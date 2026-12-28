#!/usr/bin/env python3
"""Pw along a ttyrec piece, read from the status line as combat_scan reads HP (same replay and status rows).
Writes OUTDIR/<piece>.pw.json: [[T, pw, maxpw], ...], one entry each time Pw or max Pw changes.
usage: pw_scan.py OUTDIR file.ttyrec ..."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events_extract as ee
import sizeaudit_extract as se
from sizeaudit_size import infer_size


def process(path, outdir):
    info = infer_size(path)
    ctx = se.Ctx(max(80, info['cols'] + 8), max(24, info['rows'] + 2))
    out = []; last = None
    for ts, chunk in ee.records(path):
        ctx.stream.feed(chunk)
        dirty = ctx.screen.dirty
        if ctx.srow is None:
            if ctx.find_status(dirty): ctx.status()
        elif any(ctx.srow - 2 <= r <= ctx.srow for r in dirty):
            ctx.status()
            text = ' '.join(ctx.line(r) for r in range(max(0, ctx.srow - 2), ctx.srow + 1))
            m = ee.ST_PW.search(text)
            if m and ctx.T is not None:
                v = (int(m.group(1)), int(m.group(2)))
                if v != last: out.append([ctx.T, v[0], v[1]]); last = v
        ctx.screen.dirty.clear()
    base = os.path.basename(path).removesuffix('.bz2')
    json.dump(out, open(os.path.join(outdir, base + '.pw.json'), 'w'), separators=(',', ':'))


if __name__ == '__main__':
    od = sys.argv[1]; os.makedirs(od, exist_ok=True)
    for p in sys.argv[2:]:
        b = os.path.basename(p).removesuffix('.bz2')
        if os.path.exists(os.path.join(od, b + '.pw.json')): continue
        try: process(p, od)
        except Exception as e: print('error', p, repr(e), file=sys.stderr)
