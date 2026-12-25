"""Small SVG helpers in the book's palette: bar charts, dot plots, histograms, flowcharts."""
from xml.sax.saxutils import escape as esc

INK, ACCENT, RULE, MUTED, PALE, GOOD = '#1a1a1a', '#6b2c2c', '#c4a882', '#6b6358', '#f5f0e8', '#4d6b3a'
FONT = "'EB Garamond','Garamond','Georgia',serif"

def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" '
            f'style="display:block;margin:1.2em auto;max-width:{w}px;width:100%;height:auto;font-family:{FONT};">{body}</svg>')

def text(x, y, s, size=14, fill=INK, anchor='start', weight=400, style=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {style}>{esc(str(s))}</text>')

def title(w, t, sub=None):
    b = text(w / 2, 22, t, 18, ACCENT, 'middle', 700)
    if sub: b += text(w / 2, 40, sub, 12.5, MUTED, 'middle', style='font-style="italic"')
    return b

def hbars(rows, t, sub=None, unit='%', width=700, label_w=190, max_v=None, color=ACCENT, fmt='{:.1f}', note=None, bar_h=20, gap=7):
    """rows: [(label, value, optional annotation)]"""
    top = 56 if sub else 42; max_v = max_v or max(r[1] for r in rows) * 1.12
    h = top + len(rows) * (bar_h + gap) + (24 if note else 10); pw = width - label_w - 90
    b = title(width, t, sub)
    for i, r in enumerate(rows):
        y = top + i * (bar_h + gap); v = r[1]
        b += text(label_w - 8, y + bar_h * .72, r[0], 14, anchor='end')
        b += f'<rect x="{label_w}" y="{y}" width="{pw * v / max_v:.1f}" height="{bar_h}" fill="{color}" rx="2"/>'
        ann = fmt.format(v) + unit + (f'  {r[2]}' if len(r) > 2 and r[2] else '')
        b += text(label_w + pw * v / max_v + 6, y + bar_h * .72, ann, 13, MUTED)
    if note: b += text(label_w, h - 6, note, 12, MUTED, style='font-style="italic"')
    return svg(width, h, b, t)

def dots(rows, t, sub=None, width=700, label_w=130, hi=None, note=None, unit='%'):
    """rows: [(label, value, lo, hi, n)] sorted as given; draws value with 95% interval."""
    top = 76; rh = 26; hi = hi or max(r[3] for r in rows) * 1.08
    h = top + len(rows) * rh + (30 if note else 18); pw = width - label_w - 60
    sx = lambda v: label_w + pw * v / hi
    b = title(width, t, sub)
    step = 1 if hi <= 8 else 2 if hi <= 16 else 5
    g = 0
    while g <= hi:
        b += f'<line x1="{sx(g):.1f}" y1="{top - 10}" x2="{sx(g):.1f}" y2="{top + len(rows) * rh - 4}" stroke="{RULE}" stroke-width=".6"/>'
        b += text(sx(g), top - 14, f'{g}{unit}', 11.5, MUTED, 'middle'); g += step
    for i, row_ in enumerate(rows):
        lab, v, lo, up, n = row_[:5]; raw = row_[5] if len(row_) > 5 else None
        y = top + i * rh + 10
        b += text(label_w - 10, y + 4, lab, 14, anchor='end')
        b += f'<line x1="{sx(lo):.1f}" y1="{y}" x2="{sx(up):.1f}" y2="{y}" stroke="{ACCENT}" stroke-width="2" opacity=".55"/>'
        b += f'<circle cx="{sx(v):.1f}" cy="{y}" r="4.6" fill="{ACCENT}"/>'
        if raw is not None: b += f'<circle cx="{sx(raw):.1f}" cy="{y}" r="4" fill="none" stroke="{INK}" stroke-width="1.5"/>'
        b += text(width - 8, y + 4, f'n={n:,}', 11.5, MUTED, 'end')
    if note: b += text(label_w, h - 8, note, 12, MUTED, style='font-style="italic"')
    return svg(width, h, b, t)

def hist(bins, t, sub=None, width=700, height=300, xlabel='', ylabel='', note=None, mark=None, color=ACCENT, labels=None):
    """bins: [(x_label, count)]; mark: list of (index, text) vertical markers."""
    l, r, tp, bt = 54, 16, 60, 56; pw, ph = width - l - r, height - tp - bt
    mx = max(c for _, c in bins) * 1.1; bw = pw / len(bins)
    b = title(width, t, sub)
    for k in range(5):
        y = tp + ph * k / 4; v = mx * (4 - k) / 4
        b += f'<line x1="{l}" y1="{y:.1f}" x2="{width - r}" y2="{y:.1f}" stroke="{RULE}" stroke-width=".5"/>'
        b += text(l - 6, y + 4, f'{v:.0f}', 11.5, MUTED, 'end')
    for i, (xl, c) in enumerate(bins):
        x = l + i * bw; hh = ph * c / mx
        b += f'<rect x="{x + 1:.1f}" y="{tp + ph - hh:.1f}" width="{bw - 2:.1f}" height="{hh:.1f}" fill="{color}" rx="1.5"/>'
        if labels is None or i in labels:
            b += text(x + bw / 2, tp + ph + 16, xl, 11.5, MUTED, 'middle')
    for i, s in (mark or []):
        x = l + (i + .5) * bw
        b += f'<line x1="{x:.1f}" y1="{tp - 6}" x2="{x:.1f}" y2="{tp + ph}" stroke="{INK}" stroke-dasharray="4 3" stroke-width="1"/>'
        b += text(x + 5, tp + 6, s, 12, INK)
    b += text(l + pw / 2, height - 24, xlabel, 13, anchor='middle')
    if ylabel: b += text(14, tp + ph / 2, ylabel, 13, anchor='middle', style=f'transform="rotate(-90 14 {tp + ph / 2})"')
    if note: b += text(l, height - 6, note, 12, MUTED, style='font-style="italic"')
    return svg(width, height, b, t)

def flow(nodes, edges, t, sub=None, width=720, colw=150, rowh=64, boxw=132, boxh=38, note=None):
    """nodes: {id: (col, row, label[, kind])}; kind in 'goal'|'item'|'gate'. edges: [(a, b[, label])].
    Columns run left to right. Labels may contain '\n'."""
    cols = max(v[0] for v in nodes.values()) + 1; rows = max(v[1] for v in nodes.values()) + 1
    top = 62 if sub else 48; x0 = (width - cols * colw) / 2 + (colw - boxw) / 2
    h = top + rows * rowh + (26 if note else 10)
    pos = {k: (x0 + v[0] * colw, top + v[1] * rowh) for k, v in nodes.items()}
    b = title(width, t, sub)
    b += f'<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{MUTED}"/></marker></defs>'
    for e in edges:
        a, c = pos[e[0]], pos[e[1]]
        x1, y1, x2, y2 = a[0] + boxw, a[1] + boxh / 2, c[0], c[1] + boxh / 2
        if nodes[e[0]][0] == nodes[e[1]][0]:  # same column: vertical
            x1 = x2 = a[0] + boxw / 2; y1 = a[1] + (boxh if c[1] > a[1] else 0); y2 = c[1] + (0 if c[1] > a[1] else boxh)
        mx = (x1 + x2) / 2
        d = f'M{x1:.1f} {y1:.1f} C{mx:.1f} {y1:.1f} {mx:.1f} {y2:.1f} {x2:.1f} {y2:.1f}' if x1 != x2 else f'M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}'
        b += f'<path d="{d}" fill="none" stroke="{MUTED}" stroke-width="1.3" marker-end="url(#ar)"/>'
        if len(e) > 2: b += text(mx, (y1 + y2) / 2 - 4, e[2], 11, MUTED, 'middle', style='font-style="italic"')
    for k, v in nodes.items():
        x, y = pos[k]; kind = v[3] if len(v) > 3 else 'item'
        fill, stroke, tc = {'goal': (ACCENT, ACCENT, '#fff'), 'gate': (PALE, ACCENT, INK), 'item': ('#fffff8', RULE, INK), 'kill': ('#f1e0dc', ACCENT, INK)}[kind]
        b += f'<rect x="{x:.1f}" y="{y}" width="{boxw}" height="{boxh}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
        lines = v[2].split('\n'); lh = 14
        for i, ln in enumerate(lines):
            b += text(x + boxw / 2, y + boxh / 2 + 4.5 - (len(lines) - 1) * lh / 2 + i * lh, ln, 13, tc, 'middle', 600 if kind == 'goal' else 400)
    if note: b += text(width / 2, h - 6, note, 12, MUTED, 'middle', style='font-style="italic"')
    return svg(width, h, b, t)
