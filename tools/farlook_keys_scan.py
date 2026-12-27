#!/usr/bin/env python3
"""Farlook / travel cursor paths from NAO ttyrecs (tty layout), by terminal emulation.

usage: farlook_keys_scan.py OUT.jsonl LABELS.json LAYOUTS.json TTYREC_DIR SHARD NSHARD

Keys are not in a ttyrec.  This script replays each piece through pyte and, for every getpos prompt it finds
("Pick a monster, object or location." from `;`, "Please move the cursor to ..." from `/`, "Where do you want to
travel to?" from `_`), records
  - the screen map at the prompt (so the m/o/d/... gather lists can be rebuilt later),
  - the cursor position after every ttyrec record until the getpos ends, and the top line shown at each move
    (autodescribe text, when the player has it on),
  - how it ended: 'select' (the description line "<glyph>        text" appears), 'esc' (top line cleared), 'other'.
farlook_keys_infer.py turns these paths into key sequences.  One json line per piece.  Read-only on the ttyrecs;
resumable.  Observed turns follow tools/cmds_scan.py (T: values, monotone within +3000; the end-of-game disclosure
is cut off).
"""
import json, os, re, struct, sys, zlib, base64
import pyte

PROMPTS = [(b'Pick a monster, object or location', 'farlook'),
           (b'Please move the cursor to a monster, object or location', 'slash'),
           (b'Where do you want to travel to?', 'travel')]
END = (b'You die...', b'Do you want your possessions identified', b'You ascend to the status', b'You escaped the dungeon')
TRX = re.compile(rb' T:(\d+)')
DESC = re.compile(r'^\S {8}\S')
FGS = ['default', 'black', 'red', 'green', 'brown', 'blue', 'magenta', 'cyan', 'white',
       'brightblack', 'brightred', 'brightgreen', 'brightbrown', 'brightblue', 'brightmagenta', 'brightcyan', 'brightwhite']
FGC = {n: '0123456789abcdefg'[i] for i, n in enumerate(FGS)}
MAXSTEPS = 400
# pyte skips ESC ( 0 / ESC ( B in UTF-8 mode, so DEC line-drawing bytes (q, x, l, ...) would reach the screen as letters
# and look like monsters.  Translate them ourselves, keeping CSI sequences intact.
GFX = pyte.charsets.VT100_MAP
GSPLIT = re.compile(rb'(\x1b\(0|\x1b\(B)')
GTOK = re.compile(rb'(\x1b\[[0-9;?]*[ -/]*[@-~])|([\x5f-\x7e])')
DRX = re.compile(rb'Dlvl:(\d+)')


def gfx_bytes(seg):
    def f(m):
        return m.group(1) if m.group(1) else GFX[m.group(2)[0]].encode('utf-8')
    return GTOK.sub(f, seg)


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
    d = open(path, 'rb').read(); i = 0
    while i + 12 <= len(d):
        s, u, l = struct.unpack_from('<III', d, i); i += 12
        yield s * 1000 + u // 1000, d[i:i + l]; i += l


def top_text(scr, cols):
    row = scr.buffer[0]
    return ''.join(row[x].data for x in range(cols)).rstrip()


def snapshot(scr):
    """rows 1..21, cols 0..78: chars and one fg code per cell (upper case when bold)."""
    chars = []; cols = []
    for y in range(1, 22):
        row = scr.buffer[y]; cs = []; fs = []
        for x in range(79):
            ch = row[x]
            cs.append(ch.data if ch.data else ' ')
            f = FGC.get(ch.fg, 'z')
            fs.append(f.upper() if ch.bold else f)
        chars.append(''.join(cs)); cols.append(''.join(fs))
    raw = json.dumps([chars, cols], ensure_ascii=False).encode()
    return base64.b64encode(zlib.compress(raw, 6)).decode()


