#!/usr/bin/env python3
"""Armor a hero stood on and what became of it, per role (teleport #3956): the empty-slot count.

Generalises the briefing's wizard_armor_seen.py to every role. A sighting is one (game, Dlvl, armor text
kind) the hero stood on ("You see here" or a pile list), from armor_seen_scan.py over the terminals.
Outcome: worn (a later kit "worn" facet holds one of its candidate kinds), carried (picked up on that
level, never worn), for sale, left. For left and carried pieces the slot's state at the sighting is read
from the kit rows (truth, used only to class the outcome), and what the hero could know from the text.

usage: armor_left_roles.py ROLE games.jsonl scan.jsonl armor-objects.json
"""
import json, re, sys, bisect
from collections import Counter, defaultdict
SHUFFLE = {
    'HELM': ['helmet', 'helm of caution', 'helm of opposite alignment', 'helm of telepathy'],
    'GLOVES': ['leather gloves', 'gauntlets of fumbling', 'gauntlets of power', 'gauntlets of dexterity'],
    'BOOTS': ['speed boots', 'water walking boots', 'jumping boots', 'elven boots', 'kicking boots', 'fumble boots', 'levitation boots'],
    'CLOAK': ['cloak of protection', 'cloak of invisibility', 'cloak of magic resistance', 'cloak of displacement'],
}
HARMFUL = {'fumble boots', 'levitation boots', 'gauntlets of fumbling', 'helm of opposite alignment', 'dunce cap'}
METAL = {'IRON', 'METAL', 'COPPER', 'SILVER', 'GOLD', 'PLATINUM', 'MITHRIL'}
STRIP = re.compile(r'^(?:an?|the|\d+|some)\s+|\b(?:cursed|uncursed|blessed|rustproof|fireproof|very|thoroughly|rusty|burnt|corroded|rotted|partly eaten)\s+|[+-]\d+\s+|\bpairs? of\s+|\s*\(.*?\)|\s+(?:named|called)\s+.*$')
SLOT = {'ARMOR': 0, 'SHIELD': 1, 'HELM': 2, 'GLOVES': 3, 'BOOTS': 4, 'CLOAK': 5}
def norm(t):
    prev = None; t = t.strip()
    while prev != t: prev = t; t = STRIP.sub('', t).strip()
    return t
def build(objs):
    by = defaultdict(set)
    for name, o in objs.items():
        by[name].add(name)
        if o['desc']: by[o['desc']].add(name)
    for group in SHUFFLE.values():
        for d in [objs[n]['desc'] for n in group]: by[d] |= set(group)
    return by
