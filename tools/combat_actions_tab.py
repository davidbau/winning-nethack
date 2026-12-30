#!/usr/bin/env python3
"""Tables for tools/combat_actions_scan.py: account-resampled 90% intervals, catalog per verb and item, timing and
outcome of the main items, the in-line analysis for ranged attacks, the ranking of strong against ordinary, and the
markdown.  Rows come from `combat_actions_scan.py extract`.

Intervals: accounts are resampled with replacement (1,000 draws, fixed seed), every row of a drawn account kept,
5th and 95th percentile of the statistic.  "NOT DIFFERENT" = the strong and ordinary intervals overlap.
"""
import collections, json, os, re, sys
import numpy as np

B = 1000
GROUPS = ('ascended', 'near', 'strong', 'ordinary', 'ybc')
RANGED_V = ('throw', 'fire', 'zap', 'cast')
RAY_FAMS = {'magic missile', 'sleep', 'death', 'fire', 'cold', 'lightning', 'poison'}
UNRES = {'unresolved apply', 'directional tool', 'nothing happens', 'scroll (effect not shown)', 'zap, effect not shown',
         'directional', 'cast menu, no cast seen', 'cast, spell not identified', 'unresolved read', 'unresolved quaff',
         'unresolved missile', 'unresolved wield'}
DIRECTIONAL_SPELLS = ('force bolt', 'magic missile', 'sleep', 'fireball', 'cone of cold', 'finger of death', 'drain life',
                      'slow monster', 'cancellation', 'polymorph', 'teleport away', 'knock', 'wizard lock', 'dig',
                      'stone to flesh', 'turn undead', 'probing', 'make invisible')
RAY_SPELLS = ('magic missile', 'sleep', 'fireball', 'cone of cold', 'finger of death')
FIGHT = {  # apply families: plausibly about the fight / ambiguous / incidental
    'unicorn horn': 'fight', 'mirror': 'fight', 'camera': 'fight', 'whistle': 'fight', 'instrument': 'fight',
    'polearm': 'fight', 'stethoscope': 'fight', 'whip': 'fight', 'leash': 'fight', 'bag of tricks': 'fight',
    'blindfold/towel': 'ambiguous', 'digging tool': 'ambiguous', 'directional tool': 'ambiguous', 'wand (broken)': 'fight',
    'bag/sack/chest': 'incidental', 'lamp/candle': 'incidental', 'tinning kit': 'incidental', 'key/lock pick': 'incidental',
    'marker': 'incidental', 'bell': 'incidental', 'grease': 'incidental', 'figurine': 'incidental', 'crystal ball': 'incidental',
    'cancelled': 'cancelled', 'unresolved apply': 'unresolved', 'nothing happens': 'unresolved',
}


def load(path):
    pieces, rows = [], []
    for ln in open(path):
        r = json.loads(ln)
        if 'piece' in r: pieces.append(r)
        else: rows.append(r)
    return pieces, rows


def grp_of(g):
    return ['ascended', 'near', 'ordinary', 'ybc'] if False else g


def in_group(g, grp):
    return g == grp or (grp == 'strong' and g in ('ascended', 'near'))


def draws(A, seed):
    rng = np.random.default_rng(seed)
    W = np.zeros((B, A))
    for b in range(B):
        W[b] = np.bincount(rng.integers(0, A, A), minlength=A)
    return W


def interval(S, num, den, scale=1.0):
    """point, lo, hi of scale*sum(num)/sum(den) over account draws; S = (B, K) resampled sums, point from caller."""
    with np.errstate(divide='ignore', invalid='ignore'):
        v = scale * S[:, num] / S[:, den]
    v = v[np.isfinite(v)]
    if len(v) < B * 0.5: return None
    return float(np.percentile(v, 5)), float(np.percentile(v, 95))


def fam_key(r):
    return r['v'] + ' | ' + r['fam']


def lab_key(r):
    return r['v'] + ' | ' + r['fam'] + ' | ' + r['lab']


def verb_key(r):
    return r['v']


