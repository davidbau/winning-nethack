#!/usr/bin/env python3
"""Searching for hidden passages: per-game scan of the message tables (run on minisforum).
    python3 ybccheck_search_scan.py OUT.json
then  python3 tools/ybccheck_search.py OUT.json data/ybccheck-search.json data/ybccheck-search.md   (any machine).

Cohorts: strong = rawN groups 'ascended' + 'near'; ordinary = v2/ord_pieces.json (rawOrd tty, rawOrdC curses).
Filters as holywater_scan.py: games of 1,000+ turns, accounts over the book caps left out (more than 100 games of 1,000+ turns or more than 500
games of 100+ turns), one game = (account, start time) with its pieces merged in time order; the curses message window repeats old lines for a few
turns, so a sentence seen again within 30 turns is dropped for curses pieces.

Keys are not recorded, so a search is inferred from the message line.  A counted command shows "Count: N" on the message line (tty and curses).
An episode is a "Count: N" (the last one of a run of digits) whose next message comes from the same map square on the same level: the hero stood
still while the count ran, so the command was a counted search or rest ('20s'), not a counted move.  Its search turns are min(N, time available), where the time available runs to the next count from the same square, or else to the first message from
anywhere else, or else to the last message from that square.  Plain repeated 's' presses print nothing and are not seen, so every count here is a lower bound.
A spot = all episodes on one square during one stay on one level; a stay = consecutive messages with the same (Dlvl, branch) in one piece.
A spot ends 'found' when "You find a hidden door/passage" is printed from that square after the first episode.
Mechanics (nethack-c/upstream/src/detect.c dosearch0, rnd.c rnl, mklev.c, dokick.c) are checked in the summary."""
import os, re, json, sys, collections

RAW = '/share/u/davidbau/nao/events/rawN/'
RAWORD = '/share/u/davidbau/nao/events/v2/rawOrd/'
RAWORDC = '/share/u/davidbau/nao/events/v2/rawOrdC/'
ORDP = '/share/u/davidbau/nao/events/v2/ord_pieces.json'
XLOG = os.path.expanduser('~/nao/xlog500.txt')

COUNT = re.compile(r'^Count: (\d+)$')
FIND = re.compile(r'^You find a hidden (door|passage)\.?(?:>>)?$')
KICKFIND = re.compile(r'^(?:You kick open|Your kick uncovers) a secret (door|passage)')
DIGWALL = re.compile(r'^You (?:succeed in cutting away some rock|make an opening in the wall|dig a hole through)')
FALL = re.compile(r'^(?:You fall through\.\.\.|A trap door in the ceiling opens|There is a trap door here|A trap door opens up under you)')
STOP = re.compile(r'^You stop searching')
KICKHURT = re.compile(r'^That hurts!$')
DIGPIT = re.compile(r'^You dig a pit in the')


def engr_kind(sentence):
    """'You read: "ad aerarium".' as degraded by scuffing (letters turn into look-alikes, '?' or space): same length, 55% of the letters intact"""
    m = re.match(r'^You read: "(.*)"\.?$', sentence)
    if not m:
        return None
    t = m.group(1)
    for kind, target in (('aerarium', 'ad aerarium'), ('vlad', 'Vlad was here')):
        if len(t) == len(target) and sum(1 for a, b in zip(t, target) if a == b) >= 0.55 * len(target):
            return kind
    return None


def read_game(paths_cls):
    """sentences of one game in order: dict(t,d,loc,hero,hp,mhp,x,p,cls)"""
    out = []
    seen_prior = set()
    last_seen = {}
    for pi, (path, cls) in enumerate(paths_cls):
        this = set()
        for l in open(path):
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
                out.append(dict(t=e['t'], d=e.get('d'), loc=e.get('loc'), hero=tuple(e['hero']) if e.get('hero') else None,
                                hp=e.get('hp'), mhp=e.get('mhp'), x=s, p=pi, cls=cls))
        seen_prior |= this
    return out


