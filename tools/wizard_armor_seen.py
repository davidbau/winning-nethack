#!/usr/bin/env python3
"""Not-metal armor a Wizard stood on, and what became of it; temple priests met and the gold on hand.
Teleport #3956 (the Wizard AC gap after job CF).

Joins armor_seen_scan.py output with the games.jsonl records (kit "worn" facets, heroTrajectory).

A sighting is one (game, Dlvl, armor kind) the hero stood on ("You see here" or a pile list). Its kind
is read from the text: a real name, or an appearance (objects.h; shuffled appearances map to every
kind that can wear them). Outcome:
  worn       a kit "worn" facet after the sighting holds one of its candidate kinds
  carried    picked up (an "x - <same text>" message on that level), never worn
  for sale   left, and the text said "for sale"
  left       left on the floor otherwise
Shields are listed apart: any shield charges a Wizard's spells.

Priest protection (5.0 priest.c): suggested = peak XL * (150..250); protection takes an offer of
2 * suggested (with gold below 3 * suggested), so it is certain from 500 * peak XL gold and possible
from 300 * peak XL. The 3.6 rule (400 * (XL+1)) is reported too.

usage: wizard_armor_seen.py games.jsonl armor_scan.jsonl data/armor-objects.json
(armor-objects.json: name, appearance, material and AC per armor kind, from 5.0 objects.h)
"""
import json, re, sys
from collections import Counter, defaultdict

SHUFFLE = {  # appearance groups that are shuffled per game (o_init.c)
    'helm': ['helmet', 'helm of caution', 'helm of opposite alignment', 'helm of telepathy'],
    'gloves': ['leather gloves', 'gauntlets of fumbling', 'gauntlets of power', 'gauntlets of dexterity'],
    'boots': ['speed boots', 'water walking boots', 'jumping boots', 'elven boots', 'kicking boots',
              'fumble boots', 'levitation boots'],
    'cloak': ['cloak of protection', 'cloak of invisibility', 'cloak of magic resistance',
              'cloak of displacement'],
}
METAL = {'IRON', 'METAL', 'COPPER', 'SILVER', 'GOLD', 'PLATINUM', 'MITHRIL'}
STRIP = re.compile(r'^(?:an?|the|\d+|some)\s+|\b(?:cursed|uncursed|blessed|rustproof|fireproof|'
                   r'very|thoroughly|rusty|burnt|corroded|rotted|partly eaten)\s+|[+-]\d+\s+|'
                   r'\bpairs? of\s+|\s*\(.*?\)|\s+(?:named|called)\s+.*$')


def norm(t):
    prev = None
    t = t.strip()
    while prev != t:
        prev = t; t = STRIP.sub('', t).strip()
    return t


def build(objs):
    by = defaultdict(set)
    for name, o in objs.items():
        by[name].add(name)
        if o['desc']: by[o['desc']].add(name)
    for group in SHUFFLE.values():
        descs = [objs[n]['desc'] for n in group]
        for d in descs: by[d] |= set(group)
    return by


def caster_metal(name, objs):
    return objs[name]['mat'] in METAL and name != 'helm of brilliance'


