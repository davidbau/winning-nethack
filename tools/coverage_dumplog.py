#!/usr/bin/env python3
"""Tally dumplog sections for ascenders vs near-ascenders: Major events phrases, inventory items, voluntary challenges, final attributes."""
import os, re, sys, json, collections, glob
D = sys.argv[1]; OUT = sys.argv[2]
X = {}
for line in open('data/xlogfile.nh500', errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: X[(r['name'], r.get('starttime', ''))] = r
def sect(t, head, enders):
    m = re.search(r'^' + re.escape(head) + r'.*?\n(.*?)(?=^(?:' + '|'.join(enders) + r')|\Z)', t, re.M | re.S)
    return m.group(1) if m else ''
HEADS = ['Achievements', 'Latest messages', 'Contents of the', 'Extinct species', 'Inventory:', 'Final Characteristics', 'Final Status', 'Final Attributes', 'Miscellaneous', 'Major events', 'Skills', 'Voluntary challenges', 'Vanquished', 'Spells', 'Known', 'Genocided', 'The Dungeons', 'Level ']
def norm_event(s):
    s = re.sub(r'^\s*\d+:\s*', '', s).strip()
    s = re.sub(r'^\S.*? the (?:lawful|neutral|chaotic) .*? entered the dungeon', 'entered the dungeon', s)
    s = re.sub(r'\b\d+(?:st|nd|rd|th)\b', 'Nth', s)
    s = re.sub(r'\(level \d+\)', '(level N)', s)
    s = re.sub(r'attained the rank of [A-Z][\w\' -]+', 'attained a rank', s)
    s = re.sub(r'(?:killed|destroyed) [A-Z][^,]*, the ([\w ]+?) (?:proprietor|proprietrix)', r'killed a shopkeeper (\1)', s)
    s = re.sub(r'^(killed|destroyed) (?!a shopkeeper)(.*)', lambda m: m.group(1) + ' ' + re.sub(r'^(the |an? )', '', m.group(2))[:40], s)
    s = re.sub(r'\b\d+\b', 'N', s)
    s = re.sub(r'Home \w+, the Quest', 'a Quest level', s)
    s = re.sub(r'\b(?:Mine|Sokoban|dungeon) level N', 'a level', s)
    return s
def norm_item(s):
    s = re.sub(r'^\s*\w - ', '', s); s = re.sub(r'\s*\((?:weapon|alternate|in quiver|being worn|on (?:left|right) (?:hand|finger)|wielded|lit|\d+:\d+|\d+ of \d+)[^)]*\)', '', s)
    s = re.sub(r'\s*\(.*\)$', '', s)
    s = re.sub(r'^(an?|the|\d+) ', '', s); s = re.sub(r'^(blessed|uncursed|cursed) ', '', s); s = re.sub(r'^(greased|fixed|rustproof|fireproof|corrodeproof|erodeproof|(?:very |thoroughly )?(?:rusty|corroded|burnt|rotted)) ', '', s)
    s = re.sub(r'^[+-]\d+ ', '', s); s = re.sub(r' named .*', '', s); s = re.sub(r' called .*', '', s)
    return s.strip()
res = {'ascender': collections.defaultdict(lambda: collections.Counter()), 'near': collections.defaultdict(lambda: collections.Counter())}
n = collections.Counter(); first = collections.defaultdict(list)
for f in sorted(glob.glob(D + '/*.txt')):
    b = os.path.basename(f)
    if b.count('.') != 2: continue
    nm, st = b[:-4].rsplit('.', 1); r = X.get((nm, st))
    if not r: continue
    kind = 'ascender' if r['death'] == 'ascended' else 'near'; n[kind] += 1
    t = open(f, errors='replace').read()
    ev = sect(t, 'Major events', HEADS); evs = set()
    for l in ev.splitlines():
        m = re.match(r'\s*(\d+):\s*(.*)', l)
        if m: k = norm_event(l); evs.add(k)
    for k in evs: res[kind]['events'][k] += 1
    inv = sect(t, 'Inventory:', HEADS); its = set()
    for l in inv.splitlines():
        if re.match(r'\s*\w - ', l): its.add(norm_item(l))
    for k in its: res[kind]['inv'][k] += 1
    vol = sect(t, 'Voluntary challenges', HEADS)
    for k in set(re.sub(r'\d+', 'N', x.strip()) for x in vol.splitlines() if x.strip()): res[kind]['vol'][k] += 1
    fa = sect(t, 'Final Attributes', HEADS)
    for k in set(x.strip() for x in fa.splitlines() if x.strip()): res[kind]['attr'][k] += 1
    bag = sect(t, 'Contents of the bag of holding', HEADS); bits = set()
    for l in bag.splitlines():
        if re.match(r'\s+\S', l) and not re.match(r'\s+\d+ gold pieces', l): bits.add(norm_item(l))
    for k in bits: res[kind]['bag'][k] += 1
    vq = sect(t, 'Vanquished creatures', HEADS + ['Extinct'])
    for k in set(re.sub(r'^\s*\d+\s+', '', re.sub(r'\s*\(\d+ times\)', '', x)).strip() for x in vq.splitlines() if x.strip()): res[kind]['vanq'][k] += 1
    fs = sect(t, 'Final Status', HEADS)
    for k in set(x.strip() for x in fs.splitlines() if x.strip()): res[kind]['status'][k] += 1
out = {'n': dict(n)}
for kind in res:
    out[kind] = {s: res[kind][s].most_common(400) for s in res[kind]}
json.dump(out, open(OUT, 'w'))
print(dict(n))
for s in ('vol', 'bag', 'inv'):
    print('==', s)
    a = res['ascender'][s]; ne = res['near'][s]
    for k, c in a.most_common(120 if s != 'vol' else 30):
        print(f'  {c:4d} {100*c/n["ascender"]:5.1f}%  near {100*ne.get(k,0)/n["near"]:5.1f}%  {k[:90]}')
