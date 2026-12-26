#!/usr/bin/env python3
"""Analyse ~/nao/events/kitmile/events.json (from kitmile_scan.py) plus the dumplogs.
For each of fifteen rows: first-turn timing (Kaplan-Meier over games recorded from the start, ascenders and
near-ascenders), the share who ever have it (recording lower bound, well-covered games, end-state evidence in the
dumplog), a recommended pie value, and a spot-check file.  Writes summary.json and spotcheck.txt next to events.json.
Run on quadro from ~/nao/events/kitmile (rawn.py next to it)."""
import collections, glob, json, math, os, random, re, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn

D = os.path.expanduser('~/nao/events/kitmile')
DUMP = os.path.expanduser(os.environ.get('DUMPLOGS', '~/nao/dumplogs'))
EV = json.load(open(os.path.join(D, 'events.json')))

# row id -> (label, event keys in the scan, end-state evidence name)
ROWS = [
    ('uhorn', 'get a unicorn horn', ['uhorn']),
    ('steth', 'get a stethoscope', ['steth']),
    ('charge', 'read charging', ['charge_read']),
    ('lizard', 'get a lizard corpse', ['lizard']),
    ('giant', 'eat a giant', ['giant']),
    ('wdeath', 'get a wand of death', ['wdeath']),
    ('wtele', 'get a wand of teleportation', ['wtele']),
    ('lifesave', 'get life saving', ['lifesave']),
    ('conflict', 'get a ring of conflict', ['conflict']),
    ('bribe', 'bribe a demon prince', None),            # dumplog Major events, exact turns
    ('poly', 'polymorph yourself', ['poly_turn', 'poly_new']),
    ('reflect', 'get reflection', ['refl_pack', 'refl_msg']),
    ('mr', 'get magic resistance', ['mr_pack', 'wear_mr_msg']),
    ('speed', 'get speed', ['speed_pack', 'speed_msg']),
    ('freeact', 'get free action', ['freeact']),
]
ALT = {'charge': ['charge_pack'], 'reflect': ['refl_pack'], 'mr': ['mr_pack'], 'speed': ['speed_pack']}   # item-only variants


# ---- games ---------------------------------------------------------------------------------------------
G = {}
for pid, v in EV.items():
    key = tuple(v['game'])
    g = G.setdefault(key, dict(group=v['group'], role=v['role'], game_turns=v['game_turns'], pieces=[], death=v['death'],
                               evs=collections.defaultdict(list), acc=key[0]))
    g['pieces'].append((v['first_T'], v['last_T'], v['layout']))
    for k, lst in v['ev'].items():
        for e in lst:
            g['evs'][k].append(dict(e, piece=pid))
for key, g in G.items():
    g['pieces'].sort()
    obs = 0; last = None
    for a, b, _ in g['pieces']:
        lo = max(a, last) if last is not None else a
        if b > lo: obs += b - lo
        last = b if last is None else max(last, b)
    g['observed'] = obs
    gt = g['game_turns'] or max(b for _, b, _ in g['pieces'])
    g['gt'] = gt
    g['cov'] = min(1.0, obs / gt) if gt else 0
    g['fromstart'] = g['pieces'][0][0] <= 300
    chain_end = None
    if g['fromstart']:
        chain_end = g['pieces'][0][1]
        for a, b, _ in g['pieces'][1:]:
            if a <= chain_end + 500: chain_end = max(chain_end, b)
            else: break
    g['chain_end'] = chain_end
    g['complete'] = bool(chain_end is not None and gt and chain_end >= 0.97 * gt)


def first_event(g, keys):
    es = [e for k in keys for e in g['evs'].get(k, [])]
    return min(es, key=lambda e: e['t']) if es else None


# ---- statistics ----------------------------------------------------------------------------------------
START_ROLE = {'mr': {'Wiz'}, 'steth': {'Hea'}}     # roles that start with the item (cloak of magic resistance; stethoscope)
CUR_ROW = [None]


def km(games, keys):
    """Kaplan-Meier of the first event among games recorded from the start.  A game whose first event comes at
    turn <= 20 (starting inventory) is dropped (not at risk).  Returns curve [(t, S)], n_used, n_events, n_start_items."""
    obs = []; start_items = 0
    for g in games:
        if g['role'] in START_ROLE.get(CUR_ROW[0], ()):
            start_items += 1; continue
        es = [e for k in keys for e in g['evs'].get(k, []) if e['t'] <= g['chain_end']]
        if es:
            t = min(e['t'] for e in es)
            if t <= 20:
                start_items += 1; continue
            obs.append((t, 1))
        else:
            obs.append((g['gt'] if g['complete'] else g['chain_end'], 0))
    obs.sort(); n = len(obs); S = 1.0; curve = [(0, 1.0)]; atrisk = n; i = 0
    while i < n:
        t = obs[i][0]; d = c = 0
        while i < n and obs[i][0] == t:
            d += obs[i][1]; c += 1 - obs[i][1]; i += 1
        if d: S *= 1 - d / atrisk
        curve.append((t, S)); atrisk -= d + c
    return curve, n, sum(o[1] for o in obs), start_items


