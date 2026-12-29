#!/usr/bin/env python3
"""Luck events beyond sacrifice and the luckstone: per-game counts, strong players against ordinary players.

Run on minisforum (reads /share/u/davidbau/nao/events/rawN, /share/u/davidbau/scratch-ordinary/ord, ~/nao/xlog500.txt, ~/nao/dumplogs):
    python3 luckevents_scan.py scan OUT.json            (about a minute on 8 workers; read-only)
then, on any machine (repository root):
    python3 tools/luckevents_scan.py analyze OUT.json data/luckevents-summary.json data/luckevents-summary.md

Cohorts (as tools/holywater_scan.py, tools/ybccheck_pets.py and tools/ordinary_prep.py)
  strong    rawN groups 'ascended' and 'near' (near-ascender = Medusa defeated, Gehennom entered or Dlvl 20+); games of 1,000+ turns;
            accounts over the book caps left out (more than 100 games of 1,000+ turns or more than 500 of 100+ turns); pieces with a
            failed status parse and the legacy 80x24 layout out, as tools/ybccheck_items_scan.py.
  ordinary  the 656 ordinary games of data/ordinary-summary.md (5,000+ turns, ended above Dlvl 20, not Gehennom), same caps.
One game = (account, start time); its pieces are merged in time order; a message already seen in an earlier piece of the game (same turn,
same text) is dropped; curses re-displays within 30 turns are dropped.  Recordings are partial: every count from messages is a lower bound,
so each share is given for all recorded games and for well-covered games (recording covers 80% or more of the game's turns).

Message strings and effects checked against nethack-c/upstream/src (NetHack 5.0.1); the table in data/luckevents-summary.md has file:line.
Messages are split on runs of two spaces, so "You break the mirror.  That's bad luck!" is two sentences.
"""
import os, re, json, sys, collections, multiprocessing, math, random, statistics, datetime

RAW = '/share/u/davidbau/nao/events/rawN/'
ORD = '/share/u/davidbau/scratch-ordinary/ord/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')
DUMP = os.path.expanduser('~/nao/dumplogs/')

# ------------------------------------------------------------------ patterns (one per C message site)
RX = [
    # moon and calendar (allmain.c:57-67): checked on the new-game record, see scan_game
    ('welcome', re.compile(r'welcome to NetHack!')),
    ('moon_full', re.compile(r'^Full moon tonight\.')),
    ('moon_new', re.compile(r'^New moon tonight\.')),
    ('fri13', re.compile(r'^Bad things can happen on Friday the 13th\.')),
    # mirrors: uhitm.c:1132 (melee), dokick.c breakobj / dothrow.c breakmsg (kicked, thrown: the "shatters into a thousand pieces" line)
    ('mirror_melee', re.compile(r"^That's bad luck!")),
    ('mirror_shatter', re.compile(r'\bmirrors? shatters?\b.* thousand pieces')),
    # pets and peacefuls: mon.c:3706-3711 (tame), 3659 ("You murderer!"), 3668 (co-aligned unicorn)
    ('pet_killed', re.compile(r'^You hear the (?:rumble of distant thunder|studio audience applaud)')),
    ('poor_kill', re.compile(r'^You (?:kill|destroy|drown|slay|dissolve|exterminate) the poor ')),
    ('murderer', re.compile(r'^You murderer!')),
    ('unicorn_guilt', re.compile(r'^You feel guilty\.\.\.')),
    ('really_attack', re.compile(r'^Really attack (?:the )?(.+?)\?')),
    ('kill_msg', re.compile(r'^You (?:kill|destroy) (?:the )?(.+?)[.!]')),
    # cannibalism eat.c:779
    ('cannibal', re.compile(r'^You cannibal!')),
    # gems to unicorns dothrow.c:2312-2380
    ('uni_grateful', re.compile(r'^(?:The |An? )?(?:white|gray|black) unicorn gratefully accepts your gift')),
    ('uni_hesitant', re.compile(r'^(?:The |An? )?(?:white|gray|black) unicorn hesitatingly accepts your gift')),
    ('uni_gracious', re.compile(r'^(?:The |An? )?(?:white|gray|black) unicorn graciously accepts your gift')),
    ('uni_junk', re.compile(r'^(?:The |An? )?(?:white|gray|black) unicorn is not interested in your junk')),
    ('uni_seen', re.compile(r'\b(white|gray|black) unicorn\b(?! (?:horn|corpse))')),
    ('throw', re.compile(r'^You (?:throw|toss) (.+?)\.?$')),
    # throne sit.c:402-453 ("You sit on the opulent throne."), outcomes sit.c:60-260
    ('sit_throne', re.compile(r'^You sit on the (?:opulent )?throne\.')),
    # praying pray.c
    ('pray', re.compile(r'^You begin praying to')),
    ('p_displeased', re.compile(r'^You feel that .+ is (?:displeased|bummed)')),
    ('p_angered', re.compile(r'Thou hast angered me')),
    ('p_relearn', re.compile(r'Thou must relearn')),
    ('p_durst', re.compile(r'Thou durst')),
    ('p_bolt', re.compile(r'^Suddenly, a bolt of lightning strikes you')),
    ('p_smited_minion', re.compile(r'^"?Then die, ')),
    ('p_pleased', re.compile(r'^You feel (?:a hopeful feeling|that .+ is (?:well-pleased|satisfied|pleased))|^You feel much better|^You are surrounded by a shimmering light')),
    # other luck sites
    ('blind_mon', re.compile(r'^The blind .+ cannot defend itself')),
    ('quest_bad', re.compile(r'^That was (?:probably )?a bad idea\.\.\.|^Whoopsie-daisy!')),
    ('elf_iron', re.compile(r'uneasy feeling about wielding cold iron')),
    ('altar_up', re.compile(r'^You feel the power of .+ increase')),
    ('altar_down', re.compile(r'^Unluckily, you feel the power of .+ decrease')),
    ('altar_wrath_cross', re.compile(r'Thou shalt pay, infidel')),
    ('altar_wrath_co', re.compile(r'How darest thou desecrate my altar')),
    ('guilty', re.compile(r'^You feel guilty\.$')),
    ('fedora_off', re.compile(r'^You were wearing .*\bfedora\b')),
    ('fedora_on', re.compile(r'^(?:You are now wearing .*\bfedora\b|[a-zA-Z] - .*\bfedora\b.*\(being worn\))')),
]
THRONE_OUT = [
    ('wish', re.compile(r'^You may wish for an object|For what do you wish\?')),
    ('luck_changing', re.compile(r'^You feel your luck is changing')),
    ('genocide', re.compile(r'Imperious order|What monster do you want to genocide|What class of monsters do you wish to genocide')),
    ('audience', re.compile(r'Thine audience hath been summoned')),
    ('curse', re.compile(r'A curse upon thee')),
    ('shock', re.compile(r'electric shock shoots')),
    ('heal', re.compile(r'You feel much, much better')),
    ('no_gold', re.compile(r'You notice you have no gold|You feel a strange sensation')),
    ('see_inv', re.compile(r'Your vision becomes clear|Your .* tingle')),
    ('map', re.compile(r'An image forms in your mind')),
    ('threatened', re.compile(r'You feel threatened')),
    ('teleport', re.compile(r'You feel a wrenching sensation')),
    ('identify', re.compile(r'You are granted an insight')),
    ('confused', re.compile(r'Your mind turns into a pretzel')),
    ('acid', re.compile(r'The throne is covered in acid')),
    ('attr_loss', re.compile(r'^You feel (?:very (?:stupid|foolish)|weak|clumsy|sick|ugly)')),
    ('attr_gain', re.compile(r'^You feel (?:tough|wise|charismatic|strong|agile|smart|smarter|dexterous)')),
    ('grease', re.compile(r'A greasy liquid sprays')),
    ('vlad', re.compile(r'Sitting on the throne was a terrible experience|your body and mind start to warp|throne somehow seems to be amused|throne disintegrates|extremely out of place')),
    ('nothing_comfortable', re.compile(r'You feel very comfortable here')),
    ('nothing_out_of_place', re.compile(r'You feel somehow out of place')),
    ('vanished', re.compile(r'throne (?:vanishes|has vanished) in a puff of logic')),
]