class Group:
    """Per-account sums for one comparison group."""
    def __init__(self, name, pieces, rows):
        self.name = name
        self.pieces = [p for p in pieces if in_group(p['piece']['group'], name)]
        self.rows = [r for r in rows if in_group(r['g'], name)]
        self.accts = sorted({p['piece']['account'] for p in self.pieces})
        self.ai = {a: i for i, a in enumerate(self.accts)}
        A = len(self.accts)
        self.E = np.zeros(A); self.T = np.zeros(A); self.U = np.zeros(A); self.UA = np.zeros(A)
        for p in self.pieces:
            i = self.ai[p['piece']['account']]
            self.E[i] += p['episodes']; self.T[i] += p['turns']
        self.cells = {}                       # key -> (A, 3) neps, uniq, adj-uniq
        for r in self.rows:
            i = self.ai[r['acct']]
            self.U[i] += 1; self.UA[i] += (r['adj'] > 0)
            for k in (verb_key(r), fam_key(r), lab_key(r)):
                c = self.cells.get(k)
                if c is None: c = self.cells[k] = np.zeros((A, 3))
                c[i, 0] += r['neps']; c[i, 1] += 1; c[i, 2] += (r['adj'] > 0)
        self.W = draws(A, 11) if A else None

    def cell(self, key):
        c = self.cells.get(key)
        A = len(self.accts)
        if c is None: c = np.zeros((A, 3))
        tot = c[:, 1].sum()
        out = {'n': int(tot), 'n_adjacent': int(c[:, 2].sum()), 'accounts': int((c[:, 1] > 0).sum()),
               'top_account_share': round(float(c[:, 1].max() / tot), 3) if tot else None}
        M = np.column_stack([self.E, self.T, self.U, self.UA, c[:, 0], c[:, 1], c[:, 2]])
        S = self.W @ M
        s = M.sum(0)
        for name, num, den, scale in (('per100ep', 4, 0, 100.0), ('per1000t', 5, 1, 1000.0), ('share', 5, 2, 1.0),
                                      ('per100ep_adjacent', 6, 0, 100.0), ('per1000t_adjacent', 6, 1, 1000.0)):
            pt = scale * s[num] / s[den] if s[den] else None
            iv = interval(S, num, den, scale)
            out[name] = [None if pt is None else round(pt, 4), None if iv is None else round(iv[0], 4), None if iv is None else round(iv[1], 4)]
        return out


def ratio_table(rows_by_acct, cols, W, den=0):
    """rows_by_acct: {acct: np vector}; returns {col: [pt, lo, hi]} of col/den."""
    accts = sorted(rows_by_acct)
    M = np.array([rows_by_acct[a] for a in accts])
    S = W @ M if W is not None and W.shape[1] == len(accts) else draws(len(accts), 5) @ M
    s = M.sum(0)
    out = {}
    for c in cols:
        if not s[den]: out[c] = None; continue
        iv = interval(S, c, den)
        out[c] = [round(float(s[c] / s[den]), 3)] + ([round(iv[0], 3), round(iv[1], 3)] if iv else [None, None])
    return out


def timing(rows, accts_all):
    """Timing and outcome shares for one set of rows: first 3 turns, HP band, crowd, stage, XL band, and what follows."""
    cols = ['n', 'first3', 'hp_low', 'hp_mid', 'hp_high', 'crowd', 'single', 'adjacent', 'D1', 'D2', 'D3', 'D4', 'D5',
            'X1', 'X2', 'X3', 'X4', 'killed5', 'left5', 'died5', 'dhp_sum', 'dhp_n']
    ix = {c: i for i, c in enumerate(cols)}
    by = collections.defaultdict(lambda: np.zeros(len(cols)))
    for r in rows:
        v = by[r['acct']]
        v[0] += 1; v[ix['first3']] += r['ept'] < 3
        if r['hp'] is not None and r['mhp']:
            f = r['hp'] / r['mhp']
            v[ix['hp_low' if f <= 1 / 3 else 'hp_mid' if f <= 2 / 3 else 'hp_high']] += 1
        v[ix['crowd']] += (r['adj'] >= 2 or r['ncrowd'] >= 2); v[ix['single']] += (r['adj'] < 2 and r['ncrowd'] < 2)
        v[ix['adjacent']] += r['adj'] > 0
        for n, b in zip(('D1', 'D2', 'D3', 'D4', 'D5'), ((1, 4), (5, 9), (10, 14), (15, 24), (25, 999))):
            v[ix[n]] += r['d'] is not None and b[0] <= r['d'] <= b[1]
        for n, b in zip(('X1', 'X2', 'X3', 'X4'), ((1, 5), (6, 9), (10, 13), (14, 99))):
            v[ix[n]] += r['xl'] is not None and b[0] <= r['xl'] <= b[1]
        v[ix['killed5']] += r['k5']; v[ix['left5']] += r['l5']; v[ix['died5']] += r['x5']
        if r['dhp'] is not None: v[ix['dhp_sum']] += r['dhp']; v[ix['dhp_n']] += 1
    if not by: return None
    accts = sorted(by)
    M = np.array([by[a] for a in accts]); W = draws(len(accts), 3); S = W @ M; s = M.sum(0)
    out = {'n': int(s[0]), 'accounts': len(accts)}
    for c in cols[1:20]:
        iv = interval(S, ix[c], 0)
        out[c] = [round(float(s[ix[c]] / s[0]), 3)] + ([round(iv[0], 3), round(iv[1], 3)] if iv else [None, None])
    iv = interval(S, ix['dhp_sum'], ix['dhp_n'])
    out['dhp_mean'] = [round(float(s[ix['dhp_sum']] / s[ix['dhp_n']]), 3) if s[ix['dhp_n']] else None] + ([round(iv[0], 3), round(iv[1], 3)] if iv else [None, None])
    out['dhp_n'] = int(s[ix['dhp_n']])
    return out


