#!/usr/bin/env python3
"""Extract message tables (rawN pieces) for ttyrec pieces added to the cache after the first rawN build.

usage: asc_extract_new.py PIECES.json TTYREC_DIR OUTROOT NPROC       PIECES.json is a list of ttyrec file names
Runs on the cluster next to the shared tools (NAOTOOLS, default ~/nao/tools) and follows rawn_build.py's rule per piece:
  layout label from sizeaudit_size.infer_size (the rule of sizeaudit_select_raw2.py: Dlvl row 24 tty, 25 tty3, curses when
  the row is below 25 or well above the bottom, otherwise small, no status row = none):
    tty, tty3, small -> sizeaudit_extract.process (native size)                   OUTROOT/raw2   class 'tty'
    curses           -> curses_extract.process; kept when 'clean' (curses_report: layout found, T on >= 95% of messages,
                        at most 5 backward steps, at least one message), after retries with wider canvases
                        (CX_MARGIN) when the layout is not found                  OUTROOT/raw3   class 'curses'
    anything else    -> events_extract.process (80x24)                            OUTROOT/raw    class 'legacy-80x24'
Writes OUTROOT/classes.json {piece: {label, cls, src, rows, cols, margin}}."""
import json, multiprocessing as mp, os, sys, time, traceback

T = os.path.expanduser(os.environ.get('NAOTOOLS', '~/nao/tools'))
sys.path.insert(0, T)
import events_extract as ee
import sizeaudit_extract as se
import curses_extract as cx
from sizeaudit_size import infer_size


def label_of(d):
    dl = d['dlvl_row']
    return ('none' if dl is None else 'tty' if dl == 24 else 'tty3' if dl == 25 else
            'curses' if (dl > 25 or (dl < 24 and d['rows'] - dl > 4)) else 'small')


def clean(path):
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
    return bool(H.get('layout')) and n > 0 and nT >= 0.95 * n and back <= 5


def work(a):
    name, d, root = a
    path = os.path.join(d, name)
    try:
        info = infer_size(path)
        lab = label_of(info)
        rec = {'label': lab, 'rows': info['rows'], 'cols': info['cols']}
        if lab in ('tty', 'tty3', 'small'):
            se.process(path, root + '/raw2', True)
            rec.update(cls='tty', src='raw2')
        elif lab == 'curses':
            ok = False
            for margin in ('80,40', '60,10', None):      # 80,40 first: size inference is a lower bound, and a canvas that is too small
                                                         # loses messages while the layout check still passes (curses_reextract.py)
                if margin:
                    os.environ['CX_MARGIN'] = margin
                else:
                    os.environ.pop('CX_MARGIN', None)
                cx.process(path, root + '/raw3')
                if clean(os.path.join(root, 'raw3', name + '.jsonl')):
                    ok = True; rec['margin'] = margin; break
            os.environ.pop('CX_MARGIN', None)
            if ok:
                rec.update(cls='curses', src='raw3')
            else:
                ee.process(path, root + '/raw')
                rec.update(cls='legacy-80x24', src='raw')
        else:
            ee.process(path, root + '/raw')
            rec.update(cls='legacy-80x24', src='raw')
        return name, rec, None
    except Exception:
        return name, None, traceback.format_exc()[-600:]


if __name__ == '__main__':
    pj, d, root, n = sys.argv[1:5]
    names = json.load(open(pj))
    for s in ('raw', 'raw2', 'raw3'):
        os.makedirs(os.path.join(root, s), exist_ok=True)
    t0 = time.time(); out = {}
    with mp.Pool(int(n)) as pool:
        for i, (name, rec, err) in enumerate(pool.imap_unordered(work, [(x, d, root) for x in names], chunksize=1), 1):
            if err:
                print('ERR', name, err, flush=True)
            else:
                out[name] = rec
            if i % 10 == 0 or i == len(names):
                print(f'{i}/{len(names)} {time.time() - t0:.0f}s', flush=True)
    json.dump(out, open(os.path.join(root, 'classes.json'), 'w'), indent=1)
    print('finished', len(out), f'{time.time() - t0:.0f}s')
