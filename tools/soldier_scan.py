#!/usr/bin/env python3
"""Do strong players seek out soldiers?  Soldier-class kills by place, barracks visits, encounters, rations and gear from soldiers.

Run on minisforum (reads /share/u/davidbau/nao/events/rawN, /share/u/davidbau/scratch-ordinary/ord, ~/nao/xlog500.txt, ~/nao/dumplogs; read-only):
    python3 soldier_scan.py OUT.json           (a few minutes on 12 workers; needs tools/foodsource_scan.py beside it)
then, on any machine with numpy:
    python3 tools/soldier_analyze.py OUT.json data/soldier-summary.json data/soldier-summary.md

Cohorts, de-duplication and message reading are those of tools/foodsource_scan.py (itself those of luckevents_scan.py and holywater_scan.py):
strong = rawN groups 'ascended' and 'near', ordinary = the ordinary cohort, games of 1,000+ turns, capped accounts out, curses re-displays
dropped, pieces merged.  Counts are lower bounds; they are kept in bins of 5,000 game turns next to the recorded turns of the same bins.

Soldier class = soldier, sergeant, lieutenant, captain.  Watchmen (watchman, watch captain) are counted apart.  "soldier ant" is NOT a soldier:
foodsource_scan.py's SOLDIER pattern r'^(?:soldier|...)\b' also matches "soldier ant" (\b falls between "soldier" and " ant"), so its
pick_soldier counts include rations picked up after killing soldier ants.  This scan keeps both: 'ratbug' reproduces the old detector,
'rat' uses the strict one.

Where a kill happened (place), from the status-line level name of the message ('loc') and the depth ('d'); the recordings carry no branch name
other than Fort Ludios, the Quest ("Home N") and Astral, so:
  ludios     loc == 'Fort Ludios'
  planes     loc == 'Astral Plane'
  quest      loc starts 'Home'
  castle     depth == Castle depth of the game: from the dumplog overview ("The castle." under its level, or the first level of Gehennom minus 1),
             else the Valley arrival message ("You arrive at the Valley of the Dead..." depth minus 1)
  gehennom   depth beyond the Castle
  barracks   a main-dungeon level on which the hero has been told "You enter a military barracks!" (mkroom.c BARRACKS needs depth 15+; hack.c
             check_special_room prints the message), the kill coming after that entry
  other_1_10 / other_11_24 / other_25up   everything else by depth (25up = Castle and Gehennom depth not known for that game)
Message strings were checked in nethack-c/upstream: hack.c check_special_room ("You enter a military barracks!", "You enter an abandoned
barracks."), makemon.c m_initinv (soldier-class: K-ration 1 in 3, C-ration 1 in 2, bugle 1 in 3 for the officers; armor rounds: ring mail or
studded leather armor or leather armor, helmet or dented pot, small or large shield, low or high boots, leather gloves or leather cloak; watchmen
a tin whistle), objects.h (K-ration and C-ration probability 0: they exist only on soldier-class monsters, in wishes and in bones), mon.c
xkilled ("You kill the soldier!"), mattacku/hitmu ("The soldier hits!", "The soldier misses!", "The soldier thrusts his dagger.").

Encounters: soldier-class contact messages (a soldier attacks you; you attack a soldier; you kill a soldier) joined while consecutive ones
are 40 turns or less apart.  first='hero' when the first contact message is the hero's, 'soldier' when it is a soldier attack.  outcome
'killed' (a kill in it), 'fought' (the hero attacked, no kill), 'none' (soldier attacks only: the hero never struck back); fled = the level name
changed within 20 turns after the last contact message with no kill.
"""
import os, re, json, sys, collections, multiprocessing

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import foodsource_scan as F
from foodsource_scan import RAW, ORD, XLOG, DUMP, BIN, cov_intervals, bins_of_intervals, item_kind, qty, PICK, KILL, PETKILL, SOLDIER

