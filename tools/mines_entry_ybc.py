#!/usr/bin/env python3
"""ybc in the Mines (teleport #3956, for the early Mines goal on #4180): deaths there by entry turn, level and
killer; the hero at entry, for those who died within 1,000 turns against the rest; and how each stay ends.

usage: mines_entry_ybc.py ROLE PANEL_DIR ...   (PANEL_DIR.jsonl beside each; traces for the exit rule)
"""
import collections, json, re, statistics, sys
role = sys.argv[1]
def q(v):
    v = sorted(v)
    return [v[int((len(v) - 1) * p)] for p in (0.25, 0.5, 0.75)] if v else None
def bucket(t): return 'before 2,000' if t < 2000 else '2,000-3,000' if t < 3000 else 'later'
EXIT = re.compile(r'^(strategy|expedition-[a-z-]+|mines-[a-z-]+|pace-[a-z-]+|prot-trip-[a-z-]+|sokoban-[a-z-]+|descend-[a-z-]+|ascend-[a-z-]+|climb-[a-z-]+|stair-kite|flee-[a-z-]+|goal-[a-z-]+|trip-[a-z-]+|errand-[a-z-]+) (\d+)(.*)')
rows = []; stays = []; exits = collections.Counter(); exit_ex = collections.defaultdict(list)
for panel in sys.argv[2:]:
    for line in open(panel.rstrip('/') + '.jsonl'):
        g = json.loads(line); ht = g['heroTrajectory']; S = [dict(zip(ht['fields'], x)) for x in ht['samples']]
        died = bool(g.get('deathReason')) or g.get('stopReason') == 'death'
        m = [h for h in S if h['dnum'] == 2]
        r = {'race': g.get('race'), 'entered': bool(m), 'died': died, 'turns': g['turns'], 'killer': g.get('deathReason') or g.get('killer'),
             'end_mines': g.get('endDnum') == 2, 'end_dlevel': g.get('endDlevel')}
        if m:
            e = m[0]; r.update(entry=e['turn'], xl=e['xpLevel'], hpmax=e['hpMax'], ac=e['ac'], entry_dlevel=e['dlevel'])
            r['died_mines'] = died and r['end_mines']; r['died_mines_1000'] = r['died_mines'] and g['turns'] - e['turn'] <= 1000
        rows.append(r)
        # stays
        run = None; this = []
        for i, h in enumerate(S):
            if h['dnum'] == 2:
                if run is None: run = [h['turn'], h['turn'], h['dlevel'], h['dlevel']]; first = h
                run[1] = h['turn']; run[3] = max(run[3], h['dlevel']); lastm = h
            elif run is not None:
                this.append(run + ['left to dnum %d' % h['dnum'], h['turn'], lastm, first]); run = None
        if run is not None: this.append(run + ['died there' if died else 'game ended there', g['turns'], lastm, first])
        for st in this: stays.append((g['seed'], panel, st, len(this)))
print('==', role, 'games', len(rows), 'races', dict(collections.Counter(r['race'] for r in rows)))
ent = [r for r in rows if r['entered']]
print('entered the Mines', len(ent), '; died anywhere', sum(r['died'] for r in rows), '; died in the Mines', sum(r.get('died_mines', False) for r in ent), '; of those within 1,000 turns of entry', sum(r.get('died_mines_1000', False) for r in ent))
print('\n(1) by entry turn: entered / died in the Mines / within 1,000 turns of entry')
for b in ('before 2,000', '2,000-3,000', 'later'):
    v = [r for r in ent if bucket(r['entry']) == b]
    print('  %-13s %3d / %3d / %3d' % (b, len(v), sum(r['died_mines'] for r in v), sum(r['died_mines_1000'] for r in v)))
