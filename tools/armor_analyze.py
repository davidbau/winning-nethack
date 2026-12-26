#!/usr/bin/env python3
"""Summaries over the armor ledger: coverage, keep vs try-on, special-item timing, exchange chains,
hierarchy by stage, weapon swaps.  usage: armor_analyze.py LED.json OUT.json"""
import json, sys, collections, statistics, random, re
led = json.load(open(sys.argv[1]))
S = [g for g in led if g.get('n_snap')]
ARM = ('body', 'cloak', 'shirt', 'helm', 'gloves', 'boots', 'shield')
def med(v):
    v = [x for x in v if x is not None]
    return round(statistics.median(v)) if v else None
random.seed(5)
def ci_med(vals_by_acct, B=400):
    """account-resampled interval for the median: resample accounts, pool their values."""
    accts = list(vals_by_acct)
    if len(accts) < 4: return None
    meds = []
    for _ in range(B):
        pool = []
        for a in random.choices(accts, k=len(accts)): pool += vals_by_acct[a]
        if pool: meds.append(statistics.median(pool))
    meds.sort(); return [round(meds[int(.1 * len(meds))]), round(meds[int(.9 * len(meds))])]
out = {}
# ---- coverage
cov = {}
for c in ('asc', 'near'):
    G = [g for g in led if g['cls'] == c]; Sg = [g for g in G if g.get('n_snap')]
    gaps = []
    cov[c] = {'games': len(G), 'with_snapshots': len(Sg), 'start_le_300': sum(1 for g in Sg if g['first_T'] <= 300),
              'start_le_3000': sum(1 for g in Sg if g['first_T'] <= 3000), 'ends_in_last_10pct': sum(1 for g in Sg if g['last_T'] >= 0.9 * g['turns']),
              'median_snapshots': med([g['n_snap'] for g in Sg]), 'median_span': med([g['last_T'] - g['first_T'] for g in Sg])}
out['coverage'] = cov
# ---- keep vs try-on, per slot
kt = {}
for c in ('asc', 'near'):
    for s in ARM:
        n_k = n_t = n_u = 0
        for g in S:
            if g['cls'] != c: continue
            for st in g['slots'].get(s, []):
                if st['left_cens']: continue
                if st['kept'] is None: n_u += 1
                elif st['kept']: n_k += 1
                else: n_t += 1
        kt.setdefault(s, {})[c] = {'kept': n_k, 'tryon': n_t, 'unknown': n_u}
out['keep_vs_tryon'] = kt
# try-on reasons and situational items
reason = collections.Counter(); names_try = collections.Counter(); sit_items = collections.Counter()
ex_try = []
for g in S:
    for s, sts in g['slots'].items():
        if s not in ARM: continue
        cnt = collections.Counter(st['name'] for st in sts if st['tryon'])
        for st in sts:
            if st['left_cens'] or not st['tryon']: continue
            names_try[(s, st['name'])] += 1
            raw = st['raw']
            if cnt[st['name']] >= 3: r = 'situational (same item swapped in 3+ times)'; sit_items[(s, st['name'])] += 1
            elif re.search(r'\bcursed\b', raw): r = 'cursed'
            elif (st['ench0'] or 0) < 0: r = 'negative enchantment'
            elif st.get('back_to'): r = 'tried, then the old piece came back'
            else: r = 'tried, then removed with no old piece back'
            reason[r] += 1
            if len(ex_try) < 400: ex_try.append([g['name'], g['cls'], s, st['name'], st['t_on'], st['d'], r])
out['tryon_reasons'] = reason.most_common(); out['tryon_names'] = names_try.most_common(25); out['situational'] = sit_items.most_common(15)
tot_on = sum(v for s in kt.values() for c in s.values() for v in (c['kept'], c['tryon'], c['unknown']))
tot_try = sum(c['tryon'] for s in kt.values() for c in s.values())
out['tryon_share'] = [tot_try, tot_on]
# ---- special items: ever kept + timing
items = collections.defaultdict(lambda: {'asc': {'ever': set(), 'T': [], 'D': [], 'XL': [], 'by_acct': collections.defaultdict(list), 'early_T': []}, 'near': {'ever': set(), 'T': [], 'D': [], 'XL': [], 'by_acct': collections.defaultdict(list), 'early_T': []}})
for g in S:
    c = g['cls']
    for s in ARM:
        seen = set()
        for st in g['slots'].get(s, []):
            if not st['kept']: continue
            nm = st['name']; rec = items[(s, nm)][c]
            rec['ever'].add((g['name'], g['start']))
            if nm in seen or st['left_cens']: continue
            seen.add(nm)
            rec['T'].append(st['t_on']); rec['D'].append(st['d']); rec['XL'].append(st['xl'])
            rec['by_acct'][g['name']].append(st['t_on'])
            if g['first_T'] <= 3000: rec['early_T'].append(st['t_on'])
