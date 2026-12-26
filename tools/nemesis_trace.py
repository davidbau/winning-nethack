import json,glob,os,re,sys
RAW=os.path.expanduser('~/nao/events/raw'); name,start,t0,t1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
rec=[]
for f in glob.glob(f'{RAW}/{name}-{start}-*.jsonl')+glob.glob(f'{RAW}/{name}-{start}.ttyrec.jsonl'):
    for l in open(f,errors='replace'):
        if l[:8].startswith('{"k":"m"'):
            try:r=json.loads(l)
            except: continue
            if r.get('t') and t0<=r['t']<=t1: rec.append(r)
rec.sort(key=lambda r:r['t'])
last=None
for r in rec:
    hp=f"{r['hp']}/{r['mhp']}"
    print(r['t'],r['loc'],hp,'|',r['x'][:110])
