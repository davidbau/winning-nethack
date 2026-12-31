#!/usr/bin/env python3
"""Replay a NAO ttyrec with pyte and render screens as book-styled HTML scenes.

Library:
  Replay(path)                      iterate (index, time, snapshot) after every ttyrec record
  settled(path, t_lo, t_hi, ...)    snapshots that settle (the next record comes after a pause),
                                    with the status-line turn T inside [t_lo, t_hi]
  render_frame(snap, name, crop)    one <pre class="frame"> with merged style runs
  scene_html(...)                   a <div class="scene"> with caption, alt text and a player
The hero's account name is redacted (cell by cell, so columns do not move).
"""
import bz2, html, re, struct, sys
import pyte

ROWS, COLS = 60, 200   # virtual screen: players used terminals of many sizes; frames are cropped to what is used

# the book's terminal palette (tools/fig_00.py), normal and bold variants
PAL = {
    'default': ('#c8c8c8', '#ffffff'), 'white': ('#c8c8c8', '#ffffff'),
    'black': ('#7d7d99', '#9a9ab5'), 'red': ('#e0554f', '#ff7070'),
    'green': ('#4fb85a', '#6fe07a'), 'brown': ('#c89a4f', '#f2e04a'),
    'blue': ('#5f84e8', '#86a6ff'), 'magenta': ('#c060c0', '#e282e2'),
    'cyan': ('#4fc0c0', '#6fe6e6'),
}
BG = '#000000'
HEX = re.compile(r'^[0-9a-fA-F]{6}$')


def records(path):
    op = bz2.open if path.endswith('.bz2') else open
    with op(path, 'rb') as fh:
        data = fh.read()
    i, n = 0, len(data)
    while i + 12 <= n:
        s, u, l = struct.unpack_from('<III', data, i)
        i += 12
        if i + l > n:
            break
        yield s + u / 1e6, data[i:i + l]
        i += l


def snapshot(screen):
    rows = []
    for r in range(ROWS):
        line = screen.buffer[r]
        rows.append([(c.data, c.fg, c.bg, c.bold, c.reverse, c.underscore) for c in (line[x] for x in range(COLS))])
    return {'rows': rows, 'cx': screen.cursor.x, 'cy': screen.cursor.y, 'hide': screen.cursor.hidden}


def text(snap, r):
    return ''.join(c[0] for c in snap['rows'][r])


IBM_FIX = {'⌠': '{', '\u2591': '#', '\u2592': '#', '\u2593': '#'}


def charset_of(path, limit=3000):
    """'dec' (ESC ( 0), 'ibm' (CP437 box bytes) or 'ascii'."""
    ibm = 0
    for k, (ts, data) in enumerate(records(path)):
        if b'\x1b(0' in data or b'\x0e' in data:
            return 'dec'
        ibm += sum(data.count(bytes([b])) for b in (0xB3, 0xC4, 0xDA, 0xBF, 0xC0, 0xD9))
        if k > limit:
            break
    return 'ibm' if ibm > 20 else 'ascii'


class Replay:
    def __init__(self, path):
        self.path = path
        self.mode = charset_of(path)
        self.screen = pyte.Screen(COLS, ROWS)
        if self.mode == 'ibm':
            self.stream = pyte.Stream(self.screen)
        else:
            self.stream = pyte.ByteStream(self.screen)
            self.stream.use_utf8 = False

    def feed(self, data):
        if self.mode == 'ibm':
            self.stream.feed(data.decode('cp437'))
        else:
            self.stream.feed(data)

    def __iter__(self):
        for i, (ts, data) in enumerate(records(self.path)):
            self.feed(data)
            yield i, ts, self.screen


ST_T = re.compile(r'T:(\d+)')


def turn_of(snap):
    for r in range(len(snap['rows']) - 1, -1, -1):
        line = text(snap, r)
        if 'T:' in line and ('HP:' in line or 'Pw:' in line):
            m = ST_T.search(line)
            return int(m.group(1)) if m else None
    return None


def status_row(snap):
    """Row of the bottom-most 'St:' status line, or None."""
    for r in range(len(snap['rows']) - 1, -1, -1):
        if 'St:' in text(snap, r) and 'Dx:' in text(snap, r):
            return r
    return None


def extents(snap):
    """(rows, cols) actually used by the frame, status lines included."""
    sr = status_row(snap)
    rows = (sr + 2) if sr is not None else 24
    cols = 0
    for r in range(min(rows, len(snap['rows']))):
        line = text(snap, r).rstrip()
        cols = max(cols, len(line))
    return rows, cols