PRAY_MERGE = 40


def read_game(pieces, base):
    out = []
    seen_prior = set()
    last_seen = {}
    for pi, m in enumerate(pieces):
        cls = m['layout_class']
        this = set()
        for l in open(base + m['path']):
            try:
                e = json.loads(l)
            except Exception:
                continue
            if e.get('k') != 'm' or e.get('t') is None:
                continue
            key = (e['t'], e['x'])
            if key in seen_prior or key in this:
                continue
            this.add(key)
            for s in re.split(r'  +', e['x'].replace('\u2502', ' ')):
                s = s.strip()
                if not s:
                    continue
                if cls == 'curses':
                    lt = last_seen.get(s)
                    if lt is not None and 0 <= e['t'] - lt <= 30:
                        continue
                    last_seen[s] = e['t']
                d = e.get('d')
                out.append(dict(t=e['t'], d=(d[0] if isinstance(d, list) else d), xl=e.get('xl'), x=s, p=pi))
        seen_prior |= this
    return out


def ctx_before(S, i, n=4, dt=2):
    r = []
    for j in range(i - 1, max(-1, i - 1 - n), -1):
        if S[j]['p'] != S[i]['p'] or S[i]['t'] - S[j]['t'] > dt:
            break
        r.append(S[j]['x'][:90])
    return r


def scan_game(S):
    ev = []
    started = None            # (index, t) of the new-game 'welcome to NetHack!' sentence
    for i, s in enumerate(S):
        if started is None and RX[0][1].search(s['x']) and s['t'] <= 3:
            started = i
    moon = None
    if started is not None:
        moon = dict(full=False, new=False, fri13=False)
        for j in range(started, min(len(S), started + 8)):
            if S[j]['t'] > S[started]['t'] + 2:
                break
            if RX[1][1].search(S[j]['x']): moon['full'] = True
            if RX[2][1].search(S[j]['x']): moon['new'] = True
            if RX[3][1].search(S[j]['x']): moon['fri13'] = True
    last_pray = None
    pend_attack = []          # (t, name) of 'Really attack' prompts
    last_sit_i = -99
    uni_seen = set()
    for i, s in enumerate(S):
        x = s['x']
        base = dict(t=s['t'], d=s['d'], xl=s['xl'])
        for k, rx in RX[4:]:
            m = rx.search(x)
            if not m:
                continue
            if k == 'pray':
                if last_pray is not None and s['t'] - last_pray < PRAY_MERGE:
                    last_pray = s['t']; break
                last_pray = s['t']
            if k == 'really_attack':
                pend_attack.append((s['t'], m.group(1)))
                ev.append(dict(base, k=k, x=x[:80]))
                break
            if k == 'kill_msg':
                nm = m.group(1).strip()
                for (t0, name) in pend_attack:
                    if 0 <= s['t'] - t0 <= 2 and nm == name:
                        ev.append(dict(base, k='peaceful_attack_kill', x=x[:80]))
                        break
                pend_attack = [(t0, n) for (t0, n) in pend_attack if s['t'] - t0 <= 2]
                break
            if k == 'uni_seen':
                if m.group(1) in uni_seen:
                    break
                uni_seen.add(m.group(1))
                ev.append(dict(base, k=k, color=m.group(1), x=x[:80]))
                break
            if k == 'throw':
                break          # context only (used for the gems below), not an event
            if k in ('uni_grateful', 'uni_hesitant', 'uni_gracious', 'uni_junk'):
                ctx = ctx_before(S, i)
                thrown = None
                for c in ctx:
                    mm = re.match(r'^(?:The |An? )?(?:white|gray|black) unicorn catches (?:the |an? |\d+ )?(.+?)\.?$', c)
                    if mm:
                        thrown = mm.group(1)
                        break
                ev.append(dict(base, k=k, x=x[:80], ctx=ctx[:3], thrown=thrown))
                break
            if k == 'sit_throne':
                outs = []
                for j in range(i + 1, min(len(S), i + 12)):
                    if S[j]['p'] != s['p'] or S[j]['t'] - s['t'] > 2 or RX_SIT.search(S[j]['x']):
                        break
                    for ok, orx in THRONE_OUT:
                        if orx.search(S[j]['x']):
                            outs.append(ok)
                ev.append(dict(base, k=k, outs=outs, nxt=[S[j]['x'][:70] for j in range(i + 1, min(len(S), i + 4)) if S[j]['t'] - s['t'] <= 2]))
                break
            if k == 'guilty':
                ctx = ctx_before(S, i, 4, 1)
                kind = 'scroll' if any(re.search(r'scroll|As you read|punish', c) for c in ctx) else 'corpse' if any('corpse' in c or 'tastes' in c or 'taste' in c for c in ctx) else 'other'
                ev.append(dict(base, k=k, kind=kind, ctx=ctx[:3]))
                break
            if k in ('mirror_shatter', 'mirror_melee', 'murderer', 'pet_killed', 'cannibal', 'unicorn_guilt', 'poor_kill', 'p_displeased', 'p_angered',
                     'p_relearn', 'p_durst', 'p_bolt', 'p_smited_minion', 'blind_mon', 'quest_bad', 'elf_iron', 'altar_wrath_cross', 'altar_wrath_co'):
                ev.append(dict(base, k=k, x=x[:100], ctx=ctx_before(S, i, 3, 1)))
                break
            ev.append(dict(base, k=k, x=x[:100]))
            break
    return ev, moon, started is not None