def ranged_class(r):
    v, fam, lab = r['v'], r['fam'], r['lab']
    if v in ('throw', 'fire'):
        base = {'dagger / knife': 'daggers and knives', 'dart': 'darts', 'arrow': 'arrows', 'crossbow bolt': 'crossbow bolts',
                'spear / javelin': 'spears and javelins', 'rock / gem / stone': 'rocks, gems, stones',
                'returning (boomerang, aklys)': 'aklys or boomerang', 'shuriken': 'shuriken'}.get(fam)
        if base is None: return None if fam.startswith('unresolved') else 'other thrown'
        return ('fired: ' if v == 'fire' else 'thrown: ') + base
    if v == 'zap':
        if fam in RAY_FAMS: return 'wand: ray (' + fam + ')'
        if fam in ('striking', 'slow monster', 'speed monster', 'undead turning', 'polymorph', 'cancellation', 'teleportation',
                   'make invisible', 'digging', 'probing', 'opening/locking'): return 'wand: non-ray (' + fam + ')'
        if fam.startswith('by inventory'): return 'wand: type from inventory'
        return None
    if v == 'cast' and fam.startswith('spell: '):
        sp = lab.replace(' (failed cast)', '')
        if sp in RAY_SPELLS: return 'spell: ray (' + sp + ')'
        if sp in DIRECTIONAL_SPELLS or sp == 'striking': return 'spell: directional, not a ray (' + sp + ')'
    return None


