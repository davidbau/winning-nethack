#!/usr/bin/env python3
"""Where do the extra ordinary purchases of the rawN run come from?  Splits the new shopgold2 events by the layout classes of a game's pieces.
usage: v2_buy_split.py EVENTS_NEW.json"""
import json, sys, collections
E = json.load(open(sys.argv[1]))
man = json.load(open('data/v2/rawn-MANIFEST.json'))
cls = collections.defaultdict(set); turns = collections.Counter()
for m in man:
    g = '|'.join(m['game']); cls[g].add(m['layout_class']); turns[(g, m['layout_class'])] += m['turns']
k = None
for g, v in E.items():
    if v['ev']: print(g, v['ev'][0]); break
cnt = collections.Counter(); tt = collections.Counter()
for g, v in E.items():
    ev = v['ev']
    c = 'curses' if 'curses' in cls[g] else 'tty'
    cnt[c] += sum(1 for e in ev if e.get('ty') == 'buy')
    tt[c] += sum(turns[(g, k)] for k in cls[g])
print(cnt, tt, {c: 1000.0 * cnt[c] / tt[c] for c in cnt})
print(collections.Counter(e.get('ty') for v in E.values() for e in v['ev']))
