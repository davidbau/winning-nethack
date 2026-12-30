#!/usr/bin/env python3
"""Crowds: several hostile monsters within 2 squares at once, and where the hero chooses to stand.  Strong against ordinary.

    python3 crowds_scan.py scan SCANDIR OUT.json         (quadro: SCANDIR = tools/crowds_rescan.py output; reads the two manifests)
    python3 crowds_scan.py analyze OUT.json data/crowds-summary.json data/crowds-summary.md     (any machine)

Input is the crowds rescan (tools/crowds_rescan.py: tools/combat_scan.py records plus the 5x5 neighbourhood, the glyph under the
hero and the status conditions), read through tools/combat_lib.py's episodes.  Only tty pieces.  Strong = ascended and near-ascended
pieces of the rawN manifest, ordinary = the ordinary manifest (the combat analysis's cohorts).

Crowd moment.  A sample (a screen where the game waits for a key) with 3 or more hostile letters within 2 squares of the hero
(Chebyshev).  Hostile letter: drawn without underline or reverse video (hilite_pet draws the pet so), not F, and its letter belongs
to a combat episode open at that turn (episode extended 8 turns before its first message and 2 after its last).  '@' counts only if
an '@' species (soldier, werecreature, ...) is in such an episode.  A crowd = a run of crowd samples with gaps of at most 5 turns on
one level; it ends at the last such sample.

Position.  Read from the screen: the 8 squares around the hero and the 16 of the ring beyond them, and the glyph last shown on the
hero's own square (the rescan keeps what every cell within 2 of the hero showed at each command wait, within 7 when a monster is in view).  A square is closed when
blank, a wall ('|' '-' or box drawing, not in a door colour), a closed door or a boulder; everything else (floor, corridor, open
door, doorway, objects, monsters, stairs) is open.  Blank squares are rock, unlit floor never seen, or dark: a dark room shows the
squares next to the hero but not the ring, so room labels in the dark rest on the 8 adjacent squares and "next to a doorway" can be
missed there; unlit corridors show only the squares next to the hero, which is all the corridor labels use.  Labels (priority order):
  stairs            hero's square showed < or > (ladders too)
  next to stairs    a neighbouring square is < or >
  doorway           hero's square showed a door glyph (brown), or two opposite neighbours are walls and one of the other two is open
  next to doorway   (room) a neighbouring open square with walls on both sides of it along one axis, or a door glyph
  corridor next to opening   hero on a corridor square with a door glyph or floor '.' next to it
  corridor dead end / straight / bend / junction   hero's square showed '#' (or never shown and no '.' around): 1 open neighbour, 2
                    opposite, 2 not opposite, 3 or more
  room corner / room wall / room open floor   otherwise: walls on a vertical and a horizontal side / any wall among the 8 / none
"open8" = the open squares among the 8 around the hero.

Stand square.  The square where the hero makes most of a fight's attacks (melee messages and throw/fire/zap/cast prompts in the
window; ties go to the later one).  A crowd's measures (stand square, minimum HP, kills, decisions, actions) cover its first 30 turns
(CAP); long crowds (zoos, barracks, throne rooms) would otherwise be mostly kills.  A stay on a level with 30 or more screens and no corridor square or door glyph next to the hero (the Gnomish Mines and other cave levels) is
marked "cave"; the analysis calls every position there "cave level" except stairs, because room and corridor labels mean nothing in a cave.  Distance and moves are counted from the hero's first square in the crowd.
"""
import bisect, collections, json, multiprocessing as mp, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl

STAGES = [(1, 4, 'Dlvl 1-4'), (5, 9, 'Dlvl 5-9'), (10, 99, 'Dlvl 10+')]
MIN_CROWD = 3
JOIN = 5
CAP = 30            # measures cover the first 30 turns of a crowd
LEAD, TAIL = 8, 2
WALLTRUE = set('\u2502\u2500\u250c\u2510\u2514\u2518\u251c\u2524\u252c\u2534\u253c\u00b3\u00c4\u00da\u00bf\u00c0\u00d9\u00c3\u00b4\u00c2\u00c1\u00c5|-')
DOORCH = set('|-+\u2502\u2500\u00b3\u00c4')
DOORFG = ('brown', 'yellow')
STAIRCH = set('<>')
GROUPS = [('werecreature', re.compile(r'^(werejackal|wererat|werewolf)$')),
          ('soldier', re.compile(r'^(soldier|sergeant|lieutenant|captain)$')),
          ('soldier ant', re.compile(r'^soldier ant$')), ('killer bee', re.compile(r'^(killer bee|queen bee)$')),
          ('giant beetle', re.compile(r'^giant beetle$')),
          ('zombie', re.compile(r'zombie$|^ghoul$')),
          ('jackal', re.compile(r'^(jackal|coyote|fox)$')),
          ('gnome/dwarf/orc pack', re.compile(r'^(gnome( lord| king)?|gnomish wizard|dwarf( lord| king)?|hill orc|mordor orc|uruk-hai|orc shaman|snaga|orc)$'))]
