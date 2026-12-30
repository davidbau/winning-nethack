#!/usr/bin/env python3
"""Backing into tighter squares during a fight (follow-up to crowds_scan.py).

    python3 crowds_retreat.py scan SCANDIR OUT.json      (quadro; SCANDIR = crowds_rescan.py output with the 9x9 ring on fight screens)
    python3 crowds_retreat.py analyze OUT.json CROWDS_RAW.json data/crowds-summary.json data/crowds-summary.md

Decision = a screen where the game waits for a key with 2 or more engaged hostile letters within 2 squares of the hero and at least 1 adjacent,
the hero on a room, doorway or stairs square (cave levels left out), and a next screen at most 2 turns later on the same level.  What the hero
did next, in this order: stairs, item (wand, scroll, potion, spell, apply), Elbereth or prayer (combat_lib's decision action for the screen);
else moved (up to 2 squares) to a square with fewer open neighbours ("tighter"), moved to a square with as many or more ("elsewhere"),
else stayed (melee, wait, search, ranged).  Open neighbours = open squares among the 8 around the square, monsters counting as open
(crowds_scan.py).  Reachable: squares within 3 steps through open squares not occupied by a monster, no diagonal step into or out of a door
glyph, on the 9x9 grid the rescan stores on fight screens; a tighter square is reachable if one has fewer open neighbours than the hero's,
a corridor if one shows '#'.
"""
import bisect, collections, json, multiprocessing as mp, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl
import crowds_scan as cs

