#!/usr/bin/env python3
"""Hunger counts from ybc h2h3 games (teleport #4049 handoff), the same three counts as hunger_nao.py.
- Time: heroTrajectory samples (every ~25 turns), column 10 = u.uhs (0 Satiated, 1 Not hungry, 2 Hungry,
  3 Weak, 4 Fainting, 5 Fainted); each sample's status holds until the next sample.
- Eating: trace lines "eat-floor T cell turn species" (a floor corpse) and "inventory-meal T letter" (a pack
  item). The pack item's class: the food entry that shrank between the last "hunger-eater ... pack=" list at
  or before T and the first one after T (corpse / ration / other; unknown when no list shows the change).
  Status at eating: the "hunger=N" of the last hunger-eater or meal-audit line at T or within 2 turns before,
  else the trajectory sample. Engine check: meals counted as rises of u.uhunger (column 11) between samples.
- Prayers: analysis.prayers rows [turn, p_type, p_trouble, timeoutBefore, doneTurn, timeoutAfter]; a hunger
  prayer has p_trouble 9 (TROUBLE_STARVING, Weak or worse) or -8 (TROUBLE_HUNGRY). Gap = turns since the
  game's previous prayer.
usage (on uno): hunger_ybc.py H2H3DIR OUT.json   (H2H3DIR/{arc,val,wiz,mon}/{games.jsonl,traces/})"""
import json, os, re, sys, collections
PH = lambda t: 'pre5k' if t < 5000 else '5-15k' if t < 15000 else '15k+'
UHS = {0: 'satiated', 1: 'not_hungry', 2: 'hungry', 3: 'weak', 4: 'fainting', 5: 'fainting', 6: 'fainting'}
ROLE = {'arc': 'Arc', 'val': 'Val', 'wiz': 'Wiz', 'mon': 'Mon'}
HL = re.compile(r'^(?:hunger-eater|meal-audit) (\d+) .*?hunger=(\d+)')
PACK = re.compile(r'^hunger-eater (\d+) .*pack=(\S*)')


def pack_counts(s):
    c = collections.Counter()
    for e in s.split(';'):
        if not e: continue
        q, _, name = e.partition('_')
        n = 1 if q in ('a', 'an') else int(q) if q.isdigit() else 1
        name = re.sub(r'^(?:uncursed|blessed|cursed)_', '', name)
        name = re.sub(r's$', '', name) if not name.endswith('ss') else name
        c[name] += n
    return c


def kind(name):
    return 'corpse' if 'corpse' in name else 'ration' if 'ration' in name else 'other'


def game(role, g, trace):
    S = g['heroTrajectory']['samples']
    time = collections.Counter()
    for a, b in zip(S, S[1:]):
        if b[0] > a[0]: time[(PH(a[0]), UHS.get(a[10], 'not_hungry'))] += b[0] - a[0]
    rises = sum(1 for a, b in zip(S, S[1:]) if b[11] > a[11] + 20)
    hl = []; packs = []; meals = []
    if trace and os.path.exists(trace):
        for line in open(trace, errors='replace'):
            m = HL.match(line)
            if m: hl.append((int(m.group(1)), int(m.group(2))))
            m = PACK.match(line)
            if m: packs.append((int(m.group(1)), m.group(2)))
            if line.startswith('eat-floor '):
                meals.append((int(line.split()[1]), 'floor', line.split(None, 4)[4].strip()))
            elif line.startswith('inventory-meal '):
                meals.append((int(line.split()[1]), 'pack', None))

    def status_at(t):
        best = None
        for tt, h in hl:
            if tt > t: break
            best = (tt, h)
        if best and t - best[0] <= 2: return UHS.get(best[1], 'not_hungry')
        s = None
        for r in S:
            if r[0] > t: break
            s = r[10]
        return UHS.get(s, 'not_hungry')
    eats = []
    for t, where, sp in meals:
        if where == 'floor':
            k = 'corpse'
        else:
            before = [p for tt, p in packs if tt <= t]
            after = [p for tt, p in packs if tt > t]
            k = 'unknown'
            if before and after:
                b, a = pack_counts(before[-1]), pack_counts(after[0])
                gone = [n for n in b if a[n] < b[n]]
                if gone: k = kind(gone[0])
        eats.append((t, status_at(t), k))
    prays = []
    last = None
    for r in g['analysis'].get('prayers', []):
        t = r[0]
        prays.append({'t': t, 'p_type': r[1], 'trouble': r[2], 'timeout': r[3], 'status': status_at(t), 'gap': None if last is None else t - last})
        last = t
    return {'cohort': 'ybc', 'role': role, 'game': g['seed'], 'turns': g['turns'], 'death': g.get('stopReason') == 'death',
            'time': [[a, b, v] for (a, b), v in time.items()], 'eats': eats, 'prays': prays, 'uhunger_rises': rises}


def main():
    root, outp = sys.argv[1], sys.argv[2]
    out = []
    for d, role in ROLE.items():
        for l in open(f'{root}/{d}/games.jsonl'):
            g = json.loads(l)
            out.append(game(role, g, f'{root}/{d}/traces/{g["seed"]}.log'))
    json.dump(out, open(outp, 'w'))


if __name__ == '__main__':
    main()
