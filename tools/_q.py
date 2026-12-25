import collections,re,sys
sys.path.insert(0,'tools')
rows=[]
for line in open('data/xlogfile.nh500',errors='replace'):
    r=dict(f.split('=',1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'role' in r and 'turns' in r: rows.append(r)
ALL=[r for r in rows if int(r['turns'])>=1000]
pa=collections.Counter(r['name'] for r in ALL)
C=[r for r in ALL if pa[r['name']]<=100]
ach=lambda r:set(a for a in r.get('achieveX','').split(',') if a)
dead=[r for r in C if r['death'] not in('quit','ascended','escaped')]
