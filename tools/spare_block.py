# For each "left, nothing visible against it" empty-slot case: the same-slot spare carried at
# that turn (last 'spare' kit record at or before T), its curse knowledge and its AC value.
import re, sys, json, collections
role, out, games = sys.argv[1:4]
SLOT = {'ARMOR':1,'CLOAK':5,'HELM':2,'SHIELD':0,'GLOVES':3,'BOOTS':4}
cases = []; cur = None
for l in open(out):
    m = re.match(r"\s+\('(\w+)', 'left', 'nothing visible against it'\)", l)
    if m: cur = m.group(1); continue
    if re.match(r"\s+\('", l): cur = None; continue
    m = re.match(r"\s+(\d+) T(\d+) D\d+ (.*?) \[", l)
    if cur and m: cases.append((cur, int(m.group(1)), int(m.group(2)), m.group(3)))
G = {}
for l in open(games):
    g = json.loads(l); G[g['seed']] = g
slotnum = None
tally = collections.Counter()
for slot, seed, T, what in cases:
    last = ''
    for r in G[seed]['analysis']['kit']:
        if r[0] > T: break
        if r[1] == 'spare': last = r[2]
    same = []
    for q in last.split(';'):
        if not q: continue
        p = q.split('/')
        same.append(p)
    print(role, slot, seed, T, what, '| spares:', last)
