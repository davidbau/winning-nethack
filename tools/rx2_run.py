#!/usr/bin/env python3
"""Resumable native-size re-extraction of a list of ttyrec pieces into raw2/.
usage: rx2_run.py PIECES.json LAYOUT[,LAYOUT...] TTYREC_DIR OUTDIR NPROC
Skips pieces whose output exists. Logs progress to OUTDIR/../rx2.log."""
import json, multiprocessing as mp, os, sys, time, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sizeaudit_extract as sx

def work(a):
    name, d, out = a
    path = os.path.join(d, name)
    if not os.path.exists(path) and os.path.exists(path + '.bz2'): path += '.bz2'
    try:
        h = sx.process(path, out, True)
        return (name, h.get('iface'), h.get('size'), h.get('last_T'), None)
    except Exception as e:
        return (name, None, None, None, repr(e))

if __name__ == '__main__':
    pj, lays, d, out, n = sys.argv[1:6]
    P = json.load(open(pj))
    names = [x for l in lays.split(',') for x in P.get(l, [])]
    todo = [(x, d, out) for x in names if not os.path.exists(os.path.join(out, x + '.jsonl'))]
    print(len(names), 'pieces,', len(todo), 'to do', flush=True)
    t0 = time.time(); done = 0
    with mp.Pool(int(n)) as pool:
        for r in pool.imap_unordered(work, todo, chunksize=1):
            done += 1
            if r[4]: print('ERR', r, flush=True)
            if done % 25 == 0:
                print(f'{done}/{len(todo)} {time.time()-t0:.0f}s', flush=True)
    print('finished', done, f'{time.time()-t0:.0f}s', flush=True)