print('  by race:', {race: '%d entered, %d died in the Mines, %d within 1,000' % (len(v), sum(r['died_mines'] for r in v), sum(r['died_mines_1000'] for r in v)) for race in sorted(set(r['race'] for r in ent)) for v in [[r for r in ent if r['race'] == race]]})
print('  deaths in the Mines by level:', sorted(collections.Counter(r['end_dlevel'] for r in ent if r['died_mines']).items()))
print('  killers:', collections.Counter(re.sub(r'^(killed by |an? |the )+', '', r['killer'] or '?') for r in ent if r['died_mines']).most_common(14))
print('\n(2) at Mines entry: median [quartiles] XL / HP max / AC')
for name, v in (('died in the Mines within 1,000 turns', [r for r in ent if r['died_mines_1000']]), ('did not', [r for r in ent if not r['died_mines_1000']])):
    print('  %-38s n=%3d  XL %s  HPmax %s  AC %s' % (name, len(v), q([r['xl'] for r in v]), q([r['hpmax'] for r in v]), q([r['ac'] for r in v])))
print('  share dying within 1,000 turns by XL at entry:', {k: '%d of %d' % (sum(r['died_mines_1000'] for r in v), len(v)) for k, f in (('XL 1-3', lambda x: x <= 3), ('XL 4-5', lambda x: 4 <= x <= 5), ('XL 6-7', lambda x: 6 <= x <= 7), ('XL 8+', lambda x: x >= 8)) for v in [[r for r in ent if f(r['xl'])]]})
print('  by HP max at entry:', {k: '%d of %d' % (sum(r['died_mines_1000'] for r in v), len(v)) for k, f in (('under 30', lambda x: x < 30), ('30-44', lambda x: 30 <= x < 45), ('45-59', lambda x: 45 <= x < 60), ('60+', lambda x: x >= 60)) for v in [[r for r in ent if f(r['hpmax'])]]})
print('  by AC at entry:', {k: '%d of %d' % (sum(r['died_mines_1000'] for r in v), len(v)) for k, f in (('AC 6+', lambda x: x >= 6), ('AC 3-5', lambda x: 3 <= x <= 5), ('AC 0-2', lambda x: 0 <= x <= 2), ('below 0', lambda x: x < 0)) for v in [[r for r in ent if f(r['ac'])]]})
print('\n(3) stays in the Mines:', len(stays), 'by', len(set(s[0] for s in stays)), 'heroes; stays per hero q', q(list(collections.Counter(s[0] for s in stays).values())))
L = [s[2][1] - s[2][0] + 25 for s in stays]
print('  length in turns q', q(L), '; under 100:', sum(1 for x in L if x < 100), '; 100-499:', sum(1 for x in L if 100 <= x < 500), '; 500+:', sum(1 for x in L if x >= 500))
print('  how they end:', collections.Counter(s[2][4] for s in stays).most_common())
print('  deepest Mines level of the stay:', sorted(collections.Counter(s[2][3] for s in stays).items()))
print('  first stay only: length q', q([s[2][1] - s[2][0] + 25 for s in stays if s[2][0] == min(t[2][0] for t in stays if t[0] == s[0])]))
# the strategy that typed the '<' that left the Mines: the last "strategy NAME" line before that key, and the stair goal if one is printed
import os
fo = collections.Counter(); fl = collections.defaultdict(list); fd = collections.defaultdict(list); dwhy = collections.Counter(); dlen = collections.defaultdict(list); owner = collections.Counter(); olen = collections.defaultdict(list); goal = collections.Counter(); back = []
by_seed = collections.defaultdict(list)
for seed, panel, st, n in stays: by_seed[(panel, seed)].append(st)
for (panel, seed), sts in by_seed.items():
    ex = sorted([st for st in sts if st[4].startswith('left')], key=lambda st: st[5])
    if not ex: continue
    i = 0; strat = None; gs = None; found = None
    for l in open('%s/%d.log' % (panel, seed), errors='replace'):
        if i >= len(ex): break
        st = ex[i]
        if l.startswith('strategy '): strat = l.split()[1]; gs = None; continue
        w = l.split()
        if len(w) < 2 or not w[1].isdigit(): continue
        t = int(w[1])
        if w[0] == 'goal-stair' or w[0] == 'goal-stair-cross': gs = w[3:5]
        if w[0] in ('stair-kite', 'proactive-retreat', 'projectile-stair', 'hot-arrival-retreat', 'contact-escape', 'stair-separation') and t >= st[1] - 3: found = w[0] if found is None or found[0] == '?' else found
        if w[0] == 'n' and len(w) > 3 and w[2] == 'keys' and w[3] == '60' and st[1] <= t <= st[5]: found = found or ('?' + (strat or 'none') + ('' if not gs else ' goal'))
        if t > st[5]:
            k = (found or 'no < key seen').lstrip('?'); owner[k] += 1; olen[k].append(st[1] - st[0] + 25)
            if st is min(sts, key=lambda z: z[0]): fo[k] += 1; fl[k].append(st[1] - st[0] + 25); fd[k].append(st[3])
            if k == 'descendStairs':
                h = st[6]; nth = 'first stay' if st is min(sts, key=lambda z: z[0]) else 'later stay'
                why = ('HP max under 32' if h['hpMax'] < 32 else 'XL 2 or less' if h['xpLevel'] <= 2 else 'AC 8+ on level 2+' if h['ac'] >= 8 and h['dlevel'] >= 2
                       else 'Mines level 5+' if h['dlevel'] >= 5 else 'on Mines level 3-4 (town clock or level clock)' if h['dlevel'] >= 3
                       else 'none of the hero tests: level 1-2, HP max 32+, XL 3+ (a clock, no stairs found, or the Mines already marked done)')
                dwhy[(nth, why)] += 1; dlen[(nth, why)].append(st[1] - st[0] + 25)
            i += 1; found = None
    nxt = sorted(sts, key=lambda st: st[0])
    for a, b in zip(nxt, nxt[1:]): back.append(b[0] - a[5])