RING4 = [(dx, dy) for dy in range(-4, 5) for dx in range(-4, 5) if not (abs(dx) <= 2 and abs(dy) <= 2)]
ESC = {'stairs': 'escape', 'zap': 'escape', 'read': 'escape', 'quaff': 'escape', 'cast': 'escape', 'apply': 'escape', 'elbereth': 'escape', 'pray': 'escape'}
NB8 = [(dx, dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy]


def grid9(s):
    g = cs.grid_of(s)
    nb = s['nb']
    for k, v in zip(RING4, nb[26]): g[k] = tuple(v)
    return g


def open_at(g, p):
    return sum(1 for dx, dy in NB8 if cs.is_open(g.get((p[0] + dx, p[1] + dy), (' ', ''))))


def reach(g, occupied):
    """BFS up to 3 steps from (0,0): {square: steps}"""
    dist = {(0, 0): 0}; fr = [(0, 0)]
    for d in range(1, 4):
        nxt = []
        for p in fr:
            for dx, dy in NB8:
                q = (p[0] + dx, p[1] + dy)
                if q in dist or abs(q[0]) > 3 or abs(q[1]) > 3 or q in occupied: continue
                v = g.get(q)
                if v is None or not cs.is_open(v): continue
                if dx and dy and (cs.is_door(v) or (p != (0, 0) and cs.is_door(g[p])) or (p == (0, 0) and cs.is_door(g[(0, 0)]))): continue
                dist[q] = d; nxt.append(q)
        fr = nxt
    del dist[(0, 0)]
    return dist


def band(f): return 0 if f > 0.75 else 1 if f > 0.5 else 2 if f > 1 / 3 else 3


def piece_decisions(recs, letters, meta):
    P = cs.Piece(recs, letters)
    S = P.samples
    act_by_t = {}
    for e in P.eps:
        for t, hp, mhp, act in e['decisions']: act_by_t.setdefault(t, act)
    died = P.tot['hero_died']
    out = []
    prev_tight = None
    for i, s in enumerate(S[:-1]):
        n1, n2, n7 = P.S[i]
        if n2 < 2 or n1 < 1 or len(s['nb']) < 27 or s.get('hp') is None or not s.get('mhp'): continue
        if P.seg[i] in P.cave_seg: continue
        lab, base, op = P.pos(i)
        if base == 'corridor': continue
        s2 = S[i + 1]
        if s2.get('d') != s.get('d') or s2['t'] - s['t'] > 2 or P.seg[i + 1] != P.seg[i]: continue
        h = tuple(s['h']); h2 = tuple(s2['h'])
        act = act_by_t.get(s['t'])
        g = grid9(s)
        occ = {(m[3], m[4]) for m in s['mon']}
        rc = reach(g, occ)
        reach_tight = any(open_at(g, q) < op for q in rc)
        reach_corr = any(g[q][0] == '#' for q in rc)
        reach_tight1 = any(open_at(g, q) < op for q in rc if rc[q] == 1)
        if act in ESC: kind = 'escape'
        elif h2 != h and cl.cheb(h, h2) <= 2:
            lab2, base2, op2 = P.pos(i + 1)
            kind = 'tighter' if op2 < op else 'elsewhere'
            step = cl.cheb(h, h2); new_base = base2; dop = op2 - op
        elif h2 != h: continue
        else: kind = 'stay'
        j5 = bisect.bisect_left(P.ts, s['t'] + 5)
        n1_after = P.S[j5][0] if j5 < len(S) and S[j5].get('d') == s.get('d') and S[j5]['t'] - s['t'] <= 8 else None
        hps = [x['hp'] / x['mhp'] for x in S[i + 1:i + 40] if x['t'] <= s['t'] + 20 and x.get('d') == s.get('d') and x.get('hp') is not None and x.get('mhp')]
        r = {'account': meta['account'], 'strong': meta['group'] in ('ascended', 'near'), 'piece': meta['id'], 'd': s.get('d'), 'xl': s.get('xl'), 't': s['t'], 'band': band(s['hp'] / s['mhp']),
             'hp': s['hp'] / s['mhp'], 'n2': n2, 'n1': n1, 'place': 'doorway' if base == 'doorway' else 'room', 'open': op, 'kind': kind,
             'reach_tight': reach_tight, 'reach_tight1': reach_tight1, 'reach_corr': reach_corr, 'n1_after': n1_after,
             'hpmin_after': min(hps) if hps else None, 'died50': died is not None and s['t'] <= died <= s['t'] + 50}
        if kind in ('tighter', 'elsewhere'): r.update(step=step, new_place=new_base, dop=dop)
        r['run'] = 0
        if kind == 'tighter':
            r['run'] = (prev_tight[1] + 1) if prev_tight and prev_tight[0] == i - 1 else 1
            prev_tight = (i, r['run'])
        out.append(r)
    return out


def _one(a):
    path, letters, meta = a
    try:
        return piece_decisions(cl.load(path), letters, meta)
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
    if os.environ.get('LIMIT'): jobs = jobs[:int(os.environ['LIMIT'])]
    with mp.Pool(int(os.environ.get('JOBS', '24'))) as pool: res = pool.map(_one, jobs, chunksize=2)
    flat = [r for L in res for r in L]
    errs = [r for r in flat if 'err' in r]
    json.dump([r for r in flat if 'err' not in r], open(outp, 'w'), separators=(',', ':'))
    print(len(flat) - len(errs), 'decisions', len(errs), 'errors'); print(errs[:2])


SIZES = [('2', lambda n: n == 2), ('3', lambda n: n == 3), ('4-5', lambda n: 4 <= n <= 5), ('6+', lambda n: n >= 6)]
BANDS = ['above 0.75', '0.5 to 0.75', '0.33 to 0.5', 'below 0.33']


def analyze(inp, craw, outj, outm):
    import numpy as np
    import crowds_analysis as ca
    R = json.load(open(inp))
    R = [r for r in R if not (r['d'] is not None and r['d'] <= 4 and (r['xl'] or 0) >= 14)]
    S = [r for r in R if r['strong']]; O = [r for r in R if not r['strong']]
    rate, fmt, verdict = ca.rate, ca.fmt, ca.verdict
    sh = lambda f: (lambda r: 1 if f(r) else 0)
    tight = lambda r: r['kind'] == 'tighter'
    js = {}
    sec = ['## Backing into tighter squares during a fight', '', '@@VERDICT@@', '',
           'Decisions: screens with 2 or more engaged hostile letters within 2 squares and 1 or more adjacent, hero on a room, doorway or stairs square (cave levels left out); n = decisions (strong / ordinary), intervals are account resamples. "Tighter" = the hero\'s next screen (at most 2 turns later) shows the hero on a square with fewer open neighbours than before. Definitions, the reach test (3 steps on the 9x9 grid the rescan stores on fight screens) and the action order are in the `tools/crowds_retreat.py` docstring.', '']
    # overall + by band x size
    hdr = ['HP band \\ hostiles within 2']
    rows = []; jt = {}
    for b in range(4):
        row = [BANDS[b]]
        for sn, sf in SIZES:
            f = lambda r, b=b, sf=sf: r['band'] == b and sf(r['n2'])
            a = [r for r in S if f(r)]; c = [r for r in O if f(r)]
            x = rate(a, sh(tight)); y = rate(c, sh(tight)); v = verdict(x, y)
            jt['%s | %s' % (BANDS[b], sn)] = {'strong': x, 'ordinary': y, 'verdict': v}
            row.append('%s / %s%s; n %d / %d' % (None if x['v'] is None else round(100 * x['v'], 1), None if y['v'] is None else round(100 * y['v'], 1), '' if v in ('NOT DIFFERENT', 'too few') else ' (%s)' % v, len(a), len(c)))
        rows.append(row)
    js['retreat_rate_by_band_size'] = jt
    sec += ['### Rate of retreat to a tighter square (% of decisions, strong / ordinary)', '', ca.md_table(hdr + [s_[0] for s_ in SIZES], rows), '']
    # marginals
    rows = []; jm = {}
    for nm, f in [('all decisions', lambda r: True)] + [('HP ' + BANDS[b], lambda r, b=b: r['band'] == b) for b in range(4)] + [('hostiles within 2: ' + sn, lambda r, sf=sf: sf(r['n2'])) for sn, sf in SIZES] + [('hero in a doorway', lambda r: r['place'] == 'doorway'), ('hero in a room', lambda r: r['place'] == 'room')]:
        a = [r for r in S if f(r)]; c = [r for r in O if f(r)]
        cells = [nm, '%d / %d' % (len(a), len(c))]; d = {}
        for lab, g in (('stay', lambda r: r['kind'] == 'stay'), ('tighter', tight), ('elsewhere', lambda r: r['kind'] == 'elsewhere'), ('stairs, item, Elbereth or prayer', lambda r: r['kind'] == 'escape')):
            x = rate(a, sh(g)); y = rate(c, sh(g)); v = verdict(x, y); d[lab] = {'strong': x, 'ordinary': y, 'verdict': v}
            cells.append('%s / %s%s' % (None if x['v'] is None else round(100 * x['v'], 1), None if y['v'] is None else round(100 * y['v'], 1), '' if v in ('NOT DIFFERENT', 'too few') else ' (%s)' % v))
        rows.append(cells); jm[nm] = d
    js['action_shares'] = jm
    sec += ['### What the hero does next (% of decisions, strong / ordinary)', '', ca.md_table(['decisions', 'n s/o', 'stay and fight', 'tighter square', 'elsewhere', 'stairs, item, Elbereth, prayer'], rows), '']
    # geography
    rows = []; jg = {}
    for nm, f in (('a tighter square within 3 steps', lambda r: r['reach_tight']), ('a tighter square 1 step away', lambda r: r['reach_tight1']), ('a corridor square within 3 steps', lambda r: r['reach_corr'])):
        x = rate(S, sh(f)); y = rate(O, sh(f)); v = verdict(x, y); jg[nm] = {'strong': x, 'ordinary': y, 'verdict': v}
        rows.append([nm + ' (share of decisions)', fmt(x), fmt(y), v])
        a = [r for r in S if f(r)]; c = [r for r in O if f(r)]
        x = rate(a, sh(tight)); y = rate(c, sh(tight)); v = verdict(x, y); jg[nm + ': retreat rate among those'] = {'strong': x, 'ordinary': y, 'verdict': v}
        rows.append(['  retreat rate among decisions with one' , fmt(x), fmt(y), v])
        a = [r for r in S if not f(r)]; c = [r for r in O if not f(r)]
        x = rate(a, sh(tight)); y = rate(c, sh(tight)); v = verdict(x, y); jg[nm + ': retreat rate among the rest'] = {'strong': x, 'ordinary': y, 'verdict': v}
        rows.append(['  retreat rate among decisions without one', fmt(x), fmt(y), v])
    js['geography'] = jg
    sec += ['### Is geography the limit? Reachable tighter squares and the retreat rate', '', ca.md_table(['', 'strong %', 'ordinary %', 'verdict'], rows), '']
    # rates among reach_tight by band and size
    rows = []; jr = {}
    for b in range(4):
        row = [BANDS[b]]
        for sn, sf in SIZES:
            f = lambda r, b=b, sf=sf: r['band'] == b and sf(r['n2']) and r['reach_tight']
            a = [r for r in S if f(r)]; c = [r for r in O if f(r)]
            x = rate(a, sh(tight)); y = rate(c, sh(tight)); v = verdict(x, y); jr['%s | %s' % (BANDS[b], sn)] = {'strong': x, 'ordinary': y, 'verdict': v}
            row.append('%s / %s%s; n %d / %d' % (None if x['v'] is None else round(100 * x['v'], 1), None if y['v'] is None else round(100 * y['v'], 1), '' if v in ('NOT DIFFERENT', 'too few') else ' (%s)' % v, len(a), len(c)))
        rows.append(row)
    js['retreat_rate_when_reachable'] = jr
    sec += ['### Retreat rate when a tighter square is within 3 steps (% of decisions, strong / ordinary)', '', ca.md_table(hdr + [s_[0] for s_ in SIZES], rows), '']
    # what retreats look like
    T = [r for r in R if r['kind'] == 'tighter']
    rows = []; jw = {}
    for coh, L in (('strong', [r for r in T if r['strong']]), ('ordinary', [r for r in T if not r['strong']])):
        if not L: continue
        c = collections.Counter(r['step'] for r in L); runs = collections.Counter(min(r['run'], 4) for r in L if True)
        # run lengths: count of retreats whose run index is 1 (new run) is the number of runs; max run
        mx = collections.Counter()
        d_op = [r['dop'] for r in L]
        nb = collections.Counter(r['new_place'] for r in L)
        rows.append([coh, len(L), '%d%% one square, %d%% two' % (round(100 * c[1] / len(L)), round(100 * c[2] / len(L))), 'mean %.2f (old %.2f)' % (sum(r['open'] + r['dop'] for r in L) / len(L), sum(r['open'] for r in L) / len(L)),
                     '%d%% to a doorway, %d%% to a corridor square, %d%% to room floor' % (round(100 * nb['doorway'] / len(L)), round(100 * nb['corridor'] / len(L)), round(100 * nb['room'] / len(L))),
                     '%d%% are the 2nd or later tighter step in a row' % round(100 * sum(1 for r in L if r['run'] >= 2) / len(L))])
        jw[coh] = {'n': len(L), 'step': dict(c), 'new_place': dict(nb), 'run_ge2': sum(1 for r in L if r['run'] >= 2), 'open_old': sum(r['open'] for r in L) / len(L), 'open_new': sum(r['open'] + r['dop'] for r in L) / len(L)}
    js['retreat_shape'] = jw
    sec += ['### What a retreat looks like', '', ca.md_table(['cohort', 'retreat decisions', 'squares moved', 'open neighbours new (old)', 'new square is', 'runs'], rows), '']
    # outcomes: tighter vs stay matched on band x size
    base = collections.defaultdict(list)
    for r in R:
        if r['kind'] == 'stay': base[(r['strong'], r['band'], r['n2'] if r['n2'] < 4 else (4 if r['n2'] <= 5 else 6))].append(r)
    def key(r): return (r['strong'], r['band'], r['n2'] if r['n2'] < 4 else (4 if r['n2'] <= 5 else 6))
    def mean(L, f):
        v = [f(x) for x in L if f(x) is not None]; return sum(v) / len(v) if v else None
    meas = [('adjacent hostiles 5 turns later minus now', lambda r: None if r['n1_after'] is None else r['n1_after'] - r['n1']), ('min HP fraction in the next 20 turns', lambda r: r['hpmin_after']),
            ('min HP fraction in the next 20 turns minus HP now', lambda r: None if r['hpmin_after'] is None else r['hpmin_after'] - r['hp']), ('died within 50 turns', lambda r: 1 if r['died50'] else 0)]
    rows = []; jo = {}
    for coh, L in (('strong', S), ('ordinary', O)):
        for kind in ('tighter', 'elsewhere', 'escape'):
            sub = [r for r in L if r['kind'] == kind]
            cells = [coh, kind, len(sub)]; d = {}
            for mn, f in meas:
                # matched: each decision minus the mean of stayers (both cohorts pooled) in the same band x size stratum
                bm = {k: mean(v, f) for k, v in base.items() if len(v) >= 10}
                acc = collections.defaultdict(list)
                for r in sub:
                    k = key(r); fv = f(r)
                    if fv is None or bm.get(k) is None: continue
                    acc[r['account']].append(fv - bm[k])
                arr = np.array([[sum(v), len(v)] for v in acc.values()], dtype=float)
                if len(arr) == 0: cells.append('n/a'); continue
                v0 = arr[:, 0].sum() / arr[:, 1].sum()
                if len(arr) >= 2:
                    idx = ca.rng.integers(0, len(arr), (ca.B, len(arr))); ss = arr[idx].sum(1); rr = ss[:, 0] / np.maximum(ss[:, 1], 1)
                    lo, hi = float(np.percentile(rr, 5)), float(np.percentile(rr, 95))
                else: lo = hi = None
                d[mn] = {'v': v0, 'lo': lo, 'hi': hi, 'n': int(arr[:, 1].sum())}
                cells.append('%.3f (%s to %s); n=%d' % (v0, None if lo is None else round(lo, 3), None if hi is None else round(hi, 3), int(arr[:, 1].sum())))
            rows.append(cells); jo[coh + ' | ' + kind] = d
    js['outcome_vs_stayers'] = jo
    sec += ['### Outcome of retreating against staying, matched on HP band and crowd size', '', 'Each decision\'s outcome minus the mean outcome of stayers of its own cohort in its HP band x crowd size cell, averaged over the group (cells with 10 or more stayers). Mean difference with an account-resampled interval. This is selection: a hero retreats after seeing how the fight is going, so a retreat that follows a bad turn looks worse and one that follows a good turn looks better; the matched cell holds HP band and crowd size fixed, not the unseen reason.', '',
            ca.md_table(['cohort', 'action', 'decisions'] + [m[0] for m in meas], rows), '']
    # fight start and end place
    C = json.load(open(craw))
    cr = [c for p in C['pieces'] for c in p['crowds'] if c['stage'] and not c.get('cave') and not ((c['d'] or 9) <= 4 and (c['xl'] or 0) >= 14)]
    def pl(lab): return 'doorway' if lab == 'doorway' else 'corridor' if lab.startswith('corridor') else 'room'
    ts = {}
    for coh, L in (('strong', [c for c in cr if c['strong']]), ('ordinary', [c for c in cr if not c['strong']])):
        T2 = collections.Counter((pl(c['labs'][0][2]), pl(c['labs'][-1][2])) for c in L)
        ts[coh] = {'%s -> %s' % k: v for k, v in T2.items()}; ts[coh]['n'] = len(L)
    rows = []
    for a_ in ('room', 'doorway', 'corridor'):
        for b_ in ('room', 'doorway', 'corridor'):
            k = '%s -> %s' % (a_, b_)
            xs = [c for c in cr if c['strong'] and pl(c['labs'][0][2]) == a_]; ys = [c for c in cr if not c['strong'] and pl(c['labs'][0][2]) == a_]
            x = rate(xs, sh(lambda c: pl(c['labs'][-1][2]) == b_)); y = rate(ys, sh(lambda c: pl(c['labs'][-1][2]) == b_)); v = verdict(x, y)
            rows.append([k, fmt(x), fmt(y), v]); ts.setdefault('rates', {})[k] = {'strong': x, 'ordinary': y, 'verdict': v}
    js['start_to_end_place'] = ts
    sec += ['### Where a crowd starts and where it ends (hero place at the first and the last screen of the crowd, first 30 turns; share of crowds starting in each place)', '', ca.md_table(['start -> end', 'strong %', 'ordinary %', 'verdict'], rows), '']
    # verdict text
    def pc(x): return '%.1f%%' % (100 * x['v'])
    all_ = jm['all decisions']['tighter']
    lo_ = jt['below 0.33 | 4-5']; hi_ = jt['above 0.75 | 2']
    sec[sec.index('@@VERDICT@@')] = ('**Verdict.** Heroes seldom back into a tighter square mid-fight: %s of strong decisions and %s of ordinary ones. Falling HP does not raise the rate (strong above 0.75 HP %s, below 0.33 HP %s; the cells are within each other\'s intervals or too thin to separate). A bigger crowd raises it a little (strong, full health: 2 hostiles %s, 6+ hostiles %s). A tighter square is within 3 steps in most decisions (strong %s, ordinary %s), so geography is not the limit; where one exists the rate is %s strong, %s ordinary, and a corridor square is within 3 steps in only %s of strong and %s of ordinary decisions. Most retreats are one square, to room floor with fewer open neighbours (a wall or corner) rather than into a doorway or corridor. Retreaters have about 0.2 to 0.3 fewer adjacent hostiles 5 turns later than stayers of the same HP band and crowd size, and the same minimum HP and death rate; this is selection (the hero chooses the moment) and partly mechanical (the hero has moved), so it does not show that retreating works.'
                                      % (pc(all_['strong']), pc(all_['ordinary']), pc(jt['above 0.75 | 2']['strong']) if False else '%.1f%%' % (100 * js['action_shares']['HP above 0.75']['tighter']['strong']['v']), '%.1f%%' % (100 * js['action_shares']['HP below 0.33']['tighter']['strong']['v']),
                                         pc(jt['above 0.75 | 2']['strong']), pc(jt['above 0.75 | 6+']['strong']),
                                         pc(jg['a tighter square within 3 steps']['strong']), pc(jg['a tighter square within 3 steps']['ordinary']),
                                         pc(jg['a tighter square within 3 steps: retreat rate among those']['strong']), pc(jg['a tighter square within 3 steps: retreat rate among those']['ordinary']),
                                         pc(jg['a corridor square within 3 steps']['strong']), pc(jg['a corridor square within 3 steps']['ordinary'])))
    section = '\n'.join(sec) + '\n'
    md = open(outm).read()
    if '## Backing into tighter squares during a fight' in md:
        i = md.index('## Backing into tighter squares during a fight'); j = md.index('\n## ', i + 5); md = md[:i] + md[j + 1:]
    k = md.index('## Caveats'); md = md[:k] + section + '\n' + md[k:]
    open(outm, 'w').write(md)
    D = json.load(open(outj)); D['retreat'] = js; D['retreat']['decisions'] = {'strong': len(S), 'ordinary': len(O)}
    json.dump(D, open(outj, 'w'), indent=1, default=str)
    print(section[:9000])


if __name__ == '__main__':
    if sys.argv[1] == 'scan': scan(sys.argv[2], sys.argv[3])
    else: analyze(*sys.argv[2:6])
