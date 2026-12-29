#!/usr/bin/env python3
"""Where do players search?  Per-game scan (run on quadro, which has pyte).
    python3 ybccheck_searchmap_scan.py OUT.jsonl [SHARD NSHARD]
Uses the same cohorts, de-duplication and spot definition as ybccheck_search_scan.py (imported: build_games, read_game, scan_game).
For every search spot (one square, one stay on a level) it replays the game's ttyrec with pyte and snapshots the map (screen rows 1-21, columns 0-79,
characters and colours) at the first "Count: N" prompt of that spot, i.e. the map as the player saw it when the search started.
Only tty-layout pieces are replayed (the map sits at the standard screen position); curses pieces are skipped and counted.
One json line per game: name, start, kind, spots [d, hero, effort, effort_hi, found, hp_full, snap]."""
import os, sys, bz2, json, struct, zlib, base64, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pyte
import ybccheck_search_scan as S

CACHE = '/share/u/davidbau/nao/ttyrec-cache/'
FGS = ['default', 'black', 'red', 'green', 'brown', 'blue', 'magenta', 'cyan', 'white',
       'brightblack', 'brightred', 'brightgreen', 'brightbrown', 'brightblue', 'brightmagenta', 'brightcyan', 'brightwhite']
FGC = {n: '0123456789abcdefg'[i] for i, n in enumerate(FGS)}
GFX = pyte.charsets.VT100_MAP
GSPLIT = re.compile(rb'(\x1b\(0|\x1b\(B)')
GTOK = re.compile(rb'(\x1b\[[0-9;?]*[ -/]*[@-~])|([\x5f-\x7e])')
TRX = re.compile(rb' T:(\d+)')


def gfx_bytes(seg):
    return GTOK.sub(lambda m: m.group(1) if m.group(1) else GFX[m.group(2)[0]].encode('utf-8'), seg)


class Gfx:
    def __init__(self): self.on = False

    def fix(self, b):
        if b'\x1b(' not in b and not self.on:
            return b
        out = []
        for part in GSPLIT.split(b):
            if part == b'\x1b(0': self.on = True; continue
            if part == b'\x1b(B': self.on = False; continue
            out.append(gfx_bytes(part) if self.on else part)
        return b''.join(out)


def records(path):
    d = (bz2.open if path.endswith('.bz2') else open)(path, 'rb').read(); i = 0
    while i + 12 <= len(d):
        s, u, l = struct.unpack_from('<III', d, i); i += 12
        yield d[i:i + l]; i += l


def snap(scr):
    chars, cols = [], []
    for y in range(1, 22):
        row = scr.buffer[y]; cs = []; fs = []
        for x in range(80):
            ch = row[x]
            cs.append(ch.data if ch.data else ' ')
            f = FGC.get(ch.fg, 'z')
            fs.append(f.upper() if ch.bold else f)
        chars.append(''.join(cs)); cols.append(''.join(fs))
    return base64.b64encode(zlib.compress(json.dumps([chars, cols], ensure_ascii=False).encode(), 6)).decode()


def turn_now(scr, ncols):
    for r in range(scr.lines - 1, 0, -1):
        line = ''.join(scr.buffer[r][x].data for x in range(min(ncols, 100)))
        if 'T:' in line and ('HP:' in line or 'Pw:' in line):
            m = re.search(r'T:(\d+)', line)
            return int(m.group(1)) if m else None
    return None


def piece_snaps(jsonl, wanted):
    """wanted: {T: key}.  Replays the ttyrec of this piece; returns {key: (snap, hero char)}"""
    hdr = json.loads(open(jsonl).readline())
    cols, rows = hdr.get('cols') or 80, hdr.get('rows') or 24
    if rows < 24:
        rows = 24
    tty = CACHE + os.path.basename(jsonl).replace('.jsonl', '')
    scr = pyte.Screen(max(cols, 80), rows); st = pyte.ByteStream(scr); g = Gfx()
    got = {}
    for b in records(tty):
        st.feed(g.fix(b))
        if b'Count:' in b:
            top = ''.join(scr.buffer[0][x].data for x in range(40))
            if top.startswith('Count:'):
                T = turn_now(scr, scr.columns)
                if T in wanted and wanted[T] not in got:
                    got[wanted[T]] = snap(scr)
        if len(got) == len(wanted):
            break
    return got


def main():
    out = sys.argv[1]
    shard, nshard = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    games, drop, nskip, X = S.build_games()
    done = set()
    if os.path.exists(out):
        for l in open(out):
            j = json.loads(l); done.add((j['name'], j['start']))
    with open(out, 'a') as o:
        for gi, ((name, start), (kind, ps)) in enumerate(games.items()):
            if gi % nshard != shard or (name, start) in done:
                continue
            ps.sort()
            try:
                SS = S.read_game([(p, c) for _, p, c in ps])
                gm = S.scan_game(SS)
                # locate each spot's first Count sentence -> piece
                spots = []
                for si, st in enumerate(gm['stays']):
                    for sp in st['spots']:
                        spots.append(dict(d=st['d'], loc=st['loc'], stay=si, hero=sp['hero'], first_t=sp['first_t'], effort=sp['effort'], effort_hi=sp['effort_hi'],
                                          found=bool(sp['found']), hp_full=sp['hp_full'], n_ep=sp['n_ep'], piece=None, snap=None))
                idx = collections.defaultdict(list)
                for sp in spots:
                    idx[(sp['first_t'], tuple(sp['hero']), sp['d'])].append(sp)
                for s in SS:
                    if s['hero'] is not None and s['x'].startswith('Count:'):
                        for sp in idx.get((s['t'], tuple(s['hero']), s['d']), []):
                            if sp['piece'] is None:
                                sp['piece'] = s['p']
                nskip_curses = 0
                for pi, (_, p, cls) in enumerate(ps):
                    mine = [sp for sp in spots if sp['piece'] == pi]
                    if not mine:
                        continue
                    if cls == 'curses':
                        nskip_curses += len(mine); continue
                    wanted = {}
                    for k, sp in enumerate(mine):
                        wanted.setdefault(sp['first_t'], k)
                    got = piece_snaps(p, wanted)
                    for k, sp in enumerate(mine):
                        if wanted[sp['first_t']] == k and k in got:
                            sp['snap'] = got[k]
                o.write(json.dumps(dict(name=name, start=start, kind=kind, role=X[(name, start)].get('role'), curses_skipped=nskip_curses,
                                        spots=[{k: v for k, v in sp.items() if k not in ('piece', 'stay')} for sp in spots]), ensure_ascii=False) + '\n'); o.flush()
            except Exception as e:
                sys.stderr.write('ERR %s %s %r\n' % (name, start, e))


if __name__ == '__main__':
    main()
