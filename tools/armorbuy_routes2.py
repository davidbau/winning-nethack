#!/usr/bin/env python3
"""Routes of final worn armor using wishes (dumplog, complete) plus recorded acquisitions (partial).
usage: armorbuy_routes2.py DUMPDIR XLOG EVDIR SLOTS.json ACQ.json OUT.json"""
import sys, os, re, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armorbuy_lib as L
DUMP, XLOG, EVDIR, SLOTS, ACQ, OUT = sys.argv[1:7]
x = {}
for line in open(XLOG, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: x[(r['name'], r['starttime'])] = r
ev = {}
for f in glob.glob(EVDIR + '/*.json'):
    d = json.load(open(f)); ev[(d['name'], d['start'])] = d
led = {}
for g in json.load(open(SLOTS)):
    if g.get('slots'): led[(g['name'], str(g['start']))] = g
acq = collections.defaultdict(list)
for a in json.load(open(ACQ)):
    if a['route'] in ('buy', 'theft'): acq[a['game']].append(a)
WISH2 = re.compile(r'^(\d+): .*?got "([^"]+)"')
rows = []
for fn in os.listdir(DUMP):
    m = re.match(r'(.+)\.(\d+)\.txt$', fn)
    if not m: continue
    key = (m.group(1), m.group(2)); r = x.get(key)
    if not r: continue
    ac = r.get('achieveX', '')
    cls = 'ascended' if r['death'] == 'ascended' else ('near' if ('defeated_medusa' in ac or 'entered_gehennom' in ac or int(r['maxlvl']) >= 20) else None)
    if not cls: continue
    t = open(os.path.join(DUMP, fn), errors='replace').read()
    inv = t[t.find('Inventory:'):]; inv = inv[:inv.find('\nBackground:') if '\nBackground:' in inv else len(inv)]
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
    g = '%s|%s' % key; used_w = set(); used_a = set(); has_rec = key in ev and key in led
    for w in worn:
        w.update(game=g, cls=cls, special=L.special_kind(w['stem']), route='unobserved' if not has_rec else None)
        for i, wi in enumerate(wishes):
            if i in used_w: continue
            if wi['stem'] == w['stem'] or (wi['stem'].replace('scales', 'scale mail') == w['stem'].replace('scales', 'scale mail') and 'dragon' in wi['stem']):
                used_w.add(i); w['route'] = 'wish'; break
        if w['route'] in (None, 'unobserved'):
            for i, ar in enumerate(acq.get(g, [])):
                if i in used_a: continue
                if ar['slot'] == w['slot'] and (ar.get('letter') == w['letter'] or ar['stem'] == w['stem'] or ar.get('identified_as') == w['stem']):
                    used_a.add(i); w['route'] = 'bought' if ar['route'] == 'buy' else 'pet-stolen'; break
        if w['route'] in (None, 'unobserved') and has_rec:
            G = led[key]; sts = [s for s in G['slots'].get(w['slot'], []) if s['L'] == w['letter']]
            if sts:
                s = sts[-1]; tf = s['t_first']
                pk = [e for e in ev[key]['events'] if e['ev'] == 'pick' and e['letter'] == w['letter'] and L.slot_of(e['item']) == w['slot'] and tf - 8000 <= e['t'] <= tf + 3]
                if pk and not pk[-1].get('unpaid'): w['route'] = 'found (recorded pickup)'
                elif pk: w['route'] = 'shop item (unpaid pickup)'
                elif tf <= G['first_T'] + 60: w['route'] = 'worn at start of recording (unknown)'
                else: w['route'] = 'unobserved'
            else: w['route'] = 'unobserved'
        if w['route'] is None: w['route'] = 'unobserved'
        rows.append(w)
json.dump(rows, open(OUT, 'w'))
for cls in ('ascended', 'near'):
    S = [w for w in rows if w['cls'] == cls]; c = collections.Counter(w['route'] for w in S)
    print(cls, 'games', len({w['game'] for w in S}), 'pieces', len(S), dict(c))
    for sl in ('body', 'cloak', 'helm', 'gloves', 'boots', 'shield', 'shirt'):
        T = [w for w in S if w['slot'] == sl]; print('   ', sl, len(T), dict(collections.Counter(w['route'] for w in T)))
    for sp in ('good', 'dragon'):
        T = [w for w in S if w['special'] == sp]; print('   ', sp, len(T), dict(collections.Counter(w['route'] for w in T)))
    print('   pieces by identified stem (top), wish share:', [(k, n, sum(1 for w in S if w['stem'] == k and w['route'] == 'wish')) for k, n in collections.Counter(w['stem'] for w in S).most_common(14)])