def scan_game(S):
    n = len(S)
    dturns = collections.Counter()          # '(d)' -> turns (consecutive sentences, same stay)
    # stays
    stays = []                               # list of dict
    cur = None
    for i, s in enumerate(S):
        if s['d'] is None:
            continue
        key = (s['p'], s['d'], s['loc'])
        if cur is None or cur['key'] != key:
            cur = dict(key=key, d=s['d'], loc=s['loc'], i0=i, i1=i, t0=s['t'], t1=s['t'], spots={}, finds=[], kickfinds=[], digwall=0, fall=0,
                       ouch=0, trapfinds=0, stops=0)
            stays.append(cur)
        else:
            dt = s['t'] - cur['t1']
            if 0 <= dt <= 1500:
                dturns[str(s['d'])] += dt
            cur['i1'] = i
            cur['t1'] = max(cur['t1'], s['t'])
        s['stay'] = len(stays) - 1
    episodes = []
    all_counts = collections.Counter()      # N -> n (final counts only), stationary or not
    i = 0
    while i < n:
        s = S[i]
        m = COUNT.match(s['x'])
        if m:
            j = i + 1
            # skip to the last count of this digit run (same t, same piece)
            while j < n and S[j]['p'] == s['p'] and S[j]['t'] == s['t'] and COUNT.match(S[j]['x']):
                s = S[j]; m = COUNT.match(s['x']); j += 1
            N = int(m.group(1))
            # next non-count sentence in the same piece
            k = j
            nxt = S[k] if k < n and S[k]['p'] == s['p'] else None
            if s['d'] is not None and s.get('stay') is not None and s['hero'] is not None:
                stationary = bool(nxt and nxt['hero'] == s['hero'] and nxt['d'] == s['d'] and nxt['loc'] == s['loc'] and nxt['t'] >= s['t'])
                gap = (nxt['t'] - s['t']) if nxt else None
                all_counts['n'] += 1
                # how long could the hero have kept searching?  until the next count at this square, or until the first message from
                # anywhere else (the hero has moved on by then), or the last message from this square
                avail = None
                if stationary:
                    q = k
                    last_t = s['t']
                    nextcount_t = None
                    while q < n and S[q]['p'] == s['p'] and S[q]['hero'] == s['hero'] and S[q]['d'] == s['d'] and S[q]['loc'] == s['loc']:
                        if COUNT.match(S[q]['x']) and S[q]['t'] > s['t'] and nextcount_t is None:
                            nextcount_t = S[q]['t']
                        if (FIND.match(S[q]['x']) or STOP.match(S[q]['x'])) and nextcount_t is None:
                            nextcount_t = S[q]['t']      # the find (or 'You stop searching') ends the count
                        last_t = max(last_t, S[q]['t'])
                        q += 1
                    if nextcount_t is not None:
                        avail = nextcount_t - s['t']
                    elif q < n and S[q]['p'] == s['p'] and S[q]['t'] >= last_t:
                        avail = S[q]['t'] - s['t']
                    else:
                        avail = last_t - s['t']
                ep = dict(i=i, N=N, t=s['t'], d=s['d'], loc=s['loc'], hero=s['hero'], hp=s['hp'], mhp=s['mhp'], stay=s['stay'], stationary=stationary,
                          gap=gap, avail=avail, nxt=(nxt['x'][:60] if nxt else None), cls=s['cls'])
                episodes.append(ep)
            i = j
            continue
        i += 1
    # spots
    for ep in episodes:
        if not ep['stationary'] or ep['gap'] is None or ep['gap'] < 1:
            continue
        st = stays[ep['stay']]
        sp = st['spots'].setdefault(ep['hero'], dict(hero=ep['hero'], n_ep=0, effort=0, effort_hi=0, first_t=ep['t'], hp_full=(ep['hp'] is not None and ep['mhp'] is not None and ep['hp'] >= ep['mhp']),
                                                      hp0=ep['hp'], mhp0=ep['mhp'], found=[], Ns=[], last_i=ep['i']))
        sp['n_ep'] += 1
        sp['effort'] += min(ep['N'], ep['gap'])                       # lower estimate: to the next message
        sp['effort_hi'] += min(ep['N'], max(ep['avail'], ep['gap']))  # upper estimate: to the next count, the find, or the hero leaving
        sp['Ns'].append(ep['N'])
        sp['last_i'] = ep['i']
    # finds, kick finds, dig, fall per stay (every sentence)
    finds = []
    for i, s in enumerate(S):
        st = stays[s['stay']] if s.get('stay') is not None else None
        x = s['x']
        m = FIND.match(x)
        if m:
            sp = st['spots'].get(s['hero']) if st else None
            before = None
            if sp is not None and s['t'] >= sp['first_t']:
                sp['found'].append(m.group(1))
            finds.append(dict(t=s['t'], d=s['d'], loc=s['loc'], kind=m.group(1), x=x[:60], spot=(sp is not None), hero=s['hero']))
            if st: st['finds'].append(s['t'])
            continue
        if st is None:
            continue
        if KICKFIND.match(x):
            st['kickfinds'].append(s['t'])
        elif DIGWALL.match(x):
            st['digwall'] += 1
        elif FALL.match(x):
            st['fall'] += 1
        elif KICKHURT.match(x):
            st['ouch'] += 1
        elif STOP.match(x):
            st['stops'] += 1
    # engravings that mark a hidden closet: 'ad aerarium' (teleport-trap niche, or level-teleporter niche deep down), 'Vlad was here' (trap door niche)
    engr = []
    for i, x in enumerate(S):
        if x['hero'] is None or x.get('stay') is None:
            continue
        kind = engr_kind(x['x'])
        if kind:
            # the square it is on is the hero's square; look for counts and finds at that square later in the same stay, and at squares next to it
            searched = found = False
            for e in episodes:
                if e['stay'] == x['stay'] and e['stationary'] and e['t'] >= x['t'] and e['hero'] == x['hero']:
                    searched = True
            for f in finds:
                if f['d'] == x['d'] and f['t'] >= x['t'] and f['hero'] is not None and abs(f['hero'][0] - x['hero'][0]) <= 1 and abs(f['hero'][1] - x['hero'][1]) <= 1 and f['t'] - x['t'] < 400:
                    found = True
            if not any(q['kind'] == kind and q['stay'] == x['stay'] and q['hero'] == list(x['hero']) for q in engr):
                engr.append(dict(kind=kind, d=x['d'], t=x['t'], stay=x['stay'], hero=list(x['hero']), searched=searched, found=found, x=x['x'][:60]))
    # stays summary
    out_stays = []
    for si, st in enumerate(stays):
        spots = list(st['spots'].values())
        nxt_stay = stays[si + 1] if si + 1 < len(stays) else None
        out_stays.append(dict(d=st['d'], loc=st['loc'], t0=st['t0'], t1=st['t1'], n_spots=len(spots), effort=sum(sp['effort'] for sp in spots), effort_hi=sum(sp['effort_hi'] for sp in spots),
                              finds=len(st['finds']), find_ts=st['finds'][:20], kickfinds=len(st['kickfinds']), digwall=st['digwall'], fall=st['fall'], ouch=st['ouch'],
                              spots=[dict(hero=list(sp['hero']), n_ep=sp['n_ep'], effort=sp['effort'], effort_hi=sp['effort_hi'], hp_full=sp['hp_full'], hp0=sp['hp0'], mhp0=sp['mhp0'], found=sp['found'][:3],
                                          Ns=sp['Ns'][:12], first_t=sp['first_t']) for sp in spots],
                              next_d=(nxt_stay['d'] if nxt_stay else None), next_loc=(nxt_stay['loc'] if nxt_stay else None),
                              same_piece_next=bool(nxt_stay and nxt_stay['key'][0] == st['key'][0])))
    eps = [dict(N=e['N'], d=e['d'], loc=e['loc'], stationary=e['stationary'], gap=e['gap'], hpfull=(e['hp'] is not None and e['mhp'] is not None and e['hp'] >= e['mhp']),
                nxt=(e['nxt'] if (e['nxt'] and (FIND.match(e['nxt']) or STOP.match(e['nxt']))) else None), cls=e['cls']) for e in episodes]
    return dict(dturns=dict(dturns), stays=out_stays, finds=finds, episodes=eps, engr=engr)