def main():
    games = {json.loads(l)['seed']: json.loads(l) for l in open(sys.argv[1])}
    scans = {json.loads(l)['seed']: json.loads(l) for l in open(sys.argv[2])}
    objs = json.load(open(sys.argv[3]))
    by = build(objs)
    objs_ac = {k: v.get('ac', 0) for k, v in objs.items()}
    left_why = Counter(); left_ex = defaultdict(list)
    out = Counter(); kinds = defaultdict(Counter); games_left = defaultdict(set); shields = Counter()
    for seed, s in scans.items():
        g = games[seed]
        worn = [(r[0], set(p.split('/')[1] for p in r[2].split(';') if p))
                for r in g['analysis']['kit'] if r[1] == 'worn']
        seen = {}
        for T, D, how, text in s['seen']:
            n = norm(text)
            if n not in by: continue
            cands = by[n]
            key = (D, n)
            if key not in seen: seen[key] = (T, text, cands)
            elif 'for sale' not in text: seen[key] = (seen[key][0], text, cands)
        picks = defaultdict(list)
        for T, D, text in s['picked']: picks[(D, norm(text))].append(T)
        for (D, n), (T, text, cands) in seen.items():
            kind = objs[next(iter(cands))]['kind']
            if kind == 'SHIELD': shields['seen'] += 1; continue
            metal = [caster_metal(c, objs) for c in cands]
            if all(metal): continue
            cls = 'not metal' if not any(metal) else 'not metal, %d of %d kinds metal' % (sum(metal), len(metal))
            if any(t > T and (w & cands) for t, w in worn): o = 'worn'
            elif any(t >= T for t in picks.get((D, n), [])): o = 'carried'
            elif 'for sale' in text: o = 'for sale'
            else: o = 'left'
            if o == 'left':
                cur = ''
                for r in g['analysis']['kit']:
                    if r[0] > T: break
                    if r[1] == 'worn': cur = r[2]
                slot = {'ARMOR': 0, 'SHIELD': 1, 'HELM': 2, 'GLOVES': 3, 'BOOTS': 4, 'CLOAK': 5}[kind]
                held = [q.split('/') for q in cur.split(';') if q and int(q.split('/')[0]) == slot]
                base = max(objs_ac.get(c, 0) for c in cands)
                if not held: why = 'slot empty'
                else:
                    f = held[0]; b = int(f[2][2:]) + int(f[3][3:]) - min(int(f[-1][1:]), int(f[2][2:]))
                    why = 'slot held, worn piece AC %s %s this (base %d): %s' % (
                        b, '>=' if b >= base else '<', base, f[1])
                left_why[(kind, why.split(':')[0])] += 1
                left_ex[(kind, why.split(':')[0])].append('%d T%d %s' % (seed, T, text))
            out[(kind, o)] += 1
            kinds[o][n] += 1
            if o == 'left': games_left[kind].add(seed)
    print('Not-metal armor stood on (one per game, level and kind), by slot and outcome:')
    slots = sorted({k for k, _ in out})
    print('  %-7s %6s %8s %9s %6s' % ('slot', 'worn', 'carried', 'for sale', 'left'))
    for k in slots:
        print('  %-7s %6d %8d %9d %6d   (left in %d games)' % (k, out[(k, 'worn')], out[(k, 'carried')],
              out[(k, 'for sale')], out[(k, 'left')], len(games_left[k])))
    for o in ('left', 'carried', 'for sale', 'worn'):
        print('  %s: %s' % (o, ', '.join('%s %d' % x for x in kinds[o].most_common(14))))
    print('Left on the floor, by what the slot held then:')
    for (k, w), n in sorted(left_why.items()):
        print('  %-7s %-55s %4d  e.g. %s' % (k, w, n, '; '.join(left_ex[(k, w)][:3])))
    print('  shields stood on: %d (any shield charges spells)' % shields['seen'])

    # temple priests and gold
    met = 0; rows = Counter(); donate = Counter()
    for seed, s in scans.items():
        g = games[seed]
        intones = [p for p in s['priest'] if p[2] == 'intone']
        for p in s['priest']:
            if p[2] != 'intone': donate[p[2] if p[2] != 'reward' else p[3][:40]] += 1
        if not intones: continue
        met += 1
        t0 = min(p[0] for p in intones)
        samp = [r for r in g['heroTrajectory']['samples'] if r[0] >= t0]
        peak = max([r[8] for r in g['heroTrajectory']['samples'] if r[0] <= t0] or [1])
        c = Counter()
        for r in samp:
            peak = max(peak, r[8]); gold = r[7]
            c['samples'] += 1
            if gold >= 500 * peak: c['certain'] += 1
            if gold >= 300 * peak: c['possible'] += 1
            if gold >= 400 * (r[8] + 1): c['3.6 rule'] += 1
        for k in ('certain', 'possible', '3.6 rule'):
            if c[k]: rows[k] += 1
        print('  temple %d: priest met T%d Dlvl %s; samples after %d, gold enough: certain %d, possible %d, '
              '3.6 rule %d; max gold %d at peak XL %d; end T%d' % (
                  seed, t0, [p[1] for p in intones][0], c['samples'], c['certain'], c['possible'],
                  c['3.6 rule'], max([r[7] for r in samp] or [0]), peak, g['turns']))
    print('Temple priest met (an "intones:" greeting) in %d of %d games; with the gold for certain protection '
          'afterwards in %d, possible in %d, by the 3.6 rule in %d' % (
              met, len(scans), rows['certain'], rows['possible'], rows['3.6 rule']))
    print('  donation dialogue lines: %s' % dict(donate))


if __name__ == '__main__':
    main()
