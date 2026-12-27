#!/usr/bin/env python3
import json,random,statistics as S,collections,re,sys,os
KINDS=tuple(os.environ.get('FIRSTS_KINDS','ascended,near').split(','))   # ordinary_firsts.sh sets ordinary
G=json.load(open(sys.argv[1]))
def cover(g):
    iv=sorted((a,b) for a,b in g['pieces'] if a is not None and b is not None)
    tot=0;cur=None
    for a,b in iv:
        if cur and a<=cur[1]: cur[1]=max(cur[1],b)
        else:
            if cur: tot+=cur[1]-cur[0]
            cur=[a,b]
    if cur: tot+=cur[1]-cur[0]
    return tot/max(1,g['turns']), (min(a for a,b in iv) if iv else None)
def first(g,name,filt=None):
    L=g['ev'].get(name,[])
    if filt: L=[e for e in L if filt(e)]
    return min(L,key=lambda e:e['t']) if L else None
def first_any(g,names,filt=None):
    c=[first(g,n,filt) for n in names]; c=[x for x in c if x]
    return min(c,key=lambda e:e['t']) if c else None
def wsess(g):
    # collapse typing echoes into sessions; success = no fail and a scroll/spellbook line follows
    out=[]
    for kind in ('write_scroll','write_spellbook'):
        L=sorted(g['ev'].get(kind,[]),key=lambda e:e['t'])
        sess=[]
        for e in L:
            if sess and e['t']-sess[-1][-1]['t']<=3: sess[-1].append(e)
            else: sess.append([e])
        for s in sess:
            last=s[-1]
            nx=' '.join(sum((e['extra']['nxt'] for e in s),[]))
            if any(e['extra']['fail'] for e in s): continue
            ok=re.search(r'- an? (?:blessed |uncursed |cursed )?(?:scroll|spellbook)s? ',nx) or 'warps strangely' in nx
            if not ok: continue
            ans=max((e['extra']['ans'] for e in s),key=len)
            out.append(dict(last,kind=kind,ans=ans))
    return sorted(out,key=lambda e:e['t'])
def mk(g,name):
    if name=='hw_made':   # altar prayer glow, or blessing water by dipping into holy water
        return first_any(g,['hw_altar','hw_dipwater'])
    if name=='hw_upper': # first sight of holy water, non-priests only
        return None if g['role']=='Pri' else first_any(g,['hw_altar','hw_dipwater','hw_seen'])
    if name=='marker':
        w=[e for e in wsess(g) if e['kind']=='write_scroll']; return w[0] if w else None
    if name=='polypile':
        return first_any(g,['shudder','zap_after_drops'])
    if name=='shudder': return first(g,'shudder')
    if name=='polyhard': return first(g,'shudder')
def q(a,p):
    a=sorted(a);
    if not a: return None
    k=(len(a)-1)*p;f=int(k);c=min(f+1,len(a)-1);return a[f]+(a[c]-a[f])*(k-f)
def boot(vals_by_acc,fn,B=400):
    accs=list(vals_by_acc);res=[]
    for _ in range(B):
        s=[];
        for a in random.choices(accs,k=len(accs)): s+=vals_by_acc[a]
        if s: res.append(fn(s))
    res.sort(); return (res[int(.05*len(res))],res[int(.95*len(res))]) if res else None
random.seed(1)
R={}; COV={}
for kind in KINDS:
    gs=[g for g in G if g['kind']==kind]
    for name in ('hw_made','hw_upper','marker','polyhard','polypile'):
        rows=[]
        for g in gs:
            e=mk(g,name)
            if not e: continue
            cv,first_t=cover(g)
            rows.append(dict(acc=g['account'],role=g['role'],t=e['t'],d=e['d'],xl=e['xl'],hp=e['hp'],ac=e['ac'],turns=g['turns'],cov=cv,start=first_t,fromstart=(first_t is not None and first_t<=300)))
        elig=[g for g in gs if (name!='hw_upper' or g['role']!='Pri')]
        res=dict(n_events=len(rows),n_games=len(elig),n_accounts=len({r['acc'] for r in rows}))
        for lab,sub in (('all',rows),('fromstart',[r for r in rows if r['fromstart']])):
            if not sub: continue
            d={}
            for f in ('t','d','xl','hp','ac'):
                v=[r[f] for r in sub if r[f] is not None]
                d[f]=[round(q(v,p),1) for p in (.1,.25,.5,.75,.9)] if v else None
            byacc=collections.defaultdict(list)
            for r in sub: byacc[r['acc']].append(r['t'])
            d['t_med_ci']=boot(byacc,lambda s:S.median(s))
            d['n']=len(sub)
            d['norm_med']=round(S.median([r['t']/r['turns'] for r in sub if r['turns']]),3)
            res[lab]=d
        res['rows']=rows
        R[(kind,name)]=res
# fraction of games with event among fully-covered (>=0.7 cov) games
for kind in KINDS:
    gs=[g for g in G if g['kind']==kind]
    for name in ('hw_made','marker','polypile','polyhard'):
        full=[g for g in gs if cover(g)[0]>=0.5]
        ev=[g for g in full if mk(g,name)]
        print(kind,name,'games>=50%cov',len(full),'with event',len(ev)); COV[kind+'|'+name]=[len(ev),len(full)]
out={}
for (k,n),v in R.items():
    w={a:b for a,b in v.items() if a!='rows'}
    out[k+'|'+n]=dict(w,rows=v['rows'])
    print(k,n,json.dumps(w,default=str))
out['_cover50']=COV
json.dump(out,open(sys.argv[2],'w'))