print('  what typed the < that ended a stay (stays; median stay length):')
for k, n in owner.most_common(30): print('    %4d  %-52s %s' % (n, k, q(olen[k])[1]))
print('  turns away before the next stay: q', q(back), '; back within 50 turns:', sum(1 for x in back if x <= 50), 'of', len(back))
print('  the descendStairs exits, by the hero at its last Mines sample (first test that holds; stays; median stay length):')
for k, n in sorted(dwhy.items()): print('    %4d  %-11s %-60s %s' % (n, k[0], k[1][:118], q(dlen[k])[1]))
deep = collections.Counter(max(st[3] for st in sts) for sts in by_seed.values())
print('  deepest Mines level a hero ever reached (heroes):', sorted(deep.items()))
print('  first stays only, what typed the <: stays, median length, median deepest level')
for k, n in fo.most_common(12): print('    %4d  %-40s %5d %3d' % (n, k, q(fl[k])[1], q(fd[k])[1]))
fs = [min(sts, key=lambda z: z[0]) for sts in by_seed.values()] + [st for (pp, sd) in [(None, None)] for st in []]
allfirst = {}
for seed, panel, st, n in stays:
    if (panel, seed) not in allfirst or st[0] < allfirst[(panel, seed)][0]: allfirst[(panel, seed)] = st
F = list(allfirst.values())
print('  first stays:', len(F), '; ended by death', sum(1 for st in F if st[4] == 'died there'), '; under 100 turns', sum(1 for st in F if st[1] - st[0] + 25 < 100), '; hero at entry had HP max under 32:', sum(1 for st in F if st[7]['hpMax'] < 32), '; of those, stays under 100 turns:', sum(1 for st in F if st[7]['hpMax'] < 32 and st[1] - st[0] + 25 < 100))
print('  first stays under 100 turns with HP max 32+ at entry:', sum(1 for st in F if st[7]['hpMax'] >= 32 and st[1] - st[0] + 25 < 100), 'of', sum(1 for st in F if st[7]['hpMax'] >= 32))
