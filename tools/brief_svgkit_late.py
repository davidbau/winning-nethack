"""Helpers for the brief's lead figures: paired dot-interval strips (ascenders against
near-ascenders), share panels, kit panels (XL, HP, AC) and simple bar blocks, composed
into one SVG in the book palette.  Blocks return (height, svg_fragment) in local
coordinates; compose() stacks them.  Built on svgkit.py (same palette and fonts)."""
import math
from svgkit import INK, ACCENT, RULE, MUTED, PALE, text, svg, title

ASC, NEAR = ACCENT, MUTED
W = 760


def wilson(k, n, z=1.645):
    """Wilson score interval (default 90%), as fractions."""
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (p, max(0.0, c - h), min(1.0, c + h))


def legend(y=0, labels=('ascenders', 'near-ascenders')):
    b = f'<circle cx="{W/2-120:.0f}" cy="{y+8}" r="5" fill="{ASC}"/>' + text(W/2-110, y+12, labels[0], 13)
    b += f'<circle cx="{W/2+10:.0f}" cy="{y+8}" r="4.4" fill="#fff" stroke="{NEAR}" stroke-width="2"/>' + text(W/2+20, y+12, labels[1], 13)
    return 22, b


def _mark(x, y, kind):
    if kind == 'asc':
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.8" fill="{ASC}"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="#fff" stroke="{NEAR}" stroke-width="2"/>'


def _bar(x1, x2, y, kind):
    col = ASC if kind == 'asc' else NEAR
    return f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="2.4" opacity=".5"/>'


def _fmt(v):
    return f'{v:.0f}' if abs(v - round(v)) < .05 or abs(v) >= 20 else f'{v:.1f}'


def kit_block(stages, panels, head=None, label_w=150, row_h=44):
    """stages: [(label, {'asc': {key: (v, lo, hi), 'n': n}, 'near': {...}})].
    panels: [(title, key, (left_value, right_value))]; the domain may run backwards (AC)."""
    top = 40 if head else 22
    n_pan = len(panels)
    gap = 26
    pw = (W - label_w - 20 - gap * (n_pan - 1)) / n_pan
    h = top + len(stages) * row_h + 26
    b = ''
    if head:
        b += text(0, 12, head, 14.5, ACCENT, weight=700)
    for pi, (pt, key, (a, z)) in enumerate(panels):
        x0 = label_w + pi * (pw + gap)
        sx = lambda v, x0=x0, a=a, z=z: x0 + pw * (v - a) / (z - a)
        b += text(x0 + pw / 2, top - 6, pt, 13, INK, 'middle', 600)
        lo_t, hi_t = (min(a, z), max(a, z))
        span = hi_t - lo_t
        step = 5 if span <= 25 else 10 if span <= 60 else 25 if span <= 130 else 50
        g = math.ceil(lo_t / step) * step
        while g <= hi_t:
            b += f'<line x1="{sx(g):.1f}" y1="{top}" x2="{sx(g):.1f}" y2="{h-22}" stroke="{RULE}" stroke-width=".5"/>'
            b += text(sx(g), h - 8, g, 11, MUTED, 'middle')
            g += step
        for si, (lab, d) in enumerate(stages):
            yc = top + si * row_h + row_h / 2
            if pi == 0:
                b += text(label_w - 12, yc - 2, lab, 14, anchor='end')
                b += text(label_w - 12, yc + 12, f"n = {d['asc']['n']} / {d['near']['n']}", 11.5, MUTED, 'end')
            for off, kind in ((-7, 'asc'), (7, 'near')):
                v, lo, hi = d[kind][key]
                y = yc + off
                b += _bar(sx(lo), sx(hi), y, kind) + _mark(sx(v), y, kind)
                b += text(max(sx(lo), sx(hi), sx(v)) + 7, y + 4, _fmt(v), 11.5, MUTED)
    return h, b