def qt(curve, q):
    """Unconditional: first time the cumulative share reaches q."""
    for t, s in curve:
        if 1 - s >= q - 1e-12 and t > 0: return t
    return None


def qc(curve, q):
    """Conditional on ever having it: first time the cumulative share reaches q * plateau."""
    p = 1 - curve[-1][1]
    if p <= 0: return None
    return qt(curve, q * p)


def boot_share(items, B=1000, seed=20261226, alpha=0.10):
    by = collections.defaultdict(list)
    for a, x in items: by[a].append(x)
    accs = list(by); rnd = random.Random(seed); out = []
    for _ in range(B):
        xs = []
        for _ in accs: xs += by[rnd.choice(accs)]
        out.append(sum(xs) / len(xs))
    out.sort(); return out[int(alpha / 2 * B)], out[int((1 - alpha / 2) * B) - 1]


def km_boot(games, keys, B=400, seed=20261226):
    by = collections.defaultdict(list)
    for g in games: by[g['acc']].append(g)
    accs = list(by); rnd = random.Random(seed); med = []; q1 = []; q3 = []
    for _ in range(B):
        gs = []
        for _ in accs: gs += by[rnd.choice(accs)]
        c, *_ = km(gs, keys)
        for lst, qq in ((q1, .25), (med, .5), (q3, .75)):
            v = qc(c, qq); lst.append(v if v is not None else float('inf'))
    ci = lambda xs: (sorted(xs)[int(.05 * len(xs))], sorted(xs)[int(.95 * len(xs)) - 1])
    return ci(med), ci(q1), ci(q3)


# ---- dumplogs ------------------------------------------------------------------------------------------
xl = {(r['name'], r['starttime']): r for r in rawn.load_xlog()}
END = {
    'uhorn': r'unicorn horn', 'steth': r'stethoscope', 'lizard': r'lizard corpse', 'wdeath': r'wand of death',
    'wtele': r'wand of teleportation', 'lifesave': r'amulet of life saving', 'conflict': r'ring of conflict',
    'charge': r'scrolls? of charging', 'reflect': r'(?:amulet|shield) of reflection|silver dragon scale',
    'mr': r'cloak of magic resistance|gray dragon scale', 'speed': r'speed boots|blue dragon scale', 'freeact': r'ring of free action',
}
dl = {}
for f in glob.glob(os.path.join(DUMP, '*.txt')):
    name, st_ = os.path.basename(f)[:-4].rsplit('.', 1)
    t = open(f, errors='replace').read()
    inv = ''
    if '\nInventory:' in t:
        lines = t.split('\nInventory:\n', 1)[1].split('\n'); keep = []
        for l in lines:
            if l.strip() and not l.startswith(' '): break
            keep.append(l)
        inv = '\n'.join(keep)
    attrs = t[t.index('Final Attributes'):] if 'Final Attributes' in t else ''
    major = t[t.index('Major events'):] if 'Major events' in t else ''
    d = dict(has_attr=bool(attrs), has_inv=bool(inv))
    for k, rx in END.items():
        d['inv_' + k] = bool(re.search(rx, inv))
    d['attr_reflect'] = 'You had reflection' in attrs
    d['attr_mr'] = 'You were magic-protected' in attrs
    d['attr_veryfast'] = 'You were very fast' in attrs
    d['attr_fast'] = 'You were fast' in attrs
    d['attr_freeact'] = 'You had free action' in attrs
    d['averted'] = len(re.findall(r'averted death', major))
    d['wished_lifesave'] = bool(re.search(r'wished for [^\n]*amulet of life saving', major))
    bribes = [int(m.group(1)) for m in re.finditer(r'^(\d+): bribed ', major, re.M)]
    d['bribe_t'] = min(bribes) if bribes else None
    d['bribes'] = len(bribes)
    d['wish_lines'] = re.findall(r'^(\d+): wished for "([^"]*)", got "([^"]*)"', major, re.M)
    dl[(name, st_)] = d

S = {}
GROUPS = ('ascended', 'near')


