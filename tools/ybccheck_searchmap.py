#!/usr/bin/env python3
"""Where strong and ordinary players search: map context of search spots, and a pooled screen-position map.
usage: ybccheck_searchmap.py SCAN.jsonl OUT.json OUT.md       (SCAN.jsonl = cat of ybccheck_searchmap_scan.py output)
Cohorts, de-duplication and spot definition are those of ybccheck_search.py (546 strong games, 298 ordinary).  A spot is one square and one
stay on a level with at least one counted search ("Count: N", then a message from the same square); plain 's' presses print nothing and are
invisible.  The map is the screen at the first Count prompt of the spot (tty layouts only; curses pieces are skipped and counted).

Neighbour classes (the 8 squares around the hero, read from the screen): floor '.', corridor '#', wall (- | and box-drawing), door (brown
+ | -), blank ' ', other glyph (object, monster, stairs, ...).  The hero's own square is not visible; its kind is inferred from the neighbours.
Primary context, first match:
  dead end        corridor-like square (no wall or floor neighbour) with exactly one known passable neighbour
  bend / fork     corridor-like, two passable neighbours not on opposite sides, or three or more
  corridor        corridor-like, two passable neighbours on opposite sides (straight run)
  doorway         wall neighbour and a corridor neighbour (a gap in a wall with a corridor outside)
  room wall       wall neighbour, no corridor neighbour (against a wall or door from inside)
  room interior   no wall neighbour, at least one floor neighbour
  enclosed        nothing passable known around (cannot tell)
Flags (not exclusive): near stairs ('<' or '>' within 2 squares; the hero's own square is invisible), blank region (the largest rectangle of
blank screen cells that contains a cell within 2 squares of the hero has at least BLANK_MIN cells), pocket (the hero's connected walkable
area on screen is 8 squares or fewer: closet-like)."""
import json, sys, re, zlib, base64, collections, statistics, random, math

BLANK_MIN = 150
BOX = set('\u2500\u2502\u250c\u2510\u2514\u2518\u251c\u2524\u252c\u2534\u253c\u2502')
BROWN = {'4'}          # normal-intensity brown: doors (open doors '|' '-', closed '+')
CTX = ['dead end', 'bend / fork', 'corridor', 'doorway', 'room wall', 'room interior', 'enclosed']
OPP = {(-1, -1): (1, 1), (-1, 0): (1, 0), (-1, 1): (1, -1), (0, -1): (0, 1)}
ND = [(dx, dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dx, dy) != (0, 0)]
W, H = 80, 21


def decode(s):
    ch, co = json.loads(zlib.decompress(base64.b64decode(s)))
    return ch, co


def kind(ch, co, x, y):
    if not (0 <= x < W and 0 <= y < H):
        return 'out'
    c = ch[y][x]
    f = co[y][x]
    if c == ' ':
        return 'blank'
    if c == '.':
        return 'floor'
    if c == '#':
        return 'corr'
    if c in BOX:
        return 'wall'
    if c in '|-':
        return 'door' if f in BROWN else 'wall'
    if c == '+':
        return 'door' if f in BROWN else 'other'
    return 'other'


def biggest_blank_rect(ch, x0, y0):
    """largest all-blank rectangle (cells) containing any blank cell within 2 of (x0,y0)"""
    blank = [[ch[y][x] == ' ' for x in range(W)] for y in range(H)]
    # left/right extents of the blank run through each cell
    L = [[0] * W for _ in range(H)]
    R = [[0] * W for _ in range(H)]
    for y in range(H):
        run = 0
        for x in range(W):
            run = run + 1 if blank[y][x] else 0
            L[y][x] = x - run + 1 if blank[y][x] else -1
        run = 0
        for x in range(W - 1, -1, -1):
            run = run + 1 if blank[y][x] else 0
            R[y][x] = x + run - 1 if blank[y][x] else -1
    best = 0
    for cy in range(max(0, y0 - 2), min(H, y0 + 3)):
        for cx in range(max(0, x0 - 2), min(W, x0 + 3)):
            if not blank[cy][cx]:
                continue
            for top in range(cy, -1, -1):
                if not blank[top][cx]:
                    break
                for bot in range(cy, H):
                    if not blank[bot][cx]:
                        break
                    lo = max(L[r][cx] for r in range(top, bot + 1))
                    hi = min(R[r][cx] for r in range(top, bot + 1))
                    area = (hi - lo + 1) * (bot - top + 1)
                    if area > best:
                        best = area
    return best


