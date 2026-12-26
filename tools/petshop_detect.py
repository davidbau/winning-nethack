#!/usr/bin/env python3
"""Pet shoplifting detector over the raw per-message tables.
usage: petshop_detect.py OUT.json   (reads ~/nao/events/raw/*.jsonl, ~/nao/events/gold/games/*.json)"""
import os,json,glob,re,collections,sys
R=os.path.expanduser('~/nao/events/raw'); G=os.path.expanduser('~/nao/events/gold/games')
NOVERBOSE={'Jamiro','rsa','recuerdo','Hamfist'}
WALL=set('│─┌┐└┘├┤┬┴┼|-')
PET_SPECIES=['little dog','dog','large dog','kitten','housecat','large cat','pony','horse','warhorse','jackal','wolf']
def meta():
    m={}
    for f in glob.glob(G+'/*.json'):
        d=json.load(open(f)); m[(d['name'],str(d['start']))]=d
    return m
GREET=re.compile(r'(?:Hello|Velkommen|Salutations|Aloha|Guten Tag|Konnichi wa|Shalom|Ni hao|Bon jour|Buenos dias|Ciao|Hola|Dobry den|Ahoj|Sawubona|Namaste|[A-Z][a-z]+)[^"]*?,\s*[\w .-]+!\s+Welcome( again)? to ([\w\' .-]+?)!')
ENTER=re.compile(r'You enter ([\w\' .-]+?)(?: again)?!')
def foot(win,hero_rc):
    """flood fill the shop interior from the cells beside the hero (door), return set of (dx,dy) relative to hero and truncated flag"""
    H=len(win); W=max(len(r) for r in win); rows=[r.ljust(W) for r in win]
    hr,hc=hero_rc
    best=None
    for dr,dc in ((0,1),(0,-1),(1,0),(-1,0)):
        sr,sc=hr+dr,hc+dc
        if not(0<=sr<H and 0<=sc<W): continue
        ch=rows[sr][sc]
        if ch in WALL or ch in ' #': continue
        seen={(sr,sc)}; st=[(sr,sc)]; trunc=False
        while st:
            r,c=st.pop()
            for a in (-1,0,1):
                for b in (-1,0,1):
                    rr,cc=r+a,c+b
                    if (rr,cc)==(hr,hc) or (rr,cc) in seen: continue
                    if not(0<=rr<H and 0<=cc<W): trunc=True; continue
                    ch=rows[rr][cc]
                    if ch in WALL: continue
                    if ch==' ': 
                        if a==0 or b==0: trunc=True
                        continue
                    if ch=='#': continue
                    seen.add((rr,cc)); st.append((rr,cc))
                    if len(seen)>200: trunc=True; st=[]; break
                if not st: break
        if best is None or len(seen)>len(best[0]): best=(seen,trunc)
    if not best or len(best[0])<4: return None
    return {(c-hc,r-hr) for r,c in best[0]}, best[1]
def norm(item):
    s=item.strip().rstrip('.')
    s=re.sub(r'\s*\((?:unpaid|for sale)[^)]*\)','',s)
    s=re.sub(r'\s*\(\d+ zorkmids?\)','',s)
    s=re.sub(r'^(?:an?|the|\d+)\s+','',s)
    s=re.sub(r'^(?:uncursed|cursed|blessed)\s+','',s)
    s=re.sub(r'^(?:[+-]\d+)\s+','',s)
    s=re.sub(r'\s*\(.*?\)','',s)
    return s
def base(item):
    # singularize crudely
    s=norm(item); s=re.sub(r'\b(\w+?)(?:es|s)\b(?= (?:labeled|called|of|named))',r'\1',s); return s
HEROPICK=re.compile(r'^([a-zA-Z$]) - (.+?)\.?$')
PICK=re.compile(r'^(.+?) picks up (.+?)\.$')
DROP=re.compile(r'^(.+?) drops (.+?)\.$')
def petnames(ms):
    """species/proper names consistent with a tame d/f/u: from highlighted neighbors at pick/drop time"""
    names=collections.Counter(); anyhi=False
    for r in ms:
        if r['k']!='m': continue
        for c in r.get('nb') or []:
            if len(c)>=4 and c[2]=='r': anyhi=True
        x=re.sub(r'^\W+','',r['x'])
        m=PICK.match(x) or DROP.match(x)
        if not m: continue
        nm=m.group(1)
        for c in r.get('nb') or []:
            if c[0] in 'dfu' and c[2]=='r' and abs(c[3])<=1 and abs(c[4])<=1: names[nm]+=1
    return names,anyhi
