#!/usr/bin/env python3
"""YBC check, group 'pets': hallucination and pets, ring of conflict, blue jelly passive cold, in human games.

Run on minisforum (reads the rawN message tables, the ordinary tables made by ordinary_prep.py, ~/nao/xlog500.txt):
    python3 ybccheck_pets.py scan OUT.json
then, on any machine:
    python3 tools/ybccheck_pets.py analyze OUT.json data/ybccheck-pets.json data/ybccheck-pets.md

Cohorts
  strong    rawN groups 'ascended' and 'near', games of 1,000+ turns, accounts over the book caps left out
            (more than 100 games of 1,000+ turns or more than 500 of 100+), as tools/holywater_scan.py.
  ordinary  the 656 ordinary games of data/ordinary-summary.md (5,000+ turns, ended above Dlvl 20, not Gehennom).
  all       every xlog game of 1,000+ turns from uncapped accounts (death text only, no messages).
One game = (account, start time); its pieces are merged in time order.  Curses re-displays within 30 turns are dropped.
Recordings are partial: every count from messages is a lower bound.

Message strings checked against nethack-c/upstream/src (NetHack 5.0.1):
  mon.c xkilled      pet killed by you: "You hear the rumble of distant thunder..." (hallucinating: "You hear the studio audience applaud!")
  uhitm.c attack_checks / display.h _is_safemon   "Really attack <mon>?" is skipped when Confused, Hallucinating or Stunned
  hack.c domove      a plain step into a peaceful or tame monster attacks it when is_safemon() is false (no swap)
  uhitm.c passive    AD_COLD (blue jelly, brown mold): "You are suddenly very cold!" or, cold resistant, "You feel a mild chill."
  mondata.c resist_conflict   resists if rnd(20) > min(19, Cha - monster level + your level)
"""
import os, re, json, sys, collections, statistics

RAW = '/share/u/davidbau/nao/events/rawN/'
ORD = '/share/u/davidbau/scratch-ordinary/ord/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')

# ---------------------------------------------------------------- patterns
RX_THUNDER = re.compile(r'^You hear the rumble of distant thunder')
RX_APPLAUD = re.compile(r'^You hear the studio audience applaud')
RX_POOR = re.compile(r'^You (?:kill|destroy|drown|murder|slay|dissolve|exterminate) (?:the )?poor ')
RX_REALLY = re.compile(r'^Really attack ')
RX_SAD = re.compile(r'^You have a sad feeling for a moment')
RX_YOUHIT = re.compile(r'^You (?:hit|bite|kick|punch|strike|smite|slash|thrust|pierce|whip|bash|club|slice|pound|jab|stab|chop|swing|miss|kill|destroy)\b')
RX_YELP = re.compile(r'\b(?:yelps|yowls|squeals|whines|growls|hisses|snarls|snaps|whimpers|cries out|shrieks)[.!]*$')
RX_COLD = re.compile(r'^You are suddenly very cold!')
RX_CHILL = re.compile(r'^You feel a mild chill')
RX_JELLY = re.compile(r'\bblue jelly\b')
RX_MOLD = re.compile(r'\bbrown mold\b')
RX_FREEZE = re.compile(r'\b(?:bolt of cold|frost|cone of cold|freez|frozen)\b', re.I)

RING = r'(?:uncursed |blessed |cursed )?(?:[+-]\d+ )?ring'
RX_PUTON = re.compile(r'^([a-zA-Z]) - (?:an? |\d+ )?' + RING + r'(?: of (\w[\w ]*?)| called (\w[\w ?!]*?))?(?: named \S+)?(?: \{[^}]*\})? \(on (left|right) hand\)\.?$')
RX_PUTON_ANY = re.compile(r'^([a-zA-Z]) - (?:an? |\d+ )?(?:uncursed |blessed |cursed )?(?:[+-]\d+ )?(.*?\bring\b.*?)\(on (left|right) hand\)\.?$')
RX_REMOVED = re.compile(r'^You were wearing (?:an? )?(.*?\bring\b.*?)(?: \((?:on|being) .*?\))?[.]?(?:  .*)?$')
RX_CONFL_NAME = re.compile(r'ring of conflict|ring called [^:]*conflict|ring named [^ ]* of conflict')
RX_CONFL_ANY = re.compile(r'\bring (?:of conflict|called conflict)\b|\bring called \w+ conflict\b')
RX_MVM = re.compile(r'^(?:The|Your|[A-Z][a-z]+) [^.!?]*? (?:bites|hits|misses|kicks|butts|claws|stings|gores|touches|whips|slashes|pummels|thrusts|squeezes|punches|scratches|lashes|tramples|smites|spits at|hisses at|barks at|pecks|grabs|clubs|pricks) (?:the|an?|your|it)\b')
RX_PROMPT_PUTON = re.compile(r'^What do you want to put on\?')
RX_IDENT_SRC = re.compile(r'identify|You have already identified|This is|formally|seems|You find')
RX_NAMEPROMPT = re.compile(r'^Call an? (?P<what>[^:]*ring[^:]*): (?P<typed>.*)$')

# ---------------------------------------------------------------- game reading (from holywater_scan.read_game, with hp)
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
                out.append(dict(t=e['t'], d=(d[0] if isinstance(d, list) else d), loc=e.get('loc'), xl=e.get('xl'), hp=e.get('hp'), mhp=e.get('mhp'),
                                cd=e.get('cd') or [], x=s, p=pi, cls=cls))
        seen_prior |= this
    return out