def classify(snap, hero):
    ch, co = decode(snap)
    x, y = hero[0], hero[1] - 1
    ks = {d: kind(ch, co, x + d[0], y + d[1]) for d in ND}
    cnt = collections.Counter(ks.values())
    walls, floors, corrs, doors = cnt['wall'], cnt['floor'], cnt['corr'], cnt['door']
    passable = [d for d, k in ks.items() if k in ('floor', 'corr', 'door', 'other')]
    if walls + doors == 0 and floors == 0:
        if len(passable) == 0:
            c = 'enclosed'
        elif len(passable) == 1:
            c = 'dead end'
        elif len(passable) == 2 and OPP.get(passable[0]) == passable[1] or (len(passable) == 2 and OPP.get(passable[1]) == passable[0]):
            c = 'corridor'
        else:
            c = 'bend / fork'
    elif walls + doors >= 1 and corrs >= 1:
        c = 'doorway'
    elif walls + doors >= 1:
        c = 'room wall'
    elif floors >= 1:
        c = 'room interior'
    else:
        c = 'enclosed'
    # flags
    stairs = False
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            xx, yy = x + dx, y + dy
            if (dx or dy) and 0 <= xx < W and 0 <= yy < H and ch[yy][xx] in '<>':
                stairs = True
    big = biggest_blank_rect(ch, x, y)
    # connected walkable area on screen (8-connected over floor, corridor, door, other glyphs; blank and walls block)
    seen = {(x, y)}
    todo = [(x, y)]
    while todo and len(seen) <= 9:
        px, py = todo.pop()
        for dx, dy in ND:
            q = (px + dx, py + dy)
            if q not in seen and kind(ch, co, q[0], q[1]) in ('floor', 'corr', 'door', 'other'):
                seen.add(q); todo.append(q)
    return dict(ctx=c, stairs=stairs, big=big, pocket=len(seen) <= 8, nwall=walls + doors, nfloor=floors, ncorr=corrs, npass=len(passable))


def pct(a, b):
    return round(100 * a / b, 1) if b else None


def dist(v):
    v = sorted(v)
    if not v:
        return None
    q = statistics.quantiles(v, n=4, method='inclusive') if len(v) > 1 else [v[0]] * 3
    return dict(n=len(v), q1=q[0], median=statistics.median(v), q3=q[2])


