#!/usr/bin/env python3
"""Why ybc does not buy protection: an offline funnel per role (teleport #4180, rollout step 1).

Inputs per role: ROOT/<role>.jsonl (ybc-play records) and ROOT/<role>/<seed>.log (the trace, or an extract
that keeps the soko-, prot-, town-after-soko, gold-bag-census and message lines).

Everything is recomputed from the record's 25-turn samples and the trace's controller lines. The admission
guards (ybc/policy/protection_policy.c) were not traced in these runs (YBC_STRATEGY_TRACE off), so the
"first failing guard" below is a recomputation from sampled inputs, and cooldown, declined-gold and trip
count are not known. Controller lines do not establish a purchase; only the priest's reward line does.
"""
import json, re, sys, os, bisect, collections
ROOT = sys.argv[1]
ROLES = [('val', 'Valkyrie'), ('wiz', 'Wizard'), ('arc', 'Archeologist'), ('mon', 'Monk')]
MSG = re.compile(r'^n (\d+) message (?:\(screen\) )?(.*)$')
REWARD = re.compile(r'rewarded for thy devotion')
OTHERPAY = re.compile(r'selfless generosity|pious individual|thank thee for thy contribution|Cheapskate|regret thine')
out = {}
for key, role in ROLES:
    C = collections.Counter(); ex = collections.defaultdict(list)
    for l in open(f'{ROOT}/{key}.jsonl'):
        g = json.loads(l); seed = g['seed']; C['games'] += 1
        tr = g['heroTrajectory']; fi = {f: i for i, f in enumerate(tr['fields'])}
        S = tr['samples']; ST = [s[fi['turn']] for s in S]
        def at(t):
            i = bisect.bisect_right(ST, t) - 1
            return S[max(i, 0)]
        town_t = min([m[0] for m in g['analysis']['milestones'] if m[2] == 'reached Minetown'] or [10**9])
        mines_t = min([m[0] for m in g['analysis']['milestones'] if m[2] == 'entered Mines'] or [10**9])
        reviews = []; starts = []; ends = []; intone = []; offer = []; reward = []; otherpay = []; census = []
        tas = []
        for line in open(f'{ROOT}/{key}/{seed}.log', errors='replace'):
            p = line.split()
            if not p: continue
            if p[0] == 'soko-mines-review':
                kv = dict(x.split('=') for x in p[2:]); reviews.append((int(p[1]), int(kv['town']), int(kv['done'])))
            elif p[0] == 'prot-trip-start':
                kv = dict(x.split('=') for x in p[3:]); starts.append((int(p[1]), int(kv['gold']), int(kv['xl']), int(kv['prot']), p[2]))
            elif p[0] in ('prot-trip-done', 'prot-trip-abort'):
                ends.append((int(p[1]), p[0][10:], ' '.join(p[2:])))
            elif p[0] == 'town-after-soko': tas.append(int(p[1]))
            elif p[0] == 'gold-bag-census':
                kv = dict(x.split('=') for x in p[2:] if '=' in x); census.append((int(p[1]), int(kv.get('bagged', 0)), int(kv.get('pick', 0))))
            elif p[0] == 'n':
                m = MSG.match(line)
                if not m: continue
                t = int(m.group(1)); x = m.group(2)
                if 'intones' in x: intone.append(t)
                elif 'will you offer' in x: offer.append(t)
                elif REWARD.search(x): reward.append(t)
                elif OTHERPAY.search(x): otherpay.append((t, x[:40]))
        CT = [c[0] for c in census]
        def bagged(t):
            i = bisect.bisect_right(CT, t) - 1
            return census[i][1] if i >= 0 else 0
        def pick(t):
            i = bisect.bisect_right(CT, t) - 1
            return census[i][2] if i >= 0 else 0
        priest_t = min(intone or [10**9])
        if mines_t < 10**9: C['entered the Mines (record)'] += 1
        if town_t < 10**9: C['reached Minetown (record)'] += 1
        if intone: C['greeted by a temple priest'] += 1
        # funding at the samples
        peak = 0; funded = fundedb = funded_town = funded_priest = f300 = False; firstfail = None; n_f = 0
        fails = collections.Counter()
        for s in S:
            t, gold, xl, ac, hpm, dnum, dl = (s[fi[k]] for k in ('turn', 'gold', 'xpLevel', 'ac', 'hpMax', 'dnum', 'dlevel'))
            peak = max(peak, xl)
            if gold >= 300 * peak: f300 = True
            if gold + bagged(t) >= 400 * max(xl, 1): fundedb = True
            if gold >= 400 * max(xl, 1):
                funded = True; n_f += 1
                known = t >= town_t
                if known: funded_town = True
                if t >= priest_t: funded_priest = True
                if xl < 4: why = 'XL below 4'
                elif hpm < 45: why = 'max HP below 45'
                elif ac > 5: why = 'AC above 5'
                elif not known and dnum != 0: why = 'town unknown, not in the main dungeon'
                elif not known and dl > 15: why = 'town unknown, below Dlvl 15'
                elif not known and xl > 14: why = 'town unknown, XL above 14'
                elif known and xl > 16: why = 'town known, XL above 16'
                elif known and dnum == 0 and dl > 22: why = 'town known, below Dlvl 22'
                elif known and dnum not in (0, 2): why = 'town known, in another branch'
                else: why = 'all sampled guards pass'
                fails[why] += 1
        if f300: C['ever loose gold >= 300 x peak XL'] += 1
        if funded: C['ever loose gold >= 400 x XL (the first-trip price guard)'] += 1
        if fundedb: C['ever loose + bagged gold >= 400 x XL'] += 1
        if funded_town: C['funded at a sample after reaching Minetown'] += 1
        if funded_priest: C['funded at a sample after a priest greeting'] += 1
        if funded and fails['all sampled guards pass']: C['funded and every sampled guard passes at some sample'] += 1
        if starts: C['heroes with a protection trip start'] += 1
        C['protection trip starts'] += len(starts)
        if funded and fails['all sampled guards pass'] and not starts:
            C['.. of those, no trip start'] += 1; ex['pass-nostart'].append((seed, fails['all sampled guards pass']))
        if funded and not fails['all sampled guards pass']:
            C['funded but a sampled guard fails at every funded sample'] += 1
            C['   first cause: ' + fails.most_common(1)[0][0]] += 1
        # trips
        for i, (t0, gold, xl, prot, where) in enumerate(starts):
            t1 = starts[i + 1][0] if i + 1 < len(starts) else 10**9
            e = [x for x in ends if t0 <= x[0] < t1]
            tend = e[0][0] if e else min(t1, g['turns'])
            arrived = any(t0 <= t <= tend for t in intone) or (town_t <= tend and any(t0 <= s[fi['turn']] <= tend and s[fi['dnum']] == 2 for s in S))
            inmines = any(t0 <= s[fi['turn']] <= tend and s[fi['dnum']] == 2 for s in S)
            C['trip: reached the Mines during it'] += inmines
            C['trip: priest greeting during it'] += any(t0 <= t <= tend for t in intone)
            C['trip: offer prompt during it'] += any(t0 <= t <= tend for t in offer)
            C['trip: reward line during it (protection gained)'] += any(t0 <= t <= tend + 5 for t in reward)
            C['trip: other priest answer (no gain)'] += any(t0 <= t <= tend + 5 for t, _ in otherpay)
            C['trip end: ' + (e[0][1] + (' ' + e[0][2].split()[0] if e[0][1] == 'abort' else '') if e else ('death' if g.get('stopReason') == 'death' and t1 == 10**9 else 'none recorded'))] += 1
            if e and e[0][1] == 'done':
                m = re.search(r'prot=(\d+)', e[0][2]); g1 = re.search(r'gold=(\d+)', e[0][2])
                C['trip done: protection ' + ('up' if m and int(m.group(1)) > prot else 'not up')] += 1
                if m and int(m.group(1)) <= prot and g1: ex['done-nogain'].append((seed, t0, gold, int(g1.group(1))))
        if reward: C['heroes with a reward line (protection bought)'] += 1
        C['reward lines'] += len(reward)
        if offer: C['heroes with an offer prompt'] += 1
        # reviews
        if reviews: C['heroes with a Sokoban-exit review'] += 1
        for j, (t, town, done) in enumerate(reviews):
            C['reviews'] += 1
            C['review: ' + ('Sokoban complete' if done else 'partial Sokoban')] += 1
            s = at(t); gold = s[fi['gold']] + 0; xl = max(s[fi['xpLevel']], 1); need = 400 * xl
            C['review: town known' if town > 0 else 'review: town unknown'] += 1
            C['review: priest greeted before'] += any(x <= t for x in intone)
            r = (gold + bagged(t)) / need
            C['review: gold (loose + bagged) / price ' + ('>= 1' if r >= 1 else '0.5-1' if r >= .5 else '0.25-0.5' if r >= .25 else '< 0.25')] += 1
            C['review: pick held (last census)'] += pick(t) > 0
            tn = reviews[j + 1][0] if j + 1 < len(reviews) else 10**9
            ps = [x for x in starts if t <= x[0] < tn]; ts = [x for x in tas if t <= x < tn]
            C['review window: protection trip start'] += bool(ps)
            C['review window: town-after-soko start'] += bool(ts)
            if r >= 1 and not ps: C['review funded, no protection start in window'] += 1; ex['funded-review-nostart'].append((seed, t, town, gold, xl))
            if j + 1 == len(reviews):
                C['last review, then: ' + ('died' if g.get('stopReason') == 'death' else 'run limit')] += 1
    out[key] = C
    for k, v in ex.items(): print(key, k, v[:12])
keys = []
for k in out:
    for x in out[k]:
        if x not in keys: keys.append(x)
order = sorted(keys, key=lambda x: (x.startswith('review') or x.startswith('last review') or x.startswith('heroes with a Sokoban'), x.startswith('trip'), keys.index(x)))
print('%-70s %6s %6s %6s %6s %6s' % ('', 'val', 'wiz', 'arc', 'mon', 'all'))
for k in order:
    v = [out[r][k] for r, _ in ROLES]
    print('%-70s %6d %6d %6d %6d %6d' % (k, *v, sum(v)))