def fast_T(screen):
    """Turn from the status line of a live pyte screen, without taking a snapshot."""
    for r in range(ROWS - 1, 0, -1):
        buf = screen.buffer[r]
        line = ''.join(buf[x].data for x in range(100))
        if 'T:' in line and ('HP:' in line or 'Pw:' in line):
            m = ST_T.search(line)
            return int(m.group(1)) if m else None
    return None


def settled(path, t_lo, t_hi, gap=0.18, max_frames=4000):
    """Frames where the screen settles (the next record comes after a pause), with T in [t_lo, t_hi].
    Returns [(record index, time, snapshot)]."""
    out, prev_ts = [], None
    rp = Replay(path)
    n = -1
    for n, (ts, data) in enumerate(records(path)):
        if prev_ts is not None and ts - prev_ts >= gap:
            T = fast_T(rp.screen)
            if T is not None and T > t_hi:
                return out
            if T is not None and t_lo <= T <= t_hi:
                out.append((n - 1, prev_ts, snapshot(rp.screen)))
                if len(out) >= max_frames:
                    return out
        rp.feed(data)
        prev_ts = ts
    return out


def clean(snap):
    """A trustworthy frame: one status block at the bottom, nothing below it, no stale duplicates."""
    sr = status_row(snap)
    if sr is None:
        return False
    rows = [text(snap, r) for r in range(len(snap['rows']))]
    if sum('St:' in r and 'Dx:' in r for r in rows) != 1:
        return False
    if sum('T:' in r and 'HP:' in r for r in rows) != 1:
        return False
    if not ('HP:' in rows[sr + 1] and 'T:' in rows[sr + 1]) if sr + 1 < len(rows) else True:
        return False
    if any(r.strip() for r in rows[sr + 2:]):
        return False
    return True


def relayout(snap):
    """Re-lay a frame from a larger terminal out as a standard 80x24 one: message line and map rows on top,
    the two status lines at the bottom, columns past 79 dropped. Returns None when that would lose content
    (a menu or message that sits beyond column 79 or below row 21)."""
    sr = status_row(snap)
    if sr is None or sr + 1 >= len(snap['rows']):
        return None
    rows = snap['rows']
    blank = (' ', 'default', 'default', False, False, False)
    def beyond(r):
        return any(c[0].strip() for c in rows[r][80:])
    wrap = None
    for r in range(0, sr):
        if r == 0 and beyond(0):
            # a message wider than 80 columns: continue it on the second row, as a narrower terminal would
            tail = rows[0][80:160]
            if any(c[0].strip() for c in rows[0][160:]) or any(c[0].strip() for c in rows[1][:80]) or beyond(1):
                return None
            wrap = tail
            continue
        if beyond(r):
            return None
        if 22 <= r < sr and any(c[0].strip() for c in rows[r][:80]):
            return None
    # status lines may run past column 79 (score, time fields): they are clipped
    new = [list(rows[r][:80]) for r in range(22)] + [list(rows[sr][:80]), list(rows[sr + 1][:80])]
    if wrap:
        new[1] = (list(wrap) + [blank] * 80)[:80]
    cy = snap['cy']
    cy = cy if cy < 22 else (22 + cy - sr if sr <= cy <= sr + 1 else 21)
    return {'rows': new, 'cx': min(snap['cx'], 79), 'cy': cy, 'hide': snap['hide']}


def redact(snap, names):
    """Replace the hero's name by 'Hero' (cell by cell, same width) everywhere on the screen."""
    for name in names:
        if not name:
            continue
        pat = re.compile(re.escape(name), re.I)
        rep = ('Hero' + ' ' * len(name))[:len(name)]
        for r in range(len(snap['rows'])):
            line = text(snap, r)
            for m in pat.finditer(line):
                for k, ch in enumerate(rep):
                    c = snap['rows'][r][m.start() + k]
                    snap['rows'][r][m.start() + k] = (ch,) + c[1:]
    return snap


def cell_style(fg, bg, bold, rev, ul):
    def col(name, b):
        if name in PAL:
            return PAL[name][1 if b else 0]
        if name.startswith('bright') and name[6:] in PAL:
            return PAL[name[6:]][1]
        if HEX.match(name or ''):
            return '#' + name
        return PAL['default'][1 if b else 0]
    f = col(fg, bold)
    b = BG if bg == 'default' else col(bg, False)
    if rev:
        f, b = (b if bg != 'default' else BG), f
    return f, b, bold, ul


