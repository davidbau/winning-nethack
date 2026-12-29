#!/usr/bin/env python3
"""Wizard AC by source (teleport #3956, the Wizard AC gap after job CF).

From a ybc games.jsonl (heroTrajectory samples + analysis.kit "worn"/"spare" facets):
  - AC at turn 5000 and 10000 (games alive then), split by source: body armor, cloak, helm,
    boots, gloves, shield, shirt, rings (ring of protection), and the rest ("intrinsic":
    10 - AC - worn pieces, i.e. u.ublessed protection, the protection spell, and anything else);
  - pieces carried but not worn at those turns (the "spare" facet), by metal / not metal.
Each worn piece counts as 5.0 ARM_BONUS: a_ac + spe - min(erosion, a_ac).

usage: wizard_ac.py games.jsonl [armor-material.json]
"""
import json, os, sys
from collections import Counter, defaultdict

SLOT = {0: 'body armor', 1: 'shield', 2: 'helm', 3: 'gloves', 4: 'boots', 5: 'cloak', 6: 'shirt', 9: 'rings'}
ORDER = ['body armor', 'cloak', 'helm', 'boots', 'gloves', 'shield', 'shirt', 'rings', 'intrinsic']


def pieces(facet):
    out = []
    for p in facet.split(';'):
        if not p: continue
        f = p.split('/')
        kv = {x[:1]: x for x in f[2:]}
        ac = int(f[2][2:]); spe = int(f[3][3:]); e = int(f[-1][1:])
        out.append((int(f[0]), f[1], ac, spe, e))
    return out


def bonus(slot, name, ac, spe, e):
    if slot == 9:
        return spe if name == 'protection' else 0
    return ac + spe - min(e, ac)


def facet_at(kit, kind, t):
    cur = ''
    for row in kit:
        if row[0] > t: break
        if row[1] == kind: cur = row[2]
    return cur


def main():
    path = sys.argv[1]
    mat = json.load(open(sys.argv[2] if len(sys.argv) > 2 else
                         os.path.join(os.path.dirname(os.path.abspath(__file__)), '../data/armor-material.json')))
    for T in (5000, 10000):
        n = 0; tot = Counter(); have = Counter(); ac_sum = 0
        names = defaultdict(Counter); spare = Counter(); spare_names = Counter()
        for line in open(path):
            g = json.loads(line)
            if g['turns'] < T: continue
            s = [r for r in g['heroTrajectory']['samples'] if r[0] <= T]
            if not s: continue
            ac = s[-1][9]
            kit = g['analysis']['kit']
            n += 1; ac_sum += ac
            worn = pieces(facet_at(kit, 'worn', T))
            got = Counter()
            for sl, name, a, spe, e in worn:
                b = bonus(sl, name, a, spe, e)
                if sl == 9 and name != 'protection': continue
                src = SLOT.get(sl, 'slot%d' % sl)
                got[src] += b
                names[src][name] += 1
            got['intrinsic'] = 10 - ac - sum(got.values())
            for k, v in got.items():
                tot[k] += v
                if v: have[k] += 1
            for sl, name, a, spe, e in pieces(facet_at(kit, 'spare', T)):
                if sl == 9: continue
                m = mat.get(name, {}).get('metal')
                spare['metal' if m else 'not metal' if m is False else 'unknown'] += 1
                if m is False: spare_names['%s: %s' % (SLOT.get(sl), name)] += 1
        print('== turn %d: %d Wizards alive, mean AC %.2f' % (T, n, ac_sum / max(n, 1)))
        print('  %-11s %8s %8s  %s' % ('source', 'mean AC', 'games', 'most worn'))
        for k in ORDER:
            print('  %-11s %8.2f %5d/%-3d %s' % (k, tot[k] / max(n, 1), have[k], n,
                  ', '.join('%s %d' % x for x in names[k].most_common(4))))
        print('  carried, not worn: %s' % dict(spare))
        print('  not-metal pieces carried, not worn: %s' % dict(spare_names.most_common(12)))


if __name__ == '__main__':
    main()
