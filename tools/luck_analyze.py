#!/usr/bin/env python3
"""Summarize data/luck-dump.json into data/luck-summary.json and print."""
import json, re, collections
d = json.load(open('data/luck-dump.json'))
def buc(items):
    if any(re.search(r'\bblessed', i) for i in items): return 'blessed'
    if any(re.search(r'(?<!un)cursed', i) for i in items) and not any('uncursed' in i for i in items): return 'cursed'
    if items: return 'uncursed'   # uncursed or buc not shown
    return 'none'
def qty(items):
    n = 0
    for i in items:
        m = re.match(r'(\d+) ', i); n += int(m.group(1)) if m else 1
    return n
out = {}
for k in ('ascended', 'near'):
    g = [x for x in d if x['kind'] == k]; n = len(g); o = collections.Counter()
    for x in g:
        o['n'] += 1
        stones = [i for i in x['luck_inv'] if 'luckstone' in i or 'Heart' in i]
        arti = [i for i in x['luck_inv'] if 'Orb of Fate' in i or 'Muramasa' in i]
        b = buc(x['luck_inv'])
        o['pack_' + b] += 1
        o['bag_only'] += (not x['luck_inv'] and bool(x['luck_cont']))
        o['bag_any'] += bool(x['luck_cont'])
        o['stone_pack'] += bool(stones)
        o['stone_blessed'] += any(re.search(r'\bblessed', i) for i in stones)
        o['two_stones'] += qty(stones) >= 2
        o['named'] += any('named' in i for i in stones)
        o['touch'] += any('touchstone' in i for i in x['stones_other'])
        o['flint'] += any('flint' in i for i in x['stones_other'])
        o['load'] += any('loadstone' in i for i in x['stones_other'])
        o['quest_luck_art'] += bool(arti)
        a = ' '.join(x['luck_att'])
        for lab in ('extremely lucky', 'very lucky', 'were lucky', 'unlucky'):
            o['L_' + lab] += (lab in a and not (lab == 'lucky' and 'unlucky' in a))
        o['unlucky_any'] += ('unlucky' in a)
        if x['soko'] is not None:
            o['soko_known'] += 1; o['soko_clean'] += (x['soko'] == 0); o['soko_viol'] += (x['soko'] > 0)
            o['soko_viol3'] += (x['soko'] >= 3)
        o['soko_entered'] += x['soko_entered']; o['soko_done'] += x['soko_done']
    out[k] = dict(o)
    print(k, dict(o))
# BUC given luckstone by role group: blessed share among those carrying
json.dump(out, open('data/luck-summary.json', 'w'), indent=1)