def share_block(rows, head=None, label_w=230, unit='%', xmax=100, ticks=(0, 25, 50, 75, 100), row_h=40):
    """rows: [(label, (v, lo, hi, n), (v, lo, hi, n))] with fractions 0..1 (shown as percent)."""
    top = 22
    pw = W - label_w - 90
    sx = lambda v: label_w + pw * v / xmax
    h = top + len(rows) * row_h + 22
    b = text(0, 12, head, 14.5, ACCENT, weight=700) if head else ''
    for t in ticks:
        b += f'<line x1="{sx(t):.1f}" y1="{top-4}" x2="{sx(t):.1f}" y2="{h-20}" stroke="{RULE}" stroke-width=".5"/>'
        b += text(sx(t), h - 6, f'{t}{unit}', 11, MUTED, 'middle')
    for i, (lab, a, nr) in enumerate(rows):
        yc = top + i * row_h + row_h / 2
        b += text(label_w - 12, yc + 4, lab, 14, anchor='end')
        for off, kind, d in ((-7, 'asc', a), (7, 'near', nr)):
            v, lo, hi, n = d
            y = yc + off
            b += _bar(sx(lo * 100), sx(hi * 100), y, kind) + _mark(sx(v * 100), y, kind)
            b += text(sx(hi * 100) + 8, y + 4, f'{v*100:.0f}{unit}', 11.5, MUTED)
            b += text(W - 6, y + 4, f'n={n:,}', 11, MUTED, 'end')
    return h, b


def value_block(rows, head=None, label_w=230, lo=0, hi=100, ticks=None, row_h=40, fmt='{:.0f}'):
    """Paired quartile strips for a plain number: rows [(label, (q1, med, q3, n), (q1, med, q3, n))]."""
    top = 22
    pw = W - label_w - 90
    sx = lambda v: label_w + pw * (v - lo) / (hi - lo)
    h = top + len(rows) * row_h + 22
    b = text(0, 12, head, 14.5, ACCENT, weight=700) if head else ''
    for t in (ticks or []):
        b += f'<line x1="{sx(t):.1f}" y1="{top-4}" x2="{sx(t):.1f}" y2="{h-20}" stroke="{RULE}" stroke-width=".5"/>'
        b += text(sx(t), h - 6, f'{t:,}', 11, MUTED, 'middle')
    for i, (lab, a, nr) in enumerate(rows):
        yc = top + i * row_h + row_h / 2
        b += text(label_w - 12, yc + 4, lab, 14, anchor='end')
        for off, kind, d in ((-7, 'asc', a), (7, 'near', nr)):
            q1, med, q3, n = d
            y = yc + off
            b += _bar(sx(q1), sx(q3), y, kind) + _mark(sx(med), y, kind)
            b += text(sx(q3) + 8, y + 4, fmt.format(med), 11.5, MUTED)
            b += text(W - 6, y + 4, f'n={n:,}', 11, MUTED, 'end')
    return h, b


def bar_block(rows, head=None, label_w=230, color=ACCENT, unit='', max_v=None, row_h=26, note_fmt='{:,.0f}'):
    """rows: [(label, value, annotation)]; plain counts or shares."""
    top = 22
    pw = W - label_w - 120
    max_v = max_v or max(r[1] for r in rows) * 1.05
    h = top + len(rows) * row_h + 8
    b = text(0, 12, head, 14.5, ACCENT, weight=700) if head else ''
    for i, r in enumerate(rows):
        y = top + i * row_h
        b += text(label_w - 12, y + 16, r[0], 13.5, anchor='end')
        b += f'<rect x="{label_w}" y="{y+3}" width="{pw*r[1]/max_v:.1f}" height="16" rx="2" fill="{color}"/>'
        ann = note_fmt.format(r[1]) + unit + (f'  {r[2]}' if len(r) > 2 and r[2] else '')
        b += text(label_w + pw * r[1] / max_v + 6, y + 16, ann, 12, MUTED)
    return h, b


def compose(blocks, t, sub=None, note=None, label='figure', gap=14):
    head_h = 50 if sub else 34
    b = title(W, t, sub)
    y = head_h
    for h, frag in blocks:
        b += f'<g transform="translate(0 {y})">{frag}</g>'
        y += h + gap
    if note:
        for i, line in enumerate(note.split('\n')):
            b += text(0, y + 8 + 15 * i, line, 11.5, MUTED, style='font-style="italic"')
        y += 8 + 15 * len(note.split('\n'))
    return svg(W, y + 6, b, label)
