#!/usr/bin/env python3
"""The ybc side of mines_ac_human.py (teleport #3956): AC by turn, Mines entry, dwarves killed, first dwarvish
iron helm and mithril-coat worn, from game records and traces of control arms.

usage: mines_ac_ybc.py ROLE PANEL_DIR ...     (PANEL_DIR.jsonl beside each)
"""
import collections, json, re, statistics, sys
CK = (2000, 5000, 10000, 20000)
MSG = re.compile(r'^n (\d+) message (?:\(screen\) )?(.*)')
KILL = re.compile(r'You kill (?:the|a|an) (?:poor |peaceful |invisible )*dwar(?:f|f lord|f king|f lady|f queen|f leader|f ruler)[!.]')
DIES = re.compile(r'[Dd]war(?:f|f lord|f king) is killed')
def q(v):
    v = sorted(v)
    return [v[int((len(v) - 1) * p)] for p in (0.25, 0.5, 0.75)] if v else None
role = sys.argv[1]; G = []
for panel in sys.argv[2:]:
    for line in open(panel.rstrip('/') + '.jsonl'):
        g = json.loads(line); ht = g['heroTrajectory']; S = [dict(zip(ht['fields'], x)) for x in ht['samples']]
        rec = {'turns': g['turns'], 'ac': {}, 'kill': [], 'dies': []}
        for c in CK:
            if g['turns'] >= c:
                s = [h for h in S if h['turn'] <= c]
                if s: rec['ac'][c] = s[-1]['ac']
        m = [h['turn'] for h in S if h['dnum'] == 2]; rec['mines'] = m[0] if m else None
        rec['mines_turns_5000'] = 25 * sum(1 for h in S if h['dnum'] == 2 and h['turn'] <= 5000)
        seen = set()
        for l in open('%s/%d.log' % (panel, g['seed']), errors='replace'):
            if not l.startswith('n '): continue
            mm = MSG.match(l)
            if not mm or 'war' not in l: continue
            key = (mm.group(1), mm.group(2))
            if key in seen: continue
            seen.add(key); t = int(mm.group(1))
            rec['kill'] += [t] * len(KILL.findall(mm.group(2))); rec['dies'] += [t] * len(DIES.findall(mm.group(2)))
        for what, slot, rx in (('helm', '2', 'dwarvish iron helm'), ('coat', '0', 'mithril')):
            t0 = None
            for t, k, v in g['analysis']['kit']:
                if k == 'worn' and any(it.split('/')[0] == slot and rx in it.split('/')[1] for it in v.split(';') if '/' in it): t0 = t; break
            rec[what] = t0
        G.append(rec)
n = len(G); print(role, 'games', n)
print('AC:', {c: {'alive': len(v), 'q': q(v), 'mean': round(statistics.mean(v), 2)} for c in CK for v in [[g['ac'][c] for g in G if c in g['ac']]] if v})
m = [g['mines'] for g in G if g['mines'] is not None]
print('Mines entry: entered', len(m), 'of', n, 'q', q(m), 'by turn', {c: sum(1 for x in m if x <= c) for c in (1000, 2000, 3000, 5000)}, 'games alive at', {c: sum(1 for g in G if g['turns'] >= c) for c in (1000, 2000, 3000, 5000)})
a5 = [g for g in G if g['turns'] >= 5000]
k5 = [sum(1 for t in g['kill'] if t <= 5000) for g in a5]; d5 = [sum(1 for t in g['dies'] if t <= 5000) for g in a5]
print('alive at 5000:', len(a5), 'dwarves killed by the hero by 5000: q', q(k5), 'mean', round(statistics.mean(k5), 2), 'any', sum(1 for x in k5 if x), '; killed by others seen, mean', round(statistics.mean(d5), 2),
      '; any dwarf death', sum(1 for a, b in zip(k5, d5) if a + b), '; first own kill q', q([min(g['kill']) for g in a5 if g['kill'] and min(g['kill']) <= 5000]))
print('turns spent in the Mines by 5000 (alive at 5000): q', q([g['mines_turns_5000'] for g in a5]))
for what in ('helm', 'coat'):
    print(what, {c: '%d of %d' % (sum(1 for g in G if g['turns'] >= c and g[what] is not None and g[what] <= c), sum(1 for g in G if g['turns'] >= c)) for c in (2000, 5000, 10000)}, 'first turn q', q([g[what] for g in G if g[what] is not None]),
          'after a dwarf death within 150 turns:', sum(1 for g in G if g[what] is not None and [t for t in g['kill'] + g['dies'] if g[what] - 150 <= t <= g[what]]), 'of', sum(1 for g in G if g[what] is not None))
