# Job RH close-out (teleport #3956): hold-while-hit episodes and death classes on both arms.
# Same definitions as briefing tools/holdhit.py; run layout is <run>.jsonl + <run>/<seed>.log.
import json, re, sys, os, collections, glob
RUN = '/var/tmp/davidbau-ybc/run'
ARMS = {'A': 'ybc-unicorn-rh-ctl-%s-5835e265a0', 'B': 'ybc-unicorn-rht-trial-%s-8f13ef15db'}
REST = {'rest', 'search-spot', 'spot-search', 'search-camp', 'last-wait', 'tail-wait', 'passive-wait', 'pace-hold', 'hallu-hold',
        'pet-wait', 'pet-wait-stretch', 'stair-bounce-hold', 'frontier-hold-search', 'wait-for-pet-step', 'undecided-wait', 'guard-wait'}
WARD = {'elbereth-emergency-hold', 'fast-ward-hold', 'lost-fight-ward-hold', 'post-prayer-ward-hold', 'contact-ward', 'blind-ward',
        'lost-fight-ward-write', 'elbereth-emergency-repair', 'prepare-force-ward'}
RANGED = re.compile(r'arrow|dart|dagger|knife|crossbow bolt|shuriken|spear|javelin|rock|bolt of|blast of|spit|venom|potion|zapped|exhaled|cast by|magic missile|boulder|bullet|flint|stone|cone of|ball of')
NOTRANGED = re.compile(r'fall|fell|tumbling|trap|pit|drown|lava|fountain|stairs|shaft')
def expand(series, t0, t1):
    out = {}; v = None; pairs = list(zip(series[0::2], series[1::2])); j = 0
    for t in range(t0, t1 + 1):
        while j < len(pairs) and pairs[j][0] <= t: v = pairs[j][1]; j += 1
        out[t] = v
    return out
res = {}; games = {}
for arm, pat in ARMS.items():
    for role in ('val', 'wiz', 'arc', 'mon'):
        c = collections.Counter(); ex = []; src = collections.Counter()
        name = pat % role
        for l in open(f'{RUN}/{name}.jsonl'):
            g = json.loads(l); s = g['seed']; f = f'{RUN}/{name}/{s}.log'
            dead = g.get('stopReason') == 'death'; dt = g['turns']
            hold = collections.defaultdict(set); adj = {}; melee = collections.Counter()
            for line in open(f, errors='replace'):
                p = line.split(None, 3)
                if len(p) < 2 or not p[1].isdigit(): continue
                t = int(p[1])
                if p[0] in REST: hold[t].add('rest')
                elif p[0] in WARD: hold[t].add('ward')
                elif p[0] == 'fight-pos':
                    q = line.split()
                    try: adj[t] = int(q[5])
                    except: pass
            A = g['analysis']
            pos = expand(A['series']['pos'], 0, dt + 1)
            hp = expand(A['series']['hp'], 0, dt + 1); hpm = expand(A['series']['hpMax'], 0, dt + 1)
            hung = expand(A['series']['hunger'], 0, dt + 1)
            dmg = collections.defaultdict(list)
            for d in A['damage']:
                t, amt, hpa, kind, nm = d[0], d[1], d[2], d[3], d[4]
                if kind == 'cause':
                    if RANGED.search(nm) and not NOTRANGED.search(nm): dmg[t].append(('ranged', amt, nm))
                elif t in adj and adj[t] == 0:
                    dmg[t].append(('unseen', amt, nm))
            held = sorted(t for t in hold if pos.get(t) is not None and pos.get(t) == pos.get(t - 1))
            runs = []
            for t in held:
                if runs and t - runs[-1][-1] <= 1: runs[-1].append(t)
                else: runs.append([t])
            hh_death = False
            for r in runs:
                if len(r) < 2: continue
                hits = [(t, x) for t in r for x in dmg.get(t, [])]
                if not hits: continue
                if not any(t > hits[0][0] for t in r): continue
                kinds = set(k for t in r for k in hold[t])
                hk = 'ward' if kinds == {'ward'} else 'rest' if kinds == {'rest'} else 'both'
                sk = '+'.join(sorted(set(x[0] for _, x in hits)))
                lost = sum(x[1] for _, x in hits)
                died = dead and r[-1] <= dt <= r[-1] + 30
                c['episodes'] += 1; c['hold:' + hk] += 1; c['src:' + sk] += 1; c['hp_lost'] += lost; c['deaths_30'] += died
                c['turns_held'] += len(r)
                for _, x in hits: src[x[2]] += 1
                if died: hh_death = True; ex.append((s, r[0], r[-1], dt, hk, sk, lost, g.get('deathReason')))
            c['games'] += 1; c['deaths'] += dead; c['hh_death_games'] += hh_death
            # any ranged/unseen damage at all (held or not)
            c['ranged_hits'] += sum(1 for t in dmg for x in dmg[t] if x[0] == 'ranged')
            c['ranged_hp'] += sum(x[1] for t in dmg for x in dmg[t] if x[0] == 'ranged')
            cls = None
            if dead:
                last = [d for d in A['damage'] if d[0] >= dt - 20]
                fin = A['damage'][-1] if A['damage'] else None
                dr = str(g.get('deathReason'))
                hs = [str(hung.get(t)) for t in range(max(0, dt - 25), dt + 1)]
                faint = any(('aint' in h) or h in ('4', '5', '6') for h in hs)
                restn = sum(1 for t in range(dt - 20, dt + 1) if 'rest' in hold.get(t, ()) and pos.get(t) == pos.get(t - 1))
                wardn = sum(1 for t in range(dt - 20, dt + 1) if 'ward' in hold.get(t, ()) and pos.get(t) == pos.get(t - 1))
                moves = sum(1 for t in range(dt - 20, dt + 1) if pos.get(t) != pos.get(t - 1))
                rangedkill = bool(fin and fin[3] == 'cause' and RANGED.search(fin[4]) and not NOTRANGED.search(fin[4]))
                rdmg = sum(d[1] for d in last if d[3] == 'cause' and RANGED.search(d[4]) and not NOTRANGED.search(d[4]))
                tdmg = sum(d[1] for d in last) or 1
                if 'starv' in dr or faint: cls = 'hunger (starved or Fainting in last 25)'
                elif hh_death: cls = 'hold-while-hit episode within 30'
                elif rangedkill or rdmg * 2 >= tdmg: cls = 'ranged: final blow or half the last-20 damage'
                elif wardn >= 5: cls = 'melee, ward held 5+ of last 20'
                elif restn >= 5: cls = 'melee, rest/wait held 5+ of last 20'
                elif moves >= 8: cls = 'melee, moving 8+ of last 20'
                else: cls = 'melee, other (fighting)'
                c['cls:' + cls] += 1
                h30 = hp.get(max(0, dt - 30)); m30 = hpm.get(max(0, dt - 30))
                if h30 and m30:
                    c['hp30:' + ('<1/3' if h30 * 3 < m30 else '<2/3' if h30 * 3 < 2 * m30 else '>=2/3')] += 1
            games[(arm, role, s)] = (dead, dt, g.get('deathReason'), cls, g.get('deepestDungeonDepth'))
        res[(arm, role)] = (c, ex, src)
