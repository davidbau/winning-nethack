import json,re,collections,sys
Q=json.load(open(sys.argv[1]))
runs=collections.defaultdict(set)   # run -> set of (role,key)
def norm(s): return re.sub(r'\s+',' ',s.lower()).strip(' "')
for role,keys in Q.items():
    for k,t in keys.items():
        for line in t.split('\n'):
            line=line.strip()
            for run in re.split(r'%[A-Za-z%]+[A-Za-z]?',line):
                r=norm(run)
                if len(r)>=18: runs[r].add((role,k))
sig=collections.defaultdict(list)
for r,s in runs.items():
    keys={k for _,k in s}; roles={ro for ro,_ in s}
    if len(keys)==1:  # distinctive for one key (maybe multiple roles)
        sig[list(keys)[0]].append((r,sorted(roles)))
print({k:len(v) for k,v in sig.items()})
json.dump({k:[r for r,_ in v] for k,v in sig.items()},open(sys.argv[2],'w'),indent=0)
