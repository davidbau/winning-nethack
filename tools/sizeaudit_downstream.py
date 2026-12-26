#!/usr/bin/env python3
"""What changes downstream: key message counts in raw/ (the original 80x24 extraction) against raw2 (native size)
for the same cohort pieces, by layout.

usage: sizeaudit_downstream.py SAMPLE_RAW2.json RAW_DIR RAW2_DIR OUT.json
"""
import collections, json, os, re, sys
PATS = {
    'sold': r'You sold|You sell', 'bought': r'You bought', 'offers': r'offers? (?:you )?(\d+) gold|offer you',
    'sacrifice': r'You offer|Your sacrifice|You sacrifice', 'pray': r'You begin praying|You are surrounded by a shimmering',
    'engrave': r'You write in the dust|You engrave|You burn into the floor|Elbereth', 'kill': r'You (?:kill|destroy) ',
    'welcome': r'Welcome to', 'drop': r'^You drop', 'pickup': r'^(?:[a-zA-Z$] - |You have a little trouble)',
    'credit': r'credit', 'holy': r'glows light blue|You feel a hopeful feeling',
    'write': r'You write', 'polymorph': r'shuddering vibrations', 'steal': r'stole|snatches|steals',
}
RX = {k: re.compile(v) for k, v in PATS.items()}
sample = json.load(open(sys.argv[1]))['sample']
cell = collections.defaultdict(lambda: collections.Counter())
for it in sample:
    a = os.path.join(sys.argv[2], it['file'] + '.jsonl'); b = os.path.join(sys.argv[3], it['file'] + '.jsonl')
    if not (os.path.exists(a) and os.path.exists(b)): continue
    c = cell[it['stratum']]; c['pieces'] += 1
    for tag, p in (('old', a), ('new', b)):
        for l in open(p):
            r = json.loads(l)
            if r['k'] == 'H':
                c['turns_' + tag] += (r['last_T'] or 0) - (r['first_T'] or 0) if r['last_T'] and r['first_T'] else 0
                continue
            if r['k'] != 'm': continue
            c['m_' + tag] += 1
            if r.get('t') is not None: c['m_t_' + tag] += 1
            for k, rx in RX.items():
                if rx.search(r['x']): c[k + '_' + tag] += 1
json.dump({k: dict(v) for k, v in cell.items()}, open(sys.argv[4], 'w'), indent=1)
for k, v in cell.items():
    print(k, 'pieces', v['pieces'], 'm', v['m_old'], v['m_new'], 'with t', v['m_t_old'], v['m_t_new'], 'turns', v['turns_old'], v['turns_new'])
    print('   ', {p: (v[p + '_old'], v[p + '_new']) for p in PATS})