def main():
    inp, outj, outm = sys.argv[1:4]
    spots = []
    cov = collections.Counter()
    for l in open(inp):
        j = json.loads(l)
        coh = 'ordinary' if j['kind'] == 'ordinary' else 'strong'
        cov[(coh, 'games')] += 1
        for s in j['spots']:
            band = '1-2' if s['d'] <= 2 else '3+'
            row = dict(coh=coh, band=band, acct=j['name'], d=s['d'], hero=s['hero'], eff=s['effort_hi'], eff_lo=s['effort'], found=s['found'], full=s['hp_full'],
                       snap=bool(s['snap']))
            cov[(coh, band, 'spots')] += 1
            if s['snap']:
                cov[(coh, band, 'mapped')] += 1
                row.update(classify(s['snap'], s['hero']))
            spots.append(row)
    out = dict(blank_min=BLANK_MIN, coverage={'%s|%s|%s' % k if len(k) == 3 else '%s|%s' % k: v for k, v in cov.items()})
    md = []

    def sel(coh, band, mapped=True):
        return [s for s in spots if s['coh'] == coh and s['band'] == band and (s['snap'] or not mapped)]

    def stats(rows):
        n = len(rows)
        f = [r for r in rows if r['found']]
        e = [r['eff'] for r in rows]
        return dict(spots=n, found=len(f), found_pct=pct(len(f), n),
                    found15=len([r for r in f if r['eff'] <= 15]), found15_pct=pct(len([r for r in f if r['eff'] <= 15]), n),
                    found30=len([r for r in f if r['eff'] <= 30]), found30_pct=pct(len([r for r in f if r['eff'] <= 30]), n),
                    effort=dist(e), effort_unfound=dist([r['eff'] for r in rows if not r['found']]), effort_found=dist([r['eff'] for r in f]),
                    accounts=len({r['acct'] for r in rows}))

    # coverage and bias check
    md.append('# Where players search: map context of counted-search spots (YBC check, search map)\n')
    md.append('Method: tools/ybccheck_searchmap_scan.py (pyte replay of the ttyrecs, map at the first "Count: N" prompt of each spot), tools/ybccheck_searchmap.py (this file). '
              'Cohorts and spot definition as in data/ybccheck-search.md: 546 strong games (ascended + near) and 298 ordinary games. '
              'Only counted searches ("Count: N" then a message from the same square) are seen; plain `s` presses print nothing, so these are the counted-search spots, not all searching. '
              'Curses-layout recordings are not replayed (the map is offset and framed), so the spots below are the tty-layout ones.\n')
    md.append('## Coverage\n')
    md.append('| cohort | band | spots | mapped (tty) | share mapped |\n|---|---|---|---|---|')
    for coh in ('strong', 'ordinary'):
        for band in ('3+', '1-2'):
            n = cov[(coh, band, 'spots')]; m = cov[(coh, band, 'mapped')]
            md.append('| %s | Dlvl %s | %d | %d | %s%% |' % (coh, band, n, m, pct(m, n)))
    md.append('')
    bias = {}
    md.append('Bias check: do the mapped spots look like the unmapped (curses) ones? Found-rate and median counted turns (high estimate), Dlvl 3+.\n')
    md.append('| cohort | mapped: spots, found, median effort | unmapped: spots, found, median effort |\n|---|---|---|')
    for coh in ('strong', 'ordinary'):
        a = [r for r in spots if r['coh'] == coh and r['band'] == '3+' and r['snap']]
        b = [r for r in spots if r['coh'] == coh and r['band'] == '3+' and not r['snap']]
        sa, sb = stats(a), stats(b)
        bias[coh] = dict(mapped=sa, unmapped=sb)
        md.append('| %s | %d, %s%%, %s | %d, %s%%, %s |' % (coh, sa['spots'], sa['found_pct'], sa['effort']['median'] if sa['effort'] else '-', sb['spots'], sb['found_pct'], sb['effort']['median'] if sb['effort'] else '-'))
    out['bias'] = bias
    md.append('')

    # context tables
    out['context'] = {}
    boot_rng = random.Random(7)

    def acct_groups(rows):
        g = collections.defaultdict(list)
        for r in rows:
            g[r['acct']].append(r)
        return g

    def boot_diff(rs, ro, f, reps=1000):
        """account-clustered bootstrap CI of f(strong) - f(ordinary)"""
        gs, go = list(acct_groups(rs).values()), list(acct_groups(ro).values())
        d = []
        for _ in range(reps):
            a = [r for g in (boot_rng.choice(gs) for _ in gs) for r in g]
            b = [r for g in (boot_rng.choice(go) for _ in go) for r in g]
            fa, fb = f(a), f(b)
            if fa is not None and fb is not None:
                d.append(fa - fb)
        d.sort()
        return (round(d[int(0.025 * len(d))], 1), round(d[int(0.975 * len(d))], 1)) if len(d) > 100 else None

    for band, title in (('3+', 'Dlvl 3 and deeper (main panels)'), ('1-2', 'Dlvl 1-2 (nothing on the way between the stairs is hidden)')):
        md.append('## %s\n' % title)
        S, O = sel('strong', band), sel('ordinary', band)
        out['context'][band] = dict(strong=dict(overall=stats(S)), ordinary=dict(overall=stats(O)))
        md.append('Share of mapped search spots in each context, with the success rate per context (found = a hidden door or passage was reported from that square by the end of the stay; within 15 / 30 = found and at most that many counted turns spent there, as a share of all spots in the row). '
                  'The 95% interval on the strong minus ordinary difference in share is an account-clustered bootstrap (1,000 resamples).\n')
        md.append('| context | strong spots | strong share | ordinary spots | ordinary share | share diff (95% CI), points | strong found | ordinary found | strong found in 15 / 30 | ordinary found in 15 / 30 | strong effort median (q1-q3) | ordinary effort median (q1-q3) |')
        md.append('|---|---|---|---|---|---|---|---|---|---|---|---|')
        for c in CTX + ['ALL']:
            a = S if c == 'ALL' else [r for r in S if r['ctx'] == c]
            b = O if c == 'ALL' else [r for r in O if r['ctx'] == c]
            sa, sb = stats(a), stats(b)
            sh = lambda rows, tot: (100 * len(rows) / len(tot)) if tot else None
            ci = None if c == 'ALL' else boot_diff(S, O, lambda rows, c=c: (100 * sum(1 for r in rows if r['ctx'] == c) / len(rows)) if rows else None)
            out['context'][band]['strong'][c] = sa; out['context'][band]['ordinary'][c] = sb
            out['context'][band].setdefault('share_diff_ci', {})[c] = ci
            ea = sa['effort']; eb = sb['effort']
            md.append('| %s | %d | %s%% | %d | %s%% | %s | %s%% | %s%% | %s%% / %s%% | %s%% / %s%% | %s (%s-%s) | %s (%s-%s) |' % (
                c, sa['spots'], pct(sa['spots'], len(S)), sb['spots'], pct(sb['spots'], len(O)),
                ('%+.1f (%s to %s)' % (sh(a, S) - sh(b, O), ci[0], ci[1])) if ci else '-',
                sa['found_pct'], sb['found_pct'], sa['found15_pct'], sa['found30_pct'], sb['found15_pct'], sb['found30_pct'],
                ea['median'] if ea else '-', ea['q1'] if ea else '-', ea['q3'] if ea else '-', eb['median'] if eb else '-', eb['q1'] if eb else '-', eb['q3'] if eb else '-'))
        md.append('')
        # flags
        md.append('Flags (not exclusive):\n')
        md.append('| flag | strong spots | strong share | strong found | ordinary spots | ordinary share | ordinary found | share diff (95% CI), points | strong effort median | ordinary effort median |')
        md.append('|---|---|---|---|---|---|---|---|---|---|')
        out['context'][band]['flags'] = {}
        for name, f in (('next to stairs (within 2)', lambda r: r['stairs']), ('facing a large blank region (>= %d cells)' % BLANK_MIN, lambda r: r['big'] >= BLANK_MIN),
                        ('facing a very large blank region (>= 300 cells)', lambda r: r['big'] >= 300), ('closet-like pocket (walkable area <= 8 squares)', lambda r: r['pocket']),
                        ('dead end AND large blank region', lambda r: r['ctx'] == 'dead end' and r['big'] >= BLANK_MIN),
                        ('no blank region (< 60 cells) and not a dead end', lambda r: r['big'] < 60 and r['ctx'] != 'dead end')):
            a = [r for r in S if f(r)]; b = [r for r in O if f(r)]
            sa, sb = stats(a), stats(b)
            ci = boot_diff(S, O, lambda rows: (100 * sum(1 for r in rows if f(r)) / len(rows)) if rows else None)
            out['context'][band]['flags'][name] = dict(strong=sa, ordinary=sb, share_diff_ci=ci)
            md.append('| %s | %d | %s%% | %s%% | %d | %s%% | %s%% | %+.1f (%s to %s) | %s | %s |' % (
                name, sa['spots'], pct(sa['spots'], len(S)), sa['found_pct'], sb['spots'], pct(sb['spots'], len(O)), sb['found_pct'],
                100 * len(a) / len(S) - 100 * len(b) / len(O), ci[0] if ci else '-', ci[1] if ci else '-',
                sa['effort']['median'] if sa['effort'] else '-', sb['effort']['median'] if sb['effort'] else '-'))
        md.append('')
        # success and persistence by context group, with account-clustered CIs on the strong minus ordinary difference
        md.append('Success and persistence by context group (difference = strong minus ordinary, 95% account-clustered bootstrap CI; effort-weighted share = share of all counted search turns, high estimate):\n')
        md.append('| group | strong found | ordinary found | found diff, points (CI) | strong found in 15 | ordinary found in 15 | found-in-15 diff (CI) | effort-weighted share strong / ordinary | median turns when not found, strong / ordinary |')
        md.append('|---|---|---|---|---|---|---|---|---|')
        out['context'][band]['groups'] = {}
        GR = (('corridor spots (dead end, bend / fork, straight)', ('dead end', 'bend / fork', 'corridor')), ('dead end', ('dead end',)), ('bend / fork', ('bend / fork',)),
              ('doorway', ('doorway',)), ('room wall', ('room wall',)), ('room interior', ('room interior',)), ('room spots (doorway, wall, interior)', ('doorway', 'room wall', 'room interior')))
        totS = sum(r['eff'] for r in S) or 1; totO = sum(r['eff'] for r in O) or 1
        for name, cs in GR:
            a = [r for r in S if r['ctx'] in cs]; b = [r for r in O if r['ctx'] in cs]
            sa, sb = stats(a), stats(b)
            fd = lambda rows: (100 * sum(1 for r in rows if r['found']) / len(rows)) if rows else None
            fd15 = lambda rows: (100 * sum(1 for r in rows if r['found'] and r['eff'] <= 15) / len(rows)) if rows else None
            c1 = boot_diff([r for r in S if r['ctx'] in cs], [r for r in O if r['ctx'] in cs], fd)
            c2 = boot_diff([r for r in S if r['ctx'] in cs], [r for r in O if r['ctx'] in cs], fd15)
            ea, eb = sa['effort_unfound'], sb['effort_unfound']
            out['context'][band]['groups'][name] = dict(strong=sa, ordinary=sb, found_diff_ci=c1, found15_diff_ci=c2,
                                                        eff_share=[pct(sum(r['eff'] for r in a), totS), pct(sum(r['eff'] for r in b), totO)])
            md.append('| %s | %s%% (%d) | %s%% (%d) | %+.1f (%s to %s) | %s%% | %s%% | %+.1f (%s to %s) | %s%% / %s%% | %s / %s |' % (
                name, sa['found_pct'], sa['spots'], sb['found_pct'], sb['spots'], sa['found_pct'] - sb['found_pct'], c1[0] if c1 else '-', c1[1] if c1 else '-',
                sa['found15_pct'], sb['found15_pct'], sa['found15_pct'] - sb['found15_pct'], c2[0] if c2 else '-', c2[1] if c2 else '-',
                pct(sum(r['eff'] for r in a), totS), pct(sum(r['eff'] for r in b), totO), ea['median'] if ea else '-', eb['median'] if eb else '-'))
        md.append('')
        # overall success difference
        ci = boot_diff(S, O, lambda rows: (100 * sum(1 for r in rows if r['found']) / len(rows)) if rows else None)
        ci15 = boot_diff(S, O, lambda rows: (100 * sum(1 for r in rows if r['found'] and r['eff'] <= 15) / len(rows)) if rows else None)
        out['context'][band]['found_diff_ci'] = ci; out['context'][band]['found15_diff_ci'] = ci15
        md.append('Overall found share, strong minus ordinary: %+.1f points (95%% CI %s to %s); found within 15 counted turns: %+.1f (%s to %s).\n' % (
            stats(S)['found_pct'] - stats(O)['found_pct'], ci[0], ci[1], stats(S)['found15_pct'] - stats(O)['found15_pct'], ci15[0], ci15[1]))
        # found vs context: where do finds happen
        md.append('Where the finds were (share of all found spots in the band):\n')
        md.append('| context | strong finds | strong share of finds | ordinary finds | ordinary share of finds |\n|---|---|---|---|---|')
        fs = [r for r in S if r['found']]; fo = [r for r in O if r['found']]
        for c in CTX:
            a = [r for r in fs if r['ctx'] == c]; b = [r for r in fo if r['ctx'] == c]
            md.append('| %s | %d | %s%% | %d | %s%% |' % (c, len(a), pct(len(a), len(fs)), len(b), pct(len(b), len(fo))))
        md.append('')
        # sensitivity of big-blank threshold
        md.append('Large-blank-region threshold, share of spots (strong / ordinary): ' + '; '.join(
            '>= %d: %s%% / %s%%' % (t, pct(sum(1 for r in S if r['big'] >= t), len(S)), pct(sum(1 for r in O if r['big'] >= t), len(O))) for t in (60, 100, 150, 200, 300, 400)) + '.\n')

    # full-HP only (so not resting), Dlvl 3+
    md.append('## Dlvl 3+, spots begun at full HP only (not resting)\n')
    md.append('| context | strong spots | strong share | strong found | ordinary spots | ordinary share | ordinary found |\n|---|---|---|---|---|---|---|')
    S = [r for r in sel('strong', '3+') if r['full']]; O = [r for r in sel('ordinary', '3+') if r['full']]
    out['fullhp'] = {}
    for c in CTX + ['ALL']:
        a = S if c == 'ALL' else [r for r in S if r['ctx'] == c]; b = O if c == 'ALL' else [r for r in O if r['ctx'] == c]
        sa, sb = stats(a), stats(b)
        out['fullhp'][c] = dict(strong=sa, ordinary=sb)
        md.append('| %s | %d | %s%% | %s%% | %d | %s%% | %s%% |' % (c, sa['spots'], pct(sa['spots'], len(S)), sa['found_pct'], sb['spots'], pct(sb['spots'], len(O)), sb['found_pct']))
    md.append('')

    # heatmaps
    BX, BY = 4, 3
    def grid(rows):
        g = [[0] * (W // BX) for _ in range(-(-H // BY))]
        for r in rows:
            x, y = r['hero'][0], r['hero'][1] - 1
            if 0 <= x < W and 0 <= y < H:
                g[y // BY][x // BX] += 1
        return g
    out['heat'] = dict(bin=[BX, BY], cols=W // BX, rows=-(-H // BY))
    md.append('## Screen position (hero column and row at search start)\n')
    md.append('Pooled on the 80x21 map in %dx%d-square bins (%d columns by %d rows); every spot counts once. Maps in data/ybccheck-searchmap.json under "heat". '
              'To compare layouts without the effect of how many spots each cohort has, each map is also summarised by simple spread numbers.\n' % (BX, BY, W // BX, -(-H // BY)))
    md.append('| cohort | band | all spots | mean column | mean row | share in outer 8 columns each side | share in top 3 / bottom 3 rows | share in middle 40 columns (20-59) |\n|---|---|---|---|---|---|---|---|')
    for coh in ('strong', 'ordinary'):
        for band in ('3+', '1-2'):
            for what in ('all', 'found'):
                rows = [r for r in sel(coh, band) if what == 'all' or r['found']]
                out['heat']['%s|%s|%s' % (coh, band, what)] = dict(n=len(rows), grid=grid(rows))
                if rows:
                    xs = [r['hero'][0] for r in rows]; ys = [r['hero'][1] - 1 for r in rows]
                    md.append('| %s | %s | %s %d | %.1f | %.1f | %s%% | %s%% / %s%% | %s%% |' % (
                        coh, band, what, len(rows), statistics.mean(xs), statistics.mean(ys), pct(sum(1 for x in xs if x < 8 or x >= 72), len(xs)),
                        pct(sum(1 for y in ys if y < 3), len(ys)), pct(sum(1 for y in ys if y >= 18), len(ys)), pct(sum(1 for x in xs if 20 <= x < 60), len(xs))))
    md.append('')
    def cosine(g1, g2):
        a = [v for r in g1 for v in r]; b = [v for r in g2 for v in r]
        return sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))
    sim = {}
    for band in ('3+', '1-2'):
        for what in ('all', 'found'):
            sim['%s|%s' % (band, what)] = round(cosine(out['heat']['strong|%s|%s' % (band, what)]['grid'], out['heat']['ordinary|%s|%s' % (band, what)]['grid']), 3)
    # a cohort against a random half of itself, for scale
    rr = random.Random(3)
    for coh in ('strong', 'ordinary'):
        rows = sel(coh, '3+'); rr.shuffle(rows)
        sim['%s split halves|3+|all' % coh] = round(cosine(grid(rows[:len(rows) // 2]), grid(rows[len(rows) // 2:])), 3)
    out['heat']['cosine_similarity'] = sim
    md.append('Cosine similarity of the strong and ordinary position maps (1.0 = same shape): ' + '; '.join('%s %s' % (k, v) for k, v in sim.items()) + '. A cohort against a random half of itself is the yardstick for sampling noise.\n')
    G = out['context']['3+']['groups']; C3 = out['context']['3+']
    md.append('## Verdict\n')
    md.append('**NO CLEAR DIFFERENCE IN WHERE; a weak hint in outcome and time at corridor bends.** On Dlvl 3+, the context mix of strong and ordinary search spots is the same within noise: dead ends %s%% vs %s%%, bends and forks %s%% vs %s%%, room wall %s%% vs %s%%, room interior %s%% vs %s%%, next to stairs %s%% vs %s%% (every share difference has a bootstrap CI that includes 0). '
              'The position maps are as alike as two halves of one cohort (cosine %s between cohorts, %s and %s between random halves). Both cohorts find a hidden door or passage in %s%% / %s%% of spots overall, and in about four of five dead-end spots (%s%% / %s%%). '
              'Dlvl 1-2 spots are distributed alike and almost never succeed (%s%% / %s%%). '
              'What differs, weakly, is outcome and time at corridor bends, not placement: at bends and forks strong players found something in %s%% of spots against %s%% (CI of the difference %s to %s points, found within 15 turns CI %s to %s), and corridor spots took %s%% of strong counted turns against %s%% of ordinary ones, '
              'while strong players put more of their turns into room spots (%s%% vs %s%%). This rests on one cohort of tty-layout spots (%s%% of strong and %s%% of ordinary Dlvl 3+ spots could be mapped) and wide intervals; it does not support a claim that strong players pick better places.\n' % (
        C3['strong']['dead end']['spots'] * 100 // C3['strong']['ALL']['spots'], C3['ordinary']['dead end']['spots'] * 100 // C3['ordinary']['ALL']['spots'],
        C3['strong']['bend / fork']['spots'] * 100 // C3['strong']['ALL']['spots'], C3['ordinary']['bend / fork']['spots'] * 100 // C3['ordinary']['ALL']['spots'],
        C3['strong']['room wall']['spots'] * 100 // C3['strong']['ALL']['spots'], C3['ordinary']['room wall']['spots'] * 100 // C3['ordinary']['ALL']['spots'],
        C3['strong']['room interior']['spots'] * 100 // C3['strong']['ALL']['spots'], C3['ordinary']['room interior']['spots'] * 100 // C3['ordinary']['ALL']['spots'],
        pct(C3['flags']['next to stairs (within 2)']['strong']['spots'], C3['strong']['ALL']['spots']), pct(C3['flags']['next to stairs (within 2)']['ordinary']['spots'], C3['ordinary']['ALL']['spots']),
        sim['3+|all'], sim['strong split halves|3+|all'], sim['ordinary split halves|3+|all'],
        C3['strong']['ALL']['found_pct'], C3['ordinary']['ALL']['found_pct'], C3['strong']['dead end']['found_pct'], C3['ordinary']['dead end']['found_pct'],
        out['context']['1-2']['strong']['ALL']['found_pct'], out['context']['1-2']['ordinary']['ALL']['found_pct'],
        G['bend / fork']['strong']['found_pct'], G['bend / fork']['ordinary']['found_pct'], G['bend / fork']['found_diff_ci'][0], G['bend / fork']['found_diff_ci'][1],
        G['bend / fork']['found15_diff_ci'][0], G['bend / fork']['found15_diff_ci'][1],
        G['corridor spots (dead end, bend / fork, straight)']['eff_share'][0], G['corridor spots (dead end, bend / fork, straight)']['eff_share'][1],
        G['room spots (doorway, wall, interior)']['eff_share'][0], G['room spots (doorway, wall, interior)']['eff_share'][1],
        pct(cov[('strong', '3+', 'mapped')], cov[('strong', '3+', 'spots')]), pct(cov[('ordinary', '3+', 'mapped')], cov[('ordinary', '3+', 'spots')])))
    json.dump(out, open(outj, 'w'), indent=1)
    open(outm, 'w').write('\n'.join(md) + '\n')


if __name__ == '__main__':
    main()
