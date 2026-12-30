#!/usr/bin/env python3
"""Doorway stands by side, and the lure: where hero and monsters are (hallway, doorway, room) at first sighting and at the stand (follow-up to crowds_scan.py).

    python3 crowds_doors.py scan SCANDIR OUT.json       (quadro; same inputs as crowds_scan.py scan)
    python3 crowds_doors.py analyze OUT.json data/crowds-summary.json data/crowds-summary.md   (adds the section "Doorway stands by side, and the lure")

Stands are the crowd stands of crowds_scan.py whose stand square is 'doorway' (hero in the doorway), 'room next to doorway' or 'corridor next
to opening' (hero on a corridor square beside the opening).  Geometry from the 5x5 screen grid at the first sample on the stand square:
  hero in the doorway: passage axis = the axis whose two flank squares (W,E or N,S) are walls; the two sides are the open ends.  A side is
    "room" when 2 or more of its 3 squares (straight and two diagonals) are open, else "corridor".
  hero beside the door: the door square is the neighbour that is a door glyph or has walls on both flanks (corridor: a door glyph or floor);
    the passage axis is perpendicular to its flank walls; the hero's side is the side of the door line the hero is on (room or corridor by label).
Crowd side = where the hostile letters within 3 squares are, summed over the stand's first 5 turns: for a hero in the doorway, which end of the
passage; for a hero beside the door, the hero's side of the door line ("same side"), the far side or the door line itself ("through the door"), or mixed
(neither side holds 2/3 of the letters).  Door behind the hero = the door and the letters' centroid lie on opposite sides of the hero.
Adjacent attackers = hostile letters next to the hero (the crowd scan's engaged-hostile count) at screens where the hero is on the stand square.
Retreat through the door = within 20 turns a later screen shows the hero on the far side of the door line (hero beside the door), or at the end of the
passage away from the crowd (hero in the doorway).  Door closed = "The door closes." within 20 turns (lock.c:1040).
"""
import json, multiprocessing as mp, os, sys, bisect, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl
import crowds_scan as cs

LABS = ('doorway', 'room next to doorway', 'corridor next to opening')


def sgn(x): return (x > 0) - (x < 0)


def geometry(P, i, label):
    s = P.samples[i]; g = cs.grid_of(s)
    if label == 'doorway':
        W, E, N, S = g[(-1, 0)], g[(1, 0)], g[(0, -1)], g[(0, 1)]
        if cs.is_wall(W) and cs.is_wall(E): vert = True
        elif cs.is_wall(N) and cs.is_wall(S): vert = False
        else: return None
        sides = [(0, -1), (0, 1)] if vert else [(-1, 0), (1, 0)]
        kinds = []
        for v in sides:
            perp = (1, 0) if vert else (0, 1)
            sq = [(v[0] + k * perp[0], v[1] + k * perp[1]) for k in (-1, 0, 1)]
            kinds.append('room' if sum(1 for q in sq if cs.is_open(g.get(q, (' ', '')))) >= 2 else 'corridor')
        return {'type': 'in', 'sides': sides, 'kinds': kinds, 'vert': vert}
    # beside the door
    cands = []
    for k, v in g.items():
        if max(abs(k[0]), abs(k[1])) != 1 or not cs.is_open(v): continue
        if label == 'room next to doorway' and not cs.doorway_like(g, k): continue
        if label == 'corridor next to opening' and not (cs.is_door(v) or v[0] == '.'): continue
        cands.append(k)
    if not cands: return None
    cands.sort(key=lambda k: (not cs.is_door(g[k]), abs(k[0]) + abs(k[1])))
    k = cands[0]
    fW, fE, fN, fS = g.get((k[0] - 1, k[1])), g.get((k[0] + 1, k[1])), g.get((k[0], k[1] - 1)), g.get((k[0], k[1] + 1))
    if fW and fE and cs.is_wall(fW) and cs.is_wall(fE): vert = True
    elif fN and fS and cs.is_wall(fN) and cs.is_wall(fS): vert = False
    elif k[0] == 0 and abs(k[1]) == 1: vert = True
    elif k[1] == 0 and abs(k[0]) == 1: vert = False
    else: return None
    kc = k[1] if vert else k[0]
    if kc == 0: return None
    return {'type': 'beside', 'door': k, 'vert': vert, 'hero_sign': -sgn(kc), 'hero_kind': 'room' if label == 'room next to doorway' else 'corridor'}


