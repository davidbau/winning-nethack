#!/usr/bin/env python3
"""Life saving amulet worn or only carried at the end, by group (run on quadro beside rawn.py)."""
import glob, os, re, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn
xl = {(r['name'], r['starttime']): r for r in rawn.load_xlog()}
c = collections.Counter()
ex = []
for f in glob.glob(os.path.expanduser('~/nao/dumplogs/*.txt')):
    name, st = os.path.basename(f)[:-4].rsplit('.', 1)
    r = xl.get((name, st))
    if not r: continue
    g = rawn.group_of(r)
    if g == 'ordinary': continue
    t = open(f, errors='replace').read()
    if '\nInventory:' not in t: continue
    inv = []
    for l in t.split('\nInventory:\n', 1)[1].split('\n'):
        if l.strip() and not l.startswith(' '): break
        inv.append(l)
    inv = '\n'.join(inv)
    m = re.search(r'^.*amulet of life saving.*$', inv, re.M)
    c[g, 'n'] += 1
    if m:
        w = '(being worn)' in m.group(0)
        c[g, 'worn' if w else 'carried'] += 1
        if not w and len(ex) < 6 and g == 'near': ex.append((name, st, m.group(0).strip(), r['death']))
    if 'amulet of life saving' in t and 'Final Attributes' in t:
        c[g, 'attr_ls_text'] += 1
print(dict(c)); print(ex)
