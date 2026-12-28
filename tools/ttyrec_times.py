#!/usr/bin/env python3
"""First and last record time (epoch seconds) of every ttyrec file of the games in a list.

usage: ttyrec_times.py TTYREC_DIR XLOG OUT.json NPROC
Games: every xlog row with death=ascended.  Files: TTYREC_DIR/<name>-<starttime>[-<stamp>].ttyrec[.bz2].  A ttyrec is a
sequence of records (sec, usec, length: three little-endian uint32) followed by length bytes; plain files are walked by
seeking over the payload, bz2 files are read through.  Output: {game key: {'start', 'end' (xlog), 'files': [[name, first,
last, nrec, bytes], ...]}}."""
import bz2, json, multiprocessing as mp, os, re, struct, sys

RX = re.compile(r'^(.+?)-(\d{9,10})(?:-.*)?\.ttyrec(\.bz2)?$')


def times(path):
    first = last = None; n = 0
    if path.endswith('.bz2'):
        fh = bz2.open(path, 'rb')
        def skip(k): fh.read(k)
    else:
        fh = open(path, 'rb')
        def skip(k): fh.seek(k, 1)
    with fh:
        while True:
            h = fh.read(12)
            if len(h) < 12:
                break
            s, us, ln = struct.unpack('<III', h)
            if first is None:
                first = s + us / 1e6
            last = s + us / 1e6; n += 1
            skip(ln)
    return first, last, n


def work(a):
    d, f = a
    p = os.path.join(d, f)
    try:
        first, last, n = times(p)
        return f, [f, first, last, n, os.path.getsize(p)]
    except Exception as e:
        return f, [f, None, None, 0, repr(e)]


if __name__ == '__main__':
    d, xlog, out, nproc = sys.argv[1:5]
    asc = {}
    for l in open(xlog, errors='replace'):
        r = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if r.get('death') == 'ascended':
            asc[r['name'] + '-' + r['starttime']] = {'start': int(r['starttime']), 'end': int(r['endtime']), 'files': []}
    jobs = []
    for f in sorted(os.listdir(d)):
        m = RX.match(f)
        if m and m.group(1) + '-' + m.group(2) in asc:
            jobs.append((d, f))
    with mp.Pool(int(nproc)) as pool:
        for f, rec in pool.imap_unordered(work, jobs, chunksize=2):
            m = RX.match(f)
            asc[m.group(1) + '-' + m.group(2)]['files'].append(rec)
    json.dump(asc, open(out, 'w'))
    print(len(asc), 'games', sum(len(v['files']) for v in asc.values()), 'files')
