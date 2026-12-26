#!/usr/bin/env python3
"""Build scene fragments from tools/scene_specs.json (run on quadro, where the ttyrecs are).

usage: scene_build.py OUTDIR [scene_id ...]
Each spec: id, piece, t_lo, t_hi, mode ('panels'|'anim'), panels (regexes, in order) or key+max,
           crop [first_row,last_row], caption, alt, chapter, gap.
Writes OUTDIR/<id>.html and OUTDIR/<id>.json (frames used: record indices, T) for the index.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene_render as S
out = sys.argv[1]; only = set(sys.argv[2:])
specs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scene_specs.json')))
os.makedirs(out, exist_ok=True)
CACHE = os.path.expanduser('~/nao/ttyrec-cache')
for sp in specs:
    if only and sp['id'] not in only:
        continue
    path = os.path.join(CACHE, sp['piece'])
    if not os.path.exists(path):
        alt = path[:-4] if path.endswith('.bz2') else path + '.bz2'
        path = alt if os.path.exists(alt) else path
    name = sp['piece'].split('-')[0]
    fr = S.settled(path, sp['t_lo'], sp['t_hi'], gap=sp.get('gap', 0.12))
    n0 = len(fr)
    fr = [(i, ts, sn) for i, ts, sn in fr if S.clean(sn)] if sp.get('clean', True) else fr
    n1 = len(fr)
    fr = [(i, ts, S.relayout(sn)) for i, ts, sn in fr]
    fr = [f for f in fr if f[2] is not None]
    print(sp['id'], 'frames', n0, 'clean', n1, 'relaid out to 80x24', len(fr))
    top = lambda sn: ' '.join(S.text(sn, r) for r in range(3))
    chosen = []
    if sp['mode'] == 'panels':
        pos = 0
        for rx in sp['panels']:
            pat = re.compile(rx)
            for k in range(pos, len(fr)):
                if pat.search(top(fr[k][2])):
                    chosen.append(fr[k]); pos = k + 1; break
            else:
                print(sp['id'], 'no frame for', rx, f'({len(fr)} clean frames)')
    else:
        pat = re.compile(sp['key'])
        kidx = next((k for k, f in enumerate(fr) if pat.search(top(f[2]))), None)
        if kidx is None:
            print(sp['id'], 'key not found', f'({len(fr)} clean frames)'); continue
        lo, hi = max(0, kidx - sp.get('before', 6)), min(len(fr), kidx + sp.get('after', 8) + 1)
        seq, last = [], None
        for f in fr[lo:hi]:
            t = '\n'.join(S.text(f[2], r) for r in range(len(f[2]['rows'])))
            if t != last:
                seq.append(f)
            last = t
        chosen = seq[:sp.get('max', 40)]
    if not chosen:
        continue
    snaps = [S.redact(sn, [name]) for _, _, sn in chosen]
    crop = tuple(sp['crop']) if sp.get('crop') else None
    frames = [S.render_frame(sn, crop=crop) for sn in snaps]
    cols = max(S.extents(sn)[1] for sn in snaps)
    key = next((k for k, f in enumerate(chosen) if re.search(sp.get('keyframe', 'ZZZZ'), top(f[2]))), len(chosen) - 1)
    if sp['mode'] == 'panels':
        h = S.scene_html(sp['id'], frames, sp['caption'], sp['alt'], panels=True, labels=sp.get('labels'), key=key, cols=cols)
    else:
        h = S.scene_html(sp['id'], frames, sp['caption'], sp['alt'], delays=S.delays_from([c[1] for c in chosen]), key=key, cols=cols)
    open(f'{out}/{sp["id"]}.html', 'w').write(h)
    json.dump([(c[0], S.turn_of(c[2])) for c in chosen], open(f'{out}/{sp["id"]}.json', 'w'))
    print(sp['id'], len(chosen), 'frames', [S.turn_of(c[2]) for c in chosen][:12], flush=True)