def near(S, i, dt=1, back=4):
    """sentences before i within dt turns, same piece, nearest first"""
    r = []
    for j in range(i - 1, max(-1, i - 1 - back), -1):
        if S[j]['p'] != S[i]['p'] or S[i]['t'] - S[j]['t'] > dt:
            break
        r.append(S[j])
    return r


def flags(s):
    cd = s['cd']
    return [f for f in ('Hallu', 'Conf', 'Stun') if f in cd]


def scan_game(S):
    ev = []
    worn = None            # open conflict episode
    unk = None             # open unidentified-ring wear
    first_confl = None
    for i, s in enumerate(S):
        x = s['x']
        base = dict(t=s['t'], d=s['d'], loc=s['loc'], xl=s['xl'], i=i, x=x[:110])
        # --- hallucination and pets
        if RX_THUNDER.match(x) or RX_APPLAUD.match(x):
            ctx = [n['x'][:80] for n in near(S, i, 1, 4)]
            ev.append(dict(base, k='petkill', hallu_msg=bool(RX_APPLAUD.match(x)), fl=flags(s), ctx=ctx[:3]))
        elif RX_POOR.match(x):
            ctx = [n['x'][:80] for n in near(S, i, 1, 4)]
            nxt = [S[j]['x'][:80] for j in range(i + 1, min(len(S), i + 3)) if S[j]['p'] == s['p'] and S[j]['t'] - s['t'] <= 1]
            ev.append(dict(base, k='poorkill', fl=flags(s), ctx=ctx[:3], nxt=nxt))
        elif RX_REALLY.match(x):
            ev.append(dict(base, k='really', fl=flags(s)))
        elif RX_SAD.match(x):
            ev.append(dict(base, k='sad', fl=flags(s)))
        elif RX_YELP.search(x) and not x.startswith('You'):
            prev = [n for n in near(S, i, 1, 4) if RX_YOUHIT.match(n['x'])]
            if prev:
                ev.append(dict(base, k='yelp_after_hit', fl=flags(s), ctx=[prev[0]['x'][:80]]))
        # --- blue jelly passive cold
        if RX_COLD.match(x) or RX_CHILL.match(x):
            pr = near(S, i, 1, 5)
            who = 'other'
            for n in pr:
                if RX_JELLY.search(n['x']):
                    who = 'blue jelly'; break
                if RX_MOLD.search(n['x']):
                    who = 'brown mold'; break
            hit = None
            for n in pr:
                if RX_YOUHIT.match(n['x']):
                    hit = n['x'][:60]; break
            hp_after = None
            for j in range(i + 1, min(len(S), i + 6)):
                if S[j]['p'] != s['p'] or S[j]['t'] - s['t'] > 1:
                    break
                if S[j]['hp'] is not None and S[j]['hp'] != s['hp']:
                    hp_after = S[j]['hp']; break
            ev.append(dict(base, k='cold' if RX_COLD.match(x) else 'chill', who=who, hp=s['hp'], mhp=s['mhp'], hp_after=hp_after, youhit=hit, fl=flags(s)))
        # --- conflict
        mnaming = RX_NAMEPROMPT.match(x)
        if mnaming and 'conflict' in mnaming.group('typed').lower():
            ev.append(dict(base, k='call_conflict', typed=mnaming.group('typed')[:70], what=mnaming.group('what')[:50]))
        if RX_CONFL_ANY.search(x) and 'conflict between' not in x and first_confl is None:
            first_confl = i
            ctx = [n['x'][:70] for n in near(S, i, 3, 8)]
            ev.append(dict(base, k='first_conflict', form='called' if 'called' in x else 'of',
                           shop='{buy' in x or '{sell' in x or any('{buy' in c or '{sell' in c for c in ctx),
                           ident=any(RX_IDENT_SRC.search(c) for c in ctx),
                           floor=x.startswith('You see here') or 'You see here' in x, ctx=ctx[:4]))
        pm = RX_PUTON.match(x)
        if pm and any(RX_PROMPT_PUTON.match(n['x']) for n in near(S, i, 2, 8)):
            known = pm.group(2) or pm.group(3)
            if known and 'conflict' in known:
                if worn is None:
                    worn = dict(t0=s['t'], d=s['d'], loc=s['loc'], xl=s['xl'], i0=i, form='of' if pm.group(2) else 'called', x=x[:90], mvm=0, sad=0, thunder=0, samples=[])
                ev.append(dict(base, k='puton_conflict', form='of' if pm.group(2) else 'called'))
            elif not pm.group(2):
                unk = dict(t0=s['t'], i0=i, d=s['d'], loc=s['loc'], x=x[:90], mvm=0, called=bool(pm.group(3)))
        if worn is not None:
            if RX_MVM.match(x) and 'You' not in x[:4]:
                worn['mvm'] += 1
                if len(worn['samples']) < 3:
                    worn['samples'].append(x[:90])
            if RX_SAD.match(x):
                worn['sad'] += 1
            if RX_THUNDER.match(x):
                worn['thunder'] += 1
        if unk is not None and RX_MVM.match(x):
            unk['mvm'] += 1
        rm = RX_REMOVED.match(x)
        if rm and 'ring' in rm.group(1):
            nm = rm.group(1)
            if worn is not None and 'conflict' in nm:
                worn.update(t1=s['t'], i1=i, dur=s['t'] - worn['t0'])
                ev.append(dict(base, k='conflict_episode', **{k: v for k, v in worn.items() if k not in ('i0', 'i1')}))
                worn = None
            elif unk is not None and 'conflict' not in nm and ' of ' not in nm:
                unk.update(t1=s['t'], dur=s['t'] - unk['t0'])
                ev.append(dict(base, k='unk_wear', **{k: v for k, v in unk.items() if k not in ('i0',)}))
                unk = None
    if worn is not None:
        worn.update(t1=S[-1]['t'], dur=S[-1]['t'] - worn['t0'], open=True)
        ev.append(dict(t=S[-1]['t'], k='conflict_episode', **{k: v for k, v in worn.items() if k not in ('i0', 'i1')}))
    if unk is not None:
        unk.update(t1=S[-1]['t'], dur=S[-1]['t'] - unk['t0'], open=True)
        ev.append(dict(t=S[-1]['t'], k='unk_wear', **{k: v for k, v in unk.items() if k not in ('i0',)}))
    # hallucination exposure: sentences, distinct turns, runs
    ht = sorted({s['t'] for s in S if 'Hallu' in s['cd']})
    runs = 0; last = None
    for t in ht:
        if last is None or t - last > 50:
            runs += 1
        last = t
    st = sorted({s['t'] for s in S if 'Stun' in s['cd']})
    ct = sorted({s['t'] for s in S if 'Conf' in s['cd']})
    mvm_total = sum(1 for s in S if RX_MVM.match(s['x']))
    return ev, dict(mvm_total=mvm_total, hallu_turns=len(ht), hallu_runs=runs, stun_turns=len(st), conf_turns=len(ct), n_sent=len(S))