def row(k, roles=('val', 'wiz', 'arc', 'mon')):
    out = []
    for arm in 'AB':
        out.append(sum(res[(arm, r)][0][k] for r in roles))
    return out
keys = ['games', 'deaths', 'episodes', 'turns_held', 'hp_lost', 'hold:rest', 'hold:ward', 'hold:both', 'src:ranged', 'src:unseen', 'src:ranged+unseen', 'deaths_30', 'hh_death_games', 'ranged_hits', 'ranged_hp']
allk = sorted(set(k for v in res.values() for k in v[0] if k.startswith('cls:'))) + sorted(set(k for v in res.values() for k in v[0] if k.startswith('hp30:')))
print('%-55s %11s %11s %11s %11s %11s' % ('A->B', 'val', 'wiz', 'arc', 'mon', 'pooled'))
for k in keys + allk:
    cells = ['%d->%d' % tuple(row(k, (r,))) for r in ('val', 'wiz', 'arc', 'mon')] + ['%d->%d' % tuple(row(k))]
    print('%-55s %11s %11s %11s %11s %11s' % tuple([k] + cells))
print('\npaired death changes (same seed)')
for role in ('val', 'wiz', 'arc', 'mon'):
    seeds = sorted(s for (a, r, s) in games if a == 'A' and r == role)
    onlyB = [s for s in seeds if games[('B', role, s)][0] and not games[('A', role, s)][0]]
    onlyA = [s for s in seeds if games[('A', role, s)][0] and not games[('B', role, s)][0]]
    earlier = [s for s in seeds if games[('B', role, s)][0] and games[('A', role, s)][0] and games[('B', role, s)][1] < games[('A', role, s)][1]]
    later = [s for s in seeds if games[('B', role, s)][0] and games[('A', role, s)][0] and games[('B', role, s)][1] > games[('A', role, s)][1]]
    same = [s for s in seeds if games[('B', role, s)][:3] == games[('A', role, s)][:3]]
    print(role, 'died only in B', len(onlyB), 'died only in A', len(onlyA), 'both died: B earlier', len(earlier), 'B later', len(later), 'identical end', len(same))
    cb = collections.Counter(games[('B', role, s)][3] for s in onlyB + earlier); ca = collections.Counter(games[('A', role, s)][3] for s in onlyA + later)
    print('   class of B deaths in (only B + B earlier):', dict(cb))
    print('   class of A deaths in (only A + B later):  ', dict(ca))
    for s in onlyB: print('   onlyB', s, games[('B', role, s)][1:4])
    for s in onlyA: print('   onlyA', s, games[('A', role, s)][1:4])
print('\nhold-while-hit deaths')
for (arm, role), (c, ex, src) in res.items():
    for e in ex: print(arm, role, e)
for arm in 'AB':
    s = collections.Counter()
    for r in ('val', 'wiz', 'arc', 'mon'): s.update(res[(arm, r)][2])
    print(arm, 'sources', s.most_common(12))
