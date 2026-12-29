# Last 20 turns of the ybc Wizard deaths with no hero attack (teleport #3956). Run in /scratch/cleaver/tactics/wizsp (games.jsonl, tr/, cscan/ from combat_scan.py, no_attack.json); classes made inline from na_rows.json.
import json,re,collections,sys
G={str(json.loads(l)['seed']):json.loads(l) for l in open('games.jsonl')}
no=json.load(open('no_attack.json'))
ACTS=('rest','search-spot','flee-step','proactive-retreat','contact-retreat','elbereth-emergency-hold','emergency-prayer','eat-floor','inventory-meal','stair-kite','escape-plan','hunt-target','approach','tactical-step','flee-continuation','last-wait','blind-ward','contact-ward','fast-ward-hold','lost-fight-ward-write','quaff-healing','impaired','engulfed-wait','hallu-hold','pet-wait','passive-wait','goal-stair','routine-descent','backtrack','zap-wand','apply-uhorn','hunger-prayer','watch-starve','elbereth-emergency-repair','leave-elb-hit','prepare-force-ward','burst-ward-admit','pace-hold','meal-walk')
out=[]
for s in no:
    g=G[s]; dt=g['turns']; a=g['analysis']
    S=[r for r in g['heroTrajectory']['samples'] if dt-25<=r[0]<=dt]
    hung=max((r[10] for r in S),default=None)
    pr=[p for p in a.get('prayers',[]) if dt-20<=p[0]<=dt]
    dmg=[d for d in a['damage'] if dt-20<=d[0]<=dt]
    killers=collections.Counter(d[4] for d in dmg)
    strat=collections.Counter(); acts=collections.Counter(); cur=None
    for l in open(f'tr/{s}.log'):
        p=l.split()
        if len(p)>1 and p[1].isdigit() and not l.startswith('n '): cur=int(p[1])
        if cur is None or not (dt-20<=cur<=dt): continue
        if p and p[0]=='strategy': strat[p[1]]+=1
        if p and p[0] in ACTS: acts[p[0]]+=1
    msgs=[]; samples=[]
    for l in open(f'cscan/{s}.ttyrec.jsonl'):
        r=json.loads(l)
        if r.get('t') is None or not (dt-20<=r['t']<=dt): continue
        if r['k']=='m': msgs.append(r['x'])
        if r['k']=='P': samples.append(r)
    moves=sum(1 for a_,b_ in zip(samples,samples[1:]) if a_['h']!=b_['h'])
    out.append(dict(seed=s,T=dt,death=g.get('deathReason'),hunger=hung,prayers=[(p[0],p[1],p[2]) for p in pr],killers=dict(killers),
        samples=len(samples),moves=moves,strat=dict(strat.most_common(6)),acts=dict(acts),msgs=msgs,
        near=[[m[0] for m in x['mon']] for x in samples[-3:]], dlvl=S[-1][6] if S else None))
json.dump(out,open('na_rows.json','w'))
for o in out:
    print('=== %(seed)s T%(T)d D%(dlvl)s %(death)s | hunger=%(hunger)s prayers=%(prayers)s dmg=%(killers)s'%o)
    print('   samples=%(samples)d moves=%(moves)d strat=%(strat)s'%o)
    print('   acts=%(acts)s near=%(near)s'%o)
    mx=re.compile(r'You faint|can\'t move|frozen|paralyz|asleep|stiffen|consciousness|Elbereth|You write|begin praying|^It |You are hit by|cannot see|blind|stuck|feel weak|stoned|kill|The [a-z -]+ (hits|bites|misses|claws|stings|butts|kicks|touches|shoots|thrusts)')
    print('   msgs=%s'%[m for m in o['msgs'] if mx.search(m)][-8:])
