import sys,json,re,collections,statistics as st
tape=sys.argv[1]
seen=set(); gold=[]
for l in open(tape):
    r=json.loads(l); txt=re.sub(r'\s+',' ',' '.join(r['full'][:3])).replace(' |','')
    if r['gold'] is not None: gold.append((r['T'],r['gold']))
    for rx in (r'Thou hast been rewarded for thy devotion', r'Cheapskate', r'pious individual', r'I thank thee for thy contribution', r'How much will you offer', r'You feel a certain', r'You have a feeling of reconciliation', r'You feel that .* is well-pleased',r'asks you for a contribution'):
        for m in re.finditer(rx,txt):
            k=(rx,r['T'])
            if k in seen: continue
            seen.add(k); print('T%d $%s %s'%(r['T'],r['gold'],txt[max(0,m.start()-40):m.end()+60][:170]))
# gold series sampled every 100 turns
last=None; out=[]
for t,g in gold:
    if last is None or t>=last+100: out.append((t,g)); last=t
print('gold every 100 turns:',out)
