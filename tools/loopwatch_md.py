#!/usr/bin/env python3
"""loopwatch_md.py : build data/loopwatch-rounds.md from the tapes (annotated example rounds)"""
import json, re, os, sys
D = os.path.expanduser('~/nao/events/loopwatch')
KEEP = re.compile(r'credit|offers|sold|bought|drop|Welcome|picks up|You put|owe|wallet|stashed|pick up|Pay for|You see here|Sell them|rewarded|contribution|How much|Thank you|only \d+|v - a bag|o - an uncursed sack|erased|enough gold|swap places|killed')
def show(tape, lo, hi, maxn=60):
    out = []; prev = None; t0 = None
    for l in open(os.path.join(D, tape)):
        r = json.loads(l)
        if not (lo <= r['T'] <= hi): continue
        if t0 is None: t0 = r['ts']
        top = ' '.join(re.sub(r'\s+', ' ', x).strip() for x in r['full'][:3] if x.strip())
        top = re.sub(r'\s*\|\s*', ' ', top).replace('-More--', '')
        top = top[:150]
        if not KEEP.search(top) or 'price is deducted' in top and 'bought' not in top: continue
        s = 'T%d $%s %s' % (r['T'], r['gold'], top)
        if s == prev: continue
        prev = s; out.append('%6.1fs  %s' % (r['ts'] - t0, s))
    return out[:maxn]
SECT = [
 ('1. First observed round (beginnerplayer, Pameunpeuk\'s delicatessen, Minetown, T3417-3421)',
  'bp2.jsonl', 3417, 3421,
  'The bag holds 4,000+ gold. Dropping it in the shop turns that gold into credit (+3,464). The shopkeeper offers 101 gold for the other contents; the hero says yes and gets 101 in cash. Picking the bag up takes the 3,464 credit back, then the contents are bought back for 411 out of the remaining credit. Net per round: +101 gold, -411 credit, 3 turns.'),
 ('2. A full round, mid-burst (T3603-3607)', 'bp2.jsonl', 3603, 3607,
  'The same steps with 29 items: credit total 8,613 after the drop (base 4,372 + 4,241 from the gold in the bag), sale 113 gold, pickup removes 4,241, buy-back 458 from credit, next drop shows total 8,155. Base credit falls 458 per round; cash rises 113 per round.'),
 ('3. The cat carries the bag out of the shop: credit is kept (T3577-3600)', 'bp2.jsonl', 3577, 3600,
  'The large cat picks up the bag (still holding the 4,241 gold) and drops it outside the door at (39,5)-(39,7). The hero picks it up outside, walks back in ("Welcome again") and drops it again. The credit created by the first drop was never taken back, so the next drop shows 8,613 instead of 4,372. This is the credit-cloning step, done by the pet.'),
 ('4. The shopkeeper runs dry; the hero banks the cash and leaves (T3627-3640)', 'bp2.jsonl', 3627, 3640,
  'The offer falls to "only 21 gold pieces": the shopkeeper has almost no cash left. The hero puts the 2,137 gold into the bag and walks out of the shop to the next one (Izchak\'s lighting store at T3650).'),
 ('5. The second game of the same account, Eed-morra\'s hardware store (bag called "oil?", T6455-6465)', 'bp1.jsonl', 6455, 6465,
  'The same cycle in another shop with the same bag; the pet also carries the bag around here (see the keyword scan: 24 pet bag pick-ups and drops).'),
 ('6. bobapplepie with a sack of gems (Akureyri\'s general store, Minetown, T5252-5257)', 'bob.jsonl', 5252, 5257,
  'Sacks of gems: the shopkeeper pays 1,685 then 1,394 gold for the contents; the hero buys the sack back for 4,577, partly from credit. When the credit is erased the hero cannot pay ("You don\'t have enough gold ... Maybe you have some gold stashed away?") and the burst stops.'),
 ('7. The cash is spent on protection (beginnerplayer, T4871-4874)', 'bp2.jsonl', 4871, 4874,
  'With 14,423 gold on hand the hero buys protection from the priestess three times in four turns, for 8,241, 2,091 and 2,181 gold.'),
]
with open(sys.argv[1], 'w') as fo:
    fo.write('# Shop bag loop: annotated rounds\n\nScreens trimmed to the message lines. Times are seconds since the first line shown. Source: ttyrec replays of beginnerplayer (two games) and bobapplepie.\n')
    for title, tape, lo, hi, note in SECT:
        fo.write('\n## %s\n\n%s\n\n```\n' % (title, note))
        for s in show(tape, lo, hi): fo.write(s + '\n')
        fo.write('```\n')
print('ok')
