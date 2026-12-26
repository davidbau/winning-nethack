#!/usr/bin/env python3
"""loopwatch_scan.py TAPE.jsonl : keyword scan of message rows for the teleport/pet/exploit hypotheses"""
import sys, json, re, collections
KW = {
 'pet_bag': r'(?:kitten|cat|dog|puppy|pony|horse|Your \w+|The (?:little |large )?(?:dog|cat)) (?:drops|picks up) (?:a|the|an) [^.]*?(?:bag|sack|box|chest)',
 'pet_any_pick': r'(?:picks up|drops) ',
 'teleport': r'teleport|You feel disoriented|vanishes|You are momentarily|swirling mist|magic trap|You feel a wrenching',
 'trapdoor': r'trap door|hole|You fall through|fall through',
 'steal': r'You stole|Please pay before leaving|Be careful, sir|stop, thief|You owe|You\'ve been warned|angry|You have a little trouble',
 'scroll': r'You read|scroll of (?:teleportation|scare|gold detection)|This is a scroll',
 'wand': r'You wrest|You zap|wand of (?:teleportation|digging|create|cancellation|polymorph)',
 'cancel_poly': r'cancel|polymorph|You feel a change',
 'bag_tricks': r'bag of tricks|It develops a huge set of teeth|out of the bag',
 'leave_shop': r'Welcome (?:again )?to|Come again|Thank you for shopping|Please come again|Leave the .* outside',
 'shk_displaced': r'swap places with .*(?:shopkeeper|Izchak)|shopkeeper (?:grabs|blocks)|Pameunpeuk (?:grabs|moves)',
}
seen = set(); hits = collections.defaultdict(list)
for l in open(sys.argv[1]):
    r = json.loads(l)
    txt = re.sub(r'\s+', ' ', ' '.join(r['full'][:3])).replace(' |', '')
    for k, rx in KW.items():
        for m in re.finditer(rx, txt):
            key = (k, r['T'], m.group(0)[:40])
            if key in seen: continue
            seen.add(key); hits[k].append((r['T'], r['cur'], txt[max(0, m.start()-60):m.end()+80]))
for k, v in hits.items():
    print('==', k, len(v))
    if k in ('pet_any_pick', 'leave_shop', 'scroll', 'steal'): v = v[:6]
    for t, c, x in v[:14]: print('   T%d %s %s' % (t, c, x[:200]))
