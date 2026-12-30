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
from scene_dec import dec_walls
out = sys.argv[1]; only = set(sys.argv[2:])
REAL = os.environ.get('SCENE_REAL_NAMES') == '1'   # keep the player's own name on screen (the book now shows real names)
specs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scene_specs.json')))
os.makedirs(out, exist_ok=True)
CACHE = os.path.expanduser('~/nao/ttyrec-cache')
def build_range(sp, path, name):
    """mode 'range': every screen state of the record ranges sp['ranges'] ([[lo, hi], ...], inclusive record indices,
    one range per leg), consecutive duplicates dropped. Prompt frames (turn unchanged since the leg began) are all kept;
    walking frames are thinned to 1 in k so the whole animation has at most sp['max'] frames. Delays: sp['d_prompt'] on
    the last prompt frame of a leg (cursor on the destination), sp['d_walk'] on walking frames, sp['d_end'] on the final
    frame. No control div or script: the page's own player supplies them."""
    import html as H
    rngs = sp['ranges']
    want = {}
    for li, (lo, hi) in enumerate(rngs):
        for i in range(lo, hi + 1):
            want[i] = li
    legs = [[] for _ in rngs]
    rp = S.Replay(path)
    for i, (ts, data) in enumerate(S.records(path)):
        rp.feed(data)
        if i in want:
            sn = S.relayout(S.snapshot(rp.screen))
            if sn is not None:
                legs[want[i]].append((i, sn))
        if i > rngs[-1][1]:
            break
    kinds = []   # (record, snap, 'prompt'|'walk')
    for leg in legs:
        t0 = S.turn_of(leg[0][1])
        last, ent = None, []
        for i, sn in leg:
            key = ('\n'.join(S.text(sn, r) for r in range(24)), sn['cx'], sn['cy'])
            if key == last:
                continue
            last = key
            ent.append([i, sn, 'prompt' if S.turn_of(sn) == t0 else 'walk'])
        ent[-1][2] = 'end'
        kinds.append(ent)
    npro = sum(e[2] != 'walk' for ent in kinds for e in ent)
    nwalk = sum(e[2] == 'walk' for ent in kinds for e in ent)
    k = 1
    while npro + (nwalk + k - 1) // k > sp.get('max', 45):
        k += 1
    chosen, delays = [], []
    prev_msg = ''
    for ent in kinds:
        walk = 0
        lastp = max((j for j, e in enumerate(ent) if e[2] == 'prompt'), default=-1)
        for j, (i, sn, kind) in enumerate(ent):
            if kind == 'walk':
                walk += 1
                if (walk - 1) % k:
                    continue
            chosen.append((i, sn))
            msg = S.text(sn, 0).strip()
            newmsg = kind == 'walk' and msg and msg != prev_msg
            prev_msg = msg
            delays.append(sp.get('d_end', 1.2) if kind == 'end' else sp.get('d_prompt', 1.0) if j == lastp
                          else sp.get('d_msg', 1.0) if newmsg else sp.get('d_walk', 0.09) if kind == 'walk' else sp.get('d_lead', 0.4))
    snaps = [sn if REAL else S.redact(sn, [name]) for _, sn in chosen]
    frames = [S.render_frame(sn) for sn in snaps]
    cap = sp['caption']
    h = (f'<div class="scene anim" id="scene-{sp["id"]}" role="img" aria-label="{H.escape(sp["alt"], quote=True)}" '
         f'data-delays=\'{json.dumps(delays)}\'>' + ''.join(frames) + f'<p class="cap">{H.escape(cap)}</p></div>\n')
    open(f'{out}/{sp["id"]}.html', 'w').write(dec_walls(h))
    json.dump([(c[0], S.turn_of(c[1])) for c in chosen], open(f'{out}/{sp["id"]}.json', 'w'))
    print(sp['id'], len(chosen), 'frames, walking 1 in', k, [S.turn_of(c[1]) for c in chosen], len(h), 'bytes', flush=True)


for sp in specs:
    if only and sp['id'] not in only:
        continue
    path = os.path.join(CACHE, sp['piece'])
    if not os.path.exists(path):
        alt = path[:-4] if path.endswith('.bz2') else path + '.bz2'
        path = alt if os.path.exists(alt) else path
    name = sp['piece'].split('-')[0]
    if sp['mode'] == 'range':
        build_range(sp, path, name)
        continue
    fr = S.settled(path, sp['t_lo'], sp['t_hi'], gap=sp.get('gap', 0.12))
    n0 = len(fr)
    fr = [(i, ts, sn) for i, ts, sn in fr if S.clean(sn)] if sp.get('clean', True) else fr
    n1 = len(fr)
    fr = [(i, ts, S.relayout(sn)) for i, ts, sn in fr]
    fr = [f for f in fr if f[2] is not None]
    print(sp['id'], 'frames', n0, 'clean', n1, 'relaid out to 80x24', len(fr))
    top = lambda sn: ' '.join(S.text(sn, r) for r in range(3))
    chosen = []
    if sp['mode'] == 'span':
        # one animation from the first panel pattern to the last: every settled screen between them, thinned to max
        pats = [re.compile(rx) for rx in sp['panels']]
        idx, pos = [], 0
        for pat in pats:
            k = next((k for k in range(pos, len(fr)) if pat.search(top(fr[k][2]))), None)
            if k is None:
                print(sp['id'], 'no frame for', pat.pattern, f'({len(fr)} clean frames)'); idx = None; break
            idx.append(k); pos = k + 1
        if idx is None:
            continue
        seq, last = [], None
        for k in range(max(0, idx[0] - sp.get('before', 0)), min(len(fr), idx[-1] + sp.get('after', 1))):
            t = '\n'.join(S.text(fr[k][2], r) for r in range(len(fr[k][2]['rows'])))
            if t != last:
                seq.append((k, fr[k]))
            last = t
        mx = sp.get('max', 14)
        if len(seq) > mx:
            must = {k for k in idx}
            rest = [e for e in seq if e[0] not in must]
            room = max(0, mx - len(must))
            keep = {rest[int(j * len(rest) / room)][0] for j in range(room)} if room else set()
            seq = [e for e in seq if e[0] in must or e[0] in keep]
        chosen = [f for _, f in seq]
    elif sp['mode'] == 'panels':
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
    snaps = [sn if REAL else S.redact(sn, [name]) for _, _, sn in chosen]
    crop = tuple(sp['crop']) if sp.get('crop') else None
    frames = [S.render_frame(sn, crop=crop) for sn in snaps]
    cols = max(S.extents(sn)[1] for sn in snaps)
    key = next((k for k, f in enumerate(chosen) if re.search(sp.get('keyframe', 'ZZZZ'), top(f[2]))), len(chosen) - 1)
    if sp['mode'] == 'panels':
        h = S.scene_html(sp['id'], frames, sp['caption'], sp['alt'], panels=True, labels=sp.get('labels'), key=key, cols=cols)
    else:
        h = S.scene_html(sp['id'], frames, sp['caption'], sp['alt'], delays=S.delays_from([c[1] for c in chosen]), key=key, cols=cols)
    open(f'{out}/{sp["id"]}.html', 'w').write(dec_walls(h))
    json.dump([(c[0], S.turn_of(c[2])) for c in chosen], open(f'{out}/{sp["id"]}.json', 'w'))
    print(sp['id'], len(chosen), 'frames', [S.turn_of(c[2]) for c in chosen][:12], flush=True)
