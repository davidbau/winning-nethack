#!/usr/bin/env python3
"""Routes of the armor worn at the end of the game (dumplogs): wished for, bought, pet-stolen, other.
usage: armorbuy_routes.py DUMPDIR XLOG ACQ.json OUT.json"""
import sys, os, re, json, collections, random, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armorbuy_lib as L
DUMP, XLOG, ACQ, OUT = sys.argv[1:5]
random.seed(7)
x = {}
for line in open(XLOG, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: x[(r['name'], r['starttime'])] = r
acq = json.load(open(ACQ)); by = collections.defaultdict(list)
for a in acq:
    if a['route'] in ('buy', 'theft'): by[a['game']].append(a)
WISH = re.compile(r'^(\d+): (?:made (?:his|her|their) first wish|wished for) - ?"?[^"]*"?, got "([^"]+)"|^(\d+): (?:made (?:his|her|their) first wish - |wished for )"[^"]*", got "([^"]+)"')
WISH2 = re.compile(r'^(\d+): .*?got "([^"]+)"')
rows = []
for fn in os.listdir(DUMP):
    m = re.match(r'(.+)\.(\d+)\.txt$', fn)
    r = m and x.get((m.group(1), m.group(2)))
    if not r: continue
    a = r['death'] == 'ascended'
    ac = r.get('achieveX', '')
    cls = 'ascended' if a else ('near' if ('defeated_medusa' in ac or 'entered_gehennom' in ac or int(r['maxlvl']) >= 20) else None)
    if not cls: continue
    t = open(os.path.join(DUMP, fn), errors='replace').read()
    inv = t[t.find('Inventory:'):]
    inv = inv[:inv.find('\nBackground:') if '\nBackground:' in inv else len(inv)]
    worn = []
    for l in inv.splitlines():
        mm = re.match(r'\s+([a-zA-Z]) - (.+)$', l)
        if mm and '(being worn)' in mm.group(2) and L.is_armor(mm.group(2)):
            sl = L.slot_of(mm.group(2))
            if sl: worn.append({'letter': mm.group(1), 'text': mm.group(2), 'slot': sl, 'stem': L.stem(mm.group(2))})
    wishes = []
    for l in t.splitlines():
        m2 = WISH2.match(l.strip())
        if m2 and 'wish' in l and L.is_armor(m2.group(2)): wishes.append({'t': int(m2.group(1)), 'stem': L.stem(m2.group(2)), 'got': m2.group(2)})
    g = '%s|%s' % (m.group(1), m.group(2))
    rec = [a2 for a2 in by.get(g, [])]
    used_w = set(); used_a = set()
    for w in worn:
        route = 'other'
        # wish: same stem (dragon scales stems differ: wished 'gold dragon scale mail' got 'a gold dragon scale mail')
        for i, wi in enumerate(wishes):
            if i in used_w: continue
            if wi['stem'] == w['stem'] or (L.slot_of(wi['got']) == w['slot'] and wi['stem'].replace('scales', 'scale mail') == w['stem'].replace('scales', 'scale mail')):
                used_w.add(i); route = 'wish'; w['wish_t'] = wi['t']; break
        if route == 'other':
            for i, ar in enumerate(rec):
                if i in used_a: continue
                if ar['slot'] == w['slot'] and (ar.get('letter') == w['letter'] or ar['stem'] == w['stem'] or ar.get('identified_as') == w['stem']):
                    used_a.add(i); route = 'buy' if ar['route'] == 'buy' else 'theft'; w['acq_t'] = ar['t']; break
        w['route'] = route; w['game'] = g; w['cls'] = cls; w['special'] = L.special_kind(w['stem'])
        rows.append(w)
json.dump(rows, open(OUT, 'w'))
for cls in ('ascended', 'near'):
    S = [w for w in rows if w['cls'] == cls]; games = len({w['game'] for w in S})
    c = collections.Counter(w['route'] for w in S)
    print(cls, 'games', games, 'worn pieces', len(S), dict(c))
    for sl in ('body', 'cloak', 'helm', 'gloves', 'boots', 'shield', 'shirt'):
        T = [w for w in S if w['slot'] == sl]; cc = collections.Counter(w['route'] for w in T)
        print('   ', sl, len(T), dict(cc))
    sp = [w for w in S if w['special'] in ('good', 'dragon')]; cc = collections.Counter(w['route'] for w in sp)
    print('    special/dragon pieces', len(sp), dict(cc))