def tabulate(rows_path, out_path):
    pieces, rows = load(rows_path)
    groups = {g: Group(g, pieces, rows) for g in GROUPS}
    out = {'meta': {g: {'accounts': len(groups[g].accts), 'pieces': len(groups[g].pieces), 'episodes': int(groups[g].E.sum()),
                         'turns': int(groups[g].T.sum()), 'actions': int(groups[g].U.sum()),
                         'actions_adjacent': int(groups[g].UA.sum())} for g in GROUPS}}
    keys = collections.Counter()
    for g in ('strong', 'ordinary'):
        for k, c in groups[g].cells.items(): keys[k] += c[:, 1].sum()
    out['catalog'] = {}
    for k, n in keys.items():
        if n < 15 and not k.count('|') < 2: continue
        out['catalog'][k] = {g: groups[g].cell(k) for g in GROUPS}
    # resolution
    res = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.Counter()))
    for r in rows:
        if r['v'] not in ('apply', 'zap', 'read', 'quaff', 'throw', 'fire', 'cast', 'wield', 'xswap'): continue
        for g in ('strong', 'ordinary', 'ybc'):
            if in_group(r['g'], g):
                c = res[g][r['v']]
                c['n'] += 1
                unres = r['how'] == 'none' or r['fam'] in UNRES or r['fam'].startswith('unresolved')
                c['resolved'] += not unres
                c['by_' + r['how']] += 1
                c['cancelled'] += r['fam'] == 'cancelled'
    out['resolution'] = {g: {v: dict(c) for v, c in d.items()} for g, d in res.items()}
    # timing
    fam_rows = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        for g in ('strong', 'ordinary'):
            if in_group(r['g'], g):
                fam_rows[fam_key(r)][g].append(r); fam_rows[r['v']][g].append(r)
                if r['v'] == 'apply' and r['fam'] == 'digging tool':
                    fam_rows['apply | digging tool ' + r['sub']][g].append(r)
    out['timing'] = {}
    for k, d in fam_rows.items():
        if len(d['strong']) + len(d['ordinary']) < 60: continue
        out['timing'][k] = {g: timing(d[g], None) for g in ('strong', 'ordinary') if len(d[g]) >= 25}
    # apply: about the fight
    ap = {}
    for g in ('ascended', 'near', 'strong', 'ordinary', 'ybc'):
        cnt = collections.Counter(); adjc = collections.Counter(); byacct = collections.defaultdict(collections.Counter)
        for r in groups[g].rows:
            if r['v'] != 'apply': continue
            cls = FIGHT.get(r['fam'], 'other tool' if not r['fam'].startswith('by inventory') else 'unresolved')
            if r['fam'] == 'digging tool' and r['sub'] == 'down' and r['adj'] > 0: cls = 'fight'
            cnt[cls] += 1; byacct[r['acct']][cls] += 1
            if r['adj'] > 0: adjc[cls] += 1
        tot = sum(cnt.values()); acc = sorted(byacct)
        res_ = {'n': tot, 'n_adjacent': sum(adjc.values())}
        if tot:
            M = np.array([[sum(byacct[a].values())] + [byacct[a][c] for c in ('fight', 'ambiguous', 'incidental', 'cancelled', 'unresolved', 'other tool')] for a in acc], float)
            S = draws(len(acc), 9) @ M
            for i, c in enumerate(('fight', 'ambiguous', 'incidental', 'cancelled', 'unresolved', 'other tool'), 1):
                iv = interval(S, i, 0)
                res_[c] = [round(cnt[c] / tot, 3)] + ([round(iv[0], 3), round(iv[1], 3)] if iv else [None, None])
        res_['adjacent_share_of_all'] = round(sum(adjc.values()) / tot, 3) if tot else None
        res_['adjacent_breakdown'] = {c: adjc[c] for c in adjc}
        ap[g] = res_
    out['apply_split'] = ap
    out['line'] = line_section(pieces, rows)
    out['decisions'] = decision_mix(pieces)
    json.dump(out, open(out_path, 'w'), indent=1)
    print('wrote', out_path)


def decision_mix(pieces):
    d = {}
    for g in ('ascended', 'near', 'strong', 'ordinary', 'ybc'):
        c = collections.Counter()
        for p in pieces:
            if in_group(p['piece']['group'], g):
                for k, v in p['decisions'].items(): c[k] += v
        tot = sum(c.values())
        d[g] = {k: round(v / tot, 3) for k, v in c.most_common()} if tot else {}
        d[g]['n'] = tot
    return d


def share_ci(by_acct, num_cols, den_cols):
    """by_acct: {acct: vector}; share = sum(num cols)/sum(den cols)."""
    accts = sorted(by_acct)
    if not accts: return None
    M = np.array([by_acct[a] for a in accts], float)
    S = draws(len(accts), 21) @ M; s = M.sum(0)
    nd = s[den_cols].sum()
    if not nd: return None
    pt = s[num_cols].sum() / nd
    with np.errstate(divide='ignore', invalid='ignore'):
        v = S[:, num_cols].sum(1) / S[:, den_cols].sum(1)
    v = v[np.isfinite(v)]
    return [round(float(pt), 3), round(float(np.percentile(v, 5)), 3), round(float(np.percentile(v, 95)), 3), int(nd)]