def end_state(key, grp):
    """Share of the group's dumplogs showing the thing at the end of the game, with a note."""
    ks = [k for k, r in xl.items() if rawn.group_of(r) == grp and k in dl and dl[k]['has_attr']]
    if key == 'bribe':
        f = lambda d: d['bribe_t'] is not None
    elif key == 'poly':
        f = None
    elif key == 'reflect':
        f = lambda d: d['attr_reflect']
    elif key == 'mr':
        f = lambda d: d['attr_mr']
    elif key == 'speed':
        f = lambda d: d['attr_veryfast']
    elif key == 'freeact':
        f = lambda d: d['attr_freeact']
    elif key == 'lifesave':
        f = lambda d: d['inv_lifesave'] or d['averted'] > 0 or d['wished_lifesave']
    elif key == 'giant':
        return None
    else:
        f = lambda d, k=key: d.get('inv_' + k, False)
    if key == 'poly':
        n = len(ks); k_ = sum(1 for k in ks if 'polyselfless' not in xl[k]['con'])
    else:
        n = len(ks); k_ = sum(1 for k in ks if f(dl[k]))
    lo, hi = boot_share([(k[0], 1 if (('polyselfless' not in xl[k]['con']) if key == 'poly' else f(dl[k])) else 0) for k in ks])
    return dict(k=k_, n=n, share=round(k_ / n, 4) if n else None, ci90=[round(lo, 3), round(hi, 3)])


