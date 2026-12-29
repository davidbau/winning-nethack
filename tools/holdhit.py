# Held still while hit by an attack holding cannot stop (teleport #3956): h2h3 traces, all four roles.
import json, re, sys, os, collections
ROOT = sys.argv[1]
REST = {'rest', 'search-spot', 'spot-search', 'search-camp', 'last-wait', 'tail-wait', 'passive-wait', 'pace-hold', 'hallu-hold',
        'pet-wait', 'pet-wait-stretch', 'stair-bounce-hold', 'frontier-hold-search', 'wait-for-pet-step', 'undecided-wait', 'guard-wait'}
WARD = {'elbereth-emergency-hold', 'fast-ward-hold', 'lost-fight-ward-hold', 'post-prayer-ward-hold', 'contact-ward', 'blind-ward',
        'lost-fight-ward-write', 'elbereth-emergency-repair', 'prepare-force-ward'}
RANGED = re.compile(r'arrow|dart|dagger|knife|crossbow bolt|shuriken|spear|javelin|rock|bolt of|blast of|spit|venom|potion|zapped|exhaled|cast by|magic missile|boulder|bullet|flint|stone|cone of|ball of')
NOTRANGED = re.compile(r'fall|fell|tumbling|trap|pit|drown|lava|fountain|stairs|shaft')
def expand(series, t0, t1):
    out = {}; v = None; i = 0
    pairs = list(zip(series[0::2], series[1::2]))
    j = 0
    for t in range(t0, t1 + 1):
        while j < len(pairs) and pairs[j][0] <= t: v = pairs[j][1]; j += 1
        out[t] = v
    return out
tot = collections.Counter(); byrole = collections.defaultdict(collections.Counter); src = collections.Counter(); ex = []
for role in ('arc', 'val', 'wiz', 'mon'):
    for l in open(f'{ROOT}/{role}/games.jsonl'):
        g = json.loads(l); s = g['seed']; f = f'{ROOT}/{role}/traces/{s}.log'
        if not os.path.exists(f): continue
        dead = g.get('stopReason') == 'death'; dt = g['turns']
        hold = collections.defaultdict(set); adj = {}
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
        pos = expand(g['analysis']['series']['pos'], 0, dt + 1)
        dmg = collections.defaultdict(list)
        for d in g['analysis']['damage']:
            t, amt, hpa, kind, name = d[0], d[1], d[2], d[3], d[4]
            if kind == 'cause':
                if RANGED.search(name) and not NOTRANGED.search(name): dmg[t].append(('ranged', amt, name))
            elif t in adj and adj[t] == 0:
                dmg[t].append(('unseen', amt, name))
        held = sorted(t for t in hold if pos.get(t) is not None and pos.get(t) == pos.get(t - 1))
        runs = []
        for t in held:
            if runs and t - runs[-1][-1] <= 1: runs[-1].append(t)
            else: runs.append([t])
        for r in runs:
            if len(r) < 2: continue
            hits = [(t, x) for t in r for x in dmg.get(t, [])]
            if not hits: continue
            kept = any(t > hits[0][0] for t in r)
            if not kept: continue
            kinds = set(k for t in r for k in hold[t])
            hk = 'ward' if 'ward' in kinds and 'rest' not in kinds else 'rest' if 'rest' in kinds and 'ward' not in kinds else 'both'
            sk = '+'.join(sorted(set(x[0] for _, x in hits)))
            lost = sum(x[1] for _, x in hits)
            died = dead and r[-1] <= dt <= r[-1] + 30
            for c in (tot, byrole[role]):
                c['episodes'] += 1; c['hold:' + hk] += 1; c['src:' + sk] += 1; c['hp_lost'] += lost; c['deaths_30'] += died
                c['turns_held'] += len(r)
                if died: c['deaths_30 hold:' + hk] += 1; c['deaths_30 src:' + sk] += 1
            for _, x in hits: src[x[2]] += 1
            if died: ex.append((role, s, r[0], r[-1], dt, hk, sk, lost, g.get('deathReason')))
        tot['games'] += 1; byrole[role]['games'] += 1; tot['deaths'] += dead; byrole[role]['deaths'] += dead
print(json.dumps({'all': tot, **{k: v for k, v in byrole.items()}}, indent=1))
print('sources', src.most_common(25))
for e in ex: print(e)