def scan(path, rows, ncols):
    scr = pyte.Screen(ncols, rows); st = pyte.ByteStream(scr); gfx = Gfx(); D = None
    T = None; firstT = None; turns = 0
    eps = []; ep = None; last_map = None
    for n, (ts, b) in enumerate(records(path)):
        if any(e in b for e in END):
            break
        tick = False
        if b' T:' in b:
            for m in TRX.finditer(b):
                v = int(m.group(1))
                if T is None:
                    T = v; firstT = v
                elif T < v <= T + 3000:
                    turns += v - T; T = v; tick = True
        if b'Dlvl:' in b:
            m = DRX.search(b)
            if m: D = int(m.group(1))
        st.feed(gfx.fix(b))
        cy, cx = scr.cursor.y, scr.cursor.x
        inmap = 1 <= cy <= 21 and cx <= 78
        if ep is not None:
            top = top_text(scr, ncols)
            if tick:
                # game time passed: a travel was confirmed and the hero is moving (or the command ended otherwise)
                ep['end'] = 'tick'; eps.append(ep); ep = None
            elif DESC.match(top):
                ep['end'] = 'select'; ep['desc'] = top; eps.append(ep); ep = None
            elif top == '':
                ep['end'] = 'esc'; eps.append(ep); ep = None
            elif len(ep['steps']) > MAXSTEPS or any(p in b for p, k in PROMPTS if k != ep['kind']):
                ep['end'] = 'other'; eps.append(ep); ep = None
            else:
                if inmap and (cy, cx) != (ep['steps'][-1][0], ep['steps'][-1][1]):
                    ep['steps'].append([cy, cx, top, ts - ep['t0']])
                elif ep['steps'] and top != ep['steps'][-1][2] and inmap:
                    ep['steps'][-1][2] = top
        if ep is None:
            for p, kind in PROMPTS:
                if p in b:
                    top = top_text(scr, ncols)
                    if top.startswith(p.decode()) or (kind == 'travel' and top.startswith('Where do you want to travel')):
                        # the cursor is still on the top line right after some prompts (first-use tips); getpos then
                        # starts at the hero for farlook, and at the last travel destination (unknown) for travel
                        hero = list(last_map) if last_map else None
                        start = [cy, cx] if inmap else (hero if kind != 'travel' else None)
                        ep = {'kind': kind, 'rec': n, 'T': T, 'D': D, 'hero': hero, 'start': start, 'snap': snapshot(scr),
                              'steps': [], 't0': ts, 'top0': top, 'cur0': [cy, cx]}
                        if start:
                            ep['steps'].append([start[0], start[1], top, 0])
                        else:
                            ep['steps'].append([-1, -1, top, 0])
                    break
        if inmap:
            last_map = (cy, cx)
    if ep is not None:
        ep['end'] = 'other'; eps.append(ep)
    return {'file': os.path.basename(path), 'firstT': firstT, 'lastT': T, 'turns': turns, 'eps': eps}


def main():
    out, labf, layf, ttydir, shard, nshard = sys.argv[1:7]
    shard = int(shard); nshard = int(nshard)
    lab = json.load(open(labf)); lay = json.load(open(layf))
    done = set()
    if os.path.exists(out):
        for l in open(out):
            done.add(json.loads(l)['file'])
    todo = []
    for p, grp, acct, key, role in lab:
        f = os.path.basename(p)
        L = lay.get(f)
        if not L or L[0] not in ('tty', 'tty3') or L[1] < 24:
            continue
        todo.append((f, L))
    todo.sort()
    with open(out, 'a') as o:
        for i, (f, L) in enumerate(todo):
            if i % nshard != shard or f in done:
                continue
            path = os.path.join(ttydir, f)
            try:
                r = scan(path, L[1], L[2])
                r['layout'] = L
                o.write(json.dumps(r, ensure_ascii=False) + '\n'); o.flush()
            except Exception as e:
                sys.stderr.write('ERR %s %r\n' % (f, e))


if __name__ == '__main__':
    main()