N = {c: sum(1 for g in S if g['cls'] == c) for c in ('asc', 'near')}
tab = []
for (s, nm), v in items.items():
    a, n = v['asc'], v['near']
    if len(a['ever']) + len(n['ever']) < 8: continue
    tab.append({'slot': s, 'item': nm,
                'asc_games': len(a['ever']), 'near_games': len(n['ever']),
                'asc_pct': round(100 * len(a['ever']) / N['asc']), 'near_pct': round(100 * len(n['ever']) / N['near']),
                'asc_first_T_median': med(a['T']), 'asc_first_T_n': len(a['T']), 'asc_T_interval': ci_med(a['by_acct']),
                'asc_early_T_median': med(a['early_T']), 'asc_early_n': len(a['early_T']),
                'asc_D_median': med(a['D']), 'asc_XL_median': med(a['XL']),
                'near_first_T_median': med(n['T']), 'near_first_T_n': len(n['T']), 'near_T_interval': ci_med(n['by_acct']),
                'near_early_T_median': med(n['early_T']), 'near_early_n': len(n['early_T']),
                'near_D_median': med(n['D']), 'near_XL_median': med(n['XL'])})
tab.sort(key=lambda r: (ARM.index(r['slot']), -r['asc_games'] - r['near_games']))
out['special_items'] = tab; out['n_games'] = N
# ---- exchange chains (kept -> kept in slot)
ch = collections.defaultdict(lambda: collections.Counter()); chA = collections.defaultdict(lambda: collections.Counter())
first_item = collections.defaultdict(collections.Counter)
for g in S:
    for s in ARM:
        for st in g['slots'].get(s, []):
            if st['kept'] and st['replaced'] and st['replaced'] != st['name']:
                ch[s][(st['replaced'], st['name'])] += 1
                if g['cls'] == 'asc': chA[s][(st['replaced'], st['name'])] += 1
out['exchanges'] = {s: [[a, b, n, chA[s][(a, b)]] for (a, b), n in ch[s].most_common(14)] for s in ARM}
# direction: how often A->B vs B->A
dirn = []
for s in ARM:
    seen = set()
    for (a, b), n in ch[s].items():
        if (b, a) in seen or (a, b) in seen: continue
        seen.add((a, b)); m = ch[s].get((b, a), 0)
        if n + m >= 5: dirn.append([s, a, b, n, m])
dirn.sort(key=lambda r: -(r[3] + r[4]))
out['directions'] = dirn[:30]
# ---- by stage: which item is worn (kept) in each slot at turn bins
BINS = [(0, 1000), (1000, 3000), (3000, 8000), (8000, 20000), (20000, 40000), (40000, 400000)]
stage = {}
for c in ('asc', 'near'):
    for s in ARM:
        for lo, hi in BINS:
            cnt = collections.Counter(); ng = 0
            for g in S:
                if g['cls'] != c: continue
                ts = [t for t in g['snapT'] if lo <= t < hi]
                if not ts: continue
                cur = None; best = 0
                for st in g['slots'].get(s, []):
                    if st['kept'] is False: continue
                    ov = min(hi, st['t_first'] + st['tenure']) - max(lo, st['t_first'])
                    if ov > best: best = ov; cur = st['name']
                ng += 1; cnt[cur or '(none seen worn)'] += 1
            stage.setdefault(s, {}).setdefault(c, {})[f'{lo}-{hi}'] = [ng, cnt.most_common(5)]
out['stage'] = stage
# ---- weapons
ENDWEP_SKIP = ('pick-axe', 'dwarvish mattock', 'lamp', 'corpse', 'tin', 'towel', 'wand', 'candle')
wch = collections.Counter(); wchA = collections.Counter(); wfirst = collections.defaultdict(lambda: {'asc': [], 'near': []})
wkept = {'asc': collections.Counter(), 'near': collections.Counter()}
for g in S:
    prev = None; seen = set()
    for w in g['weapons']:
        if any(k in w['nm'] for k in ENDWEP_SKIP): continue
        ten = w['last'] - w['t_first']
        if ten < 300 and w is not g['weapons'][-1]: continue
        wkept[g['cls']][w['nm']] += 1 if w['nm'] not in seen else 0
        if w['nm'] not in seen:
            wfirst[w['nm']][g['cls']].append(w['t_first'])
            seen.add(w['nm'])
        if prev and prev != w['nm']:
            wch[(prev, w['nm'])] += 1
            if g['cls'] == 'asc': wchA[(prev, w['nm'])] += 1
        prev = w['nm']
out['weapon_exchanges'] = [[a, b, n, wchA[(a, b)]] for (a, b), n in wch.most_common(25)]
out['weapon_kept_games'] = {c: wkept[c].most_common(20) for c in wkept}
out['weapon_first_T'] = {k: {c: [len(v[c]), med(v[c])] for c in v} for k, v in wfirst.items() if len(v['asc']) + len(v['near']) >= 8}
json.dump(out, open(sys.argv[2], 'w'), indent=1, default=list)
print('ok', len(tab), 'special rows; try-on share', out['tryon_share'])