def run(out):
    M=meta(); games=collections.defaultdict(list)
    for f in glob.glob(R+'/*.jsonl'):
        m=re.match(r'(.+?)-(\d{9,10})',os.path.basename(f))
        if m and (m.group(1),m.group(2)) in M: games[(m.group(1),m.group(2))].append(f)
    res=[]
    for g,fs in games.items():
        d=M[g]; kind='ascended' if d['kind'] in ('asc','ascended') else 'near'
        piecefiles=[]
        for f in fs:
            ms=[]; hdr=None
            for l in open(f):
                try:r=json.loads(l)
                except: continue
                if r.get('k')=='H': hdr=r
                elif r.get('k') in ('m','L') and r.get('t') is not None: ms.append(r)
            piecefiles.append((os.path.basename(f),ms))
        for fname,ms in piecefiles:
            # dedupe consecutive identical (t,x)
            seen=set(); mm=[]
            for r in ms:
                key=(r['t'],r.get('x'),r.get('k'))
                if r['k']=='m' and key in seen: continue
                seen.add(key); mm.append(r)
            ms=sorted(mm,key=lambda r:r['t'])
            names,anyhi=petnames(ms)
            petset={n for n,c in names.items() if c>=1}
            visits=[]; cur=None
            for i,r in enumerate(ms):
                if r['k']=='L':
                    if cur: cur['end']=r['t']; cur['end_why']='level change'; visits.append(cur); cur=None
                    continue
                x=re.sub(r'^\W+','',r['x'])
                gm=GREET.search(x); em=ENTER.search(x)
                if (gm or em) and r.get('hero') and r.get('win'):
                    if cur: cur['end']=r['t']; cur['end_why']='new greeting'; visits.append(cur)
                    win=r['win']; hx=r.get('hx') or r['hero']
                    # hero in window: find '@' in the row at index 5 / col 10 center
                    hr,hc=None,None
                    H=len(win); 
                    for rr,row in enumerate(win):
                        pass
                    hr,hc=5,10
                    if len(win)<=hr or len(win[hr])<=hc or win[hr][hc]!='@':
                        # search '@' with hero nearest the center
                        c=[(abs(rr-5)+abs(cc-10),rr,cc) for rr,row in enumerate(win) for cc,ch in enumerate(row) if ch=='@']
                        if c: _,hr,hc=min(c)
                    fp=foot(win,(hr,hc)) if hr is not None else None
                    name=(gm.group(2) if gm else em.group(1))
                    cur={'greet_t':r['t'],'d':r['d'],'loc':r['loc'],'door':r['hero'],'shop':name,'foot':sorted(fp[0]) if fp else None,'trunc':fp[1] if fp else None,'idx':i,'events':[],'pet_present':False,'xl':r['xl']}
            if cur: cur['end']=ms[-1]['t']; cur['end_why']='piece end'; visits.append(cur)
            # per visit scan
            for v in visits:
                dx,dy=v['door']; F={(dx+a,dy+b) for a,b in v['foot']} if v['foot'] else None
                inshop=lambda p:(p is not None and F is not None and tuple(p) in F)
                evs=[]
                for r in ms[v['idx']+1:]:
                    if r['t']>v['end']+400: break   # allow retrieval shortly after the visit
                    if r['k']=='L': break
                    if r['loc']!=v['loc']: break
                    x=re.sub(r'^\W+','',r['x']); hero=r.get('hero')
                    nb=r.get('nb') or []
                    pets=[c for c in nb if c[0] in 'dfu' and abs(c[3])<=1 and abs(c[4])<=1 and (c[2]=='r' or not anyhi)]
                    pp=(hero[0]+pets[0][3],hero[1]+pets[0][4]) if (hero and pets) else None
                    if r['t']<=v['end'] and pets: v['pet_present']=True
                    m=PICK.match(x)
                    if m and (m.group(1) in petset or (pets and m.group(1).split(' ',1)[-1] in PET_SPECIES) or (m.group(1) in names)):
                        evs.append(dict(ev='pet_pick',t=r['t'],name=m.group(1),item=m.group(2),hero_in=inshop(hero),pet_in=inshop(pp) if pp else None,hero=hero)); continue
                    m=DROP.match(x)
                    if m and (m.group(1) in petset):
                        evs.append(dict(ev='pet_drop',t=r['t'],name=m.group(1),item=m.group(2),hero_in=inshop(hero),pet_in=inshop(pp) if pp else None,hero=hero)); continue
                    m=HEROPICK.match(x)
                    if m and len(x)<120:
                        evs.append(dict(ev='hero_pick',t=r['t'],item=m.group(2),letter=m.group(1),unpaid='unpaid' in x,hero_in=inshop(hero),hero=hero)); continue
                    if re.match(r'^You drop ',x): evs.append(dict(ev='hero_drop',t=r['t'],item=x[9:],hero_in=inshop(hero),hero=hero)); continue
                    if re.search(r'You stole|You owe|angry|Thief|robbed|You bought|credit|Thank you for shopping',x): evs.append(dict(ev='shk',t=r['t'],x=x[:120])); continue
                v['events']=evs
                v['game']='|'.join(g); v['kind']=kind; v['file']=fname
                res.append(v)
    json.dump(res,open(out,'w'))
    print(len(res),'visits;',sum(1 for v in res if v['foot']),'with footprint;',sum(1 for v in res if any(e['ev']=='pet_pick' for e in v['events'])),'with a pet pick')
if __name__=='__main__': run(sys.argv[1])
