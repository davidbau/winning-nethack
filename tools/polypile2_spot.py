import json,sys,os
os.chdir(os.path.expanduser('~/nao/events/rawN'))
S=json.load(open('/tmp/spot.json'))
for grp,acc,st,e in S:
    M=[json.loads(l) for l in open(e['piece']+'.jsonl')]
    M=[r for r in M if r['k']=='m' and r.get('t') is not None]
    i=e['i']
    print('==',grp,acc,st,'t',e['t'],e['ev'],'pile',e['line'])
    for r in M[max(0,i-10):i+6]:
        print('  ',r['t'],r.get('hero'),r['x'][:95])
