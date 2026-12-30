#!/usr/bin/env python3
"""Analyse tools/digtool_scan.py output: the source of each game's first digging tool, where in the Mines, and what is done with it.

usage (repository root): python3 tools/digtool_analyze.py SCAN.json data/digtool-summary.json data/digtool-summary.md
Rules (all first-seen turns are late bounds, recordings being partial):
  game       recorded games only (rawN strong, ordinary cohort); dumplog-only strong games add the end-of-game inventory facts only.
  tool time  Archeologist: start.  Else the earliest of: the first pick-axe/mattock PICKUP seen (pick-up line after 'Pick up what?' / 'trouble lifting' /
             a floor line at the same turn), a 'You bought' message, a wand of digging first named (inventory line or engrave test 'Gravel flies up').
             If no pick-up was seen but the pack lists one, the source is unknown (carried before the recording or taken from a container).
  exact      the recording runs unbroken from turn 5 or earlier to the pick-up: the first tool is then the first tool, not just the first seen.
  source     shop = bought; dwarf = a dwarf-class kill, dwarf corpse or 'The dwarf wields' within 150 turns before on the same Dlvl, or a dwarf wielding
             one seen on that Dlvl in the 300 turns before; floor = any other pick-up; wand = the wand first named (its own pick-up is not traced).
  Mines      the visit (consecutive messages on one Dlvl) has gnome-family mentions on 2 or more distinct turns and the Dlvl is below the branch level
             (dumplog branch level when there is one); Mines level number = Dlvl - branch level (inferred as the shallowest gnome-heavy Dlvl - 1 otherwise).
"""
import json, sys, re, math, collections, statistics

SCAN, OUTJ, OUTM = sys.argv[1:4]
D = json.load(open(SCAN))['games']
DWARF = re.compile(r'You (?:kill|destroy) the (dwarf lord|dwarf king|dwarf)\b|The (?:[A-Za-z\' ]+?) (?:kills|destroys) the (dwarf lord|dwarf king|dwarf)\b|The (dwarf lord|dwarf king|dwarf) (?:is killed|dies)|\b(dwarf lord|dwarf king|dwarf) corpse|The (dwarf lord|dwarf king|dwarf) (?:wields|swings)')
TOOLRX = re.compile(r'pick-axe|mattock|broad pick')
PETKILL = re.compile(r'^The (?!dwarf)[A-Za-z\' ]+? (?:kills|destroys) the dwarf|is killed!')


def wilson(k, n, z=1.645):
    if n == 0: return (None, None)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(100 * max(0, c - h)), round(100 * min(1, c + h)))


def pct(k, n):
    return '%.1f%% [%d-%d] (%d/%d)' % ((100 * k / n, *wilson(k, n), k, n)) if n else 'n/a (0)'


def med(xs):
    xs = sorted(xs)
    if not xs: return 'n/a'
    q = lambda f: xs[min(len(xs) - 1, int(f * (len(xs) - 1) + 0.5))]
    return '%d (%d to %d), n=%d' % (statistics.median(xs), q(0.25), q(0.75), len(xs))


def visit_info(g, d, t):
    best = None
    for v in g['visits']:
        if v['d'] == d and v['t0'] - 3 <= t <= v['t1'] + 3:
            if best is None or v['gn'] > best['gn']: best = v
    return best


def infer_L(g):
    dmp = (g.get('dump') or {}).get('ov', {})
    if dmp.get('branch') is not None: return dmp['branch'], 'dump'
    ds = [v['d'] for v in g['visits'] if v['gn'] >= 3 and v['d'] is not None and v['d'] <= 13]
    return (min(ds) - 1, 'inferred') if ds else (None, None)


def town_depth(g):
    dmp = (g.get('dump') or {}).get('ov', {})
    if dmp.get('minetown') is not None: return dmp['minetown']
    L, _ = infer_L(g)
    ds = [v['d'] for v in g['visits'] if v['town'] >= 2 and v['gn'] >= 1 and L is not None and v['d'] > L]
    return min(ds) if ds else None