def build_games():
    """the cohort and de-duplication: {(name,start): (kind, [(first_T, jsonl path, layout class)])}, drop counts, capped-account count"""
    rows = []
    for l in open(XLOG, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' in d and 'starttime' in d and 'turns' in d:
            rows.append(d)
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    games = collections.OrderedDict()      # (name,start) -> (kind, [(first_T, path, cls)])
    drop = collections.Counter()
    seen = set()
    man = json.load(open(RAW + 'MANIFEST.json'))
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
        games.setdefault((name, start), (m['group'], []))[1].append((m.get('first_T') or 0, RAW + m['path'], m['layout_class']))
    op = json.load(open(ORDP))
    for cls, lst in op.items():
        if cls == 'none':
            continue
        for fn in lst:
            base = fn.replace('.ttyrec', '')
            name, start = base.rsplit('-', 1)
            r = X.get((name, start))
            if r is None:
                drop['ord no xlog row'] += 1; continue
            if name in skip:
                drop['ord capped account'] += 1; continue
            if int(r['turns']) < 1000:
                drop['ord under 1000 turns'] += 1; continue
            p = (RAWORDC if cls == 'curses' else RAWORD) + fn + '.jsonl'
            if not os.path.exists(p):
                drop['ord missing file'] += 1; continue
            if (name, start) in games:
                drop['ord also strong'] += 1; continue
            games.setdefault((name, start), ('ordinary', []))[1].append((0, p, 'curses' if cls == 'curses' else 'tty'))
    return games, drop, len(skip), X


def main():
    outf = sys.argv[1]
    games, drop, nskip, X = build_games()
    res = []
    for (name, start), (kind, ps) in games.items():
        ps.sort()
        r = X[(name, start)]
        S = read_game([(p, c) for _, p, c in ps])
        g = scan_game(S)
        g.update(name=name, start=start, kind=kind, role=r.get('role'), turns=int(r['turns']), n_pieces=len(ps), layouts=sorted({c for _, _, c in ps}))
        res.append(g)
    json.dump(dict(games=res, excluded=dict(drop), capped_accounts=nskip), open(outf, 'w'), separators=(',', ':'))
    print(len(res), 'games', len({g['name'] for g in res}), 'accounts', dict(drop))


if __name__ == '__main__':
    main()