MSG = [('sleep_ray', re.compile(r'^The sleep ray ')), ('fire_ray', re.compile(r'^The (?:bolt of fire|fire ray|blast of fire)')),
       ('cold_ray', re.compile(r'^The (?:bolt of cold|frost ray)')), ('lightning_ray', re.compile(r'^The bolt of lightning')),
       ('death_ray', re.compile(r'^The death ray ')), ('magic_missile', re.compile(r'^The magic missile ')),
       ('scare_read', re.compile(r'^You hear (?:maniacal laughter|sad wailing)')),
       ('fire_scroll', re.compile(r'^The scroll erupts in a tower of flame'))]
# 5x5 grid offsets in the order the rescan writes them: nb[0:8] = NB_ORDER, nb[8:24] = ring rows -2..2, columns -2..2 without the inner 3x3
RING = [(dx, dy) for dy in range(-2, 3) for dx in range(-2, 3) if not (abs(dx) <= 1 and abs(dy) <= 1)]
CAVE = 'cave level'
LABELS = ['cave level', 'stairs', 'next to stairs', 'doorway', 'room next to doorway', 'corridor next to opening', 'room corner', 'room wall',
          'room open floor', 'corridor dead end', 'corridor straight', 'corridor bend', 'corridor junction']


def is_wall(g): return g[0] in WALLTRUE and g[1] not in DOORFG
def is_door(g): return g[0] in DOORCH and g[1] in DOORFG
def is_closed(g): return g[0] == ' ' or is_wall(g) or g[0] in '0`' or (g[0] == '+' and g[1] in DOORFG)
def is_open(g): return not is_closed(g)


def grid_of(s):
    nb = s['nb']
    g = {(0, 0): tuple(nb[24]) if len(nb) > 24 else ('', '')}
    for (dx, dy), v in zip(cl.NB_ORDER, nb[:8]): g[(dx, dy)] = tuple(v)
    if len(nb) >= 24:
        for (dx, dy), v in zip(RING, nb[8:24]): g[(dx, dy)] = tuple(v)
    return g


def doorway_like(g, p):
    """open square p of the grid with walls on both sides of it along one axis, or a door glyph"""
    v = g.get(p)
    if v is None or is_closed(v): return False
    if is_door(v): return True
    x, y = p
    a, b = g.get((x - 1, y)), g.get((x + 1, y))
    if a and b and is_wall(a) and is_wall(b): return True
    a, b = g.get((x, y - 1)), g.get((x, y + 1))
    return bool(a and b and is_wall(a) and is_wall(b))


def position(s):
    """-> (label, base, open8)"""
    g = grid_of(s)
    under = g[(0, 0)]
    nbs = {k: v for k, v in g.items() if max(abs(k[0]), abs(k[1])) == 1}
    opens = [k for k, v in nbs.items() if is_open(v)]
    n_open = len(opens)
    if under[0] in STAIRCH: return 'stairs', 'stairs', n_open
    if any(v[0] in STAIRCH for v in nbs.values()): return 'next to stairs', 'room', n_open
    N, S, W, E = (nbs[(0, -1)], nbs[(0, 1)], nbs[(-1, 0)], nbs[(1, 0)])
    if is_door(under): return 'doorway', 'doorway', n_open
    if (is_wall(W) and is_wall(E) and (is_open(N) or is_open(S))) or (is_wall(N) and is_wall(S) and (is_open(W) or is_open(E))):
        return 'doorway', 'doorway', n_open
    corridor = under[0] == '#' or (under[0] == '' and not any(v[0] == '.' for v in nbs.values()) and any(v[0] == '#' for v in nbs.values()))
    if corridor:
        if any(is_door(v) or v[0] == '.' for v in nbs.values()): return 'corridor next to opening', 'corridor', n_open
        if n_open <= 1: return 'corridor dead end', 'corridor', n_open
        if n_open == 2:
            (ax, ay), (bx, by) = opens
            return ('corridor straight' if (ax, ay) == (-bx, -by) else 'corridor bend'), 'corridor', n_open
        return 'corridor junction', 'corridor', n_open
    if any(doorway_like(g, k) for k in nbs if is_open(nbs[k])): return 'room next to doorway', 'room', n_open
    vert = is_wall(N) or is_wall(S); hor = is_wall(W) or is_wall(E)
    if vert and hor: return 'room corner', 'room', n_open
    if any(is_wall(v) for v in nbs.values()): return 'room wall', 'room', n_open
    return 'room open floor', 'room', n_open


