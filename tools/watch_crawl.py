#!/usr/bin/env python3
"""Crawl NAO userdata listings; record accounts whose directory changed recently.
1 request per second, generic UA. Output data/watch/accounts.json."""
import re, sys, time, json, urllib.request, datetime
UA = 'nethack-briefing-research'
BASE = 'https://www.alt.org/nethack/userdata/'
def get(u):
    time.sleep(1.0)
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=60).read().decode('utf8', 'replace')
def parse(h):
    out = []
    for m in re.finditer(r'<a href="([^"]+)/">[^<]*/</a>\s+(\d\d-\w{3}-\d{4} \d\d:\d\d)', h):
        out.append((m.group(1), datetime.datetime.strptime(m.group(2), '%d-%b-%Y %H:%M').isoformat()))
    return out
inits = [n for n, _ in parse(get(BASE))]
acc = {}
for i in inits:
    for n, t in parse(get(BASE + i + '/')):
        acc[n] = {'dir_mtime': t, 'init': i}
json.dump(acc, open('data/watch/accounts.json', 'w'))
print(len(acc), 'accounts')
