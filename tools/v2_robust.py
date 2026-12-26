#!/usr/bin/env python3
"""Robustness of the curses counts: per-account median rate per 1,000 turns of travel, farlook and pickup-menu prompts, counted two ways.
(a) message records of the curses reader (what the scanners use); (b) for curses pieces, the reader's own frame counters in the
piece header ('pat': travel; farlook + farlook2; pickup), which count screens showing the prompt and so do not repeat a prompt whose
message line is redrawn.  tty pieces use the message count in both.  The pickup menu is invisible in curses message records, so (a) for
pickup counts tty pieces only.
usage: v2_robust.py SCANDIR LABELS.json OUT.json"""
import collections, glob, json, os, statistics, sys
sd, labf, out = sys.argv[1:4]
lab = {os.path.basename(x[0]): x for x in json.load(open(labf))}
hdr = {}
for b, x in lab.items():
    h = json.loads(open(x[0]).readline()); hdr[b] = (h.get('iface'), h.get('pat', {}))
acc = collections.defaultdict(lambda: {'T': 0, 'Tt': 0, 'a': collections.Counter(), 'b': collections.Counter(), 'at': collections.Counter()})
for f in glob.glob(os.path.join(sd, 'v2_cmds_scan.s*.jsonl')):
    for l in open(f):
        s = json.loads(l); L = lab.get(s['file'])
        if not L: continue
        a = acc[(L[1], L[2])]; T = sum(s['turns'].values()); a['T'] += T
        iface, pat = hdr[s['file']]
        cur = iface == 'curses'
        if not cur: a['Tt'] += T
        for k, pk in (('travel', lambda p: p.get('travel', 0)), ('farlook', lambda p: p.get('farlook', 0) + p.get('farlook2', 0)), ('pickup_menu', lambda p: p.get('pickup', 0))):
            n = sum(s['cnt'].get(k, {}).values())
            a['a'][k] += n
            a['b'][k] += pk(pat) if cur else n
            if not cur: a['at'][k] += n
res = {}
for g in ('ascended', 'near', 'other'):
    A = [a for (kk, nm), a in acc.items() if kk == g and a['T'] >= 3000]
    for k in ('travel', 'farlook', 'pickup_menu'):
        ra = [1000 * a['a'][k] / a['T'] for a in A]; rb = [1000 * a['b'][k] / a['T'] for a in A]
        rt = [1000 * a['at'][k] / a['Tt'] for a in A if a['Tt'] >= 3000]
        res.setdefault(k, {})[g] = {'accounts': len(A), 'median_messages': statistics.median(ra) if ra else None,
                                    'median_header_for_curses': statistics.median(rb) if rb else None,
                                    'median_tty_pieces_only': statistics.median(rt) if rt else None, 'accounts_tty': len(rt)}
json.dump(res, open(out, 'w'), indent=1)
for k, d in res.items():
    print(k, {g: (v['accounts'], round(v['median_messages'], 2), round(v['median_header_for_curses'], 2), round(v['median_tty_pieces_only'] or 0, 2)) for g, v in d.items()})