def group_of(sp):
    for g, rx in GROUPS:
        if rx.search(sp): return g
    return None


def stage_of(d):
    for lo, hi, name in STAGES:
        if d is not None and lo <= d <= hi: return name
    return None


def merged(iv):
    iv.sort(); out = []
    for a, b in iv:
        if out and a <= out[-1][1] + 1: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out


def group_of_episodes(eps_in):
    sp_w = collections.Counter()
    for e in eps_in: sp_w[e['sp']] += e['hits'] + e['misses'] + e['mon_atk'] + e['rhits'] + 1
    if any(group_of(sp) == 'werecreature' for sp in sp_w): return 'werecreature', sorted(sp_w)
    gc = collections.Counter()
    for sp, w in sp_w.items():
        g = group_of(sp)
        if g: gc[g] += w
    return (gc.most_common(1)[0][0] if gc else 'other'), sorted(sp_w)


class Piece:
    def __init__(self, recs, letters):
        self.letters = {k.lower(): v for k, v in letters.items()}
        self.eps, self.tot = cl.piece_episodes(recs, letters)
        self.samples = []; self.seg = []
        seg = 0
        for r in recs:
            if r['k'] == 'L': seg += 1
            elif r['k'] == 'P' and r.get('t') is not None and r.get('h'):
                self.samples.append(r); self.seg.append(seg)
        # cave levels (Gnomish Mines and the like): a stay on a level (between level changes) with 30+ samples and not one corridor
        # square or door glyph among the squares next to the hero
        stat = collections.defaultdict(lambda: [0, 0])
        for r, sg in zip(self.samples, self.seg):
            st = stat[sg]; st[0] += 1
            if any(v[0] == '#' or (v[0] in DOORCH and v[1] in DOORFG) for v in r['nb'][:8]): st[1] += 1
        self.cave_seg = {sg for sg, (n, c) in stat.items() if n >= 30 and c == 0}
        self.msgs = [r for r in recs if r['k'] == 'm' and r.get('t') is not None]
        self.levels = [r for r in recs if r['k'] == 'L' and r.get('t') is not None]
        iv = collections.defaultdict(list)
        for e in self.eps: iv[self.letters.get(e['sp'])].append([e['start_t'] - LEAD, e['end_t'] + TAIL])
        self.ivm = {k: merged(v) for k, v in iv.items()}
        self.ivs = {k: [a for a, b in v] for k, v in self.ivm.items()}
        self.ts = [s['t'] for s in self.samples]
        self.ev = [(m['t'], cl.classify(m['x']), m) for m in self.msgs]
        self.melee = [t for t, (k, g), m in self.ev if k in ('hero_hit', 'hero_miss', 'hero_kill')]
        self.ranged = [a[0] for a in self.tot['actions'] if a[1] in ('throw', 'fire', 'zap', 'cast')]
        self._pos = {}
        self.S = [self.count(s) for s in self.samples]

    def engaged(self, letter, t):
        v = self.ivm.get(letter)
        if not v: return False
        i = bisect.bisect_right(self.ivs[letter], t) - 1
        return i >= 0 and v[i][0] <= t <= v[i][1]

    def hostile(self, s, rad):
        out = []
        for ch, fg, at, dx, dy in (m[:5] for m in s['mon']):
            if max(abs(dx), abs(dy)) > rad or not (ch.isalpha() or ch in '@&') or ch == 'F': continue
            if 'u' in at or 'r' in at: continue
            if self.engaged(ch, s['t']): out.append((ch, dx, dy))
        return out

    def count(self, s):
        return (len(self.hostile(s, 1)), len(self.hostile(s, 2)), len(self.hostile(s, 7)))

    def pos(self, i):
        p = self._pos.get(i)
        if p is None: p = self._pos[i] = position(self.samples[i])
        return p

    def sample_at(self, t, lo=0, hi=None):
        """index of the last sample with turn <= t (within [lo, hi]) or None"""
        j = bisect.bisect_right(self.ts, t) - 1
        if hi is not None: j = min(j, hi)
        return j if j >= lo else None

    def stand(self, i0, i1, t0, t1):
        """stand square of the fight in samples i0..i1 (turns t0..t1)"""
        S = self.samples
        cnt = collections.Counter(); first = {}
        for tm in [t for t in self.melee if t0 - 1 <= t <= t1 + 1] + [t for t in self.ranged if t0 - 1 <= t <= t1 + 1]:
            j = self.sample_at(tm, i0, i1)
            if j is None: continue
            h = tuple(S[j]['h']); cnt[h] += 1; first.setdefault(h, (j, tm))
        out = {'attacks': sum(cnt.values())}
        h0 = tuple(S[i0]['h'])
        moves = sum(1 for k in range(i0 + 1, i1 + 1) if S[k]['h'] != S[k - 1]['h'] and S[k].get('d') == S[k - 1].get('d'))
        out['never_moved'] = moves == 0
        out['moves_total'] = moves
        lab0 = self.pos(i0)
        out['label0'], out['base0'], out['open0'] = lab0
        if not cnt: out['stand'] = None; return out
        top = max(cnt.values()); h = [k for k, v in cnt.items() if v == top][-1]
        j, tm = first[h]
        # the sample index where the hero first stood on h in the window (position as seen there)
        jj = next(k for k in range(i0, i1 + 1) if tuple(S[k]['h']) == h)
        lab, base, op = self.pos(jj)
        mv = sum(1 for k in range(i0 + 1, jj + 1) if S[k]['h'] != S[k - 1]['h'])
        dist = cl.cheb(h0, h)
        mon = [m for m in S[i0]['mon'] if max(abs(m[3]), abs(m[4])) <= 2 and (m[0].isalpha() or m[0] in '@&') and not ('u' in m[2] or 'r' in m[2])]
        cx = sum(m[3] for m in mon); cy = sum(m[4] for m in mon)
        sx, sy = h[0] - h0[0], h[1] - h0[1]
        dot = sx * cx + sy * cy
        out.update(stand=lab, base=base, open=op, dist=dist, moves_to=mv, turns_to=S[jj]['t'] - t0, share=top / sum(cnt.values()),
                   dir=('stayed' if dist == 0 else 'toward' if dot > 0 else 'away' if dot < 0 else 'sideways'),
                   n_squares=len(cnt), h=list(h), jj=jj)
        return out