def stretch(g):
    """per visit: True if in the Mines by the dumplog branch level and first-entry turn (first Mines trip exact, re-entries by the gnome cue)"""
    if '_st' in g: return g['_st']
    st = {}
    dmp = g.get('dump')
    if dmp and dmp['ov'].get('branch') is not None and 'M' in dmp['ev']:
        L, M = dmp['ov']['branch'], dmp['ev']['M']
        inm = None; first = True
        for i, v in sorted(enumerate(g['visits']), key=lambda e: e[1]['t0']):
            d = v['d']
            if d <= L: inm = False; st[i] = False; continue
            if d == L + 1 and not inm:
                if first and v['t1'] >= M - 2: inm = True; first = False
                else: inm = v['gn'] >= 2
            elif inm is None:
                inm = v['gn'] >= 2
            st[i] = bool(inm) and d <= 13
    g['_st'] = st
    return st


def place(g, d, t):
    """('mines', mines level n, label) or ('main',) or ('unknown',)"""
    if d is None: return ('unknown', None, 'unknown')
    v = visit_info(g, d, t)
    L, how = infer_L(g)
    gn = v['gn'] if v else 0
    st = stretch(g)
    if L is not None and d <= L: return ('main', None, 'main dungeon Dlvl %d' % d)
    vi = g['visits'].index(v) if v else None
    if st and vi in st: mines = st[vi]
    else: mines = d <= 13 and (gn >= 2 or (v and v['town'] >= 2 and gn >= 1))
    if mines:
        n = d - L if L is not None else None
        td = town_depth(g)
        if td is not None and d == td: lab = 'Minetown'
        elif td is not None and d > td: lab = 'below Minetown'
        elif n == 1: lab = 'Mines level 1'
        elif n == 2: lab = 'Mines level 2'
        elif n is not None and n >= 3: lab = 'Mines level 3 or deeper, above or at Minetown (Minetown level not seen)'
        else: lab = 'Mines (level unknown)'
        return ('mines', n, lab)
    return ('main', None, 'main dungeon Dlvl %d' % d)


HEIST = json.load(open('data/vaultheist-rows.json'))


def r_group_has_heists(rows, hs):
    return any((r['g']['name'], r['g']['start']) in hs for r in rows)


def pick_time(g):
    """turn the hero first has a pick-axe or mattock (start, pick-up, purchase, else first listed in the pack), or None"""
    if g['role'] == 'Arc': return 0
    ts = []
    if g['pickup']: ts.append(g['pickup']['t'])
    if g['bought'] and 'wand' not in g['bought']['x']: ts.append(g['bought']['t'])
    if g['letline']: ts.append(g['letline']['t'])
    return min(ts) if ts else None


def first_tool(g):
    """returns dict(src, t, d, exact, kind, ctx) or None"""
    if g['role'] == 'Arc':
        return dict(src='start', t=0, d=1, exact=True, kind='pick', ctx=None)
    cands = []
    if g['pickup']:
        p = g['pickup']; cands.append((p['t'], 'pick', p))
    b = g['bought']
    if b:
        cands.append((b['t'], 'bought-wand' if 'wand' in b['x'] else 'bought', b))
    wt = [x['t'] for x in (g['wdig'], g['gravel']) if x]
    if wt:
        w = g['gravel'] if g['gravel'] and g['gravel']['t'] == min(wt) else g['wdig']
        cands.append((min(wt), 'wand', w))
    if g['letline']:
        cands.append((g['letline']['t'], 'late', g['letline']))
    if cands:
        cands.sort(key=lambda c: c[0])
        t, k, p = cands[0]
        cov = g['cov']
        exact = bool(cov) and cov[0][0] <= 5 and t <= cov[0][1]
        if k == 'late':
            return dict(src='carried', t=t, d=p['d'], exact=False, kind='late', ctx=None)
        if k in ('bought', 'bought-wand'):
            src = 'shop'
        elif k == 'wand':
            src = 'wand'
        else:
            src = None
            dw = None
            for c in p['ctx']:
                if c[0] <= t and c[0] >= t - 150 and c[1] == p['d']:
                    m = DWARF.search(c[2])
                    if m: dw = next(x for x in m.groups() if x); break
            if dw is None:
                for w in g['wields']:
                    if p['d'] == w[1] and t - 300 <= w[0] <= t and w[2].startswith('dwarf'): dw = w[2]; break
            src = 'dwarf' if dw else 'floor'
            cx = [c for c in p['ctx'] if c[0] <= t]
            ii = max(i for i, c in enumerate(cx) if TOOLRX.search(c[2]))
            return dict(src=src, t=t, d=p['d'], exact=exact, kind=k, ctx=cx[:ii + 1][-8:], who=dw)
        return dict(src=src, t=t, d=p['d'] if isinstance(p, dict) and 'd' in p else None, exact=exact, kind=k, ctx=(p.get('ctx') or [])[-8:] if isinstance(p, dict) else None)
    late = [x['t'] for x in (g['letline'],) if x]
    if late:
        return dict(src='carried', t=late[0], d=g['letline']['d'], exact=False, kind='late', ctx=None)
    if g['digtool'] or g['wdig']:
        return dict(src='carried', t=(g['digtool'] or g['wdig'])['t'], d=None, exact=False, kind='late', ctx=None)
    return None


