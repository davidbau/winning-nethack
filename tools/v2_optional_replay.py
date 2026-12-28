#!/usr/bin/env python3
"""v2 of optional_replay.py (fountain and sink glyph sightings), on the native-size replay of tools/v2_replay.py.
Same output as optional_replay.py: OUTDIR/<piece id>.json {file, first_T, last_T, feats, stood}.
usage: v2_optional_replay.py OUTDIR PIECE_ID ...   (layout class and curses margin from ~/nao/events/v2/rawNs/MANIFEST.json)
FountainScan is also used by v2_screens.py, which scans fountains and armor lists in one pass."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_replay as R
from optional_replay import classify, plain

MANIFEST = os.path.expanduser('~/nao/events/v2/rawNs/MANIFEST.json')


class FountainScan:
    def __init__(self):
        self.feats = {}; self.stood = []; self.first_T = self.last_T = None; self.laststand = None; self.lastcheck = None

    def chunk(self, ctx):
        feats = self.feats
        dirty = ctx.map_dirty_rows()
        if ctx.T is not None:
            if self.first_T is None: self.first_T = ctx.T
            self.last_T = ctx.T
        bad = ('Hallu' in ctx.conds) or ('Blind' in ctx.conds)
        if ctx.loc is not None and not bad:
            for y in dirty:
                row = ctx.screen.buffer[y]
                for x in range(R.MAPW):
                    c = row[x]
                    if c.data == '{' and plain(row, x):
                        k = classify(c.fg)
                        if k:
                            key = (ctx.loc, k, x, y)
                            if key not in feats: feats[key] = [ctx.loc, ctx.dlvl, k, x, y, ctx.T, c.fg, 1, ctx.T]
        if ctx.loc is not None and ctx.T is not None and feats and ctx.T != self.lastcheck:
            self.lastcheck = ctx.T
            for kk, f in feats.items():
                if kk[0] == ctx.loc and ctx.T != f[8]:
                    c = ctx.screen.buffer[kk[3]][kk[2]]
                    if c.data == '{' and classify(c.fg) == kk[1] and plain(ctx.screen.buffer[kk[3]], kk[2]):
                        f[7] += 1; f[8] = ctx.T
        if ctx.loc is not None and ctx.T is not None and feats and ctx.T != self.laststand:
            cur = ctx.screen.cursor
            if 1 <= cur.y <= 21:
                for kind in ('fountain', 'sink'):
                    if (ctx.loc, kind, cur.x, cur.y) in feats:
                        self.stood.append([ctx.loc, kind, cur.x, cur.y, ctx.T]); self.laststand = ctx.T

    def result(self, piece_id):
        return {'file': piece_id, 'first_T': self.first_T, 'last_T': self.last_T, 'feats': list(self.feats.values()), 'stood': self.stood}


def process(piece_id, cls, outdir):
    H = R.Hooks(); fs = FountainScan()
    def on_chunk(ctx):
        ctx.refresh_status(); fs.chunk(ctx)
    H.on_chunk = on_chunk
    R.run(piece_id, cls, H)
    res = fs.result(piece_id)
    with open(os.path.join(outdir, piece_id + '.json'), 'w') as fh: json.dump(res, fh)
    return {'file': piece_id, 'cls': cls, 'feats': len(res['feats']), 'stood': len(res['stood']), 'first_T': res['first_T'], 'last_T': res['last_T']}


if __name__ == '__main__':
    outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    man = {e['id']: e for e in json.load(open(MANIFEST))}
    for p in sys.argv[2:]:
        os.environ['CX_MARGIN'] = '80,40' if man[p]['source'] in ('raw3fixed', 'reex') else '8,2'
        try: print(json.dumps(process(p, man[p]['layout_class'], outdir)), flush=True)
        except Exception as e:
            import traceback
            print(json.dumps({'file': p, 'err': repr(e), 'tb': traceback.format_exc()[-300:]}), flush=True)