def piece_records(recs, letters, meta):
    P = Piece(recs, letters)
    S = P.samples
    died = P.tot['hero_died']
    # crowd windows
    crowds = []; cur = None
    for i, s in enumerate(S):
        t, d, n2 = s['t'], s.get('d'), P.S[i][1]
        if cur is not None and (d != cur['d'] or t - cur['last'] > JOIN):
            crowds.append(cur); cur = None
        if n2 >= MIN_CROWD:
            if cur is None: cur = {'i0': i, 'start': t, 'd': d, 'last': t, 'i1': i}
            cur['last'] = t; cur['i1'] = i
    if cur is not None: crowds.append(cur)
    windows = [(c['start'] - 8, c['last'] + 8) for c in crowds]
    out_c = []
    for c in crowds:
        t0, i0 = c['start'], c['i0']
        full_len = c['last'] - t0
        i1 = max(i for i in range(i0, c['i1'] + 1) if S[i]['t'] <= t0 + CAP)
        t1 = S[i1]['t']
        s0 = S[i0]
        hp0, mhp0 = s0.get('hp'), s0.get('mhp')
        if hp0 is None or not mhp0: continue
        hps = [S[i].get('hp') for i in range(i0, i1 + 1) if S[i].get('hp') is not None]
        hps += [m['hp'] for t, (k, g), m in P.ev if t0 <= t <= t1 + 1 and m.get('hp') is not None and m.get('mhp') == mhp0 and m.get('d') == c['d']]
        eps_in = [e for e in P.eps if e['start_t'] - LEAD <= t1 and e['end_t'] + TAIL >= t0]
        grp, species = group_of_episodes(eps_in)
        st = P.stand(i0, i1, t0, t1)
        # positions through the window (labels and squares)
        labs = [(S[i]['t'] - t0, tuple(S[i]['h']), P.pos(i)[0], P.pos(i)[2], P.S[i][0], P.S[i][1]) for i in range(i0, i1 + 1)]
        h0 = labs[0][1]
        visited = sorted({l[2] for l in labs if l[1] != h0})
        # decisions (deduped by turn)
        dec = {}
        for e in eps_in:
            for t, hp, mhp, act in e['decisions']:
                if t0 <= t <= t1 + 1 and t not in dec: dec[t] = (hp, mhp, act)
        decisions = []
        for t, (hp, mhp, act) in sorted(dec.items()):
            j = P.sample_at(t, i0, i1)
            decisions.append((t - t0, hp, mhp, act, P.pos(j)[0] if j is not None else None, P.pos(j)[2] if j is not None else None))
        acts = [(a[0] - t0, a[1]) for a in P.tot['actions'] if t0 - 1 <= a[0] <= t1 + 1]
        mm = [(t - t0, k, m['x']) for t, (k, g), m in P.ev if t0 - 1 <= t <= t1 + 3]
        kills_h = sum(1 for _, k, _ in mm if k == 'hero_kill'); kills_o = sum(1 for _, k, _ in mm if k == 'other_kill')
        flags = sorted({n for _, k, x in mm for n, rx in MSG if rx.search(x)})
        mel = [tt for tt, k, x in mm if k in ('hero_hit', 'hero_miss', 'hero_kill')]
        rng = [a for a, k in acts if k in ('throw', 'fire', 'zap', 'cast')]
        fm = min(mel) if mel else None; fr = min(rng) if rng else None
        first_attack = None if fm is None and fr is None else ('ranged' if fm is None or (fr is not None and fr <= fm) else 'melee')
        stairs = None; fell = False
        for l in P.levels:
            if not (t0 - 1 <= l['t'] <= t1 + 3): continue
            fell_ = any(m['t'] in (l['t'] - 1, l['t']) and cl.classify(m['x'])[0] == 'nonstair' for m in P.msgs)
            fd, td = l['from'][1], l['to'][1]
            if not fell_ and fd is not None and td is not None and abs(fd - td) == 1: stairs = 'up' if td < fd else 'down'
            else: fell = True
        j = bisect.bisect_right(P.ts, t1)
        after = P.S[j][2] if j < len(S) and S[j].get('d') == c['d'] and S[j]['t'] - t1 <= 20 else None
        died50 = died is not None and t0 <= died <= t1 + 50
        if died50: outcome = 'died'
        elif stairs or fell: outcome = 'left level'
        elif (after is None or after == 0) and kills_h + kills_o >= 1: outcome = 'cleared'
        else: outcome = 'dispersed'
        pet2 = any(('u' in m[2] or 'r' in m[2]) and max(abs(m[3]), abs(m[4])) <= 2 and m[0].isalpha() for m in s0['mon'])
        pet7 = any(('u' in m[2] or 'r' in m[2]) and m[0].isalpha() for m in s0['mon'])
        out_c.append({'cave': P.seg[i0] in P.cave_seg, 't0': t0, 't1': t1, 'd': c['d'], 'stage': stage_of(c['d']), 'xl': s0.get('xl'), 'n0': P.S[i0][1],
                      'npeak': max(P.S[i][1] for i in range(i0, i1 + 1)), 'nsamples': i1 - i0 + 1,
                      'hp0': hp0 / mhp0, 'hpmin': min(hps + [hp0]) / mhp0, 'hp0abs': hp0, 'mhp': mhp0,
                      'group': grp, 'species': species, 'labs': labs, 'visited': visited, 'stand': st, 'decisions': decisions,
                      'full_len': full_len, 'acts': acts, 'kills_h': kills_h, 'kills_o': kills_o, 'flags': flags, 'first_attack': first_attack,
                      'stairs': stairs, 'fell': fell, 'after': after, 'died50': died50, 'outcome': outcome, 'pet2': pet2, 'pet7': pet7})
    # single-monster fights: episodes with 4+ adjacent samples that overlap no crowd window
    fights = []
    for e in P.eps:
        if e['adj_samples'] < 4 or e['hp0'] is None or not e['mhp']: continue
        if any(a <= e['end_t'] and e['start_t'] <= b for a, b in windows): continue
        i0 = bisect.bisect_left(P.ts, e['start_t']); i1 = bisect.bisect_right(P.ts, e['end_t']) - 1
        if i1 < i0: continue
        if S[i0].get('d') != S[i1].get('d'): i1 = max(i for i in range(i0, i1 + 1) if S[i].get('d') == S[i0].get('d'))
        grp = group_of(e['sp']) or 'other'
        st = P.stand(i0, i1, e['start_t'], e['end_t'])
        fights.append({'cave': P.seg[i0] in P.cave_seg, 'sp': e['sp'], 'group': grp, 'stage': stage_of(e['d']), 'd': e['d'], 'xl': e['xl'], 'hp0': e['hp0'] / e['mhp'],
                       'hpmin': (e['hpmin'] if e['hpmin'] is not None else e['hp0']) / e['mhp'], 'mhp': e['mhp'],
                       'stand': st, 'kill': e['kill'], 'end': e['end'], 'nadj': e['adj_samples'],
                       'died50': died is not None and e['start_t'] <= died <= e['end_t'] + 50,
                       'decisions': [(t - e['start_t'], hp, mhp, act) for t, hp, mhp, act in e['decisions']]})
    # Elbereth engravings
    elb = []
    for a in P.tot['actions']:
        if a[1] != 'elbereth': continue
        t = a[0]
        i = P.sample_at(t)
        if i is None or S[i].get('hp') is None or not S[i].get('mhp') or t - S[i]['t'] > 2: continue
        s = S[i]
        n1, n2, n7 = P.S[i]
        let = ''.join(sorted(m[0] for m in P.hostile(s, 1)))
        age_eps = [e['start_t'] for e in P.eps if e['start_t'] <= t <= e['end_t'] + TAIL]
        j5 = bisect.bisect_left(P.ts, t + 5)
        a5 = P.S[j5][0] if j5 < len(S) and S[j5].get('d') == s.get('d') and S[j5]['t'] - t <= 10 else None
        stay = [tuple(S[k]['h']) for k in range(i + 1, len(S)) if S[k]['t'] <= t + 5 and S[k].get('d') == s.get('d')]
        j20 = bisect.bisect_left(P.ts, t + 20)
        hp20 = S[j20]['hp'] / S[j20]['mhp'] if j20 < len(S) and S[j20].get('d') == s.get('d') and S[j20]['t'] - t <= 30 and S[j20].get('hp') is not None and S[j20].get('mhp') else None
        elb.append({'t': t, 'hp': s['hp'], 'mhp': s['mhp'], 'frac': s['hp'] / s['mhp'], 'd': s.get('d'), 'stage': stage_of(s.get('d')),
                    'n1': n1, 'n2': n2, 'letters': let, 'age': (t - min(age_eps)) if age_eps else None,
                    'adj5': a5, 'stay5': bool(stay) and all(h == tuple(s['h']) for h in stay) if stay else None,
                    'attacks10': sum(1 for tm in P.melee if t < tm <= t + 10), 'kills20': sum(1 for tt, (k, g), m in P.ev if k == 'hero_kill' and t < tt <= t + 20),
                    'again30': any(b[1] == 'elbereth' and t < b[0] <= t + 30 for b in P.tot['actions']),
                    'died50': died is not None and t <= died <= t + 50, 'hp20': hp20,
                    'cave': P.seg[i] in P.cave_seg, 'crowd': n2 >= MIN_CROWD, 'label': P.pos(i)[0], 'open8': P.pos(i)[2],
                    'in_crowd_window': any(a_ <= t <= b_ for a_, b_ in windows)})
    # unseen targets
    un = collections.Counter()
    for t, (k, g), m in P.ev:
        if k in ('hero_hit', 'hero_miss', 'hero_kill'):
            un['melee'] += 1
            if g['m'].strip().lower() == 'it': un['melee_it'] += 1
    miss_it = [t for t, (k, g), m in P.ev if k == 'missile' and g['m'].strip().lower() == 'it']
    for a in P.tot['actions']:
        if a[1] not in ('throw', 'fire'): continue
        t = a[0]
        un['ranged'] += 1
        i = P.sample_at(t)
        near = i is not None and t - S[i]['t'] <= 2
        blind = near and 'Blind' in (S[i]['nb'][25][0] if len(S[i]['nb']) > 25 else '')
        letters = near and any((m[0].isalpha() or m[0] in '@&') and not ('u' in m[2] or 'r' in m[2]) and m[0] != 'F' for m in S[i]['mon'])
        itres = any(t <= x <= t + 1 for x in miss_it)
        corridor = near and P.pos(i)[1] == 'corridor'
        unseen = bool(blind) or bool(itres) or (near and not letters)
        if blind: un['ranged_blind'] += 1
        if itres: un['ranged_it'] += 1
        if near and not letters: un['ranged_noletter'] += 1
        if unseen:
            un['ranged_unseen'] += 1
            if corridor: un['ranged_unseen_corridor'] += 1
        if corridor: un['ranged_corridor'] += 1
    # single and pair decisions (for fight-or-flee against crowds)
    singles = {}
    samples_by_t = {}
    for i, s in enumerate(S): samples_by_t.setdefault(s['t'], i)
    for e in P.eps:
        for t, hp, mhp, act in e['decisions']:
            if t in singles or hp is None or not mhp: continue
            i = samples_by_t.get(t)
            if i is None: continue
            n7 = P.S[i][2]
            singles[t] = (S[i].get('d'), hp, mhp, act, n7, P.S[i][1], S[i].get('xl'))
    sing = [[t] + list(v) for t, v in singles.items()]
    turns = collections.Counter(); prev = None
    for r in P.msgs:
        if prev is not None:
            dt = r['t'] - prev['t']
            if 0 < dt <= 200: turns[stage_of(prev.get('d')) or 'other'] += dt
        prev = r
    for L in (out_c, fights, elb):
        for r in L: r.update(piece=meta['id'], strong=meta['group'] in ('ascended', 'near'), cohort=meta['group'], account=meta['account'], role=meta.get('role'))
    return {'id': meta['id'], 'strong': meta['group'] in ('ascended', 'near'), 'account': meta['account'], 'crowds': out_c, 'fights': fights,
            'elbereth': elb, 'unseen': dict(un), 'turns': dict(turns), 'decisions': sing}