def load_xlog():
    rows = []
    for l in open(XLOG, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' in d and 'starttime' in d and 'turns' in d:
            rows.append(d)
    return rows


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


def scan(outf):
    rows = load_xlog()
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    # all-games death table
    alld = collections.Counter(); allj = collections.Counter(); allacc = set(); jelly_acc = set()
    allrole = collections.Counter(); jrole = collections.Counter()
    for r in rows:
        if r['name'] in skip or int(r['turns']) < 1000:
            continue
        alld['games'] += 1; allacc.add(r['name']); allrole[r['role']] += 1
        if 'blue jelly' in r.get('death', ''):
            allj['jelly'] += 1; jelly_acc.add(r['name']); jrole[r['role']] += 1
            allj[r['death']] += 1
        if r.get('death', '').startswith('killed by') or r.get('death', '').startswith('poisoned') or True:
            pass
    allsummary = dict(games=alld['games'], accounts=len(allacc), jelly_deaths=allj['jelly'], jelly_accounts=len(jelly_acc),
                      jelly_texts={k: v for k, v in allj.items() if k != 'jelly'}, role_games=dict(allrole), role_jelly=dict(jrole))
    games = collections.OrderedDict()
    drop = collections.Counter()
    man = json.load(open(RAW + 'MANIFEST.json'))
    seen = set()
    for m in man:
        name, start = m['game']
        r = X.get((name, start))
        if r is None:
            drop['no xlog row'] += 1; continue
        if name in skip:
            drop['capped account'] += 1; continue
        if int(r['turns']) < 1000:
            drop['under 1000 turns'] += 1; continue
        if m['id'] in seen:
            continue
        seen.add(m['id'])
        games.setdefault(('strong', name, start), (RAW, []))[1].append(m)
    man2 = json.load(open(ORD + 'MANIFEST.json'))
    for m in man2:
        name, start = m['game']
        r = X.get((name, start))
        if r is None:
            drop['ord no xlog row'] += 1; continue
        games.setdefault(('ordinary', name, start), (ORD + 'raw/', []))[1].append(m)
    res = []
    for (kind, name, start), (base, ps) in games.items():
        ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
        r = X[(name, start)]
        S = read_game(ps, base)
        ev, expo = scan_game(S)
        res.append(dict(kind=kind, group=ps[0]['group'], name=name, start=start, role=r.get('role'), turns=int(r['turns']),
                        death=r.get('death'), maxlvl=r.get('maxlvl'), observed=cov(ps), n_pieces=len(ps),
                        layouts=sorted({m['layout_class'] for m in ps}), expo=expo, events=ev))
    # dumplogs of strong games: final inventory ring of conflict, blue jellies vanquished
    grp = {}
    for m in man:
        grp[tuple(m['game'])] = m['group']
    dl = []
    dd = os.path.expanduser('~/nao/dumplogs/')
    for fn in sorted(os.listdir(dd)):
        mm = re.match(r'^(.*)\.(\d+)\.txt$', fn)
        if not mm or (mm.group(1), mm.group(2)) not in X:
            continue
        key = (mm.group(1), mm.group(2))
        r = X[key]
        txt = open(dd + fn, errors='replace').read()
        inv = re.search(r'\nInventory:\n(.*?)\n\n', txt, re.S)
        invt = inv.group(1) if inv else ''
        cl = [l.strip() for l in invt.split('\n') if re.search(r'ring (?:of|called) conflict', l)]
        van = re.search(r'\nVanquished creatures:\n(.*?)\n\n', txt, re.S)
        bj = 0
        if van:
            for l in van.group(1).split('\n'):
                m2 = re.match(r'\s*(?:(\d+) )?(?:a |an |the )?(.*)$', l)
                if m2 and re.search(r'blue jell', m2.group(2)):
                    bj += int(m2.group(1) or 1)
        dl.append(dict(name=key[0], start=key[1], group=grp.get(key), role=r.get('role'), death=r.get('death'), turns=int(r['turns']), capped=key[0] in skip,
                       has_inv=bool(inv), conflict=bool(cl), conflict_worn=any('(on ' in l or '(being worn' in l for l in cl),
                       conflict_line=cl[:1], blue_jelly_kills=bj, never_pet='You never had a pet' in txt))
    json.dump(dict(games=res, dumplogs=dl, excluded=dict(drop), capped_accounts=len(skip), all=allsummary), open(outf, 'w'), separators=(',', ':'))
    print(len(res), 'games', len({g['name'] for g in res}), 'accounts', sum(len(g['events']) for g in res), 'events', dict(drop))


if __name__ == '__main__' and sys.argv[1] == 'scan':
    scan(sys.argv[2])


# ---------------------------------------------------------------- analysis
VERDICT = '''
## Verdicts and proposed book text

**Candidate 2, hallucination and pets: PARTLY.** The mechanic is real (Hallucination, Confusion and Stun all make a plain step into a pet an attack with no prompt; `m` into a monster only bumps: "You move right into <name>." and costs a turn, where a sober step into a peaceful says "Pardon me, <name>."). Human games: hallucination in 28.4% of strong and 16.3% of ordinary games, but a pet killed by the hero's own hand while hallucinating once in 1,202 games (0.08%). While confused or stunned there are 12 pet kills, 7 of them in melee. So it is a rare accident for people, unlike the agent's 14 in 256 games. Both groups are rarely asked "Really attack?" at all (6 strong, 9 ordinary prompts). Chapter 12-pet. Proposed: "While you are hallucinating, confused or stunned, walking into your pet attacks it and nothing asks you first. Wait it out, or step with `m`, which only bumps."

**Candidate 13, conflict: PARTLY (use and cost measured; the 'pet attacks you' recognition CANNOT BE MEASURED).** The attack lines are ordinary monster lines, so no message pattern separates a conflicted pet from any hostile; two detections tried: short wears of an unidentified ring followed by monster-vs-monster lines (5 of 58 strong wears), and the player naming the ring type "conflict" after a wear (9 strong games, 1 ordinary game, with no fixed message before it). Measured instead: 72% of ascenders and 32% of near-ascenders end with a ring of conflict (37% and 16% still wearing it), 20% of strong recorded games show it put on (median 121 turns, quartiles 40 to 295), 76% of the episodes in Gehennom, the Elemental Planes or Astral and only 4% on Dlvl 10 or shallower; monsters fight each other 69 lines per 100 turns while it is on against 2.5 otherwise; a pet dying out of sight is 10 times as frequent while it is on. Ordinary players: 1.2% of games show a known ring put on. Strong players price-identify rings (labels such as "300" or "400" in the type note) and then name the type; wearing it does not identify it. Sokoban or Minetown use cannot be separated (Dlvl 2 to 10 holds 4% of episodes). Chapter 52 (the book has one sentence on conflict and none on recognising it or on the pet cost). Proposed: "Putting on conflict does not identify it. If you wear an unknown ring and your pet or a peaceful monster attacks you, or monsters beside you start fighting each other, it is conflict: take it off at once or lose the pet. Each monster resists with chance (20 minus Charisma plus its level minus your level) in 20, at least 5%, so it works best at high level and Charisma against weaker monsters, and a guardian angel does not resist: it leaves and sends 2 to 4 hostile Angels."

**Candidate 7, blue jelly: SUPPORTED.** Strong players die to it 0 of 546 games and 105 of 124 passive hits are resisted (cold resistance); ordinary players 6 of 656 games (0.9%), damaging hits 94 against 45 resisted, median 18 HP a hit (quartiles 14.5 to 21.5, 43 hits readable). Across all 17,498 uncapped games of 1,000+ turns blue jelly kills 0.37% of games; Monks 15 of 744 (2.0%, five times the overall rate, 23% of all blue-jelly deaths from 4% of games), Barbarians 10 of 1,165 (0.9%), Wizards 13 of 4,845 (0.27%). 85 to 90% of damaging hits come right after your own hit or miss on it. Chapter 51 (what kills). Proposed: "Do not melee a blue jelly unless you resist cold: even a miss makes it freeze you for about 5d6 two times in three, and a Monk with a double punch gets it twice a turn. It never moves: shoot or throw at it, or walk around."

Contradictions with the book: none. The book says nothing about hallucination or stun with pets, nothing about blue jellies, and one line on conflict (ch52: "Wear it among many weak monsters, and take it off after.", which fits: the data say strong players wear it deep, for a few hundred turns).
'''
def dist(v):
    v = sorted(v)
    if not v:
        return None
    q = statistics.quantiles(v, n=4, method='inclusive') if len(v) > 1 else [v[0]] * 3
    return dict(n=len(v), q1=q[0], median=statistics.median(v), q3=q[2], max=v[-1], sum=sum(v))


def pct(a, b):
    return round(100.0 * a / b, 1) if b else None


RANGED = re.compile(r'In what direction|What do you want to (?:zap|throw|fire|apply)|Choose which spell|spell|ray|magic missile|arrow|dagger|explo|Boom|Lightning|boulder|blast|whizzes|bounces|blade|hammer|bolt|breath|You throw|You fire', re.I)


def analyze(scanf, outj, outm):
    d = json.load(open(scanf))
    G = d['games']
    R = {}
    kinds = ('strong', 'ordinary')
    by = {k: [g for g in G if g['kind'] == k] for k in kinds}
    R['cohort'] = {k: dict(games=len(v), accounts=len({g['name'] for g in v}), observed_turns=sum(g['observed'] for g in v),
                           median_game_turns=statistics.median([g['turns'] for g in v]),
                           ascended=sum(1 for g in v if g['group'] == 'ascended'), near=sum(1 for g in v if g['group'] == 'near'))
                   for k, v in by.items()}
    # ---------------- hallucination
    H = {}
    for k, v in by.items():
        hg = [g for g in v if g['expo']['hallu_turns'] > 0]
        H[k] = dict(games=len(v), games_hallu=len(hg), pct_hallu=pct(len(hg), len(v)),
                    accounts_hallu=len({g['name'] for g in hg}),
                    hallu_turns_per_game=dist([g['expo']['hallu_turns'] for g in hg]),
                    hallu_runs_per_game=dist([g['expo']['hallu_runs'] for g in hg]),
                    hallu_turns=sum(g['expo']['hallu_turns'] for g in v), stun_turns=sum(g['expo']['stun_turns'] for g in v),
                    conf_turns=sum(g['expo']['conf_turns'] for g in v), obs_turns=sum(g['observed'] for g in v))
        pk = [(g, e) for g in v for e in g['events'] if e['k'] == 'poorkill']
        def st(e):
            return 'Hallu' if 'Hallu' in e['fl'] else ('Conf/Stun' if e['fl'] else 'none')
        tab = collections.Counter()
        tabm = collections.Counter()
        for g, e in pk:
            tab[st(e)] += 1
            if not any(RANGED.search(c) for c in e['ctx']):
                tabm[st(e)] += 1
        H[k]['pet_kills_by_state'] = dict(tab)
        H[k]['pet_kills_no_ranged_context'] = dict(tabm)
        H[k]['pet_kill_games'] = len({(g['name'], g['start']) for g, e in pk})
        H[k]['really_prompts'] = dict(collections.Counter(st(e) for g in v for e in g['events'] if e['k'] == 'really'))
        H[k]['yelp_after_hit'] = dict(collections.Counter(st(e) for g in v for e in g['events'] if e['k'] == 'yelp_after_hit'))
        H[k]['sad_feelings'] = sum(1 for g in v for e in g['events'] if e['k'] == 'sad')
        H[k]['examples'] = [dict(x=e['x'], ctx=e['ctx'], nxt=e.get('nxt'), fl=e['fl']) for g, e in pk if e['fl']][:6]
        H[k]['thunder_applause_hallu_msg'] = sum(1 for g in v for e in g['events'] if e['k'] == 'petkill' and e['hallu_msg'])
    R['hallu'] = H
    # ---------------- conflict
    C = {}
    D = d['dumplogs']
    X = {}
    for grp in ('ascended', 'near'):
        v = [x for x in D if x['group'] == grp and not x['capped'] and x['turns'] >= 1000 and x['has_inv']]
        X[grp] = dict(n=len(v), accounts=len({x['name'] for x in v}), conflict=sum(x['conflict'] for x in v), pct=pct(sum(x['conflict'] for x in v), len(v)),
                      worn=sum(x['conflict_worn'] for x in v), pct_worn=pct(sum(x['conflict_worn'] for x in v), len(v)))
    v = [x for x in D if x['group'] in ('ascended', 'near') and not x['capped'] and x['turns'] >= 1000 and x['has_inv']]
    X['strong'] = dict(n=len(v), conflict=sum(x['conflict'] for x in v), pct=pct(sum(x['conflict'] for x in v), len(v)),
                       worn=sum(x['conflict_worn'] for x in v), pct_worn=pct(sum(x['conflict_worn'] for x in v), len(v)))
    C['final_inventory'] = X
    E = {}
    for k, v in by.items():
        eps = [(g, e) for g in v for e in g['events'] if e['k'] == 'conflict_episode']
        gms = {(g['name'], g['start']) for g, e in eps}
        durs = [e['dur'] for g, e in eps]
        inside_t = sum(e['dur'] for g, e in eps)
        inside_m = sum(e['mvm'] for g, e in eps)
        tot_m = sum(g['expo']['mvm_total'] for g in v)
        obs = sum(g['observed'] for g in v)
        locs = collections.Counter()
        for g, e in eps:
            loc = str(e['loc'])
            if e['d'] is None or not re.match(r'^\d+$', loc):
                locs[loc if loc != 'None' else 'unknown'] += 1
            else:
                n = int(loc)
                locs['Elemental Planes (status reads Dlvl 1, XL 15+)' if n == 1 and (e['xl'] or 0) >= 15 else 'Dlvl 1' if n == 1 else 'Dlvl 2-10' if n <= 10 else 'Dlvl 11-24' if n <= 24 else 'Dlvl 25-60'] += 1
        pets = 0; sad = 0
        for g in v:
            for e in g['events']:
                if e['k'] == 'conflict_episode':
                    pets += sum(1 for p in g['events'] if p['k'] == 'poorkill' and e['t0'] <= p['t'] <= e['t1'])
                    sad += e['sad']
        E[k] = dict(games=len(v), games_with_episode=len(gms), pct_games=pct(len(gms), len(v)), accounts=len({g['name'] for g, e in eps}),
                    episodes=len(eps), episodes_per_game=dist([sum(1 for g2, e2 in eps if (g2['name'], g2['start']) == gm) for gm in gms]),
                    duration=dist(durs), pct_le_100=pct(sum(1 for x in durs if x <= 100), len(durs)), pct_ge_1000=pct(sum(1 for x in durs if x >= 1000), len(durs)),
                    still_worn_at_end=sum(1 for g, e in eps if e.get('open')), where=dict(locs.most_common()),
                    mvm_inside=inside_m, turns_inside=inside_t, mvm_per_100_inside=round(100.0 * inside_m / inside_t, 2) if inside_t else None,
                    mvm_per_100_outside=round(100.0 * (tot_m - inside_m) / max(1, obs - inside_t), 3),
                    pct_episodes_ge5_fights=pct(sum(1 for g, e in eps if e['mvm'] >= 5), len(eps)),
                    pct_episodes_zero_fights=pct(sum(1 for g, e in eps if e['mvm'] == 0), len(eps)),
                    pet_kill_msgs_inside=pets, sad_feelings_inside=sad,
                    form=dict(collections.Counter(e['form'] for g, e in eps)),
                    samples=[s for g, e in eps for s in e['samples'][:1]][:5])
        unk = [e for g in v for e in g['events'] if e['k'] == 'unk_wear']
        ud = [e['dur'] for e in unk]
        E[k]['unidentified_wears'] = dict(n=len(unk), duration=dist(ud), pct_le_20=pct(sum(1 for x in ud if x <= 20), len(ud)),
                                          short_with_fights=sum(1 for e in unk if e['dur'] <= 100 and e['mvm'] >= 3),
                                          labelled_with_price=sum(1 for e in unk if re.search(r'called .*\b\d{3}\b', e['x'])))
        E[k]['first_seen_form'] = dict(collections.Counter(e['form'] for g in v for e in g['events'] if e['k'] == 'first_conflict'))
        pos = lambda t: re.search(r'(?<![!\w])conflict', t, re.I) is not None
        E[k]['call_conflict'] = [e['typed'] for g in v for e in g['events'] if e['k'] == 'call_conflict' and pos(e['typed'])][:12]
        E[k]['call_conflict_negated'] = [e['typed'] for g in v for e in g['events'] if e['k'] == 'call_conflict' and not pos(e['typed'])][:12]
        E[k]['call_conflict_games'] = len({(g['name'], g['start']) for g in v for e in g['events'] if e['k'] == 'call_conflict' and pos(e['typed'])})
        sad_all = sum(1 for g in v for e in g['events'] if e['k'] == 'sad')
        E[k]['sad_per_100_inside'] = round(100.0 * sad / inside_t, 3) if inside_t else None
        E[k]['sad_per_100_outside'] = round(100.0 * (sad_all - sad) / max(1, obs - inside_t), 4)
    C['recorded_use'] = E
    R['conflict'] = C
    # ---------------- blue jelly
    J = {}
    A = d['all']
    for k, v in by.items():
        jd = [g for g in v if g['death'] and 'blue jelly' in g['death']]
        anyjelly = [g for g in v if g['death'] and re.search(r'jelly', g['death'])]
        cold = [(g, e) for g in v for e in g['events'] if e['k'] == 'cold' and e['who'] == 'blue jelly']
        chill = [(g, e) for g in v for e in g['events'] if e['k'] == 'chill' and e['who'] == 'blue jelly']
        obs = sum(g['observed'] for g in v)
        pairs = [e['hp'] - e['hp_after'] for g, e in cold if e['hp_after'] is not None and e['hp'] is not None and e['hp'] > e['hp_after']]
        J[k] = dict(games=len(v), blue_jelly_deaths=len(jd), pct_deaths=pct(len(jd), len(v)), jelly_family_deaths=len(anyjelly),
                    death_roles=dict(collections.Counter(g['role'] for g in jd)), death_xl=[g.get('maxlvl') for g in jd],
                    cold_hits=len(cold), cold_games=len({(g['name'], g['start']) for g, e in cold}), chill_hits=len(chill),
                    chill_games=len({(g['name'], g['start']) for g, e in chill}),
                    cold_per_10k_turns=round(10000.0 * len(cold) / obs, 2), chill_per_10k_turns=round(10000.0 * len(chill) / obs, 2),
                    cold_hit_roles=dict(collections.Counter(g['role'] for g, e in cold)),
                    pct_cold_after_you_hit_or_miss=pct(sum(1 for g, e in cold if e['youhit']), len(cold)),
                    pct_cold_after_miss=pct(sum(1 for g, e in cold if e['youhit'] and 'miss' in e['youhit']), len(cold)),
                    hp_loss=dist(pairs), mon_games=sum(1 for g in v if g['role'] == 'Mon'),
                    games_by_role=dict(collections.Counter(g['role'] for g in v)))
        J[k]['cold_pct_of_passive_hits'] = pct(len(cold), len(cold) + len(chill))
        J[k]['death_texts'] = [g['death'] for g in jd]
    jd_strong = [x for x in D if x['group'] in ('ascended', 'near') and not x['capped'] and x['turns'] >= 1000]
    J['strong_dumplog_blue_jelly_kills'] = dict(n=len(jd_strong), games_with_kill=sum(1 for x in jd_strong if x['blue_jelly_kills'] > 0),
                                                pct=pct(sum(1 for x in jd_strong if x['blue_jelly_kills'] > 0), len(jd_strong)),
                                                kills=dist([x['blue_jelly_kills'] for x in jd_strong if x['blue_jelly_kills'] > 0]))
    rg = A['role_games']; rj = A['role_jelly']
    J['all_xlog'] = dict(games=A['games'], accounts=A['accounts'], blue_jelly_deaths=A['jelly_deaths'], accounts_dead=A['jelly_accounts'],
                         pct=pct(A['jelly_deaths'], A['games']), texts=A['jelly_texts'],
                         by_role={r: dict(games=rg[r], deaths=rj.get(r, 0), pct=pct(rj.get(r, 0), rg[r])) for r in sorted(rg)})
    R['jelly'] = J
    R['excluded'] = d['excluded']
    json.dump(R, open(outj, 'w'), indent=1)
    write_md(R, outm)


def write_md(R, outm):
    H, C, J = R['hallu'], R['conflict'], R['jelly']
    L = []
    a = L.append
    a('# Pets, conflict, blue jelly: checks against human games (candidates 2, 13, 7)\n')
    a('Tool: `tools/ybccheck_pets.py` (scan on minisforum, `analyze` here). Cohorts: strong = ascended and near-ascended games of 1,000+ turns, accounts over the book caps left out; '
      'ordinary = the 656 games of `data/ordinary-summary.md`. Message counts come from partial recordings (lower bounds); curses re-displays within 30 turns are dropped. '
      'Cohort sizes: ' + '; '.join('%s %d games, %d accounts, %d recorded turns' % (k, v['games'], v['accounts'], v['observed_turns']) for k, v in R['cohort'].items()) + '.\n')
    # hallu
    a('## 1. Hallucination: a plain step into a pet attacks it (candidate 2)\n')
    a('Mechanics (NetHack 5.0.1 C): `_is_safemon()` (display.h) is false while Confused, Hallucinating or Stunned, so a plain step into a pet or peaceful attacks it (no swap) and the "Really attack?" prompt (uhitm.c attack_checks) is skipped. '
      'Confusion and stun do the same; running, `m`-prefixed moves and travel do not attack. Killing a pet gives "You kill the poor <name>!" then "You hear the rumble of distant thunder..." '
      '(hallucinating: "You hear the studio audience applaud!"), alignment -15 and Luck -1 (mon.c xkilled; -5 Luck is for a named quest leader, not pets).\n')
    for k in ('strong', 'ordinary'):
        h = H[k]
        a('- **%s**: %d games, %d hallucinated at least once (%s%%, %d accounts); among those, median %s message-turns hallucinating (quartiles %s to %s), median %s separate episodes. '
          'Pet kills by the hero ("You kill the poor ..."): while hallucinating %d, while confused or stunned %d, otherwise %d (no ranged cue in context: hallu %d, conf/stun %d, other %d). '
          '"Really attack" prompts shown: %s (none while hallucinating, as C). Yelp or growl lines right after a hit (any monster, not only pets; noisy): %s.' % (
              k, h['games'], h['games_hallu'], h['pct_hallu'], h['accounts_hallu'], h['hallu_turns_per_game']['median'], h['hallu_turns_per_game']['q1'], h['hallu_turns_per_game']['q3'],
              h['hallu_runs_per_game']['median'], h['pet_kills_by_state'].get('Hallu', 0), h['pet_kills_by_state'].get('Conf/Stun', 0), h['pet_kills_by_state'].get('none', 0),
              h['pet_kills_no_ranged_context'].get('Hallu', 0), h['pet_kills_no_ranged_context'].get('Conf/Stun', 0), h['pet_kills_no_ranged_context'].get('none', 0),
              h['really_prompts'], h['yelp_after_hit']))
    a('')
    for k in ('strong', 'ordinary'):
        h = H[k]
        tot = h['obs_turns']
        a('- %s exposure (recorded message-turns): hallucinating %d, confused %d, stunned %d of %d recorded turns.' % (k, h['hallu_turns'], h['conf_turns'], h['stun_turns'], tot))
    a('\nVerbatim (pet kills while hallucinating, confused or stunned):\n')
    for k in ('strong', 'ordinary'):
        for ex in H[k]['examples'][:3]:
            a('- %s %s: `%s` then `%s` (state %s)' % (k, 'before', ex['x'], ' | '.join(ex['nxt'] or [])[:90], '/'.join(ex['fl'])))
    a('')
    # conflict
    a('\n## 2. Ring of conflict (candidate 13)\n')
    a('Mechanics (C): `resist_conflict()` (mondata.c): a monster resists when rnd(20) > min(19, Cha - monster level + your level), so the chance it resists is (20 - that number)/20, never below 5%, and it always resists when the number is 0 or less. '
      'Luck plays no part. Higher Charisma, higher experience level and lower-level monsters make conflict work: Cha 10, XL 14 against a level-10 monster: it resists 30%. '
      'With Conflict, dochug (monmove.c phase four) lets a peaceful or tame monster that fails the roll attack you, and movemon calls fightm() for every monster that can see you, that you can see, within 8 squares, so it attacks its neighbours; '
      'a monster stepping into view gets one free round first. Pets that fail the roll fight you and each other (dogmove.c). A guardian angel is special: it rebukes you ("Since you desire conflict, have some more!"), vanishes, and 2 to 4 hostile Angels replace it (minion.c lose_guardian_angel). '
      'A steed that fails the roll throws you. Hunger: one extra nutrition every even turn. Putting the ring on does not identify it (do_wear.c Ring_on does nothing for conflict). Hitting a pet under Conflict halves its tameness (abuse_dog) instead of lowering it by 1. '
      'No "sense of abandonment" message exists in the source; the only abandonment text is the guardian-angel rebuke. The attack messages are the ordinary ones ("The little dog bites!", "Fido misses!"), so nothing in the text says Conflict.\n')
    X = C['final_inventory']
    a('End-of-game inventory (dumplogs, games of 1,000+ turns, uncapped accounts): ascended %d of %d (%s%%) hold a ring of conflict, %s%% still wearing one; near-ascended %d of %d (%s%%), %s%% wearing. Both pooled: %s%%.\n' % (
        X['ascended']['conflict'], X['ascended']['n'], X['ascended']['pct'], X['ascended']['pct_worn'], X['near']['conflict'], X['near']['n'], X['near']['pct'], X['near']['pct_worn'], X['strong']['pct']))
    for k in ('strong', 'ordinary'):
        e = C['recorded_use'][k]
        a('- **%s recorded use**: %d of %d games (%s%%, %d accounts) show a known ring of conflict put on, %d episodes (median %s per such game); duration median %s turns (quartiles %s to %s), %s%% last 100 turns or less, %s%% 1,000+; %d still worn when the recording ended. Where: %s. '
          'Fights between monsters (a line like "The X hits the Y.") run %s per 100 turns while worn against %s outside; %s%% of episodes show 5+ such lines, %s%% none. Pet-kill messages inside episodes: %d; "sad feeling" (a pet died out of sight) inside: %d, %s per 100 turns against %s outside.' % (
              k, e['games_with_episode'], e['games'], e['pct_games'], e['accounts'], e['episodes'], e['episodes_per_game']['median'] if e['episodes_per_game'] else None,
              e['duration']['median'] if e['duration'] else None, e['duration']['q1'] if e['duration'] else None, e['duration']['q3'] if e['duration'] else None,
              e['pct_le_100'], e['pct_ge_1000'], e['still_worn_at_end'], e['where'], e['mvm_per_100_inside'], e['mvm_per_100_outside'], e['pct_episodes_ge5_fights'], e['pct_episodes_zero_fights'],
              e['pet_kill_msgs_inside'], e['sad_feelings_inside'], e['sad_per_100_inside'], e['sad_per_100_outside']))
        a('  - Unidentified rings put on (appearance or a note instead of "of <type>"): %d wears, duration median %s, %s%% 20 turns or less, %d short wears (<=100 turns) with 3+ monster-vs-monster lines, %d labelled with a price in the note. Type-name prompts containing "conflict": %d games, e.g. %s. First sighting form: %s.' % (
            e['unidentified_wears']['n'], e['unidentified_wears']['duration']['median'] if e['unidentified_wears']['duration'] else None, e['unidentified_wears']['pct_le_20'],
            e['unidentified_wears']['short_with_fights'], e['unidentified_wears']['labelled_with_price'], e['call_conflict_games'], e['call_conflict'][:4], e['first_seen_form']))
        a('  - Sample lines inside episodes: ' + '; '.join('`%s`' % s for s in e['samples'][:3]))
    a('')
    # jelly
    a('\n## 3. Blue jelly passive cold (candidate 7)\n')
    a('Mechanics (C, uhitm.c passive): the passive is AT_NONE AD_COLD 0d6, so damage is d(level+1, 6): d(5,6) for a level-4 jelly (average 17.5), up to d(7,6) = 42 for a grown one. It fires only if the jelly is still alive and rn2(3) != 0 (2 in 3), '
      'only when you are adjacent, and it does not need a hit: a miss still triggers it. With cold resistance: "You feel a mild chill." and no damage. Each hit heals the jelly by about half the damage and it splits when its max HP passes (level+1)*8. '
      'passive() runs once per attack round, and again after the second blow of a double punch (martial arts, Skilled+) or two-weapon attack, but only if the second blow hits.\n')
    for k in ('strong', 'ordinary'):
        j = J[k]
        a('- **%s** (%d games): deaths "killed by a blue jelly" %d (%s%%), any jelly %d; roles of blue-jelly deaths %s. Passive cold from a blue jelly: "You are suddenly very cold!" %d times in %d games, "You feel a mild chill." %d times in %d games (%s%% of passive hits are damaging); per 10,000 recorded turns %s damaging, %s resisted. '
          '%s%% of damaging hits came right after you hit or missed it, %s%% after a miss. HP lost per hit where readable: %s.' % (
              k, j['games'], j['blue_jelly_deaths'], j['pct_deaths'], j['jelly_family_deaths'], j['death_roles'], j['cold_hits'], j['cold_games'], j['chill_hits'], j['chill_games'], j['cold_pct_of_passive_hits'],
              j['cold_per_10k_turns'], j['chill_per_10k_turns'], j['pct_cold_after_you_hit_or_miss'], j['pct_cold_after_miss'], j['hp_loss']))
    s = J['strong_dumplog_blue_jelly_kills']
    a('\nStrong players kill them routinely: %d of %d dumplog games (%s%%) list blue jellies among vanquished creatures, median %s per such game.\n' % (s['games_with_kill'], s['n'], s['pct'], s['kills']['median'] if s['kills'] else None))
    al = J['all_xlog']
    a('All uncapped-account games of 1,000+ turns (%d games, %d accounts): "killed by a blue jelly" %d (%s%%), %d accounts. By role (deaths / games): %s.\n' % (
        al['games'], al['accounts'], al['blue_jelly_deaths'], al['pct'], al['accounts_dead'], ', '.join('%s %d/%d' % (r, v['deaths'], v['games']) for r, v in al['by_role'].items() if v['deaths'])))
    a('Texts: %s.\n' % al['texts'])
    a('Ordinary blue-jelly death lines: ' + '; '.join(J['ordinary']['death_texts']) + '.\n')
    a(VERDICT)
    open(outm, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__' and sys.argv[1] == 'analyze':
    analyze(sys.argv[2], sys.argv[3], sys.argv[4])
