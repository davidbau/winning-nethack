#!/usr/bin/env python3
"""Find NAO accounts with recent ttyrecs and read the tail status line of each account's newest file.
1 request/s, generic UA. Output data/watch/live.json (per account: files list, tail status)."""
import re, sys, time, json, os, urllib.request, urllib.parse, datetime, subprocess
UA = 'nethack-briefing-research'
B = 'https://www.alt.org/nethack/userdata/'
def req(u, rng=None):
    time.sleep(1.0)
    h = {'User-Agent': UA}
    if rng: h['Range'] = rng
    return urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=60).read()
subprocess.run(['curl', '-s', '-A', UA, '-o', 'data/xlog-live.nh500', 'https://www.alt.org/nethack/xlogfile.nh500'], check=True)
last = {}
for l in open('data/xlog-live.nh500', errors='replace'):
    d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
    last[d['name']] = max(last.get(d['name'], 0), int(d.get('endtime', 0)))
mx = max(last.values()); now = time.time()
cand = {n for n, e in last.items() if e > mx - 60 * 86400}
acc = json.load(open('data/watch/accounts.json'))
cutoff = (datetime.datetime.utcnow() - datetime.timedelta(days=9)).isoformat()
cand |= {n for n, v in acc.items() if v['dir_mtime'] > cutoff}
cand = sorted(cand)
print(len(cand), 'candidates', file=sys.stderr)
out = {}
if os.path.exists('data/watch/live.json'): out = json.load(open('data/watch/live.json'))
for i, n in enumerate(cand):
    if n in out: continue
    try:
        h = req(B + n[0] + '/' + urllib.parse.quote(n) + '/ttyrec/').decode('utf8', 'replace')
    except Exception as e:
        out[n] = {'err': str(e)}; continue
    files = []
    for m in re.finditer(r'<a href="([^"]+\.ttyrec)">[^<]*</a>\s+(\d\d-\w{3}-\d{4} \d\d:\d\d)\s+(\d+)', h):
        files.append([urllib.parse.unquote(m.group(1)), datetime.datetime.strptime(m.group(2), '%d-%b-%Y %H:%M').isoformat(), int(m.group(3))])
    rec = {'files': files, 'last_xlog_end': last.get(n)}
    if files:
        f = files[-1]
        try:
            b = req(B + n[0] + '/' + urllib.parse.quote(n) + '/ttyrec/' + urllib.parse.quote(f[0]), 'bytes=-40000')
            t = b.decode('latin1')
            ts = re.findall(r'T:(\d+)', t)
            rec['tail'] = {'T': int(ts[-1]) if ts else None,
                           'dlvl': (re.findall(r'Dlvl:(\d+)', t) or [None])[-1],
                           'xl': (re.findall(r'Xp:(\d+)', t) or re.findall(r'Exp:(\d+)', t) or [None])[-1],
                           'tail_has_dungeon_overview': 'Dungeon overview' in t}
        except Exception as e:
            rec['tail'] = {'err': str(e)}
    out[n] = rec
    if i % 25 == 0:
        json.dump(out, open('data/watch/live.json', 'w'))
        print(i, file=sys.stderr, flush=True)
json.dump(out, open('data/watch/live.json', 'w'))
print('done', file=sys.stderr)