def q(xs):
    xs = sorted(x for x in xs if x is not None)
    if not xs: return None
    n = len(xs); return dict(n=n, q1=xs[n // 4], med=statistics.median(xs), q3=xs[(3 * n) // 4])


for rid, label, keys in ROWS:
    CUR_ROW[0] = rid
    R = {'label': label, 'event_keys': keys}
    for grp in GROUPS:
        gs = [g for g in G.values() if g['group'] == grp]
        r = {'games_recorded': len(gs)}
        if keys:
            hit = lambda g, ks=keys: first_event(g, ks) is not None
            k_, n_ = sum(1 for g in gs if hit(g)), len(gs)
            r['recorded_any'] = dict(k=k_, n=n_, share=round(k_ / n_, 4))
            for f in (.5, .8):
                cs = [g for g in gs if g['cov'] >= f]
                kk = sum(1 for g in cs if hit(g)); lo, hi = boot_share([(g['acc'], 1 if hit(g) else 0) for g in cs]) if cs else (0, 0)
                r[f'cov{int(f * 100)}'] = dict(k=kk, n=len(cs), share=round(kk / len(cs), 4) if cs else None, ci90=[round(lo, 3), round(hi, 3)])
            fs = [g for g in gs if g['fromstart'] and g['chain_end'] and g['chain_end'] > 500]
            c, n, nev, nstart = km(fs, keys)
            r['km'] = dict(n_fromstart=len(fs), n_at_risk=n, n_events=nev, dropped_start_items=nstart,
                           plateau=round(1 - c[-1][1], 4),
                           uncond=dict(q1=qt(c, .25), med=qt(c, .5), q3=qt(c, .75)),
                           cond=dict(q1=qc(c, .25), med=qc(c, .5), q3=qc(c, .75)))
            r['km']['at_risk_at'] = {str(t): sum(1 for g in fs if g['chain_end'] >= t) for t in (5000, 10000, 20000, 30000, 40000, 50000)}
            if n >= 8 and nev >= 4:
                mci, q1ci, q3ci = km_boot(fs, keys)
                r['km']['cond_ci90'] = dict(med=list(mci), q1=list(q1ci), q3=list(q3ci))
            # raw first turns among start-recorded games with the event (biased early)
            raw = [first_event(g, keys)['t'] for g in fs if first_event(g, keys) and first_event(g, keys)['t'] > 20 and first_event(g, keys)['t'] <= g['chain_end']]
            r['raw_first_fromstart'] = q(raw)
            # all recorded games, first event turn (biased)
            r['raw_first_all'] = q([first_event(g, keys)['t'] for g in gs if first_event(g, keys)])
            # games where the item is in the pack at turn <= 20 (starting inventory)
            r['start_items'] = sum(1 for g in gs if g['fromstart'] and first_event(g, keys) and first_event(g, keys)['t'] <= 20)
            if rid in ALT:
                c2, n2, nev2, ns2 = km(fs, ALT[rid])
                r['km_item_only'] = dict(n_at_risk=n2, n_events=nev2, plateau=round(1 - c2[-1][1], 4),
                                         cond=dict(q1=qc(c2, .25), med=qc(c2, .5), q3=qc(c2, .75)))
        # end-state evidence
        es = end_state(rid, grp)
        if es: r['end_state'] = es
        if rid == 'bribe':
            ts = [dl[k]['bribe_t'] for k, rr in xl.items() if rawn.group_of(rr) == grp and k in dl and dl[k]['bribe_t'] is not None]
            r['dumplog_first_bribe'] = q(ts)
            r['bribes_per_briber'] = q([dl[k]['bribes'] for k, rr in xl.items() if rawn.group_of(rr) == grp and k in dl and dl[k]['bribes']])
        R[grp] = r
    if keys:
        fs2 = [g for g in G.values() if g['fromstart'] and g['chain_end'] and g['chain_end'] > 500]
        c, n, nev, nst = km(fs2, keys)
        R['pooled'] = dict(n_at_risk=n, n_events=nev, plateau=round(1 - c[-1][1], 4),
                           cond=dict(q1=qc(c, .25), med=qc(c, .5), q3=qc(c, .75)))
    S[rid] = R

# recall of the pack detector against the end-of-game inventory: games with a (nearly) complete recording
for rid, label, keys in ROWS:
    if not keys or rid not in END and rid not in ('reflect', 'mr', 'speed', 'freeact'): continue
    for grp in GROUPS:
        cs = [(k, g) for k, g in G.items() if g['group'] == grp and g['cov'] >= 0.9 and k in dl and dl[k]['has_attr']]
        if rid in ('reflect', 'mr', 'speed', 'freeact'):
            fld = {'reflect': 'attr_reflect', 'mr': 'attr_mr', 'speed': 'attr_veryfast', 'freeact': 'attr_freeact'}[rid]
            has = [(k, g) for k, g in cs if dl[k][fld]]
        else:
            has = [(k, g) for k, g in cs if dl[k].get('inv_' + rid)]
        det = sum(1 for k, g in has if first_event(g, keys))
        S[rid][grp]['recall_vs_end_state'] = dict(covered90_games=len(cs), with_item_at_end=len(has), detected=det,
                                                  recall=round(det / len(has), 3) if has else None)
# false positive proxy: detected in a covered game but the end-state says never (items can be lost, so only a hint)
for rid, label, keys in ROWS:
    if not keys or rid not in END: continue
    for grp in GROUPS:
        cs = [(k, g) for k, g in G.items() if g['group'] == grp and g['cov'] >= 0.9 and k in dl and dl[k]['has_attr']]
        det = [(k, g) for k, g in cs if first_event(g, keys)]
        miss = sum(1 for k, g in det if not dl[k].get('inv_' + rid))
        S[rid][grp]['detected_but_not_at_end'] = dict(detected=len(det), not_at_end=miss)

# ---- spot check: six detections per row ----------------------------------------------------------------
rnd = random.Random(11)
by_piece_games = collections.defaultdict(list)
for pid, v in EV.items(): by_piece_games[tuple(v['game'])].append(pid)
lines = []
for rid, label, keys in ROWS:
    if not keys: continue
    pool = []
    for k, g in G.items():
        e = first_event(g, keys)
        if e and g['group'] == 'ascended': pool.append((k, e))
    for k, e in rnd.sample(pool, min(6, len(pool))):
        lines.append(f"=== {label} | {k[0]} {k[1]} piece {e['piece']} T={e['t']} d={e['d']} xl={e['xl']}")
        lines.append(f"    match: {e['m']!r}")
        H, recs = rawn.load_piece(e['piece'])
        M = [r for r in recs if r['k'] == 'm' and r.get('t') is not None]
        idx = next((i for i, r in enumerate(M) if r['t'] == e['t'] and r['x'][:160] == e['s']), None)
        if idx is not None:
            for r in M[max(0, idx - 2): idx + 2]:
                lines.append(f"    T{r['t']} {r['x'][:150]}")
    lines.append('')
open(os.path.join(D, 'spotcheck.txt'), 'w').write('\n'.join(lines) + '\n')
json.dump(S, open(os.path.join(D, 'summary.json'), 'w'), indent=1, default=str)
for rid, label, keys in ROWS:
    a = S[rid]['ascended']
    print(rid, label, '| km', a.get('km', {}).get('n_at_risk'), a.get('km', {}).get('n_events'), a.get('km', {}).get('plateau'),
          a.get('km', {}).get('cond'), '| end', a.get('end_state', {}).get('share'), '| cov80', a.get('cov80', {}).get('share'),
          '| dumplog bribe', a.get('dumplog_first_bribe'))