CLS = r'(?:soldier|sergeant|lieutenant|captain)(?! ants?\b)'
ADJ = r'(?:invisible |peaceful |tame |poor )?'
SOLD_STRICT = re.compile(r'^' + CLS + r'$')
WATCH = re.compile(r'^(?:watchman|watch captain)$')
SATT = re.compile(r'^(?:The )?' + ADJ + r'(' + CLS + r') (?:hits|misses)(?: you)?[!.]|^(?:The )?' + ADJ + r'(' + CLS + r') (?:thrusts|swings|shoots|throws|fires|zaps)\b')
HATT = re.compile(r'^You (?!see|hear|feel|notice|sense|know|remember|smell|stop|swap|displace|get|are|have)[a-z]+(?: at)? the ' + ADJ + CLS + r'\b')
ENTER = re.compile(r'You enter a military barracks!')
ABAND = re.compile(r'You enter an abandoned barracks\.')
DIG = re.compile(r'You (?:succeed in cutting away some rock|dig through|make an opening|dig a (?:pit|hole))|You cut through|You dig .* wall')
VALLEY = re.compile(r'You arrive at the Valley of the Dead')
GEAR = [     # what soldiers are given (makemon.c m_initinv), by name or by the unidentified appearance; the hero's own enchanted gear is not matched
    ('wand', re.compile(r'\bwands?\b')), ('bugle', re.compile(r'\bbugles?\b')), ('whistle', re.compile(r'\bwhistles?\b')),
    ('gloves', re.compile(r'\b(?:leather gloves|old gloves|padded gloves|riding gloves|fencing gloves)\b')),
    ('boots', re.compile(r'\b(?:low boots|high boots|walking shoes|jackboots)\b')),
    ('shield', re.compile(r'\b(?:small shield|large shield|wooden shield)\b')), ('helmet', re.compile(r'\b(?:helmet|dented pot)\b')),
    ('cloak', re.compile(r'\bleather cloak\b')),
    ('body', re.compile(r'\b(?:ring mail|studded leather armor|leather armor|splint mail|banded mail|plate mail)\b')),
]
CONTACT_GAP = 40
FLEE_GAP = 20


def read_game(pieces, base):
    """foodsource_scan.read_game with the status-line level name ('loc') added; same de-duplication (earlier pieces, curses re-display within 30 turns)"""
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
            hallu = 'Hallu' in (e.get('cd') or [])
            parts = [s.strip() for s in re.split(r'  +', e['x'].replace('\u2502', ' ')) if s.strip()]
            for j, s in enumerate(parts):
                if cls == 'curses':
                    lt = last_seen.get(s)
                    if lt is not None and 0 <= e['t'] - lt <= 30:
                        continue
                    last_seen[s] = e['t']
                d = e.get('d')
                out.append(dict(t=e['t'], d=(d[0] if isinstance(d, list) else d), loc=e.get('loc'), x=s, p=pi, hallu=hallu))
        seen_prior |= this
    return out


def gear_kind(item):
    t = item.lower()
    for k, rx in GEAR:
        if rx.search(t):
            return k
    return None


def classify(loc, d, castle, valley):
    if loc == 'Fort Ludios':
        return 'ludios'
    if loc and loc.startswith('Home'):
        return 'quest'
    if loc == 'Astral Plane':
        return 'planes'
    if loc is None or d is None:
        return 'unknown'
    if castle is not None and d == castle:
        return 'castle'
    if castle is not None and d > castle:
        return 'gehennom'
    return None


def depth_band(d):
    if d is None:
        return 'other_unknown'
    return 'other_1_10' if d <= 10 else ('other_11_24' if d <= 24 else 'other_25up')


def dump_levels(name, start):
    """(castle depth, has K/C-ration counts, has_inv) from the dumplog, or None"""
    f = DUMP + '%s.%s.txt' % (name, start)
    if not os.path.exists(f):
        return None
    txt = open(f, errors='replace').read()
    castle = valley = None
    cur = None
    for l in txt.split('\n'):
        m = re.match(r'\s+Level (\d+):', l)
        if m:
            cur = int(m.group(1))
        elif 'The castle.' in l and cur:
            castle = cur
        m = re.match(r'\s*Gehennom: levels (\d+) to', l)
        if m:
            valley = int(m.group(1))
    if castle is None and valley is not None:
        castle = valley - 1
    di = F.dump_info(name, start)
    return dict(castle=castle, food=(di or {}).get('food', {}), has_inv=bool(di and di['has_inv']))


