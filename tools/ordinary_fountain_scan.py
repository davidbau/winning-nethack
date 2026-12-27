#!/usr/bin/env python3
"""Fountain and sink glyph sightings for the ordinary pieces: v2_optional_replay.FountainScan on the native-size replay,
in N processes.  Same output as v2/fount/<piece>.json for the strong pieces.
usage: ordinary_fountain_scan.py ORD_DIR OUTDIR NPROC [PIECE_ID ...]   (ORD_DIR from ordinary_prep.py; no ids = every piece)
Curses pieces use the same margin as the rawN curses pieces that were not re-extracted (8,2)."""
import json, multiprocessing as mp, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_optional_replay as O

def work(a):
    pid, cls, out = a
    os.environ['CX_MARGIN'] = '8,2'
    if os.path.exists(os.path.join(out, pid + '.json')): return {'file': pid, 'skip': True}
    try: return O.process(pid, cls, out)
    except Exception as e:
        import traceback
        return {'file': pid, 'err': repr(e), 'tb': traceback.format_exc()[-300:]}

if __name__ == '__main__':
    ord_dir, out, n = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    man = json.load(open(os.path.join(ord_dir, 'MANIFEST.json')))
    ids = set(sys.argv[4:])
    jobs = [(e['id'], e['layout_class'], out) for e in man if not ids or e['id'] in ids]
    with mp.Pool(int(n)) as pool:
        for i, r in enumerate(pool.imap_unordered(work, jobs, chunksize=1)):
            print(json.dumps(r), flush=True)