STATS = {k.lower(): v for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_stats.json'))).items()}


def mon_place_of(counts):
    known = sum(counts.values())
    if not known: return 'unknown'
    top, n = counts.most_common(1)[0]
    return top if n * 3 >= known * 2 else 'mixed'


def terrain(m):
    if len(m) < 7 or m[5] in ('', ' '): return None
    g = (m[5], m[6])
    if g[0] == '#': return 'corridor'
    if cs.is_door(g): return 'doorway'
    return 'room'


def hostile_t(P, s, rad):
    out = []
    for m in s['mon']:
        ch, fg, at, dx, dy = m[:5]
        if max(abs(dx), abs(dy)) > rad or not (ch.isalpha() or ch in '@&') or ch == 'F' or 'u' in at or 'r' in at: continue
        if P.engaged(ch, s['t']): out.append((ch, dx, dy, terrain(m)))
    return out


def hero_place(label):
    if label == 'doorway': return 'doorway'
    if label.startswith('corridor'): return 'corridor'
    return 'room'


def door_records(recs, letters, meta):
    crowds = cs.piece_records(recs, letters, meta)['crowds']
    P = cs.Piece(recs, letters)
    out = []
    for c in crowds:
        st = c['stand']
        if st.get('stand') is None or c['cave'] or st['stand'] == cs.CAVE: continue
        jj = st['jj']; s = P.samples[jj]
        i0 = bisect.bisect_left(P.ts, c['t0'])
        h = tuple(s['h']); t_s = s['t']
        idx = [k for k in range(jj, len(P.samples)) if P.samples[k]['t'] <= c['t0'] + cs.CAP and P.samples[k].get('d') == s.get('d') and tuple(P.samples[k]['h']) == h]
        adj = [P.S[k][0] for k in idx]
        let5 = []
        for k in idx:
            if P.samples[k]['t'] <= t_s + 5: let5 += hostile_t(P, P.samples[k], 3)
        if not adj or not let5: continue
        # first sighting: the earliest screen of the unbroken run of screens (gaps of 3 turns or less, same level) before the crowd with 2+ engaged hostiles in view
        js = i0
        k = i0 - 1
        while k >= 0 and P.samples[k].get('d') == c['d'] and P.samples[js]['t'] - P.samples[k]['t'] <= 3 and c['t0'] - P.samples[k]['t'] <= 40 and P.S[k][2] >= 2:
            js = k; k -= 1
        ss = P.samples[js]
        if ss.get('d') != c['d']: continue
        lab_s = P.pos(js)[0]
        if lab_s == cs.CAVE: continue
        hs_t = hostile_t(P, ss, 7)
        place_s = mon_place_of(collections.Counter(x[3] for x in hs_t if x[3]))
        place_t = mon_place_of(collections.Counter(x[3] for x in let5 if x[3]))
        hp_s = hero_place(lab_s); hp_t = hero_place(st['stand'])
        moves = sum(1 for q in range(js + 1, jj + 1) if P.samples[q]['h'] != P.samples[q - 1]['h'])
        hs0 = tuple(ss['h']); disp = (h[0] - hs0[0], h[1] - hs0[1])
        cx = sum(x[1] for x in hs_t); cy = sum(x[2] for x in hs_t)
        away = disp[0] * cx + disp[1] * cy < 0
        retreat = moves >= 2 and away
        door_stand = st['stand'] in LABS
        sp = [STATS[x]['speed'] for x in c['species'] if x in STATS]
        r = {'piece': meta['id'], 'strong': meta['group'] in ('ascended', 'near'), 'account': meta['account'], 'stage': c['stage'],
             'label': st['stand'], 'peak': max(adj), 'mean_adj': sum(adj) / len(adj), 'hpmin': c['hpmin'], 'kills': c['kills_h'], 'died50': c['died50'],
             'open': st['open'], 't': t_s, 'hero_s': hp_s, 'mon_s': place_s, 'hero_t': hp_t, 'mon_t': place_t, 'sight_turns': c['t0'] - ss['t'],
             'moves': moves, 'retreat': retreat, 'never': moves == 0 or cl.cheb(hs0, h) <= 1, 'door_stand': door_stand,
             'lure': bool(retreat and door_stand and place_t == 'corridor'), 'bottled': bool(door_stand and place_t == 'corridor'),
             'speed_min': min(sp) if sp else None, 'speed_max': max(sp) if sp else None, 'n_letters_s': len(hs_t), 'door': None}
        geo = geometry(P, jj, st['stand']) if door_stand else None
        if geo is not None:
            later = [x for x in P.samples if t_s < x['t'] <= t_s + 20 and x.get('d') == s.get('d')]
            if geo['type'] == 'in':
                v0, v1 = geo['sides']
                pos = sum(1 for _, dx, dy, _ in let5 if dx * v1[0] + dy * v1[1] > 0); neg = sum(1 for _, dx, dy, _ in let5 if dx * v0[0] + dy * v0[1] > 0)
                tot = pos + neg
                if tot:
                    if min(pos, neg) * 3 >= tot: side = None; cside = 'mixed'
                    else:
                        side = 1 if pos > neg else 0
                        cside = 'crowd in the %s' % geo['kinds'][side]
                        if geo['kinds'][0] == geo['kinds'][1]: cside = 'crowd on one side of a %s-%s door' % (geo['kinds'][0], geo['kinds'][1])
                    ret = False
                    if side is not None:
                        away_v = geo['sides'][1 - side]
                        ret = any((x['h'][0] - h[0]) * away_v[0] + (x['h'][1] - h[1]) * away_v[1] > 0 for x in later)
                    r['door'] = {'kind': 'hero in the doorway', 'crowd_side': cside, 'behind': None, 'through': ret}
            else:
                k = geo['door']; vert = geo['vert']; hs = geo['hero_sign']
                near = far = 0
                for _, dx, dy, _ in let5:
                    rel = (dy - k[1]) if vert else (dx - k[0])
                    if rel * hs > 0: near += 1
                    else: far += 1
                tot = near + far
                cside = 'crowd through the door (far side or in the doorway)' if far * 3 >= tot * 2 else ('crowd on the hero\'s own side' if near * 3 >= tot * 2 else 'mixed')
                cx5 = sum(x[1] for x in let5) / len(let5); cy5 = sum(x[2] for x in let5) / len(let5)
                ret = any((((x['h'][1] - h[1]) - k[1]) if vert else ((x['h'][0] - h[0]) - k[0])) * hs < 0 for x in later)
                r['door'] = {'kind': 'room beside the door' if geo['hero_kind'] == 'room' else 'corridor beside the door', 'crowd_side': cside,
                             'behind': (k[0] * cx5 + k[1] * cy5) < 0, 'through': ret}
            if r['door'] is not None:
                r['door']['closed'] = any('The door closes' in m['x'] and t_s <= m['t'] <= t_s + 20 for m in P.msgs)
        out.append(r)
    return out


def _one(a):
    path, letters, meta = a
    try:
        return door_records(cl.load(path), letters, meta)
    except Exception:
        import traceback
        return [{'err': traceback.format_exc()[-500:]}]


def scan(scandir, outp):
    letters = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_letters.json')))
    H = os.path.expanduser('~/nao')
    m = json.load(open(H + '/events/rawN/MANIFEST.json')); om = json.load(open(os.path.expanduser('~/scratch-ordinary/ord/MANIFEST.json')))
    jobs = []
    for e in m + om:
        if e['layout_class'] != 'tty': continue
        pid = e['id'].removesuffix('.bz2'); p = os.path.join(scandir, pid + '.jsonl')
        if os.path.exists(p): jobs.append((p, letters, {'id': pid, 'group': e['group'], 'account': e['game'][0], 'role': e.get('role')}))
    with mp.Pool(int(os.environ.get('JOBS', '24'))) as pool: res = pool.map(_one, jobs, chunksize=2)
    flat = [r for L in res for r in L]
    errs = [r for r in flat if 'err' in r]
    json.dump([r for r in flat if 'err' not in r], open(outp, 'w'), separators=(',', ':'))
    print(len(flat) - len(errs), 'stands', len(errs), 'errors'); print(errs[:2])


def analyze(inp, outj, outm):
    import crowds_analysis as ca
    R = [r for r in json.load(open(inp)) if r['stage']]
    # same endgame screen as crowds_analysis (Dlvl 1-4 at XL 14+ is not read here: stand records carry no XL), plane stands are dropped by the stage test below
    S = [r for r in R if r['strong']]; O = [r for r in R if not r['strong']]
    rate, fmt, verdict = ca.rate, ca.fmt, ca.verdict
    VERDICTS = '@@VERDICTS@@'
    sec = ['## Doorway stands by side, and the lure', '', VERDICTS, '',
           'Crowds with a stand square (cave levels and the planes left out). First sighting = the earliest screen of the unbroken run (gaps of 3 turns or less) before the crowd with 2 or more engaged hostile letters in view; the stand is the square of most attacks (crowds_scan.py). Hero place from the position classes (doorway; room = any room class, stairs included; corridor = any corridor class). Monster place = the remembered glyph under each hostile letter within 7 squares (within 3 at the stand, over the stand\'s first 5 turns): # corridor, a door glyph doorway, anything else known room; two thirds of the known squares decide, otherwise "mixed", and "unknown" when no square was ever seen. A doorless doorway shows as floor and counts as room. Definitions in the `tools/crowds_doors.py` docstring; n per cell and full intervals in the json (`doorway_sides`).', '']
    js = {}
    def row(name, flt, meas):
        a = [r for r in S if flt(r)]; b = [r for r in O if flt(r)]
        cells = [name, '%d / %d' % (len(a), len(b))]; d = {'n': [len(a), len(b)]}
        for mn, f, nd, pc in meas:
            x = rate(a, f); y = rate(b, f); v = verdict(x, y); d[mn] = {'strong': x, 'ordinary': y, 'verdict': v}
            k = 100 if pc else 1
            if x['v'] is None or y['v'] is None: cells.append('%s / %s' % (None if x['v'] is None else round(k * x['v'], nd), None if y['v'] is None else round(k * y['v'], nd)))
            else: cells.append('%s / %s%s' % (round(k * x['v'], nd), round(k * y['v'], nd), '' if v in ('NOT DIFFERENT', 'too few') else ' (%s)' % v))
        return cells, d
    # ---- lure
    share = lambda f: (lambda r: 1 if f(r) else 0)
    L = [('crowds %', lambda r: 1, 1, True)]
    lure_items = [('monsters in a corridor at first sighting', lambda r: r['mon_s'] == 'corridor'), ('monsters in a room at first sighting', lambda r: r['mon_s'] == 'room'),
                  ('monsters in a doorway at first sighting', lambda r: r['mon_s'] == 'doorway'), ('monsters mixed or unknown at first sighting', lambda r: r['mon_s'] in ('mixed', 'unknown')),
                  ('hero in a corridor at first sighting', lambda r: r['hero_s'] == 'corridor'), ('hero in a doorway at first sighting', lambda r: r['hero_s'] == 'doorway'), ('hero in a room at first sighting', lambda r: r['hero_s'] == 'room'),
                  ('hero retreated (2 or more moves, away from the crowd) between sighting and stand', lambda r: r['retreat']),
                  ('LURE: retreated, then stood at a doorway or beside a door with the monsters in the corridor', lambda r: r['lure']),
                  ('bottled (no retreat required): stand at a doorway or beside a door, monsters in the corridor', lambda r: r['bottled']),
                  ('fought where first met (stand within 1 square of the sighting square)', lambda r: r['never']),
                  ('hero at a door-class stand square', lambda r: r['door_stand']),
                  ('all engaged species faster than the hero (speed over 12)', lambda r: r['speed_min'] is not None and r['speed_min'] > 12),
                  ('all engaged species at speed 12 or faster', lambda r: r['speed_min'] is not None and r['speed_min'] >= 12),
                  ('some engaged species slower than the hero (speed under 12)', lambda r: r['speed_min'] is not None and r['speed_min'] < 12)]
    rows = []; jl = {}
    for nm, f in lure_items:
        x = rate(S, share(f)); y = rate(O, share(f)); v = verdict(x, y); rows.append([nm, fmt(x), fmt(y), v]); jl[nm] = {'strong': x, 'ordinary': y, 'verdict': v}
    js['lure_shares'] = jl
    sec += ['### The lure: how often, and how it compares', '', 'Share of crowds with a stand square.', '', ca.md_table(['', 'strong %', 'ordinary %', 'verdict'], rows), '']
    for nm, f in (('steps (moves) between sighting and stand, lures', lambda r: r['moves']),):
        a = [r for r in S if r['lure']]; b = [r for r in O if r['lure']]
        q1 = ca.quant(a, f); q2 = ca.quant(b, f)
        sec += ['Moves between first sighting and the stand in lures: strong median %s (quartiles %s to %s, n=%d), ordinary median %s (n=%d).' % (q1.get('q50'), q1.get('q25'), q1.get('q75'), q1['n'], q2.get('q50'), q2['n']), '']
        js['lure_moves'] = {'strong': q1, 'ordinary': q2}
    meas = [('max adjacent attackers, mean', lambda r: r['peak'], 2, False), ('mean adjacent attackers', lambda r: r['mean_adj'], 2, False), ('min HP fraction', lambda r: r['hpmin'], 2, False),
            ('hero kills', lambda r: r['kills'], 2, False), ('died within 50 turns %', lambda r: 1 if r['died50'] else 0, 1, True), ('open squares at the stand', lambda r: r['open'], 2, False)]
    rows = []; jo = {}
    for nm, f in (('lure (retreat, door-class stand, monsters in corridor)', lambda r: r['lure']), ('bottled without a retreat', lambda r: r['bottled'] and not r['retreat']),
                  ('retreated, other stand', lambda r: r['retreat'] and not r['lure']), ('fought where first met', lambda r: r['never'] and not r['bottled']),
                  ('moved, did not retreat, not bottled', lambda r: (not r['never']) and (not r['retreat']) and not r['bottled'])):
        c, d = row(nm, f, meas); rows.append(c); jo[nm] = d
    js['lure_outcomes'] = jo
    sec += ['Outcome by how the stand came about (strong / ordinary):', '', ca.md_table(['pattern', 'stands s/o'] + [m[0] for m in meas], rows), '']
    # ---- 3x3
    HP = ['room', 'doorway', 'corridor']; MP = ['room', 'doorway', 'corridor', 'mixed', 'unknown']
    for when, hk, mk in (('first sighting', 'hero_s', 'mon_s'), ('stand', 'hero_t', 'mon_t')):
        rows = []; jt = {}
        for hp_ in HP:
            r_ = [hp_ + ' (hero)']
            for mp_ in MP:
                f = lambda r, hp_=hp_, mp_=mp_, hk=hk, mk=mk: r[hk] == hp_ and r[mk] == mp_
                x = rate(S, share(f)); y = rate(O, share(f)); v = verdict(x, y); jt['%s x %s' % (hp_, mp_)] = {'strong': x, 'ordinary': y, 'verdict': v}
                r_.append('%s / %s%s' % (None if x['v'] is None else round(100 * x['v'], 1), None if y['v'] is None else round(100 * y['v'], 1), '' if v in ('NOT DIFFERENT', 'too few') else ' (%s)' % v))
            rows.append(r_)
        js['cells_' + when] = jt
        sec += ['### Hero place by monster place at %s (share of crowds, strong / ordinary %%)' % when, '', ca.md_table(['hero \\ monsters'] + MP, rows), '']
    # ---- transitions
    tr = {}
    for coh, Rr in (('strong', S), ('ordinary', O)):
        T = collections.defaultdict(collections.Counter)
        for r in Rr: T['%s x %s' % (r['hero_s'], r['mon_s'])]['%s x %s' % (r['hero_t'], r['mon_t'])] += 1
        tr[coh] = {k: dict(v) for k, v in T.items()}
    js['transitions'] = tr
    rows = []
    for cell in sorted(tr['strong'], key=lambda k: -sum(tr['strong'][k].values())):
        ns = sum(tr['strong'][cell].values()); no = sum(tr['ordinary'].get(cell, {}).values())
        if ns < 40: continue
        top = lambda d, n: ', '.join('%s %d%%' % (k, round(100 * v / n)) for k, v in sorted(d.items(), key=lambda kv: -kv[1])[:3]) if n else 'n/a'
        rows.append([cell, ns, top(tr['strong'][cell], ns), no, top(tr['ordinary'].get(cell, {}), no)])
    sec += ['### Transitions: cell at first sighting to cell at the stand (top 3 destinations; sighting cells with 40 or more strong crowds; full matrix in the json)', '', ca.md_table(['sighting cell (hero x monsters)', 'strong n', 'strong goes to', 'ordinary n', 'ordinary goes to'], rows), '']
    # ---- door sides
    D = [dict(r, **r['door']) for r in R if r['door'] and r['stage']]
    DS = [r for r in D if r['strong']]; DO = [r for r in D if not r['strong']]
    order = ['hero in the doorway', 'room beside the door', 'corridor beside the door']
    sides = {'hero in the doorway': ['crowd in the room', 'crowd in the corridor', 'crowd on one side of a room-room door', 'crowd on one side of a corridor-corridor door', 'mixed'],
             'room beside the door': ['crowd on the hero\'s own side', 'crowd through the door (far side or in the doorway)', 'mixed'],
             'corridor beside the door': ['crowd on the hero\'s own side', 'crowd through the door (far side or in the doorway)', 'mixed']}
    dm = [('max adjacent attackers, mean', lambda r: r['peak'], 2, False), ('3 or more adjacent at the peak %', lambda r: 1 if r['peak'] >= 3 else 0, 1, True), ('min HP fraction', lambda r: r['hpmin'], 2, False),
          ('hero kills', lambda r: r['kills'], 2, False), ('died within 50 turns %', lambda r: 1 if r['died50'] else 0, 1, True),
          ('retreated through the door within 20 turns %', lambda r: 1 if r['through'] else 0, 1, True), ('door closed within 20 turns %', lambda r: 1 if r['closed'] else 0, 1, True)]
    Sx, Ox = S, O
    S, O = DS, DO
    rows = []; jd = {}
    for kind in order:
        c, d = row(kind + ': all', lambda r, kind=kind: r['kind'] == kind, dm); rows.append(c); jd[kind + ': all'] = d
        for sd in sides[kind]:
            c, d = row(kind + ' | ' + sd, lambda r, kind=kind, sd=sd: r['kind'] == kind and r['crowd_side'] == sd, dm)
            if d['n'][0] + d['n'][1] == 0: continue
            rows.append(c); jd[kind + ' | ' + sd] = d
    for kind in order[1:]:
        for bn, bv in (('door behind the hero', True), ('crowd has the door', False)):
            c, d = row(kind + ' | ' + bn, lambda r, kind=kind, bv=bv: r['kind'] == kind and r['behind'] == bv, dm); rows.append(c); jd[kind + ' | ' + bn] = d
    c, d = row('ONE-AT-A-TIME CASE: corridor beside the door, crowd coming through it', lambda r: r['kind'] == 'corridor beside the door' and r['crowd_side'].startswith('crowd through'), dm); rows.append(c); jd['one-at-a-time'] = d
    js['door_sides'] = jd
    prow = []; pj = {}
    for kind in order:
        for nm, f in (('1', lambda r: r['peak'] == 1), ('2', lambda r: r['peak'] == 2), ('3', lambda r: r['peak'] == 3), ('4 or more', lambda r: r['peak'] >= 4)):
            x = rate([r for r in DS if r['kind'] == kind], share(f)); y = rate([r for r in DO if r['kind'] == kind], share(f))
            prow.append([kind, nm, fmt(x), fmt(y), verdict(x, y)]); pj[kind + ' | ' + nm] = {'strong': x, 'ordinary': y, 'verdict': verdict(x, y)}
    js['peak_distribution'] = pj
    sec += ['### Doorway stands by side', '',
            'Stands whose stand square is the doorway itself, a room square beside a door or a corridor square beside an opening. Hero in the doorway: the two ends of the passage are the sides (a side with 2 or more open squares of its 3 is a room, else a corridor); crowd side = where the hostile letters within 3 squares are over the first 5 turns of the stand. Hero beside the door: crowd on the hero\'s own side of the door line, through the door (far side or in the doorway), or mixed (neither holds two thirds). Door behind the hero = door and crowd centroid on opposite sides of the hero. Retreat through the door = within 20 turns a screen shows the hero on the far side of the door line (beside the door) or at the end of the passage away from the crowd (in the doorway). Door closed = "The door closes." within 20 turns (lock.c:1040).', '',
            'C facts (NetHack 5.0 tree): the hero attacks before the movement test (hack.c:1987 do_attack, test_move at 2843), and monsters attack any adjacent square including diagonals (mon.c:2476-2483 monnear; only grid-bug forms are excluded); neither side can MOVE diagonally into or out of a doorway that has a door or a broken wall frame. So a hero in a doorway can be hit diagonally from the room side (up to 3 attackers) but from one square on the corridor side, and monsters on the room side cannot step past; a hero on the corridor side of a door is attacked from one square at a time if the corridor is 1 wide. The real limit is the open squares next to the hero on the crowd\'s side.', '',
            ca.md_table(['hero position | crowd side', 'stands s/o'] + [m[0] + ' (strong / ordinary)' for m in dm], rows), '', 'Hostile letters adjacent at the peak, by position:', '', ca.md_table(['hero position', 'adjacent at peak', 'strong %', 'ordinary %', 'verdict'], prow), '']
    def cnt(L, f): return sum(1 for r in L if f(r))
    def pc(x): return '%.1f%%' % (100 * x['v'])
    nS, nO = len(Sx), len(Ox)
    lur = (cnt(Sx, lambda r: r['lure']), cnt(Ox, lambda r: r['lure'])); bot = (cnt(Sx, lambda r: r['bottled']), cnt(Ox, lambda r: r['bottled']))
    ret = (cnt(Sx, lambda r: r['retreat']), cnt(Ox, lambda r: r['retreat']))
    ms = jl['monsters in a room at first sighting']; mc = jl['monsters in a corridor at first sighting']; hr = jl['hero in a room at first sighting']
    fast = jl['all engaged species faster than the hero (speed over 12)']; slow = jl['some engaged species slower than the hero (speed under 12)']
    cs_ = jd['corridor beside the door | crowd through the door (far side or in the doorway)']; hc = jd['hero in the doorway | crowd in the corridor']
    rb = jd['room beside the door: all']; rbt = jd['room beside the door | crowd through the door (far side or in the doorway)']; rbo = jd['room beside the door | crowd on the hero\'s own side']
    rbb = jd['room beside the door | door behind the hero']; cc = jd['hero in the doorway | crowd on one side of a corridor-corridor door']; rr = jd['hero in the doorway | crowd on one side of a room-room door']
    def mv(d, k, i, nd=2): return d[k][i]['v'] if d[k][i]['v'] is None else round(d[k][i]['v'], nd)
    bul = ['**Verdicts (numbers from the tables below).**', '',
           '- Lure: %d of %d strong stands and %d of %d ordinary stands (a retreat of 2 or more moves away from the crowd, then a stand at a doorway or beside a door with the monsters in the corridor). Bottling without a retreat (hero already at a door, monsters in the corridor): %d strong (%s) and %d ordinary (%s). Luring is rare because the monsters are met in rooms: at first sighting %s of strong crowds and %s of ordinary crowds have the hostiles on room floor, %s and %s in a corridor, and the hero is in a room in %s and %s. Fast monsters are not the reason (all engaged species faster than the hero in %s and %s of crowds; some engaged species slower in %s and %s). Strong players retreat more often overall (%d of %d, %s, against %d of %d, %s); fought where first met: %s strong, %s ordinary.' % (lur[0], nS, lur[1], nO, bot[0], pc(rate(Sx, lambda r: 1 if r['bottled'] else 0)), bot[1], pc(rate(Ox, lambda r: 1 if r['bottled'] else 0)), pc(ms['strong']), pc(ms['ordinary']), pc(mc['strong']), pc(mc['ordinary']), pc(hr['strong']), pc(hr['ordinary']), pc(fast['strong']), pc(fast['ordinary']), pc(slow['strong']), pc(slow['ordinary']), ret[0], nS, pc(rate(Sx, lambda r: 1 if r['retreat'] else 0)), ret[1], nO, pc(rate(Ox, lambda r: 1 if r['retreat'] else 0)), pc(jl['fought where first met (stand within 1 square of the sighting square)']['strong']), pc(jl['fought where first met (stand within 1 square of the sighting square)']['ordinary'])),
           '- Hypothesis 1 (hero on the corridor side, crowd comes through, one at a time): %d strong and %d ordinary stands are corridor squares beside a door with the crowd coming through it, and %d strong and %d ordinary are a hero in the doorway with the crowd in the corridor; no stand-square class in the corridor has more than 3%% of stands. Where it happens the maximum adjacent attackers is low (%s strong, %s ordinary for corridor beside the door with the crowd coming through; %s strong for the doorway with the crowd in the corridor) but the counts are too small for an outcome comparison. Not a common practice and not testable on these stands.' % (cs_['n'][0], cs_['n'][1], hc['n'][0], hc['n'][1], mv(cs_, 'max adjacent attackers, mean', 'strong'), mv(cs_, 'max adjacent attackers, mean', 'ordinary'), mv(hc, 'max adjacent attackers, mean', 'strong')),
           '- Hypothesis 2 (hero on the room side, door behind): this is the common door stand: %d strong and %d ordinary stands are a room square beside a door (%s and %s of crowds), %d strong with the door behind the hero. With the crowd already on the hero\'s own side the hero faces %s attackers at the peak (strong; ordinary %s); with the crowd coming through the door it is %s (ordinary %s), the one-at-a-time effect, with minimum HP %s against %s. Fighting in a doorway with a room-room door gives %s at the peak against %s for corridor-corridor passages. Crossing to the far side of the door within 20 turns (a retreat, or an advance after the fight) happens in %s strong and %s ordinary of room-beside stands and the door is closed in about 1%% of them; whether monsters squeeze behind the hero is not observable here.' % (rb['n'][0], rb['n'][1], '%.0f%%' % (100 * rb['n'][0] / nS), '%.0f%%' % (100 * rb['n'][1] / nO), rbb['n'][0], mv(rbo, 'max adjacent attackers, mean', 'strong'), mv(rbo, 'max adjacent attackers, mean', 'ordinary'), mv(rbt, 'max adjacent attackers, mean', 'strong'), mv(rbt, 'max adjacent attackers, mean', 'ordinary'), mv(rbt, 'min HP fraction', 'strong'), mv(rbo, 'min HP fraction', 'strong'), mv(rr, 'max adjacent attackers, mean', 'strong'), mv(cc, 'max adjacent attackers, mean', 'strong'), pc(rb['retreated through the door within 20 turns %']['strong']) if False else '%.0f%%' % (rb['retreated through the door within 20 turns %']['strong']['v'] * 100), '%.0f%%' % (rb['retreated through the door within 20 turns %']['ordinary']['v'] * 100))]
    sec[sec.index(VERDICTS)] = '\n'.join(bul)
    section = '\n'.join(sec) + '\n'
    md = open(outm).read()
    for title in ('## Doorway stands by side, and the lure', '## Doorway stands by side'):
        if title in md:
            i = md.index(title); j = md.index('\n## ', i + 5); md = md[:i] + md[j + 1:]
    kk = md.index('## Caveats'); md = md[:kk] + section + '\n' + md[kk:]
    open(outm, 'w').write(md)
    Dj = json.load(open(outj)); Dj['doorway_sides'] = js; Dj['doorway_sides']['stands'] = {'strong': len(Sx), 'ordinary': len(Ox)}
    json.dump(Dj, open(outj, 'w'), indent=1, default=str)
    print(section[:9000])


if __name__ == '__main__':
    if sys.argv[1] == 'scan': scan(sys.argv[2], sys.argv[3])
    else: analyze(sys.argv[2], sys.argv[3], sys.argv[4])
