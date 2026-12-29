# SS job (teleport #4052 8182706455): Wizard slow-step episodes vs deaths, run on uno over the unicorn traces.
import json,sys,collections,re,os
R='/var/tmp/davidbau-ybc/run/'
def load(name):
    G={}
    for l in open(R+name+'.jsonl'):
        g=json.loads(l); G[g['seed']]=g
    return G
for arm,name in (('ctl','ybc-unicorn-ss-ctl-wiz-939d28cbab'),('trial','ybc-unicorn-sst-trial-wiz-c9bc509927')):
    G=load(name); c=collections.Counter(); kills=collections.Counter()
    for s,g in G.items():
        dead=g.get('stopReason')=='death'; dt=g['turns']; killer=(g.get('deathReason') or '')
        steps=[]; strikes=[]
        f=R+name+'/%s.log'%s
        if not os.path.exists(f): continue
        for l in open(f,errors='replace'):
            if l.startswith('slow-step '):
                p=l.split(None,4); steps.append((int(p[1]),p[4].strip()))
            elif l.startswith('strike '):
                p=l.split(); strikes.append((int(p[1]),' '.join(p[3:p.index('wielded')]) if 'wielded' in p else p[3]))
        # episodes: group steps per threat with gaps <=10
        eps=[]
        for t,n in steps:
            if eps and eps[-1][2]==n and t-eps[-1][1]<=10: eps[-1][1]=t
            else: eps.append([t,t,n])
        c['games']+=1; c['deaths']+=dead; c['step_lines']+=len(steps); c['episodes']+=len(eps)
        for a,b,n in eps:
            re_=any(b<ts<=b+20 and nm==n for ts,nm in strikes)
            c['re-engaged within 20']+=re_
            if dead and b<=dt<=b+50 and n in killer: c['died to that monster within 50']+=1
        if dead:
            near=[e for e in eps if e[1]<=dt<=e[1]+50]
            c['deaths with a step-away in last 50 turns']+=bool(near)
            if near and any(e[2] in killer for e in near): c['  ...killed by the monster stepped from']+=1
            kills[killer.split(',')[0]]+=1
    print(arm,dict(c))
    print('  top killers',kills.most_common(12))