def scan_game(S, castle_dump):
    B = collections.defaultdict(collections.Counter)

    def add(t, key, n=1):
        B[t // BIN][key] += n

    castle = castle_dump
    if castle is None:
        for s in S:
            if VALLEY.search(s['x']) and s['d'] is not None:
                castle = s['d'] - 1
                break
    barracks_loc = {}            # loc -> visit dict
    visits = []
    last_loc = None
    loc_since = 0
    last_att = -999
    last_dig = (None, -999)
    last_kill = -999             # strict soldier-class kill, game turn
    last_kill_loc = None
    last_kill_bug = -999
    cluster = None
    clusters_out = []
    seen_att = 0

    def place(s):
        p = classify(s['loc'], s['d'], castle, None)
        if p:
            return p
        if s['loc'] in barracks_loc:
            return 'barracks'
        return depth_band(s['d'])

    def close(c, next_s):
        if c is None:
            return
        fled = bool(next_s is not None and not c['kills'] and next_s['loc'] != c['loc'] and 0 <= next_s['t'] - c['last'] <= FLEE_GAP)
        outcome = 'killed' if c['kills'] else ('fought' if c['hero'] else 'none')
        add(c['t0'], 'ep|%s|%s|%s' % (c['place'], c['first'], outcome))
        if fled:
            add(c['t0'], 'ep_fled|%s|%s' % (c['place'], c['first']))
        add(c['t0'], 'epatt|' + c['place'], c['att'])
        clusters_out.append([c['t0'], c['place'], c['first'], outcome, c['att'], c['hero'], c['kills'], int(fled)])

    def contact(s, kind, p, kills=0):
        nonlocal cluster
        t = s['t']
        if cluster is not None and (t - cluster['last'] > CONTACT_GAP or s['loc'] != cluster['loc']):
            close(cluster, s)
            cluster = None
        if cluster is None:
            cluster = dict(t0=t, last=t, loc=s['loc'], place=p, first=('soldier' if kind == 'att' else 'hero'), att=0, hero=0, kills=0)
        cluster['last'] = t
        if kind == 'att':
            cluster['att'] += 1
        else:
            cluster['hero'] += 1
        cluster['kills'] += kills

    prev = None
    ex = collections.defaultdict(list)
    lv = {}                      # numeric level name -> [sentences, first t, last t] for Dlvl 15 to 28 (where random barracks can be)
    lastt = None

    def example(kind, s, pv):
        if len(ex[kind]) < 2:
            ex[kind].append([s['t'], s['loc'], s['x'], pv['x'] if pv else None])

    for s in S:
        x, t = s['x'], s['t']
        pv, prev = prev, s
        # recorded turns spent per place (gap to the previous sentence of the same piece when it is 200 turns or less), for rates per turn spent
        if pv is not None and pv['p'] == s['p'] and 0 <= t - pv['t'] <= 200 and t != pv['t']:
            add(pv['t'], 'tb|' + place(pv), t - pv['t'])
        if s['loc'] == 'Fort Ludios':
            add(t, 'msg|ludios')
        elif castle is not None and s['d'] == castle and s['loc'] is not None and s['loc'].isdigit():
            add(t, 'msg|castle')
        if s['loc'] is not None and s['loc'].isdigit() and 15 <= (s['d'] or 0) <= 28 and (castle is None or s['d'] < castle):
            e_ = lv.setdefault(s['loc'], [0, t, t])
            e_[0] += 1
            e_[2] = t
        if s['loc'] != last_loc:
            last_loc = s['loc']
            loc_since = t
        if s['hallu']:
            continue
        if cluster is not None and (t - cluster['last'] > CONTACT_GAP or s['loc'] != cluster['loc']):
            close(cluster, s)
            cluster = None
        if DIG.search(x):
            last_dig = (s['loc'], t)
        m1 = ENTER.search(x)
        if m1 or ABAND.search(x):
            p0 = classify(s['loc'], s['d'], castle, None) or ('main_deep_unknown' if castle is None and (s['d'] or 0) >= 25 else 'main')
            v = dict(t=t, d=s['d'], loc=s['loc'], place=p0, abandoned=(not m1), kills=0, dig=int(last_dig[0] == s['loc'] and 0 <= t - last_dig[1] <= 80),
                     att_before=int(0 <= t - last_att <= 30), since_arrival=t - loc_since)
            visits.append(v)
            example('enter' if m1 else 'abandoned', s, pv)
            if p0 == 'main':
                if m1:
                    barracks_loc[s['loc']] = v
                add(t, 'barracks_enter|' + ('main' if m1 else 'abandoned'))
            else:
                add(t, 'barracks_enter|' + p0)
        for rx_name, rx in (('hatt', HATT),):
            if rx.search(x):
                contact(s, 'hero', place(s))
        ma = SATT.search(x)
        if ma:
            p = place(s)
            add(t, 'att|' + p)
            example('att', s, pv)
            last_att = t
            contact(s, 'att', p)
        mk = KILL.match(x)
        if mk:
            name = re.sub(r'^(?:invisible |peaceful |tame )', '', mk.group(1).strip())
            if SOLDIER.match(name):
                last_kill_bug = t
            if SOLD_STRICT.match(name):
                p = place(s)
                add(t, 'kill|%s|%s' % (p, name))
                example('kill_' + p, s, pv)
                last_kill, last_kill_loc = t, s['loc']
                if s['loc'] in barracks_loc and p == 'barracks':
                    barracks_loc[s['loc']]['kills'] += 1
                elif s['loc'] in barracks_loc and p in ('ludios', 'castle'):
                    pass
                contact(s, 'hero', p, 1)
            elif WATCH.match(name):
                add(t, 'wkill|' + name)
            continue
        mp = PETKILL.match(x)
        if mp and not x.startswith('You'):
            nm = re.sub(r'^(?:invisible |peaceful )', '', mp.group(1))
            if SOLD_STRICT.match(nm):
                add(t, 'petkill|' + place(s))
            continue
        mp = PICK.match(x)
        if mp:
            it = mp.group(1)
            if 'unpaid' in it or '{buy' in it:
                continue
            k = item_kind(it) if re.search(r'ration', it.lower()) else None
            if k in ('K-ration', 'C-ration'):
                n = qty(it)
                p = place(s)
                short = k[0]
                post = (0 <= t - last_kill <= 12 and s['loc'] == last_kill_loc)
                add(t, 'rat|%s|%s|%s' % (short, p, 'after_kill' if post else 'no_kill'), n)
                if post:
                    add(t, 'rat_ev|' + short)
                    example('ration_after_kill', s, pv)
                if 0 <= t - last_kill_bug <= 12:
                    add(t, 'ratbug|' + short, n)
            if 0 <= t - last_kill <= 5 and s['loc'] == last_kill_loc:
                gk = gear_kind(it)
                if gk:
                    add(t, 'gear|' + gk)
                    example('gear_' + gk, s, pv)
            gk = gear_kind(it)
            if gk:
                add(t, 'pickall|' + gk)
    close(cluster, None)
    return ({str(b): dict(c) for b, c in B.items()}, visits, clusters_out, castle, dict(ex), lv)


def do(job):
    kind, name, start, base, ps, r = job
    ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
    S = read_game(ps, base)
    dl = dump_levels(name, start) if kind == 'strong' else None
    ev, visits, clusters, castle, ex, lv = scan_game(S, dl['castle'] if dl else None)
    merged = cov_intervals(ps)
    return dict(kind=kind, group=ps[0]['group'], name=name, start=start, role=r.get('role'), turns=int(r['turns']), capped=bool(r.get('capped')),
                observed=sum(b - a for a, b in merged), first_T=merged[0][0] if merged else None, n_pieces=len(ps),
                obs_bins=bins_of_intervals(merged), ev=ev, visits=visits, clusters=clusters, castle=castle, ex=ex, lv=lv,
                dump=dict(has_inv=dl['has_inv'], K=dl['food'].get('K-ration', 0), C=dl['food'].get('C-ration', 0)) if dl else None)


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
    for m in json.load(open(RAW + 'MANIFEST.json')):          # same selection as foodsource_scan.scan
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
        if name in skip: r = dict(r, capped='1')
        games.setdefault(('ordinary', name, start), (ORD + 'raw/', r, []))[2].append(m)
    jobs = [(k[0], k[1], k[2], v[0], v[2], v[1]) for k, v in games.items()]
    print(len(jobs), 'games', nstrong, 'strong', dict(drop), flush=True)
    with multiprocessing.Pool(12) as p:
        res = p.map(do, jobs, chunksize=4)
    json.dump(dict(games=res, excluded=dict(drop), capped_accounts=len(skip)), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res), 'games', len({g['name'] for g in res}), 'accounts')


if __name__ == '__main__':
    scan(sys.argv[1])