def _one(a):
    path, letters, meta = a
    try:
        return piece_records(cl.load(path), letters, meta)
    except Exception as e:
        import traceback
        return {'err': traceback.format_exc()[-600:], 'id': meta['id']}


def scan(scandir, outp):
    letters = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_letters.json')))
    H = os.path.expanduser('~/nao')
    m = json.load(open(H + '/events/rawN/MANIFEST.json'))
    om = json.load(open(os.path.expanduser('~/scratch-ordinary/ord/MANIFEST.json')))
    jobs = []
    for e in m + om:
        if e['layout_class'] != 'tty': continue
        pid = e['id'].removesuffix('.bz2')
        p = os.path.join(scandir, pid + '.jsonl')
        if os.path.exists(p):
            jobs.append((p, letters, {'id': pid, 'group': e['group'], 'account': e['game'][0], 'role': e.get('role')}))
    if os.environ.get('LIMIT'): jobs = jobs[:int(os.environ['LIMIT'])]
    with mp.Pool(int(os.environ.get('JOBS', '24'))) as pool:
        res = pool.map(_one, jobs, chunksize=2)
    errs = [r for r in res if 'err' in r]
    json.dump({'pieces': [r for r in res if 'err' not in r], 'errors': errs}, open(outp, 'w'), separators=(',', ':'))
    print(len(res), 'pieces', len(errs), 'errors', sum(len(r['crowds']) for r in res if 'err' not in r), 'crowds',
          sum(len(r['fights']) for r in res if 'err' not in r), 'fights', sum(len(r['elbereth']) for r in res if 'err' not in r), 'elbereth')
    for e in errs[:3]: print(e)


if __name__ == '__main__':
    if sys.argv[1] == 'scan': scan(sys.argv[2], sys.argv[3])
    else:
        import crowds_analysis
        crowds_analysis.main(sys.argv[2], sys.argv[3], sys.argv[4])