RX_SIT = RX[[k for k, _ in RX].index('sit_throne')][1]


def cov(ps):
    iv = sorted((m.get('first_T') or 0, m.get('last_T') or 0) for m in ps)
    c = 0; cur = None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: c += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur: c += cur[1] - cur[0]
    return c


def do(job):
    kind, name, start, base, ps, r = job
    ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
    S = read_game(ps, base)
    ev, moon, fromstart = scan_game(S)
    return dict(kind=kind, group=ps[0]['group'], name=name, start=start, role=r.get('role'), race=r.get('race'), align0=r.get('align0') or r.get('align'),
                turns=int(r['turns']), capped=bool(r.get('capped')), death=r.get('death'), maxlvl=r.get('maxlvl'), observed=cov(ps), n_pieces=len(ps), from_start=fromstart, moon=moon,
                layouts=sorted({m['layout_class'] for m in ps}), events=ev)


def moon_calendar(starttime):
    """phase_of_the_moon() and friday_13th() of calendar.c for the game's start time, server clock (UTC, checked against the recordings)"""
    lt = datetime.datetime.fromtimestamp(int(starttime), datetime.timezone.utc)
    diy = lt.timetuple().tm_yday - 1
    goldn = ((lt.year - 1900) % 19) + 1
    epact = (11 * goldn + 18) % 30
    if (epact == 25 and goldn > 11) or epact == 24:
        epact += 1
    phase = ((((((diy + epact) * 6) + 11) % 177) // 22) & 7)
    return phase, (lt.weekday() == 4 and lt.day == 13)


def dump_info(name, start):
    f = DUMP + '%s.%s.txt' % (name, start)
    if not os.path.exists(f):
        return None
    txt = open(f, errors='replace').read()
    inv = re.search(r'\nInventory:\n(.*?)\n\n', txt, re.S)
    lines = [l.strip() for l in (inv.group(1).split('\n') if inv else [])]
    worn = [l for l in lines if '(being worn)' in l]
    helm = [l for l in worn if re.search(r'\b(?:helmet|helm|hard hat|cornuthaum|dunce cap|dented pot|fedora|cap of)\b', l)]
    return dict(has_inv=bool(inv), fedora_worn=any('fedora' in l for l in worn), fedora_in_pack=any('fedora' in l for l in lines),
                helm_worn=[re.sub(r'^[a-zA-Z] - ', '', l)[:70] for l in helm][:2])


def scan(outf):
    rows = []
    for l in open(XLOG, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' in d and 'starttime' in d and 'turns' in d:
            rows.append(d)
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    drop = collections.Counter()
    games = collections.OrderedDict()
    seen = set()
    for m in json.load(open(RAW + 'MANIFEST.json')):
        name, start = m['game']
        r = X.get((name, start))
        if r is None: drop['no xlog row'] += 1; continue
        if name in skip: drop['capped account'] += 1; continue
        if int(r['turns']) < 1000: drop['under 1000 turns'] += 1; continue
        if m['id'] in seen: continue
        seen.add(m['id'])
        if not m.get('status_ok') or m['layout_class'].startswith('legacy'):
            drop['legacy or failed status piece'] += 1; continue
        games.setdefault(('strong', name, start), (RAW, r, []))[2].append(m)
    nstrong = len(games)
    for m in json.load(open(ORD + 'MANIFEST.json')):
        name, start = m['game']
        r = X.get((name, start))
        if r is None: drop['ord no xlog row'] += 1; continue
        if int(r['turns']) < 1000: drop['ord under 1000 turns'] += 1; continue
        if name in skip: r = dict(r, capped='1')      # kept, flagged: the analysis leaves them out and reports them as a sensitivity row
        games.setdefault(('ordinary', name, start), (ORD + 'raw/', r, []))[2].append(m)
    jobs = [(k[0], k[1], k[2], v[0], v[2], v[1]) for k, v in games.items()]
    print(len(jobs), 'games', nstrong, 'strong', dict(drop), flush=True)
    with multiprocessing.Pool(8) as p:
        res = p.map(do, jobs, chunksize=4)
    for g in res:
        if g['kind'] == 'strong':
            g['dump'] = dump_info(g['name'], g['start'])
    # all uncapped games of 1,000+ turns: calendar moon and Friday the 13th at the start time, role counts, Monk and Archeologist denominators
    allg = []
    for r in rows:
        if r['name'] in skip or int(r['turns']) < 1000:
            continue
        ph, f13 = moon_calendar(r['starttime'])
        allg.append((r['name'], r['starttime'], r.get('role'), r.get('race'), int(r['turns']), ph, f13))
    # calendar check on the recorded new-game messages
    chk = collections.Counter()
    for g in res:
        if g['moon'] is None:
            continue
        ph, f13 = moon_calendar(g['start'])
        chk[(('full' if g['moon']['full'] else 'new' if g['moon']['new'] else 'none'), ('full' if ph == 4 else 'new' if ph == 0 else 'none'),
             g['moon']['fri13'], f13)] += 1
    json.dump(dict(games=res, all_games=allg, excluded=dict(drop), capped_accounts=len(skip),
                   calendar_check=[[list(k), v] for k, v in chk.items()]), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res), 'games', len({g['name'] for g in res}), 'accounts', sum(len(g['events']) for g in res), 'events')


# ====================================================================== analysis
def pct(a, b):
    return round(100.0 * a / b, 1) if b else None


def boot_share(items, pred, n=1000, seed=7):
    """5th-95th percentile of the share of games satisfying pred, resampling accounts (items = list of (account, game))"""
    by = collections.defaultdict(list)
    for a, g in items:
        by[a].append(1 if pred(g) else 0)
    accts = list(by)
    if not accts:
        return None
    rnd = random.Random(seed)
    vals = []
    for _ in range(n):
        h = t = 0
        for _ in accts:
            v = by[accts[rnd.randrange(len(accts))]]
            h += sum(v); t += len(v)
        vals.append(100.0 * h / t)
    vals.sort()
    return [round(vals[int(n * .05)], 1), round(vals[int(n * .95)], 1)]


def boot_rate(games, counts, n=1000, seed=11):
    """events per 10,000 recorded turns with the 5th-95th percentile of account resamples"""
    by = collections.defaultdict(lambda: [0, 0])
    for g, c in zip(games, counts):
        by[g['name']][0] += c; by[g['name']][1] += g['observed']
    accts = list(by)
    if not accts or not sum(v[1] for v in by.values()):
        return None
    pt = 10000.0 * sum(v[0] for v in by.values()) / sum(v[1] for v in by.values())
    rnd = random.Random(seed)
    vals = []
    for _ in range(n):
        h = t = 0
        for _ in accts:
            v = by[accts[rnd.randrange(len(accts))]]
            h += v[0]; t += v[1]
        vals.append(10000.0 * h / t if t else 0.0)
    vals.sort()
    return [round(pt, 2), round(vals[int(n * .05)], 2), round(vals[int(n * .95)], 2)]


def per_group(games, key, minmatch=1):
    """share of games with at least one event key, with interval, median count among games that have any, accounts"""
    c = [sum(1 for e in g['events'] if e['k'] == key) if isinstance(key, str) else sum(1 for e in g['events'] if e['k'] in key) for g in games]
    has = [x for x in c if x >= minmatch]
    n = len(games)
    items = [(g['name'], g) for g in games]
    flag = {id(g): (x >= minmatch) for g, x in zip(games, c)}
    obs = sum(g['observed'] for g in games)
    rate = boot_rate(games, c)
    return dict(rate_per_10k_observed_turns=rate, games=n, accounts=len({g['name'] for g in games}), games_with=len(has), accounts_with=len({g['name'] for g, x in zip(games, c) if x >= minmatch}),
                share=pct(len(has), n), interval=boot_share(items, lambda g: flag[id(g)]) if n else None,
                total=sum(c), median_among_with=statistics.median(has) if has else None, max=max(c) if c else 0,
                per_1000_observed_turns=round(1000.0 * sum(c) / obs, 3) if obs else None)


def cohorts(games):
    well = lambda g: g['observed'] >= 0.8 * g['turns']
    return collections.OrderedDict([
        ('strong', [g for g in games if g['kind'] == 'strong']),
        ('ordinary', [g for g in games if g['kind'] == 'ordinary' and not g['capped']]),
        ('strong_well', [g for g in games if g['kind'] == 'strong' and well(g)]),
        ('ordinary_well', [g for g in games if g['kind'] == 'ordinary' and not g['capped'] and well(g)]),
        ('ordinary_with_capped', [g for g in games if g['kind'] == 'ordinary']),
    ])


def verdict_rate(a, b):
    x, y = a['rate_per_10k_observed_turns'], b['rate_per_10k_observed_turns']
    if x is None or y is None:
        return 'no data'
    if x[2] < y[1]:
        return 'strong lower'
    if y[2] < x[1]:
        return 'strong higher'
    return 'NOT DIFFERENT'


def verdict(a, b):
    """NOT DIFFERENT when the 5th-95th intervals overlap"""
    if a['interval'] is None or b['interval'] is None:
        return 'no data'
    if a['interval'][1] < b['interval'][0]:
        return 'strong lower'
    if b['interval'][1] < a['interval'][0]:
        return 'strong higher'
    return 'NOT DIFFERENT'


def examples(games, key, n=3, field='x'):
    out = []
    for g in games:
        for e in g['events']:
            if e['k'] == key and e.get(field) and e[field] not in out:
                out.append(e[field]); break
        if len(out) >= n:
            break
    return out


def analyze(inf, outj, outm):
    D = json.load(open(inf))
    games = D['games']
    C = cohorts(games)
    S = {}
    # ---- plain event keys
    simple = collections.OrderedDict([
        ('mirror_melee', ['mirror_melee']), ('mirror_any', ['mirror_melee', 'mirror_shatter']), ('pet_killed', ['pet_killed']), ('murderer', ['murderer']),
        ('peaceful_attack_kill', ['peaceful_attack_kill']), ('really_attack', ['really_attack']), ('cannibal', ['cannibal']),
        ('unicorn_guilt', ['unicorn_guilt']), ('blind_mon', ['blind_mon']), ('quest_bad', ['quest_bad']), ('elf_iron', ['elf_iron']),
        ('altar_up', ['altar_up']), ('altar_down', ['altar_down']), ('altar_wrath_cross', ['altar_wrath_cross']), ('altar_wrath_co', ['altar_wrath_co']),
        ('uni_seen', ['uni_seen']), ('uni_gift', ['uni_grateful', 'uni_hesitant', 'uni_gracious', 'uni_junk']), ('uni_grateful', ['uni_grateful']),
        ('uni_hesitant', ['uni_hesitant']), ('uni_gracious', ['uni_gracious']), ('uni_junk', ['uni_junk']),
        ('sit_throne', ['sit_throne']),
        ('pray', ['pray']), ('p_displeased', ['p_displeased']), ('p_angered', ['p_angered']), ('p_relearn', ['p_relearn']), ('p_durst', ['p_durst']),
        ('p_bolt', ['p_bolt']), ('p_smited_minion', ['p_smited_minion']),
        ('pray_bad_any', ['p_displeased', 'p_angered', 'p_relearn', 'p_durst', 'p_bolt', 'p_smited_minion']),
    ])
    for key, ks in simple.items():
        S[key] = {c: per_group(g, ks) for c, g in C.items()}
        S[key]['verdict'] = verdict(S[key]['strong'], S[key]['ordinary'])
        S[key]['verdict_well_covered'] = verdict(S[key]['strong_well'], S[key]['ordinary_well'])
        S[key]['verdict_rate'] = verdict_rate(S[key]['strong'], S[key]['ordinary'])
        S[key]['examples'] = examples(games, ks[0])
    # ---- bad prayers: any of the smiting or angry results, per prayer
    bad = ['p_displeased', 'p_angered', 'p_relearn', 'p_durst', 'p_bolt', 'p_smited_minion']
    pr = {}
    for c in ('strong', 'ordinary', 'ordinary_with_capped'):
        n = bad_n = near_lines = loose = 0
        kinds = collections.Counter()
        for g in C[c]:
            ps = sorted(e['t'] for e in g['events'] if e['k'] == 'pray')
            lines = [e for e in g['events'] if e['k'] in bad]
            n += len(ps)
            used = set()
            for t0 in ps:
                hit = [i for i, e in enumerate(lines) if 0 <= e['t'] - t0 <= 8]
                if hit:
                    bad_n += 1
                    for i in hit: used.add(i); kinds[lines[i]['k']] += 1
            loose += len(lines) - len(used)
        pr[c] = dict(prayers=n, prayers_followed_by_bad_line=bad_n, bad_per_100_prayers=round(100.0 * bad_n / n, 1) if n else None,
                     bad_lines_not_after_a_prayer=loose, line_kinds_after_prayers=dict(kinds), games_with_prayer=sum(1 for g in C[c] if any(e['k'] == 'pray' for e in g['events'])))
    S['pray_rates'] = pr
    # ---- unicorns: co-aligned seen, gifts, identified gems
    amap = {'Law': 'white', 'Neu': 'gray', 'Cha': 'black'}
    uni = {}
    for c in ('strong', 'ordinary', 'ordinary_with_capped'):
        gs = C[c]
        co = []
        anyu = []
        thr = []
        for g in gs:
            seen = {e['color'] for e in g['events'] if e['k'] == 'uni_seen'}
            if seen: anyu.append(g)
            if amap.get(g['align0']) in seen: co.append(g)
            if any(e['k'] in ('uni_grateful', 'uni_hesitant', 'uni_gracious', 'uni_junk') for e in g['events']): thr.append(g)
        gifts = [e for g in gs for e in g['events'] if e['k'] in ('uni_grateful', 'uni_hesitant', 'uni_gracious', 'uni_junk')]

        def name_class(t):
            # the catch line names the gem as the hero sees it ("catches the gem called gem", "the violet gem", "the agate stone", "the diamond"):
            # "called"/"named" = a guess (+2 co-aligned); "<colour> gem" or "gray stone" = unidentified (+1); "worthless piece of ... glass" = identified glass
            # (no Luck, "not interested"); any other name = an identified gem (+5 co-aligned, random -3 to +3 cross-aligned)
            if not t: return 'unknown'
            if re.search(r'\b(?:called|named)\b', t): return 'guess'
            if re.search(r'worthless piece', t): return 'identified_glass'
            if re.search(r'\bgem$|^gray stone$', t): return 'unidentified'
            return 'identified'
        co_g = [e for g in co for e in g['events'] if e['k'] == 'uni_grateful']
        uni[c] = dict(games=len(gs), games_meeting_any_unicorn=len(anyu), share_any=pct(len(anyu), len(gs)), games_meeting_coaligned=len(co),
                      share_coaligned=pct(len(co), len(gs)), games_that_threw_gem=len(thr), thrown_share_of_coaligned_games=pct(sum(1 for g in thr if g in co), len(co)),
                      gifts=len(gifts), by_kind=dict(collections.Counter(e['k'] for e in gifts)),
                      grateful_by_name_class=dict(collections.Counter(name_class(e.get('thrown')) for e in gifts if e['k'] == 'uni_grateful')),
                      hesitant_by_name_class=dict(collections.Counter(name_class(e.get('thrown')) for e in gifts if e['k'] == 'uni_hesitant')),
                      gracious_by_name_class=dict(collections.Counter(name_class(e.get('thrown')) for e in gifts if e['k'] == 'uni_gracious')),
                      games_grateful_identified=len({(g['name'], g['start']) for g in gs for e in g['events'] if e['k'] == 'uni_grateful' and name_class(e.get('thrown')) == 'identified'}),
                      accounts_grateful_identified=len({g['name'] for g in gs for e in g['events'] if e['k'] == 'uni_grateful' and name_class(e.get('thrown')) == 'identified'}),
                      accounts_meeting_coaligned=len({g['name'] for g in co}),
                      median_identified_per_game=statistics.median(list(collections.Counter((g['name'], g['start']) for g in gs for e in g['events'] if e['k'] == 'uni_grateful' and name_class(e.get('thrown')) == 'identified').values()) or [0]),
                      games_grateful_any=len({(g['name'], g['start']) for g in gs for e in g['events'] if e['k'] == 'uni_grateful'}),
                      thrown_samples=sorted({e.get('thrown') for e in gifts if e.get('thrown')})[:14])
    S['unicorn'] = uni
    # ---- throne
    th = {}
    for c in ('strong', 'ordinary', 'ordinary_with_capped'):
        gs = C[c]
        sits = [e for g in gs for e in g['events'] if e['k'] == 'sit_throne']
        n_by_game = [sum(1 for e in g['events'] if e['k'] == 'sit_throne') for g in gs]
        oc = collections.Counter()
        gw = collections.defaultdict(set)
        for g in gs:
            for e in g['events']:
                if e['k'] == 'sit_throne':
                    for o in set(e['outs']):
                        oc[o] += 1; gw[o].add((g['name'], g['start']))
        th[c] = dict(sits=len(sits), games_with_sit=sum(1 for x in n_by_game if x), accounts_with_sit=len({g['name'] for g, x in zip(gs, n_by_game) if x}),
                     median_sits_among=statistics.median([x for x in n_by_game if x]) if any(n_by_game) else None,
                     outcomes={k: dict(sits=v, games=len(gw[k])) for k, v in oc.most_common()},
                     sits_with_no_listed_outcome=sum(1 for e in sits if not e['outs']))
    S['throne_detail'] = th
    # ---- victims of "You murderer!"
    mv = collections.Counter()
    for c in ('strong', 'ordinary', 'ordinary_with_capped'):
        for g in C[c]:
            for e in g['events']:
                if e['k'] == 'murderer':
                    nm = next((re.sub(r'^You (?:kill|destroy) (?:the )?', '', x).rstrip('!.') for x in e['ctx'] if x.startswith('You kill') or x.startswith('You destroy')), '(not shown)')
                    mv[(c, g['align0'], nm)] += 1
    S['murder_victims'] = [[list(k), v] for k, v in mv.most_common()]
    # ---- throne, tty pieces only (curses drops a repeated sentence within 30 turns, so repeated sits undercount there)
    tt = {}
    for c in ('strong', 'ordinary', 'ordinary_with_capped'):
        gs = [g for g in C[c] if g['layouts'] == ['tty']]
        sits = [sum(1 for e in g['events'] if e['k'] == 'sit_throne') for g in gs]
        tt[c] = dict(games=len(gs), games_with_sit=sum(1 for x in sits if x), share=pct(sum(1 for x in sits if x), len(gs)), sits=sum(sits),
                     median_sits_among=statistics.median([x for x in sits if x]) if any(sits) else None)
    S['throne_tty_only'] = tt
    # ---- Monk guilt
    mon = {}
    for c in ('strong', 'ordinary', 'ordinary_with_capped'):
        gs = [g for g in C[c] if g['role'] == 'Mon']
        k = {kind: [sum(1 for e in g['events'] if e['k'] == 'guilty' and e['kind'] == kind) for g in gs] for kind in ('corpse', 'other', 'scroll')}
        meat = [a + b for a, b in zip(k['corpse'], k['other'])]
        mon[c] = dict(monk_games=len(gs), accounts=len({g['name'] for g in gs}), games_guilty=sum(1 for x in meat if x), share=pct(sum(1 for x in meat if x), len(gs)),
                      interval=boot_share([(g['name'], g) for g in gs], lambda g: any(e['k'] == 'guilty' and e['kind'] != 'scroll' for e in g['events'])) if gs else None,
                      total=sum(meat), median_among=statistics.median([x for x in meat if x]) if any(meat) else None, max=max(meat) if meat else 0,
                      scroll_guilt=sum(k['scroll']), by_kind=dict(corpse=sum(k['corpse']), other=sum(k['other'])),
                      per_1000_observed_turns=round(1000.0 * sum(meat) / max(1, sum(g['observed'] for g in gs)), 3),
                      examples=[e['ctx'][:2] for g in gs for e in g['events'] if e['k'] == 'guilty' and e['kind'] != 'scroll'][:4])
        gs_w = [g for g in gs if g['observed'] >= 0.8 * g['turns']]
        mon[c]['well_covered_games'] = len(gs_w)
        mon[c]['well_covered_share'] = pct(sum(1 for g in gs_w if any(e['k'] == 'guilty' and e['kind'] != 'scroll' for e in g['events'])), len(gs_w))
    S['monk'] = mon
    S['monk']['verdict'] = ('NOT DIFFERENT' if (mon['strong']['interval'] and mon['ordinary']['interval'] and mon['strong']['interval'][1] >= mon['ordinary']['interval'][0]
                                                 and mon['ordinary']['interval'][1] >= mon['strong']['interval'][0]) else 'differs')
    # ---- Archeologist fedora
    arc = {}
    for c in ('strong', 'ordinary', 'ordinary_with_capped'):
        gs = [g for g in C[c] if g['role'] == 'Arc']
        off = [g for g in gs if any(e['k'] == 'fedora_off' for e in g['events'])]
        on = [g for g in gs if any(e['k'] == 'fedora_on' for e in g['events'])]
        arc[c] = dict(arc_games=len(gs), accounts=len({g['name'] for g in gs}), took_fedora_off=len(off), share_off=pct(len(off), len(gs)), put_fedora_on=len(on), share_on=pct(len(on), len(gs)))
    ds = [g for g in C['strong'] if g['role'] == 'Arc' and g.get('dump')]
    arc['strong']['dumplogs'] = len(ds)
    arc['strong']['fedora_worn_at_end'] = sum(1 for g in ds if g['dump']['fedora_worn'])
    arc['strong']['fedora_in_pack_not_worn'] = sum(1 for g in ds if g['dump']['fedora_in_pack'] and not g['dump']['fedora_worn'])
    arc['strong']['helm_worn_instead'] = collections.Counter(re.sub(r'^(?:a|an|the)\s+(?:(?:blessed|uncursed|cursed|greased|fireproof|rustproof|rotproof|corrodeproof|tempered|thoroughly|very|\+\d+|-\d+)\s+)*', '', h.split(' named')[0].split(' (')[0])
                                                              for g in ds if not g['dump']['fedora_worn'] for h in g['dump']['helm_worn'][:1]).most_common(6)
    S['fedora'] = arc
    # ---- moon and Friday the 13th: recorded new-game message, from-start games; and the calendar for every uncapped game of 1,000+ turns
    mo = {}
    for c in ('strong', 'ordinary', 'ordinary_with_capped'):
        gs = [g for g in C[c] if g['moon'] is not None]
        mo[c] = dict(games_from_start=len(gs), accounts=len({g['name'] for g in gs}),
                     full=sum(1 for g in gs if g['moon']['full']), new=sum(1 for g in gs if g['moon']['new']), fri13=sum(1 for g in gs if g['moon']['fri13']))
        for k in ('full', 'new', 'fri13'):
            mo[c]['share_' + k] = pct(mo[c][k], len(gs))
            mo[c]['interval_' + k] = boot_share([(g['name'], g) for g in gs], lambda g, k=k: g['moon'][k]) if gs else None
    cal = collections.Counter(); calf = 0
    for (n, s, role, race, turns, ph, f13) in D['all_games']:
        cal['games'] += 1
        cal['full'] += ph == 4; cal['new'] += ph == 0; cal['fri13'] += bool(f13)
    mo['calendar_all_uncapped_games_1000_turns'] = dict(cal, share_full=pct(cal['full'], cal['games']), share_new=pct(cal['new'], cal['games']), share_fri13=pct(cal['fri13'], cal['games']))
    # strong vs others by calendar: strong keys
    keyset = {(g['name'], g['start']): g for g in games}
    cs = collections.Counter(); co = collections.Counter()
    for (n, s, role, race, turns, ph, f13) in D['all_games']:
        g = keyset.get((n, s))
        tgt = cs if (g and g['kind'] == 'strong') else co if (g and g['kind'] == 'ordinary') else None
        if tgt is not None:
            tgt['games'] += 1; tgt['full'] += ph == 4; tgt['new'] += ph == 0; tgt['fri13'] += bool(f13)
    mo['calendar_strong'] = dict(cs); mo['calendar_ordinary'] = dict(co)
    mo['calendar_check_recorded_vs_clock'] = D['calendar_check']
    S['moon'] = mo
    # ---- cannibal by race (who can be a cannibal: not Orc, not Caveman)
    cb = collections.Counter()
    for c in ('strong', 'ordinary', 'ordinary_with_capped'):
        for g in C[c]:
            for e in g['events']:
                if e['k'] == 'cannibal':
                    cb[(c, g['race'], g['role'])] += 1
    S['cannibal_by_race_role'] = [[list(k), v] for k, v in cb.most_common()]
    S['cannibal_contexts'] = [[g['kind'], g['race'], g['role'], e['x'], e['ctx'][:2]] for g in games for e in g['events'] if e['k'] == 'cannibal'][:12]
    S['cohort'] = {c: dict(games=len(g), accounts=len({x['name'] for x in g}), observed_turns=sum(x['observed'] for x in g), game_turns=sum(x['turns'] for x in g),
                           median_game_turns=statistics.median(x['turns'] for x in g), roles=dict(collections.Counter(x['role'] for x in g).most_common(13)))
                   for c, g in C.items()}
    S['excluded'] = D['excluded']; S['capped_accounts'] = D['capped_accounts']
    json.dump(S, open(outj, 'w'), indent=1)
    write_md(S, C, outm)


C_TABLE = """
## The C effects (nethack-c/upstream/src, NetHack 5.0.1)

| event | Luck | message | where |
|---|---|---|---|
| mirror broken by a melee hit | -2 | "You break the mirror.  That's bad luck!" | uhitm.c:1130-1133 |
| mirror broken by a kick, a throw or any hero-caused break | -2 | "A mirror shatters into a thousand pieces!" | dokick.c:444-445 and 1722-1724, dothrow.c:2494-2496 |
| egg laid by you broken | -1 each, at most -5 | "Splat!" | dokick.c:448-450 and 1727-1729, dothrow.c:2526-2528, uhitm.c:1196-1200 |
| pet killed by you | -1 (mon.c:3665), alignment -15 | "You hear the rumble of distant thunder..." (hallucinating: "You hear the studio audience applaud!"); there is no "shrieks of anguish" line in 5.0.1 | mon.c:3665, 3702-3712 |
| peaceful killed by you | -1 half of the time, alignment -5 | none of its own | mon.c:3665, 3722 |
| human peaceful or watchman killed, hero not chaotic | -2 more, telepathy lost | "You murderer!" | mon.c:3648-3662 |
| co-aligned unicorn killed | -5 | "You feel guilty..." | mon.c:3666-3669 |
| quest leader killed | -20, god angry +7 | "That was a bad idea..." | mon.c:3677-3682 |
| quest guardian killed | -4 | "That was probably a bad idea..." (hallucinating: "Whoopsie-daisy!") | mon.c:3688-3694 |
| hero's own race eaten (not for Orcs and Cavemen) | -2 to -5 (rn1(4,2)), permanent aggravate monster | "You cannibal!  You will regret this!" | eat.c:770-786 |
| gem thrown to a unicorn, co-aligned | +5 identified, +2 named or guessed, +1 unknown | "The X unicorn gratefully accepts your gift." | dothrow.c:2330-2332, 2345-2347, 2360-2362 |
| gem thrown to a unicorn, cross-aligned | random -3 to +3 identified, -1 to +1 otherwise | "... hesitatingly accepts your gift." | dothrow.c:2333-2335, 2348-2350, 2363-2365 |
| worthless glass or other non-gem thrown, unidentified | 0 | "... graciously accepts your gift."; identified or named non-gems: "... is not interested in your junk." | dothrow.c:2336-2339 (identified or named non-gem), 2366-2368 (unknown) |
| throne: curse | -1, or -rnd(2) if Luck is above 1; blinded 250 to 349 turns; at Luck 0 or less a random curse instead | "A curse upon thee for sitting upon this most holy throne!" | sit.c:134-142 |
| throne: luck is changing | +1 when Luck + rn2(5) is below 0, else a wish | "You feel your luck is changing." / "You may wish for an object." | sit.c:104-110 |
| throne: genocide, audience, others | no Luck | "By thine Imperious order, Sire..." and so on | sit.c:57-205; each sit has a 1 in 3 chance of an effect (sit.c:45), then 1 in 13 for each of the 13 effects |
| Archeologist puts on a fedora / takes it off | +1 / -1 | none | do_wear.c:437-440 and 523-526 |
| Archeologist wearing a fedora at a timeout | Luck times out toward +1, not 0 | none | timeout.c:603-604; the starting fedora is set with setworn (u_init.c:1271), so it gives no +1 until the first timeout (turn 600) |
| full moon at the start | +1 (and times out toward +1) | "You are lucky!  Full moon tonight." | allmain.c:58-61, timeout.c:595 |
| new moon at the start | none in 5.0.1 (every hissing cockatrice starts stoning, uhitm.c:4245) | "Be careful!  New moon tonight." | allmain.c:62 |
| Friday the 13th at the start | -1 (and times out toward -1, so prayer fails all day at Luck below 0) | "Watch out!  Bad things can happen on Friday the 13th." | allmain.c:65-68, timeout.c:597 |
| a save and restore | the moon and Friday adjustments are taken off at save and put back at restore | none | save.c:141-145 |
| prayer too soon | -3, prayer timeout up, god angry +1, then the angry-god roll | "You feel that X is displeased." is its mildest result; "Thou must relearn thy lessons!" (level lost), "Thou hast angered me." (curse, minions, lightning) | pray.c:2152-2154, 2318-2322, angrygods 700-790 |
| prayer with Luck below 0 | the angry-god roll with the Luck-weighted anger | as above | pray.c:2155-2156, 2323-2324 |
| altar converted to your god / the attempt fails | +1 / -1 | "You feel the power of X increase." / "Unluckily, you feel the power of X decrease." | pray.c:1667 and 1688 |
| you convert to the altar's god / sacrifice rejected | -3 / -5 | "Beware, Conversion is costly" | pray.c:1646 and 1653 |
| another god's altar desecrated (dig, kick, eat, engrave, sit) | -1 (5% -2) when Luck is above -5, odds falling toward -5; or Wis -1 and alignment -1 on your own altar | "Thou shalt pay, infidel!" / "How darest thou desecrate my altar!" | pray.c:2652-2673, callers dig.c:428, dokick.c:1071, eat.c:3776, engrave.c:1016, sit.c:532 |
| fake Amulet sacrificed | -1 unidentified / -3 known | "You realize you have made a mistake." | pray.c:1611-1622 |
| attacking a blinded floating eye | -1 with chance 1 in 500 | "The blind floating eye cannot defend itself." | uhitm.c:6048-6052 |
| elf wielding an iron weapon | would be -1, but the code is under `#if 0` | "You have an uneasy feeling about wielding cold iron." | wield.c:253-260 (disabled) |
| magic whistle sends a pet onto a deadly trap | -1 | none | apply.c:584 |
| Sokoban rule broken | -1 | see the book | trap.c:7043 |
"""

RECS = """
## Recommendations for the Luck section

Verdict language: DIFFERENT means the 5th to 95th percentile intervals of account resamples do not overlap; counts are lower bounds from partial recordings.

- List (strong players differ): throwing identified gems to a co-aligned unicorn. The book's line "Ascenders seldom bother" does not hold in these recordings: 37 strong games threw an identified gem that was accepted gratefully, 30% of the 125 strong games that met a co-aligned unicorn (22 of 70 such accounts; 28 ascended and 10 near-ascended games), against 1 of 24 ordinary games. Add the 3 values (+5, +2, +1) and that glass gives nothing.
- List (strong players differ): the throne. 14% of strong games sit on a throne (median 4 sits among those) against 2% of ordinary games; 3.5% of strong games got a wish and 3.0% a genocide that way. The Luck effects are small: a curse costs 1 or 2 Luck only when Luck is positive, and a wish needs Luck + rn2(5) of 0 or more, so bad Luck can turn the wish into +1 Luck.
- List (same for everyone, but cheap to state and rare to know): Friday the 13th is -1 Luck all game and the timeout target is -1, so prayer fails until you raise Luck; full moon is +1. 12% of games start on a full moon and 0.5% on Friday the 13th (clock of the start time, checked against the message in 99% of recorded games). Strong players are not different.
- List (same for everyone): killing your pet is -1 Luck and -15 alignment ("rumble of distant thunder"); praying too soon is -3 Luck; desecrating an altar of another god (kick, dig, eat, engrave, sit) is -1; Archeologist fedora is +1. Strong players kill pets as often as others by rate.
- Skip: elves and iron (code disabled in 5.0.1), attacking a blind monster (1 in 500, never seen), quest leader (-20) and guardians (-4; never seen), breaking a mirror (one kicked mirror in 742 games, none in melee; the book line stays), eggs, magic whistle.
- Alignment text, not Luck: the Monk "You feel guilty." is -1 alignment per meat meal. 38% of strong Monk games (9 of 24) show it, median 3 times among those, against 10% (1 of 10) of ordinary Monk games and 22% (5 of 23) with the capped accounts; the intervals overlap. The strong ones eat floating eye and wraith corpses on purpose.
"""


def fmt(p):
    iv = p['interval']
    return '%s%% (%s to %s)' % (p['share'], iv[0], iv[1]) if iv else str(p['share'])


def write_md(S, C, outm):
    L = []
    w = L.append
    w('# Luck events beyond sacrifice and the luckstone: strong against ordinary players\n')
    w('Tool: `tools/luckevents_scan.py` (scan on minisforum, `analyze` here). Cohorts: strong = ascended and near-ascended games of 1,000+ turns, accounts over the book caps left out; ordinary = the 656-game ordinary cohort of `data/ordinary-summary.md` with the same caps (377 of the 656 games come from accounts over the caps and are left out of the headline; the cohort `ordinary_with_capped` in the json and the Monk, Archeologist, unicorn and throne blocks is the sensitivity check). Strong games are 6 times longer than ordinary games (median 46,907 against 7,885 turns) and the recordings cover 16% of strong turns against 46% of ordinary turns, so compare the rates per 10,000 recorded turns as well as the shares of games. One game = (account, start time); curses re-displays within 30 turns dropped. Recordings are partial, so every count from messages is a lower bound; "well covered" = the recording spans 80% or more of the game\'s turns. Intervals are 5th to 95th percentiles of account resamples; NOT DIFFERENT means the intervals overlap. Numbers: `data/luckevents-summary.json`.\n')
    for c, v in S['cohort'].items():
        w('- %s: %d games, %d accounts, %d recorded turns of %d, median game %d turns' % (c, v['games'], v['accounts'], v['observed_turns'], v['game_turns'], v['median_game_turns']))
    w('\nExcluded while building the cohort: %s; %d capped accounts.\n' % (S['excluded'], S['capped_accounts']))
    w('## Per-game table (share of games with at least one; median count among games that have any)\n')
    w('| event | strong | ordinary | all recorded | well-covered games | per 10,000 recorded turns (strong, ordinary, verdict) |')
    w('|---|---|---|---|---|---|')
    for key, label in (('mirror_any', 'mirror broken (melee line or "shatters into a thousand pieces")'), ('mirror_melee', 'melee mirror break "That\'s bad luck!"'),
                       ('pet_killed', 'pet killed by you ("rumble of distant thunder" or applause)'), ('murderer', '"You murderer!"'),
                       ('really_attack', '"Really attack?" prompt (peaceful or pet)'), ('peaceful_attack_kill', 'prompt then kill of the same monster within 2 turns'),
                       ('cannibal', '"You cannibal!"'), ('unicorn_guilt', 'killed a co-aligned unicorn ("You feel guilty...")'),
                       ('uni_seen', 'saw a white, gray or black unicorn'), ('uni_gift', 'threw anything a unicorn caught'), ('uni_grateful', '"gratefully accepts your gift"'),
                       ('uni_hesitant', '"hesitatingly accepts your gift"'), ('uni_gracious', '"graciously accepts your gift"'), ('uni_junk', '"is not interested in your junk"'),
                       ('sit_throne', 'sat on a throne'), ('pray', 'prayed (merged within 40 turns)'), ('pray_bad_any', 'a bad-prayer line (displeased, angered, relearn, durst, bolt, minion)'),
                       ('blind_mon', '"The blind X cannot defend itself" (1 in 500: -1)'), ('quest_bad', 'quest leader or guardian killed ("bad idea")'), ('elf_iron', '"uneasy feeling about wielding cold iron"'),
                       ('altar_up', 'altar converted ("power of X increase")'), ('altar_down', 'conversion failed ("Unluckily")'),
                       ('altar_wrath_cross', 'desecrated another god\'s altar ("Thou shalt pay, infidel!")'), ('altar_wrath_co', 'desecrated your own altar ("How darest thou")')):
        a, b = S[key]['strong'], S[key]['ordinary']
        aw, bw = S[key]['strong_well'], S[key]['ordinary_well']
        w('| %s | %d of %d: %s; median %s, total %d | %d of %d: %s; median %s, total %d | %s | strong %s, ordinary %s: %s | %s, %s: %s |' % (
            label, a['games_with'], a['games'], fmt(a), a['median_among_with'], a['total'], b['games_with'], b['games'], fmt(b), b['median_among_with'], b['total'],
            S[key]['verdict'], fmt(aw), fmt(bw), S[key]['verdict_well_covered'], a['rate_per_10k_observed_turns'], b['rate_per_10k_observed_turns'], S[key]['verdict_rate']))
    w('\nBad prayers per 100 prayers: %s\n' % json.dumps(S['pray_rates']))
    w('Murder victims: %s\n' % json.dumps(S['murder_victims']))
    w('Throne, tty-only games: %s\n' % json.dumps(S['throne_tty_only']))
    w(C_TABLE)
    w(RECS)
    w('\n## Unicorns\n')
    w(json.dumps(S['unicorn'], indent=1))
    w('\n## Throne\n')
    w(json.dumps(S['throne_detail'], indent=1))
    w('\n## Monk, "You feel guilty."\n')
    w(json.dumps(S['monk'], indent=1))
    w('\n## Archeologist fedora\n')
    w(json.dumps(S['fedora'], indent=1))
    w('\n## Moon and Friday the 13th\n')
    w(json.dumps(S['moon'], indent=1))
    w('\n## Cannibalism by race and role\n')
    w(json.dumps(S['cannibal_by_race_role']))
    w('\nContexts:\n' + '\n'.join('- ' + json.dumps(x) for x in S['cannibal_contexts']))
    w('\n## Verbatim examples\n')
    for key in ('mirror_any', 'pet_killed', 'murderer', 'cannibal', 'uni_grateful', 'uni_hesitant', 'uni_gracious', 'sit_throne', 'blind_mon', 'quest_bad', 'p_displeased', 'p_angered', 'unicorn_guilt'):
        w('- %s: %s' % (key, json.dumps(S[key]['examples'])))
    open(outm, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        scan(sys.argv[2])
    elif sys.argv[1] == 'analyze':
        analyze(sys.argv[2], sys.argv[3], sys.argv[4])