def analyse(games, label):
    rows = []
    for g in games:
        ft = first_tool(g)
        r = dict(g=g, ft=ft)
        if ft:
            r['place'] = place(g, ft['d'], ft['t']) if ft['src'] not in ('start',) else ('start', None, 'start')
            tt = ft['t']
            dd = [e for e in g['dig_down'] if e[0] >= tt]
            if ft['src'] == 'carried': dd = [e for e in g['dig_down'] if e[0] >= tt]
            r['dig'] = dd[0] if dd else None
            r['dig_place'] = place(g, dd[0][1], dd[0][0]) if dd else None
        rows.append(r)
    return rows


def section(name, games, out, summ):
    rows = analyse(games, name)
    N = len(rows)
    out.append('### %s: %d recorded games' % (name, N))
    srcs = collections.Counter((r['ft']['src'] if r['ft'] else 'none') for r in rows)
    ex = collections.Counter((r['ft']['src'] if r['ft'] else 'none') for r in rows if r['ft'] and r['ft']['exact'])
    nex = sum(1 for r in rows if r['ft'] and r['ft']['exact'])
    summ[name] = dict(n=N, sources=dict(srcs), exact_sources=dict(ex))
    decided = sum(srcs[k] for k in ('start', 'shop', 'dwarf', 'floor', 'wand'))
    out.append('- first tool seen at all (any form): %s' % pct(N - srcs['none'], N))
    out.append('- source decided (start, shop, dwarf, floor, wand; pick-up or purchase seen): %s' % pct(decided, N))
    out.append('- carried when first seen (pick-axe in the pack, no pick-up in the recording): %s; none seen: %s' % (pct(srcs['carried'], N), pct(srcs['none'], N)))
    out.append('')
    out.append('Source shares among decided games (90%% Wilson), and among the %d games whose recording is unbroken from the start to the pick-up (exact first tool):' % nex)
    out.append('')
    out.append('| source | all decided | exact (unbroken) |')
    out.append('|---|---|---|')
    exdec = sum(ex[k] for k in ('start', 'shop', 'dwarf', 'floor', 'wand'))
    names = dict(start='(a) starting inventory (Archeologist)', dwarf='(b/d) taken at a dwarf kill', floor='(c) floor, no dwarf kill seen', shop='(c) bought', wand='(e) wand of digging (first named)')
    for k in ('start', 'dwarf', 'floor', 'shop', 'wand'):
        out.append('| %s | %s | %s |' % (names[k], pct(srcs[k], decided), pct(ex[k], exdec)))
    # dwarf split: mines vs main
    dr = [r for r in rows if r['ft'] and r['ft']['src'] == 'dwarf']
    fl = [r for r in rows if r['ft'] and r['ft']['src'] == 'floor']
    pl = collections.Counter(r['place'][2] if r['place'][0] != 'main' else 'main dungeon' for r in dr)
    plf = collections.Counter(r['place'][2] if r['place'][0] != 'main' else 'main dungeon' for r in fl)
    out.append('')
    out.append('Where the dwarf pick was taken (n=%d): %s' % (len(dr), '; '.join('%s %s' % (k, pct(v, len(dr))) for k, v in pl.most_common())))
    out.append('Where a floor pick-up (no dwarf kill seen) happened (n=%d): %s' % (len(fl), '; '.join('%s %s' % (k, pct(v, len(fl))) for k, v in plf.most_common())))
    mines_all = [r for r in rows if r['ft'] and r['ft']['src'] in ('dwarf', 'floor') and r['place'][0] == 'mines']
    mines_dw = [r for r in dr if r['place'][0] == 'mines']
    out.append('Mines share of decided games: dwarf pick in the Mines %s; any pick-up (dwarf or floor) in the Mines %s' % (pct(len(mines_dw), decided), pct(len(mines_all), decided)))
    summ[name]['dwarf_place'] = dict(pl); summ[name]['floor_place'] = dict(plf)
    summ[name]['decided'] = decided
    summ[name]['mines_dwarf'] = len(mines_dw); summ[name]['mines_any'] = len(mines_all)
    # Mines level and turn
    mlv = collections.Counter(r['place'][2] for r in mines_all)
    out.append('Mines level of the first pick-up in the Mines (n=%d): %s' % (len(mines_all), '; '.join('%s %s' % (k, pct(v, len(mines_all))) for k, v in mlv.most_common())))
    dl = [r['ft']['d'] for r in mines_all if r['ft']['d']]
    out.append('Dlvl of that pick-up: %s; turn: %s' % (med(dl), med([r['ft']['t'] for r in mines_all])))
    out.append('Turn of the first digging tool by source (median, quartiles): ' + '; '.join('%s %s' % (k, med([r['ft']['t'] for r in rows if r['ft'] and r['ft']['src'] == k])) for k in ('dwarf', 'floor', 'shop', 'wand')))
    summ[name]['mines_level'] = dict(mlv)
    # dig down and vaults, from the first PICK-AXE or mattock in hand (a wand zap is not a pick dig)
    pk = []
    for r in rows:
        g = r['g']
        pt = pick_time(g)
        if pt is None: continue
        r['pick_t'] = pt
        end = next((b for a, b in g['cov'] if a - 3 <= pt <= b + 3), None)
        r['pick_cov_end'] = end
        pk.append(r)
    out.append('Pick-axe or mattock in hand (start, pick-up, purchase, or first seen in the pack): %s' % pct(len(pk), N))
    for W in (5000, 20000):
        ok = [r for r in pk if r['pick_cov_end'] is not None and (r['pick_cov_end'] - r['pick_t'] >= W or r['pick_cov_end'] >= r['g']['turns'] - 50)]
        dg = []
        for r in ok:
            g = r['g']
            dd = [e for e in g['dig_down'] if r['pick_t'] <= e[0] <= r['pick_t'] + W]
            if dd: dg.append((r, dd[0]))
        mn = [x for x in dg if place(x[0]['g'], x[1][1], x[1][0])[0] == 'mines']
        mn_any = sum(1 for r in ok if any(r['pick_t'] <= e[0] <= r['pick_t'] + W and place(r['g'], e[1], e[0])[0] == 'mines' for e in r['g']['dig_down']))
        dly = [x[1][0] - x[0]['pick_t'] for x in dg if x[0]['g']['role'] != 'Arc']
        out.append('- %d turns after getting it, recording unbroken that far (%d games): dug a pit or hole %s; first dig down in the Mines %s of those, in the main dungeon %s; dug down on a Mines level at least once %s of the %d; turns to the first dig down (non-Archeologists) %s' % (
            W, len(ok), pct(len(dg), len(ok)), pct(len(mn), len(dg)), pct(len(dg) - len(mn), len(dg)), pct(mn_any, len(ok)), len(ok), med(dly)))
        summ[name]['dig_%d' % W] = dict(ok=len(ok), dug=len(dg), first_in_mines=len(mn), any_in_mines=mn_any, delay_median=statistics.median(dly) if dly else None)
    hs = {(h['game'], h['start']): h for h in HEIST}
    gh = [(r, hs[(r['g']['name'], r['g']['start'])]) for r in pk if (r['g']['name'], r['g']['start']) in hs]
    if r_group_has_heists(rows, hs):
        after = [(r, h) for r, h in gh if h['t0'] >= r['pick_t']]
        dug = [(r, h) for r, h in after if h['method'].startswith('dug')]
        out.append('- vault heists (data/vaultheist-rows.json: ledger detector, a lower bound): %d of the %d games with a pick-axe or mattock have a first heist on record, %d of them after the pick was in hand (%s of the pick holders); %d of those %d heists were entered by digging an opening in the wall seen in the recording' % (len(gh), len(pk), len(after), pct(len(after), len(pk)), len(dug), len(after)))
        summ[name]['vault'] = dict(pick_games=len(pk), heist_games=len(gh), after_pick=len(after), dug_in=len(dug))
    else:
        out.append('- vault heists: the vault scan covers the strong games only')
    out.append('')
    return rows


