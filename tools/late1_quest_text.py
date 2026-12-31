import os
import re,json,sys
nethack_root = os.environ.get('NETHACK_ROOT') or os.path.abspath(os.path.join(
    os.path.dirname(__file__), '../../teleport/maud/nethack-c/upstream'))
src=open(os.path.join(nethack_root, 'dat/quest.lua'),errors='replace').read()
# split by role blocks at 3-space indent "   Xxx = {"
blocks={}
pos=[(m.start(),m.group(1)) for m in re.finditer(r'^   ([A-Za-z]+) = \{',src,re.M)]
pos.append((len(src),None))
for (s,n),(e,_) in zip(pos,pos[1:]): blocks[n]=src[s:e]
out={}
for role,b in blocks.items():
    if role in('msg_fallbacks',): continue
    keys={}
    for m in re.finditer(r'^      ([a-z_]+) = \{(.*?)^      \},',b,re.M|re.S):
        k,body=m.group(1),m.group(2)
        t=re.search(r'text = (?:\[\[(.*?)\]\]|"((?:[^"\\]|\\.)*)")',body,re.S)
        if not t: continue
        text=t.group(1) if t.group(1) is not None else t.group(2).encode().decode('unicode_escape')
        keys[k]=text
    out[role]=keys
print({r:len(k) for r,k in out.items()})
json.dump(out,open(sys.argv[1],'w'),indent=1)
print(list(out['Val']))
print(list(out['common']))
print(out['common'].get('banished'))
print(out['Val'].get('badlevel')); print(out['Val'].get('assignquest')); print(out['Val'].get('killed_nemesis')); print(out['Val'].get('gotit')); print(out['Val'].get('leader_first'))