def render_frame(snap, crop=None, cursor=True, cls='frame'):
    """One frame as <pre>. crop=(first_row, last_row) keeps rows in that range, plus the last two
    (status) rows when include_status is implied by last_row >= 20."""
    r0, r1 = crop if crop else (0, extents(snap)[0] - 1)
    lines = []
    width = 0
    for r in range(r0, r1 + 1):
        row = snap['rows'][r]
        end = max((x + 1 for x in range(len(row)) if row[x][0] != ' ' or row[x][4] or row[x][2] != 'default'), default=0)
        if cursor and not snap['hide'] and snap['cy'] == r:
            end = max(end, snap['cx'] + 1)
        width = max(width, end)
    for r in range(r0, r1 + 1):
        row = snap['rows'][r]
        out, run, style = [], '', None
        for x in range(width):
            d, fg, bg, bold, rev, ul = row[x]
            if not d or d == '\x00':
                d = ' '
            d = IBM_FIX.get(d, d)
            isc = cursor and not snap['hide'] and snap['cy'] == r and snap['cx'] == x
            st = cell_style(fg, bg, bold, rev, ul) + (isc,)
            if st != style and run:
                out.append(span(run, style)); run = ''
            style = st; run += d
        if run:
            out.append(span(run, style))
        lines.append(''.join(out))
    return f'<pre class="{cls}">' + '\n'.join(lines) + '</pre>'


def span(s, st):
    f, b, bold, ul, isc = st
    s = html.escape(s)
    if f == PAL['default'][0] and b == BG and not bold and not ul and not isc:
        return s
    sty = f'color:{f}'
    if b != BG:
        sty += f';background:{b}'
    cls = ' class="cur"' if isc else ''
    if bold:
        sty += ';font-weight:700'
    if ul:
        sty += ';text-decoration:underline'
    return f'<span{cls} style="{sty}">{s}</span>'


PLAYER_JS = """if(!window.nhScene){window.nhScene=function(sc){var fr=sc.querySelectorAll('.frame'),d=JSON.parse(sc.getAttribute('data-delays')),i=0,t=null,b=sc.querySelector('.ctl');
sc.classList.add('js');function show(k){i=k;for(var j=0;j<fr.length;j++)fr[j].classList.toggle('on',j==k);var n=sc.querySelector('.pos');if(n)n.textContent=(k+1)+' / '+fr.length;}
function stop(){if(t){clearTimeout(t);t=null;}b.querySelector('.play').textContent='play';}
function step(){if(i<fr.length-1){show(i+1);t=setTimeout(step,d[i]*1000);}else{stop();}}
function play(){if(t){stop();return;}if(i>=fr.length-1)show(0);b.querySelector('.play').textContent='pause';t=setTimeout(step,d[i]*1000);}
b.querySelector('.play').onclick=play;b.querySelector('.prev').onclick=function(){stop();show(Math.max(0,i-1));};
b.querySelector('.next').onclick=function(){stop();show(Math.min(fr.length-1,i+1));};show(0);};}
nhScene(document.currentScript.parentNode);"""


def wide(cols):
    return 'xwide' if cols > 110 else 'wide' if cols > 90 else ''


def delays_from(times, lo=0.35, hi=1.2):
    out = []
    for a, b in zip(times, times[1:]):
        out.append(round(min(hi, max(lo, b - a)), 2))
    out.append(1.2)
    return out


def scene_html(sid, frames_html, caption, alt, delays=None, key=0, panels=False, labels=None, cols=80):
    """frames_html: list of <pre class="frame"> strings. panels=True lays them side by side (static)."""
    body = []
    for k, f in enumerate(frames_html):
        cls = 'frame key' if k == key else 'frame'
        f2 = f.replace('class="frame"', f'class="{cls}"', 1)
        if panels:
            lab = f'<div class="plab">{html.escape(labels[k])}</div>' if labels else ''
            f2 = f'<div class="panel">{lab}{f2}</div>'
        body.append(f2)
    if panels or len(frames_html) == 1:
        return (f'<div class="scene static {wide(cols)}" id="scene-{sid}" role="img" aria-label="{html.escape(alt, quote=True)}">'
                + ''.join(body) + f'<p class="cap">{html.escape(caption)}</p></div>\n')
    ctl = ('<div class="ctl"><button class="prev" type="button">&lt;</button>'
           '<button class="play" type="button">play</button><button class="next" type="button">&gt;</button>'
           '<span class="pos"></span></div>')
    import json
    return (f'<div class="scene anim {wide(cols)}" id="scene-{sid}" role="img" aria-label="{html.escape(alt, quote=True)}" '
            f'data-delays=\'{json.dumps(delays)}\' data-key="{key}">' + ''.join(body) + ctl
            + f'<p class="cap">{html.escape(caption)}</p><script>{PLAYER_JS}</script></div>\n')


if __name__ == '__main__':
    path = sys.argv[1]
    t_lo, t_hi = int(sys.argv[2]), int(sys.argv[3])
    fr = settled(path, t_lo, t_hi)
    print(len(fr), 'settled frames')
    for i, ts, snap in fr[:int(sys.argv[4]) if len(sys.argv) > 4 else 5]:
        print(i, turn_of(snap), text(snap, 0).strip()[:70])
