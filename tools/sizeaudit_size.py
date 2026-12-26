#!/usr/bin/env python3
"""Infer how big a terminal a ttyrec piece needs, from the escape sequences alone.

infer_size(path) -> dict with
  rows, cols        lower bounds: the highest row addressed and the rightmost column
                    touched (addressed column plus the text run written there)
  tall, wide        rows > 24, cols > 80
  status_rows       1-indexed rows on which 'Dlvl:' is drawn (tty puts them on 23 or 24)
  dlvl_row          1-indexed screen row the status 'Dlvl:' is drawn on
  iface             'tty' (Dlvl on row 24) | 'tty3' (row 25: three status lines) | 'curses' (row 26 or lower: bordered
                    windows, status at the bottom of a tall screen) | 'small' (above row 24: short terminal) | 'unknown'
  decgraphics       the piece switches to the DEC line-drawing charset
  scroll_bottom     largest bottom row in a CSI t;b r scroll region
  resize            (rows, cols) from a CSI 8;r;c t sequence, if present

The size is a lower bound: a tall terminal shows its extra rows only when a menu or
text window is long enough to use them, so a piece that never opens one looks 24 rows.
That is the right test for the audit: the 80x24 replay breaks exactly when the content
reaches beyond 24 rows or 80 columns.

usage: sizeaudit_size.py OUT.jsonl SHARD NSHARDS [dir]
"""
import bz2, json, os, re, sys, glob

ADDR = re.compile(rb'\x1b\[(\d*)(?:;(\d*))?[Hf]([^\x1b\r\n]{0,240})')
ADDR_ONLY = re.compile(rb'\x1b\[(\d*)(?:;(\d*))?[Hf]')
SCROLL = re.compile(rb'\x1b\[(\d+);(\d+)r')
RESIZE = re.compile(rb'\x1b\[8;(\d+);(\d+)t')
CURSES_HINT = re.compile(rb'\x1b\[\?1049h|\x1b\[\?47h')


def infer_size(path, limit=None):
    op = bz2.open if path.endswith('.bz2') else open
    with op(path, 'rb') as fh:
        data = fh.read() if limit is None else fh.read(limit)
    rows = cols = 0
    status_rows = {}
    for m in ADDR.finditer(data):
        r = int(m.group(1) or 1)
        c = int(m.group(2) or 1)
        txt = m.group(3)
        if r > rows:
            rows = r
        end = c + len(txt) - 1 if txt.strip(b' \x1b') else c
        if end > cols:
            cols = end
        if b'Dlvl:' in txt:
            status_rows[r] = status_rows.get(r, 0) + 1
    if not status_rows:
        # the status text often follows colour codes or a clear-to-eol after the address: look back for it
        n = 0
        for m in re.finditer(rb'Dlvl:', data):
            n += 1
            if n > 60: break
            win = data[max(0, m.start() - 160):m.start()]
            last = None
            for a in ADDR_ONLY.finditer(win): last = a
            if last:
                r = int(last.group(1) or 1)
                status_rows[r] = status_rows.get(r, 0) + 1
    sb = 0
    for m in SCROLL.finditer(data):
        sb = max(sb, int(m.group(2)))
    rz = RESIZE.search(data)
    resize = (int(rz.group(1)), int(rz.group(2))) if rz else None
    dec = (b'\x1b(0' in data) or (b'\x1b)0' in data and b'\x0e' in data)
    alt = bool(CURSES_HINT.search(data))
    srows = sorted(status_rows)
    # the row the 'Dlvl:' text is drawn on (the most common one), 1-indexed.
    # 24 = last row of a two-line status on a 24-row screen; 25 or more = statuslines:3 or a tall terminal.
    dl = max(status_rows, key=status_rows.get) if status_rows else None
    if dl is None:
        iface = 'unknown'
    elif dl == 24:
        iface = 'tty'
    elif dl == 25:
        iface = 'tty3'          # tty with statuslines:3
    elif dl > 25 or (dl < 24 and rows - dl > 4):
        iface = 'curses'        # status window away from the bottom row of the screen: bordered windows
    else:
        iface = 'small'         # a short terminal: the status is its last two lines
    return {'bytes': len(data), 'rows': rows, 'cols': cols, 'tall': rows > 24, 'wide': cols > 80,
            'status_rows': srows[:4], 'dlvl_row': dl, 'iface': iface, 'decgraphics': dec, 'altscreen': alt,
            'scroll_bottom': sb, 'resize': resize}


def size_class(d):
    return ('tall' if d['tall'] else 'std') + ('+wide' if d['wide'] else '')


if __name__ == '__main__':
    out, shard, nsh = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    root = sys.argv[4] if len(sys.argv) > 4 else os.path.expanduser('~/nao/ttyrec-cache')
    files = sorted(glob.glob(root + '/*.ttyrec') + glob.glob(root + '/*.ttyrec.bz2'))[shard::nsh]
    with open(out, 'w') as fh:
        for f in files:
            try:
                d = infer_size(f)
            except Exception as e:
                d = {'err': repr(e)}
            d['file'] = os.path.basename(f)
            fh.write(json.dumps(d) + '\n')
            fh.flush()
