#!/usr/bin/env python3
"""Re-extract curses pieces with the current curses_extract.py at one fixed canvas margin.

usage: curses_reextract.py PIECES.json TTYREC_DIR OUTDIR MARGIN NPROC       MARGIN is 'cols,rows' (CX_MARGIN), e.g. 8,2 or 80,40
PIECES.json is a list of ttyrec file names.  Output OUTDIR/<name>.jsonl (resumable); OUTDIR/summary.json has per piece
{first_T, last_T, n_msgs, T_rate, back, layout, cols, rows}.  Size inference is a lower bound, so a canvas that is too
small loses messages without any sign in the layout check; the margin is the way to widen it (see curses_extract.process)."""
import json, multiprocessing as mp, os, sys, time, traceback

T = os.path.expanduser(os.environ.get('NAOTOOLS', '~/nao/tools'))
sys.path.insert(0, T)
import curses_extract as cx


def stats(path):
    with open(path) as fh:
        H = json.loads(fh.readline())
        n = nT = back = 0; prev = None
        for l in fh:
            r = json.loads(l)
            if r['k'] != 'm':
                continue
            n += 1
            if r['t'] is not None:
                nT += 1
                if prev is not None and r['t'] < prev - 2:
                    back += 1
                prev = r['t']
    return {'first_T': H.get('first_T'), 'last_T': H.get('last_T'), 'n_msgs': n, 'T_rate': round(nT / n, 4) if n else 0.0,
            'back': back, 'layout': bool(H.get('layout')), 'cols': H.get('cols'), 'rows': H.get('rows')}


def work(a):
    name, d, out, margin = a
    os.environ['CX_MARGIN'] = margin
    try:
        if not os.path.exists(os.path.join(out, name + '.jsonl')):
            cx.process(os.path.join(d, name), out)
        return name, stats(os.path.join(out, name + '.jsonl')), None
    except Exception:
        return name, None, traceback.format_exc()[-600:]


if __name__ == '__main__':
    pj, d, out, margin, n = sys.argv[1:6]
    names = json.load(open(pj))
    os.makedirs(out, exist_ok=True)
    t0 = time.time(); res = {}
    with mp.Pool(int(n)) as pool:
        for i, (name, st, err) in enumerate(pool.imap_unordered(work, [(x, d, out, margin) for x in names], chunksize=1), 1):
            if err:
                print('ERR', name, err, flush=True)
            else:
                res[name] = st
            if i % 10 == 0 or i == len(names):
                print(f'{i}/{len(names)} {time.time() - t0:.0f}s', flush=True)
    json.dump(res, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    print('finished', len(res), f'{time.time() - t0:.0f}s')