def line_section(pieces, rows):
    out = {}
    for g in ('strong', 'ordinary', 'ybc'):
        gp = [p for p in pieces if in_group(p['piece']['group'], g)]
        gr = [r for r in rows if in_group(r['g'], g)]
        sec = {}
        # (a) ranged attacks: in line or not, by class
        cls_rows = collections.defaultdict(lambda: collections.defaultdict(lambda: np.zeros(5)))
        allr = collections.defaultdict(lambda: np.zeros(3))
        for r in gr:
            if r['v'] not in RANGED_V or not r['hasP']: continue
            c = ranged_class(r)
            if c is None: continue
            for k in (c, 'ALL'):
                cls_rows[k][r['acct']] += [1, r['inl'], r['adj'] > 0, r['adj'] == 0, r['inl'] and r['adj'] == 0]
        sec['ranged_in_line'] = {}
        for k, d in cls_rows.items():
            n = sum(v[0] for v in d.values())
            if n < 20: continue
            sec['ranged_in_line'][k] = {'n': int(n), 'in_line': share_ci(d, [1], [0]), 'hostile_adjacent': share_ci(d, [2], [0]), 'in_line_none_adjacent': share_ci(d, [4], [3])}
        # distance of the first ranged attack in each episode
        first = {}
        for r in gr:
            if r['v'] in RANGED_V and r['hasP'] and ranged_class(r) is not None:
                key = (r['p'], r['eps'], r['psp'])
                if key not in first or r['t'] < first[key]['t']: first[key] = r
        dist = collections.Counter(); byacct = collections.defaultdict(lambda: np.zeros(6))
        for r in first.values():
            dd = r['dist']
            if dd is None: continue
            b = 0 if dd == 1 else 1 if dd <= 3 else 2 if dd <= 5 else 3
            byacct[r['acct']] += [1] + [1 if i == b else 0 for i in range(4)] + [r['adj'] > 0]
            dist[dd] += 1
        sec['first_ranged'] = {'n': int(sum(dist.values())), 'distance_counts': dict(sorted(dist.items())),
                               'distance_1': share_ci(byacct, [1], [0]), 'distance_2_3': share_ci(byacct, [2], [0]),
                               'distance_4_5': share_ci(byacct, [3], [0]), 'distance_6_plus': share_ci(byacct, [4], [0]),
                               'hostile_adjacent': share_ci(byacct, [5], [0]),
                               'median_distance': float(np.median(list(r['dist'] for r in first.values() if r['dist'] is not None))) if first else None}
        # (b) what the hero does next, by state; (c) ranged within 3 turns after waiting or stepping
        nxt = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.Counter()))
        for p in gp:
            a = p['piece']['account']
            for state, opt, nx, flag, inl, n in p['lines']:
                if flag == 0:
                    nxt[(state, opt)][a][nx] += n
                else:
                    nxt[('C', state, opt, nx)][a][('r3', flag, inl)] += n
        order = ['ranged', 'melee', 'wait_other', 'step_line', 'step_other', 'other_action']
        sec['next_action'] = {}
        for (state, opt), d in [(k, v) for k, v in nxt.items() if k[0] != 'C']:
            by = {a: np.array([c[o] for o in order], float) for a, c in d.items()}
            n = int(sum(v.sum() for v in by.values()))
            if n < 30: continue
            sec['next_action'][f'{state} | ranged option {"known" if opt else "not seen"}'] = {
                'n': n, **{o: share_ci(by, [i], list(range(len(order)))) for i, o in enumerate(order)}}
        sec['after_wait_or_step'] = {}
        for k, d in nxt.items():
            if k[0] != 'C': continue
            _, state, opt, nx = k
            by = {a: np.array([c[('r3', 1, 1)] + c[('r3', 1, 2)] + c[('r3', 2, 0)], c[('r3', 1, 1)] + c[('r3', 1, 2)], c[('r3', 1, 2)]], float)
                  for a, c in d.items()}
            n = int(sum(v[0] for v in by.values()))
            if n < 30: continue
            sec['after_wait_or_step'][f'{nx} | ranged option {"known" if opt else "not seen"}'] = {
                'n': n, 'ranged_within_3': share_ci(by, [1], [0]), 'of_which_in_line': share_ci(by, [2], [1])}
        out[g] = sec
    return out


# ------------------------------------------------------------------------------------------------ markdown
def f(v, nd=1, pct=False):
    if v is None: return '-'
    return ('%.0f%%' % (100 * v)) if pct else ('%.*f' % (nd, v))


def ci(c, nd=1, pct=False, scale=1.0):
    if not c or c[0] is None: return '-'
    if c[1] is None: return f(c[0] * scale, nd, pct)
    return '%s [%s-%s]' % (f(c[0] * scale, nd, pct), f(c[1] * scale, nd, pct), f(c[2] * scale, nd, pct))


def overlap(a, b):
    if not a or not b or a[1] is None or b[1] is None: return True
    return not (a[2] < b[1] or b[2] < a[1])


def verdict(strong, ord_):
    if strong['n'] < 10 and ord_['n'] < 10: return 'too few'
    if overlap(strong['per1000t'], ord_['per1000t']): return 'NOT DIFFERENT'
    return 'strong more' if strong['per1000t'][0] > ord_['per1000t'][0] else 'ordinary more'


def report(json_path, md_path):
    d = json.load(open(json_path))
    import combat_actions_report as rep
    open(md_path, 'w').write(rep.render(d))
    print('wrote', md_path)


if __name__ == '__main__':
    {'tabulate': tabulate, 'report': report}[sys.argv[1]](*sys.argv[2:])