def main():
    role = sys.argv[1]
    games = {json.loads(l)['seed']: json.loads(l) for l in open(sys.argv[2])}
    scans = {json.loads(l)['seed']: json.loads(l) for l in open(sys.argv[3])}
    objs = json.load(open(sys.argv[4])); by = build(objs)
    out = Counter(); hist = Counter(); worse = Counter(); gain = Counter(); big = defaultdict(list); worse_ex = defaultdict(list); empty = Counter(); miss = defaultdict(list); carried = Counter(); state = Counter(); worn_at = Counter()
    for seed, s in scans.items():
        g = games[seed]; kit = g['analysis']['kit']
        worn = [(r[0], set(p.split('/')[1] for p in r[2].split(';') if p)) for r in kit if r[1] == 'worn']
        tr = g['heroTrajectory']; fi = {f: i for i, f in enumerate(tr['fields'])}; ST = [x[0] for x in tr['samples']]
        def samp(t):
            i = bisect.bisect_right(ST, t) - 1
            return tr['samples'][max(i, 0)]
        # slots worn at 5k and 10k (alive)
        for T in (5000, 10000):
            if g['turns'] >= T:
                cur = ''
                for r in kit:
                    if r[0] > T: break
                    if r[1] == 'worn': cur = r[2]
                have = {int(q.split('/')[0]) for q in cur.split(';') if q}
                worn_at[(T, 'alive')] += 1
                for k, v in SLOT.items(): worn_at[(T, k)] += v in have
        seen = {}
        for T, D, how, text in s['seen']:
            n = norm(text)
            if n not in by: continue
            key = (D, n)
            if key not in seen: seen[key] = (T, text, by[n])
            elif 'for sale' not in text: seen[key] = (seen[key][0], text, by[n])
        picks = defaultdict(list)
        for T, D, text in s['picked']: picks[(D, norm(text))].append(T)
        for (D, n), (T, text, cands) in seen.items():
            kind = objs[next(iter(cands))]['kind']
            metal = [objs[c]['mat'] in METAL and c != 'helm of brilliance' for c in cands]
            # the role rule
            if role == 'Monk' and kind in ('ARMOR', 'SHIELD'): out[(kind, 'role rule: not for this role')] += 1; continue
            if role == 'Wizard' and (kind == 'SHIELD' or all(metal)): out[(kind, 'role rule: not for this role')] += 1; continue
            if any(t > T and (w & cands) for t, w in worn): o = 'worn'
            elif any(t >= T for t in picks.get((D, n), [])): o = 'carried, never worn'
            elif 'for sale' in text: o = 'for sale'
            else: o = 'left'
            out[(kind, o)] += 1
            if o in ('worn', 'for sale'): continue
            cur = ''
            for r in kit:
                if r[0] > T: break
                if r[1] == 'worn': cur = r[2]
            held = [q.split('/') for q in cur.split(';') if q and int(q.split('/')[0]) == SLOT[kind]]
            cloak_on = any(int(q.split('/')[0]) == 5 for q in cur.split(';') if q)
            base = max(objs[c].get('ac', 0) for c in cands)
            if held:
                f = held[0]; b = int(f[2][2:]) + int(f[3][3:]) - min(int(f[-1][1:]), int(f[2][2:]))
                out[(kind, o + ': slot held, worn piece ' + ('as good or better' if b >= base else 'worse (base AC)'))] += 1
                if b < base:
                    known = len(cands) == 1 and not re.search(r'\bcursed\b', text)
                    worse[(kind, o, 'kind known, not shown cursed' if known else 'kind unknown or shown cursed')] += 1
                    if known:
                        gk = 'worn piece cursed (truth)' if f[5] == 'C' else 'gain %s' % ('1' if base - b == 1 else '2' if base - b == 2 else '3+')
                        gain[(kind, o, gk)] += 1
                        if f[5] != 'C' and base - b >= 2: big[(kind, o)].append('%d T%d %s (AC %d) over worn %s (AC %d, %s)' % (seed, T, text, base, f[1], b, '/'.join(f[2:6])))
                    if known: worse_ex[(kind, o)].append('%d T%d %s (AC %d) over worn %s (AC %d)%s' % (seed, T, text, base, f[1], b, ' cursed-worn' if f[5] == 'C' else ''))
                continue
            shuffled = len(cands) > 1
            if re.search(r'\bcursed\b', text): why = 'shown cursed'
            elif cands & HARMFUL and not shuffled: why = 'known harmful kind'
            elif shuffled and kind in ('BOOTS', 'GLOVES') and not re.search(r'\b(uncursed|blessed)\b', text): why = 'unidentified boots or gloves, curse unknown (trial rule)'
            elif shuffled and kind in ('BOOTS', 'GLOVES'): why = 'unidentified boots or gloves, shown not cursed'
            elif base == 0: why = 'adds no AC (base 0)'
            elif kind == 'ARMOR' and cloak_on: why = 'suit, with a cloak worn over the empty slot'
            else: why = 'nothing visible against it'
            empty[(kind, o, why)] += 1
            if why in ('nothing visible against it', 'unidentified boots or gloves, shown not cursed', 'suit, with a cloak worn over the empty slot'):
                x = samp(T); hp = x[fi['hp']] / max(x[fi['hpMax']], 1)
                st = []
                if hp < 0.8: st.append('HP below 80%')
                if x[fi['hunger']] and x[fi['hunger']] >= 3: st.append('Weak or worse')
                if x[fi['encumbrance']]: st.append('Burdened or worse')
                state[(o, ', '.join(st) or 'healthy, fed, unburdened')] += 1
                last = None
                for r in kit:
                    if r[0] > T: break
                    if r[1] == 'worn':
                        for q in r[2].split(';'):
                            if q and int(q.split('/')[0]) == SLOT[kind]: last = q.split('/')
                if last is None: hk = 'slot never filled before'
                else:
                    bad = last[5] in 'cC' or int(last[3][3:]) < 0 or last[1] in HARMFUL
                    hk = 'slot filled before, last piece ' + ('cursed, negative or harmful' if bad else 'ordinary') + (', same kind as the floor piece' if last[1] in cands else '')
                hist[(o, hk)] += 1
                miss[(kind, o, why)].append('%d T%d D%d %s [%s]' % (seed, T, D, text, ', '.join(st) or 'ok'))
    kinds = ['ARMOR', 'SHIELD', 'HELM', 'CLOAK', 'GLOVES', 'BOOTS']
    print('== %s: %d games' % (role, len(scans)))
    print('slot worn (alive at 5k: %d; at 10k: %d): ' % (worn_at[(5000, 'alive')], worn_at[(10000, 'alive')]) +
          '; '.join('%s %d/%d' % (k, worn_at[(5000, k)], worn_at[(10000, k)]) for k in kinds))
    cols = sorted({o for _, o in out})
    for o in cols: print('  %-62s' % o + ' '.join('%s %4d' % (k[:5], out[(k, o)]) for k in kinds))
    print(' slot EMPTY at the sighting:')
    for (o, why) in sorted({(o, w) for _, o, w in empty}):
        print('  %-20s %-58s' % (o, why) + ' '.join('%s %3d' % (k[:5], empty[(k, o, why)]) for k in kinds))
    print(' slot HELD by a worse piece:')
    for (o, why) in sorted({(o, w) for _, o, w in worse}):
        print('  %-20s %-58s' % (o, why) + ' '.join('%s %3d' % (k[:5], worse[(k, o, why)]) for k in kinds))
    print(' .. kind known, not shown cursed, by base-AC gain over the worn piece (its enchantment and erosion counted):')
    for (o, why) in sorted({(o, w) for _, o, w in gain}):
        print('  %-20s %-58s' % (o, why) + ' '.join('%s %3d' % (k[:5], gain[(k, o, why)]) for k in kinds))
    for k, v in sorted(big.items()):
        print('  gain 2+', k, len(v))
        for x in v[:40]: print('      ', x)
    print(' slot history, for the cases with nothing visible against them:', json.dumps({'%s | %s' % k: v for k, v in sorted(hist.items())}, indent=1))
    print(' state at the sighting, for the cases with nothing visible against them:', dict(state))
    for k, v in sorted(miss.items()):
        print('  ', k, len(v)); names = Counter(norm(x.split(' ', 3)[3].rsplit(' [', 1)[0]) for x in v)
        print('      kinds:', dict(names.most_common(12)))
        for x in v[:10]: print('      ', x)
if __name__ == '__main__': main()
