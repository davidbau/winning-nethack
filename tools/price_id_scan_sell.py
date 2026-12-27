#!/usr/bin/env python3
"""Shopkeeper offers for single objects whose type the player knows by name (rawN, runs on quadro).
Writes ~/nao/events/price_id_sell.json: [role, xl, class, name, offer, base, game]."""
import json, os, re, collections
RAWN = os.path.expanduser('~/nao/events/rawN')
ALL = json.load(open(os.path.expanduser('~/nao/events/price-id-all.json')))
OFF = re.compile(r"(\w+) offers( only)? (\d+) gold pieces? for your (.+?)\.\s+Sell (it|them)\?")
D = json.load(open(os.path.expanduser('~/nao/events/price-id-data.json')))
DESC = {ck: {it[1] for it in D['classes'][ck]['items']} for ck in D['classes']}
unid = []
out = []
for e in json.load(open(RAWN + '/MANIFEST.json')):
    if e['layout_class'] == 'legacy-80x24': continue
    seen = set()
    for l in open(os.path.join(RAWN, e['path'])):
        if 'offers' not in l: continue
        try: r = json.loads(l)
        except Exception: continue
        x = r.get('x') or ''
        for m in OFF.finditer(x):
            key = (r['t'], m.group(0))
            if key in seen or m.group(5) != 'it' or m.group(2): continue
            seen.add(key)
            name = re.sub(r'^(?:an?|the) ', '', m.group(4)); name = re.sub(r'^(?:uncursed |cursed |blessed )', '', name)
            name = re.sub(r'^[+]0 ', '', name); name = re.sub(r'^pair of ', '', name)
            if re.search(r'named|called|\(', name): continue
            mm = re.match(r'(.+) (potion|wand|ring|amulet|spellbook)$', name)
            if mm and mm.group(1) in DESC[mm.group(2)]:
                unid.append([e['role'], r.get('xl'), mm.group(2), mm.group(1), int(m.group(3)), e['game']])
            elif name.startswith('scroll labeled') or name == 'unlabeled scroll':
                unid.append([e['role'], r.get('xl'), 'scroll', name, int(m.group(3)), e['game']])
            ent = ALL.get(name)
            if ent and ent[0] != 'food':
                out.append([e['role'], r.get('xl'), ent[0], name, int(m.group(3)), ent[1], e['game']])
json.dump(out, open(os.path.expanduser('~/nao/events/price_id_sell.json'), 'w'))
json.dump(unid, open(os.path.expanduser('~/nao/events/price_id_sell_unid.json'), 'w'))
print(len(out), 'offers for known types;', len(unid), 'for unidentified types')
