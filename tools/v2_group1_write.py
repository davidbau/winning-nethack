import json,sys
R=json.load(open('data/v2/group1-metrics.json'))
def f(x):
    if x is None: return 'n/a'
    if isinstance(x,float):
        return '%.3g'%x if abs(x)<100 else '%d'%round(x)
    return str(x)
def nn(n):
    if n is None: return ''
    if isinstance(n,list): n=[x for x in n if x is not None]; return '/'.join(str(x) for x in n)
    return str(n)
flags=[];lines=[]
for r in R:
    rel=r['dd_rel']; fl=''
    if rel is not None and rel!=float('inf') and abs(rel)>0.10: fl='>10%'
    if r['old'] is not None and r['dd'] is not None and r['old']!=0 and abs(rel or 0)>0.10 or (r['old'] in (0,None) and r['dd'] not in (0,None) and r['old']==0): fl=fl or '>10%'
    sign=False
    if r['ratio'] and r['old'] and r['dd'] and (r['old']-1)*(r['dd']-1)<0: sign=True; fl+=' SIGN'
    relS='' if rel is None or rel==float('inf') else '%+.0f%%'%(rel*100)
    lines.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s |'%(r['key'].replace('|',' / '),r['chapters'],f(r['old']),f(r['dd']),relS,f(r['tty']),f(r['raw']),nn(r['old_n'])+' > '+nn(r['dd_n']),fl.strip()))
    if fl: flags.append(r)
nflag=len(flags)
head=open('/tmp/v2_head.md').read()
tail=open('/tmp/v2_tail.md').read()
open('data/v2/group1-compare.md','w').write(head.replace('@NFLAG@',str(nflag)).replace('@NROWS@',str(len(R)))+'\n'.join(lines)+'\n\n'+tail)
print(nflag,len(R))
