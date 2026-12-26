#!/usr/bin/env python3
"""End-of-game weapon setup from dumplogs: wielded, alternate, quiver, two-weapon, skills. Ascenders vs near-ascenders."""
import os, re, sys, json, collections, glob
D = sys.argv[1]
X = {}
for line in open(os.path.join(os.path.dirname(__file__), '..', 'data', 'xlogfile.nh500'), errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: X[(r['name'], r.get('starttime', ''))] = r
res = []
for f in sorted(glob.glob(D + '/*.txt')):
    b = os.path.basename(f)
    if b.count('.') != 2: continue
    nm, st = b[:-4].rsplit('.', 1)
    r = X.get((nm, st))
    if not r: continue
    kind = 'ascender' if r['death'] == 'ascended' else 'near'
    t = open(f, errors='replace').read()
    wield = re.findall(r'^\s*\w - (.+?) \(weapon in hands?\)', t, re.M)
    hands2 = bool(re.search(r'\(weapon in hands\)', t))
    alt = re.findall(r'^\s*\w - (.+?) \(alternate weapon[^)]*\)', t, re.M)
    other = re.findall(r'^\s*\w - (.+?) \(wielded in (?:left|right) hand\)', t, re.M)
    quiv = re.findall(r'^\s*\w - (.+?) \(in quiver[^)]*\)', t, re.M)
    sk = dict((m.group(1).strip(), m.group(2)) for m in re.finditer(r'^   ([a-z -]+?)\s+\[(\w+)\]', t, re.M))
    res.append({'name': nm, 'kind': kind, 'role': r['role'], 'wield': wield, 'twohand': hands2, 'alt': alt, 'other': other, 'quiver': quiv, 'skills': sk})
json.dump(res, open(os.path.join(os.path.dirname(__file__), '..', 'data', 'cmds-dump.json'), 'w'))
LV = {'Unskilled': 0, 'Basic': 1, 'Skilled': 2, 'Expert': 3, 'Master': 4, 'Grand Master': 5, 'Restricted': -1}
for k in ('ascender', 'near'):
    g = [x for x in res if x['kind'] == k]; n = len(g)
    f = lambda p: sum(1 for x in g if p(x))
    print(k, n, 'alt weapon', f(lambda x: x['alt']), 'twoweap active', f(lambda x: x['other']), 'quiver', f(lambda x: x['quiver']),
          'two-handed wielded', f(lambda x: x['twohand']),
          'twoweapon skill>=Basic', f(lambda x: LV.get(x['skills'].get('two weapon combat'), -1) >= 1),
          'twoweapon>=Skilled', f(lambda x: LV.get(x['skills'].get('two weapon combat'), -1) >= 2))
    for role in sorted({x['role'] for x in g}):
        h = [x for x in g if x['role'] == role]
        print('  ', role, len(h), 'alt', sum(1 for x in h if x['alt']), 'twoweap', sum(1 for x in h if x['other']), 'quiver', sum(1 for x in h if x['quiver']), '2h', sum(1 for x in h if x['twohand']))
    c = collections.Counter(re.sub(r'^(a|an|the|\d+) ', '', re.sub(r'^(blessed|uncursed|cursed) ', '', re.sub(r'[+-]\d+ ', '', w))) for x in g for w in x['wield'])
    print('  wielded', c.most_common(12))
    c = collections.Counter(re.sub(r'^(a|an|the|\d+) ', '', re.sub(r'^(blessed|uncursed|cursed) ', '', re.sub(r'[+-]\d+ ', '', w))) for x in g for w in x['alt'])
    print('  alt', c.most_common(10))
    c = collections.Counter(re.sub(r'^(a|an|the|\d+) ', '', re.sub(r'^(blessed|uncursed|cursed) ', '', re.sub(r'[+-]\d+ ', '', w))) for x in g for w in x['quiver'])
    print('  quiver', c.most_common(12))