def main():
    rec = [g for g in D if g['kind'] != 'dumponly']
    groups = collections.OrderedDict([
        ('strong (ascended + near)', [g for g in rec if g['kind'] == 'strong']),
        ('ascended', [g for g in rec if g['kind'] == 'strong' and g['group'] == 'ascended']),
        ('near-ascended', [g for g in rec if g['kind'] == 'strong' and g['group'] == 'near']),
        ('ordinary', [g for g in rec if g['kind'] == 'ordinary' and not g['capped']]),
    ])
    out = ['# Where the first digging tool comes from', '',
           'Reading guide: the fixed-window section (games recorded unbroken from the start) has a denominator that does not depend on when the tool turned up, and is the headline. The first-tool tables over-weight wands of digging, which are timed when first named (a late bound, median turn 42,000) while a pick-up is timed exactly. Produced by `tools/digtool_scan.py` (minisforum) and `tools/digtool_analyze.py`. Strong = ascenders and near-ascenders (rawN recordings, status-line pieces only); ordinary = the 5,000+ turn ordinary cohort without capped accounts; games of 1,000+ turns. Recordings are partial: every first-seen turn is a late bound, and a pick-axe that was already in the pack when recording began shows as "carried" with no source. See the method block in the scripts. Intervals are 90% Wilson.', '']
    summ = {}
    allrows = {}
    for k, gs in groups.items():
        allrows[k] = section(k, gs, out, summ)
    # strong dumplog end state
    dl = [g for g in D if g['kind'] in ('strong', 'dumponly') and g.get('dump') and g['dump']['ov'].get('has_inv')]
    out.append('## End-of-game inventory (dumplogs, all strong games with an inventory, recorded or not)')
    for grp in ('ascended', 'near'):
        gg = [g for g in dl if g['group'] == grp]
        anyd = [g for g in gg if g['dump']['ov']['end_pick'] or g['dump']['ov']['end_mattock'] or g['dump']['ov']['end_wdig']]
        pk = [g for g in gg if g['dump']['ov']['end_pick'] or g['dump']['ov']['end_mattock']]
        out.append('- %s: digging tool in the final inventory or a container %s (pick-axe or mattock %s; wand of digging %s)' % (grp, pct(len(anyd), len(gg)), pct(len(pk), len(gg)), pct(sum(1 for g in gg if g['dump']['ov']['end_wdig']), len(gg))))
        summ['end_' + grp] = dict(n=len(gg), any=len(anyd), pick=len(pk))
    out.append('')
    # strong not from the Mines
    st = allrows['strong (ascended + near)']
    dec = [r for r in st if r['ft'] and r['ft']['src'] in ('start', 'shop', 'dwarf', 'floor', 'wand')]
    minesr = [r for r in dec if r['ft']['src'] in ('dwarf', 'floor') and r['place'][0] == 'mines']
    notm = [r for r in st if r not in minesr]
    out.append('## Strong players whose first digging tool was not taken in the Mines (recorded strong games: %d, of which %d not Mines)' % (len(st), len(notm)))
    cnt = collections.Counter()
    ever = collections.Counter()
    for r in notm:
        g = r['g']
        e = g['dump']['ov'] if g.get('dump') else None
        srcname = r['ft']['src'] + (' outside the Mines' if r['ft']['src'] in ('dwarf', 'floor') else '') if r['ft'] else 'none seen'
        cnt[srcname] += 1
        pick_seen = bool(g['digtool'] or g['pickup'] or g['letline'] or g['role'] == 'Arc' or (e and (e['end_pick'] or e['end_mattock'])))
        any_seen = pick_seen or bool(g['wdig'] or g['gravel'] or (e and e['end_wdig']))
        mines_pick = False
        ever['pick-axe or mattock at some point (seen, or in the final inventory)'] += pick_seen
        ever['any digging tool at some point (adds wands)'] += any_seen
        ever['no digging tool seen, none in the final inventory (dumplog games only)'] += (not any_seen and bool(e and e['has_inv']))
        ever['no digging tool seen, no dumplog to check'] += (not any_seen and not (e and e['has_inv']))
    for k, v in cnt.most_common(): out.append('- first tool: %s %s' % (k, pct(v, len(notm))))
    for k, v in ever.items(): out.append('- %s: %s' % (k, pct(v, len(notm))))
    summ['not_mines'] = dict(n=len(notm), of=len(st), parts=dict(cnt), ever=dict(ever))
    # dwarf kills seen before first tool but pick not taken: skip
    out.append('')
    # examples
    out.append('## Verbatim examples (message, Dlvl; last lines before the pick-up)')
    seen = set()
    for r in st:
        if r['ft'] and r['ft']['src'] in ('dwarf', 'floor') and r['ft']['ctx']:
            key = (r['ft']['src'], r['place'][0] if r['place'] else '')
            if key in seen: continue
            seen.add(key)
            out.append('')
            out.append('%s, %s (turn %s, Dlvl %s):' % (r['ft']['src'], r['place'][2] if r['place'] else '', r['ft']['t'], r['ft']['d']))
            for c in r['ft']['ctx'][-6:]:
                out.append('    T%s D%s %s' % (c[0], c[1], c[2][:110]))
    # accuracy of the gnome cue (used for the ordinary games, which have no dumplog) against the dumplog-based stretch, over visits of 30+ turns on Dlvl 3 to 13
    conf = collections.Counter()
    for g in [g for g in rec if g['kind'] == 'strong']:
        st = stretch(g)
        for i, v in enumerate(g['visits']):
            if i in st and v['t1'] - v['t0'] >= 30 and v['d'] <= 13:
                conf[(st[i], v['gn'] >= 2)] += 1
    tp, fn, fp, tn = conf[(True, True)], conf[(True, False)], conf[(False, True)], conf[(False, False)]
    out.append('')
    out.append('Gnome-cue check (two or more gnome-family mentions on the visit) against the dumplog-based Mines stretch, strong visits of 30+ turns on Dlvl 13 or shallower: finds %s of Mines visits, and %s of non-Mines visits are called Mines. The ordinary games rest on this cue, so their Mines shares are a rough lower bound.' % (pct(tp, tp + fn), pct(fp, fp + tn)))
    summ['gnome_cue'] = dict(tp=tp, fn=fn, fp=fp, tn=tn)
    # fixed windows: games recorded unbroken from the start to turn T
    out.append('')
    out.append('## Fixed windows: games recorded unbroken from the start to turn T')
    out.append('Unlike the first-tool shares above, this denominator does not depend on when the tool turned up: every game here was watched from turn 5 or earlier to turn T without a gap.')
    for T in (3000, 5000, 10000):
        out.append('')
        out.append('By turn %d:' % T)
        for k in ('ascended', 'near-ascended', 'ordinary'):
            gs = [r for r in allrows[k] if r['g']['cov'] and r['g']['cov'][0][0] <= 5 and r['g']['cov'][0][1] >= T]
            n = len(gs)
            has = [r for r in gs if r['ft'] and r['ft']['t'] <= T and r['ft']['src'] in ('start', 'shop', 'dwarf', 'floor', 'wand', 'carried')]
            mn = [r for r in has if r['ft']['src'] in ('dwarf', 'floor') and r['place'][0] == 'mines']
            def cat(r):
                f = r['ft']
                if f['src'] in ('dwarf', 'floor'): return f['src'] + (' in the Mines' if r['place'][0] == 'mines' else ' outside the Mines')
                return f['src']
            cc = collections.Counter(cat(r) for r in has)
            out.append('- %s (%d games): digging tool in hand by turn %d %s; first tool by source: %s' % (k, n, T, pct(len(has), n), '; '.join('%s %s' % (c, pct(v, len(has))) for c, v in cc.most_common())))
            summ.setdefault('window', {}).setdefault(str(T), {})[k] = dict(n=n, has=len(has), mines=len(mn), start=sum(1 for r in has if r['ft']['src'] == 'start'))
    out.append('')
    out.append('Pooled strong (ascended + near-ascended) from the fixed windows:')
    for T in (3000, 5000, 10000):
        w = summ['window'][str(T)]
        n = w['ascended']['n'] + w['near-ascended']['n']; h = w['ascended']['has'] + w['near-ascended']['has']; m = w['ascended']['mines'] + w['near-ascended']['mines']; a = w['ascended']['start'] + w['near-ascended']['start']
        out.append('- by turn %d (%d games watched from the start): digging tool in hand %s; of those, picked up in the Mines %s, Archeologist start %s' % (T, n, pct(h, n), pct(m, h), pct(a, h)))
    out.append('')
    out.append('What the data cannot answer: recordings are partial (games whose pick-up falls outside the recorded stretch show only as carried); the Mines test is a gnome-mention cue plus the dumplog branch level, so a Mines level visited twice or a main-dungeon level with several gnomes can be misread; a wand of digging is timed when first named, not when found; bought and taken items are told apart only by the message; pet kills and hero kills are not separated; digging tools stolen, dropped or lost are not tracked; the unrecorded half of each game is silent.')
    open(OUTM, 'w').write('\n'.join(out) + '\n')
    json.dump(summ, open(OUTJ, 'w'), indent=1)


main()
