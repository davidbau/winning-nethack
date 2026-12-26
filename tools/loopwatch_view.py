import sys,json,re
f,lo,hi=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); t0=None; prev=None
for l in open(f):
    r=json.loads(l)
    if not (lo<=r['T']<=hi): continue
    if t0 is None: t0=r['ts']
    top=' | '.join(re.sub(r'\s+',' ',x).strip()[:150] for x in r['full'][:3] if x.strip())
    s=f"{r['ts']-t0:8.2f} T{r['T']} ${r['gold']} cur{tuple(r['cur'])} {top}"
    if s[9:]!=prev: print(s)
    prev=s[9:]
