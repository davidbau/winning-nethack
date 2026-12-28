#!/usr/bin/env python3
"""One native-size replay pass per piece that writes both the fountain and sink sightings (v2_optional_replay) and the armor
snapshots (v2_armor_screens).
usage: v2_screens.py FOUNTDIR ARMORDIR PIECE_ID ...     (skips pieces whose outputs exist)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_replay as R
from v2_optional_replay import FountainScan, MANIFEST
from v2_armor_screens import ArmorScan


def process(piece_id, cls, fdir, adir):
    H = R.Hooks(); fs = FountainScan(); a = ArmorScan(None)
    def on_chunk(ctx):
        ctx.refresh_status(); fs.chunk(ctx); a.chunk(ctx)
    H.on_chunk = on_chunk; H.on_msg = a.msg
    R.run(piece_id, cls, H)
    with open(os.path.join(fdir, piece_id + '.json'), 'w') as fh: json.dump(fs.result(piece_id), fh)
    json.dump(a.res, open(os.path.join(adir, piece_id + '.snap.json'), 'w'), separators=(',', ':'))
    return {'file': piece_id, 'cls': cls, 'feats': len(fs.feats), 'snaps': len(a.res)}


if __name__ == '__main__':
    fdir, adir = sys.argv[1:3]
    os.makedirs(fdir, exist_ok=True); os.makedirs(adir, exist_ok=True)
    man = {e['id']: e for e in json.load(open(MANIFEST))}
    for p in sys.argv[3:]:
        if os.path.exists(os.path.join(adir, p + '.snap.json')): continue
        os.environ['CX_MARGIN'] = '80,40' if man[p]['source'] in ('raw3fixed', 'reex') else '8,2'
        try: print(json.dumps(process(p, man[p]['layout_class'], fdir, adir)), flush=True)
        except Exception as e:
            import traceback
            print(json.dumps({'file': p, 'err': repr(e), 'tb': traceback.format_exc()[-300:]}), flush=True)
