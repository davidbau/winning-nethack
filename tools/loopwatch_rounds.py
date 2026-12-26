#!/usr/bin/env python3
"""loopwatch_rounds.py TAPE.jsonl OUT.json : extract per-round events (drop/credit/sold/bought/pay) with timestamps from a loopwatch tape"""
import sys, json, re, collections
tape, out = sys.argv[1], sys.argv[2]
DROP = re.compile(r'You drop (?:a|an|the) ([^.]*?(?:bag|sack|box|chest)[^.]*?)\.\s*(?:(\d+) zorkmids added to your credit; total is now (\d+) zorkmids)?')
CRED_ADD = re.compile(r'(\d+) zorkmids added to your credit; total i\s*s now (\d+) zorkmids')
RED = re.compile(r'Your credit is (reduced by (\d+) zorkmids|erased)')
SOLD = re.compile(r'You sold (?:the contents of )?(.+?) for (\d+) gold pieces')
BOUGHT = re.compile(r'You bought (.+?) for (\d+) gold pieces')
OFFER = re.compile(r'(\S+) offers (\d+) gold pieces? for (.+?)\.? Sell')
HAVE = re.compile(r'You have (\d+) zorkmids credit at ([^.]+?)[.]')
ONLY = re.compile(r'only (\d+) zorkmids for the contents of this bag')
WEL = re.compile(r"Welcome (?:again )?to ([^!]+)!")
ev = []; seen = set()
for l in open(tape):
    r = json.loads(l)
    txt = re.sub(r'\s+', ' ', ' '.join(r['full'][:3])).replace('- -More--', '').replace('-More--', '')
    txt2 = txt.replace(' |', '')
    for name, rx in (('drop', DROP), ('cred_add', CRED_ADD), ('reduced', RED), ('sold', SOLD), ('bought', BOUGHT), ('offer', OFFER), ('have', HAVE), ('only', ONLY), ('welcome', WEL)):
        for m in rx.finditer(txt2):
            k = (name, r['T'], m.group(0)[:60])
            if k in seen: continue
            seen.add(k)
            ev.append(dict(ev=name, T=r['T'], ts=r['ts'], gold=r['gold'], g=list(m.groups()), cur=r['cur'], dlvl=r['dlvl'], xl=r['xl']))
json.dump(ev, open(out, 'w'))
print(tape, len(ev), collections.Counter(e['ev'] for e in ev))
