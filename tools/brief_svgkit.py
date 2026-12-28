"""Dumbbell / dot-interval panels for the brief's lead figures, in the book palette.

Ascenders are a filled burgundy dot, near-ascenders a hollow dark ring, ordinary games a tan square.
A panel is a titled axis with one row per item; several panels stack into one figure.

Also here: dumbbell (paired intervals, ascenders against near-ascenders), stackbars (share bars),
rate_dots (median rates on a log-like axis) and heatstrip (cell strips by level).

Rebuilt 2026-12-26 from the compiled module and the figures it had produced.
"""
import math
from svgkit import text, title, svg, INK, ACCENT, RULE, MUTED, PALE

OTHER = '#9b8b6e'
NEAR = '#8a7a5c'
W = 720


def wilson(k, n, z=1.96):
    """Wilson 95% interval for k of n, as percent: (p, lo, hi)."""
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (100 * p, 100 * max(0, c - h), 100 * min(1, c + h))


def _mark(key, x, y):
    if key == 'a':
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{ACCENT}"/>'
    if key == 'n':
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.4" fill="#fffff8" stroke="{INK}" stroke-width="1.7"/>'
    return f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{OTHER}" stroke="#fffff8" stroke-width="1"/>'


def panel(head, rows, lo, hi, ticks, tickfmt='{:g}', log=False, ref=None, y0=0, label_w=215, right_w=118,
          valfmt='{:.0f}%', rh=33, note=None):
    """rows: [(label, nlabel, [(key, value, ci_lo, ci_hi), ...])]; key in a/n/o; ci may be None.
    Returns (svg body, height used)."""
    px0, px1 = label_w, W - right_w
    f = (lambda v: math.log(v)) if log else (lambda v: v)
    sx = lambda v: px0 + (px1 - px0) * (f(v) - f(lo)) / (f(hi) - f(lo))
    b = text(14, y0 + 16, head, 14.5, ACCENT, weight=700)
    top = y0 + 44
    for t in ticks:
        b += f'<line x1="{sx(t):.1f}" y1="{top - 8}" x2="{sx(t):.1f}" y2="{top + len(rows) * rh - 6}" stroke="{RULE}" stroke-width=".6"/>'
        b += text(sx(t), top - 13, tickfmt.format(t), 11.5, MUTED, 'middle')
    if ref is not None:
        b += f'<line x1="{sx(ref):.1f}" y1="{top - 8}" x2="{sx(ref):.1f}" y2="{top + len(rows) * rh - 6}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 3"/>'
    for i, (lab, nlab, ser) in enumerate(rows):
        y = top + i * rh + 8
        b += text(label_w - 12, y + 1, lab, 13.5, anchor='end')
        if nlab:
            b += text(label_w - 12, y + 14, nlab, 10.5, MUTED, 'end')
        pts = [s for s in ser if s[1] is not None]
        if len(pts) > 1:
            xs = [sx(s[1]) for s in pts]
            b += f'<line x1="{min(xs):.1f}" y1="{y - 4}" x2="{max(xs):.1f}" y2="{y - 4}" stroke="{RULE}" stroke-width="3" opacity=".8"/>'
        for key, v, cl, ch in pts:
            if cl is None:
                continue
            b += f'<line x1="{sx(cl):.1f}" y1="{y - 4}" x2="{sx(ch):.1f}" y2="{y - 4}" stroke="{ACCENT if key == "a" else INK}" stroke-width="2" opacity=".5"/>'
        for key, v, cl, ch in pts:
            b += _mark(key, sx(v), y - 4)
        vals = ' | '.join(valfmt.format(s[1]) for s in pts)
        b += text(W - 8, y, vals, 12.5, INK, 'end')
    h = top + len(rows) * rh - y0 + (16 if note else 4)
    if note:
        b += text(14, y0 + h - 4, note, 11, MUTED, style='font-style="italic"')
    return b, h


def legend(y, items):
    """items: [(key, label)]"""
    b = ''
    x = 14
    for key, lab in items:
        b += _mark(key, x + 5, y - 4) + text(x + 16, y, lab, 12.5, INK)
        x += 28 + 7.2 * len(lab)
    return b


def figure(name, t, sub, panels, key_items, note=None, label=None, outdir='brief/figures'):
    """panels: list of (head, rows, kwargs). Writes outdir/name.svg."""
    body = title(W, t, sub)
    body += legend(62, key_items)
    y = 78
    for head, rows, kw in panels:
        b, h = panel(head, rows, **{**kw, 'y0': y})
        body += b
        y += h + 12
    if note:
        body += text(14, y + 2, note, 11.5, MUTED, style='font-style="italic"')
        y += 10
    s = svg(W, y + 6, body, label or t)
    with open(f'{outdir}/{name}.svg', 'w') as fh:
        fh.write(s)
    return s


# ---- dumbbell: ascender (filled dot) and near-ascender (diamond) intervals per row ----
DW = 760

def dumbbell(rows, t, sub, hi=75, note=None, label_w=190, x1=630, step=10, single=None, names=None, show_n=True):
    """rows: [(label, (pct, lo, hi, n), (pct, lo, hi, n))], percentages. Two lines per row.
    single: the label of one pooled group; rows are then [(label, (pct, lo, hi, n), None)], one line per row.
    names: (first, second) group names for a comparison that is not ascenders against near-ascenders, e.g.
    ('strong players', 'ordinary players'); the second group is then drawn as the tan square used for ordinary games."""
    sx = lambda v: label_w + (x1 - label_w) * v / hi
    rh, ty = (24, 4) if single else (34, 13)
    b = title(DW, t, sub)
    col2 = OTHER if names else NEAR
    b += f'<circle cx="{label_w}" cy="62" r="5" fill="{ACCENT}"/>' + text(label_w + 10, 66, single or (names[0] if names else 'ascenders'), 12.5)
    if names:
        b += f'<rect x="{label_w + 150}" y="58" width="8" height="8" fill="{OTHER}"/>' + text(label_w + 164, 66, names[1], 12.5)
    elif not single:
        b += f'<path d="M{label_w + 130} 56 l6 6 l-6 6 l-6 -6z" fill="none" stroke="{NEAR}" stroke-width="1.8"/>' + text(label_w + 142, 66, 'near-ascenders', 12.5)
    gtop, gbot = 88, 90 + rh * len(rows)
    for v in range(0, int(hi) + 1, step):
        b += f'<line x1="{sx(v):.1f}" y1="{gtop}" x2="{sx(v):.1f}" y2="{gbot}" stroke="{RULE}" stroke-width=".6"/>'
        b += text(sx(v), gtop - 4, f'{v:g}%', 11.5, MUTED, 'middle')
    for i, (lab, a, n) in enumerate(rows):
        y = 100 + rh * i
        b += text(label_w - 10, y + ty, lab, 13.5, anchor='end')
        for k, (ser, yy, col) in enumerate(((a, y, ACCENT), (n, y + 15, col2))):
            if ser is None:
                continue
            p, lo, hh, nn = ser
            b += f'<line x1="{sx(lo):.1f}" y1="{yy}" x2="{sx(hh):.1f}" y2="{yy}" stroke="{col}" stroke-width="2" opacity=".55"/>'
            if k == 0:
                b += f'<circle cx="{sx(p):.1f}" cy="{yy}" r="4.6" fill="{ACCENT}"/>'
            elif names:
                b += f'<rect x="{sx(p) - 4:.1f}" y="{yy - 4}" width="8" height="8" fill="{OTHER}" stroke="#fffff8" stroke-width="1"/>'
            else:
                x = sx(p)
                b += f'<path d="M{x:.1f} {yy - 5} l5 5 l-5 5 l-5 -5z" fill="#fff" stroke="{NEAR}" stroke-width="1.8"/>'
            if show_n:
                b += text(DW - 8, yy + 4, f'n={nn}', 11.5, col, 'end')
    ny = gbot + 34
    if note:
        b += text(label_w, ny, note, 12, MUTED, style='font-style="italic"')
    return svg(DW, ny + 8, b, t)


# ---- stackbars: share bars, one per group ----
def stackbars(groups, cats, colors, t, sub, note=None, pw=532, x0=150):
    """groups: [(label, Counter of category -> count)]; cats: ordered categories; colors: category -> fill."""
    b = title(DW, t, sub)
    x = x0
    for c in cats:
        b += f'<rect x="{x:g}" y="54" width="11" height="11" fill="{colors[c]}" rx="2"/>' + text(x + 16, 64, c, 12.5)
        x += 24 + 7.2 * len(c)
    y = 90
    for lab, cnt in groups:
        tot = sum(cnt.get(c, 0) for c in cats)
        b += text(140, y + 22.1, lab, 14, anchor='end')
        x = x0
        for c in cats:
            v = cnt.get(c, 0)
            if not v:
                continue
            w = pw * v / tot
            b += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="34" fill="{colors[c]}" rx="2"/>'
            if w >= 30:
                dark = colors[c] in (RULE, '#c4a882')
                b += text(x + w / 2, y + 22.1, f'{100 * v / tot:.0f}%', 11.5, INK if dark else '#fff', 'middle')
            x += w + 2
        b += text(DW - 8, y + 22.1, f'n={tot}', 11.5, MUTED, 'end')
        y += 50
    ny = y - 50 + 34 + 38
    if note:
        b += text(x0, ny, note, 12, MUTED, style='font-style="italic"')
    return svg(DW, ny + 8, b, t)


# ---- rate_dots: median rates on a log-like axis with share columns ----
RW = 860

def rate_dots(rows, t, sub, note=None, x0=210, x1=540.15, vmax=14, c=0.05, near=True, axis='uses per 1,000 turns, median account'):
    """rows: [(label, rate_a, rate_n, rate_o, share_a, share_n, share_o)]. Plain version: dots on a log-like axis,
    no title, no number columns; the picture carries the stats."""
    sx = lambda v: x0 + (x1 - x0) * math.log(1 + v / c) / math.log(1 + vmax / c)
    n = len(rows); W = 600
    top = 30; gbot = top + 26 * n
    b = ''
    for v in ((0, 0.1, 0.3, 1, 3, 10) + ((30,) if vmax > 14 else ())):
        b += f'<line x1="{sx(v):.1f}" y1="{top}" x2="{sx(v):.1f}" y2="{gbot}" stroke="{RULE}" stroke-width=".6"/>' + text(sx(v), top - 8, f'{v:g}', 12, MUTED, 'middle')
    b += text((x0 + x1) / 2, gbot + 22, axis, 13, INK, 'middle')
    for i, (lab, ra, rn, ro, sa, sn, so, *hr) in enumerate(rows):
        y = top + 13 + 26 * i
        if hr and hr[0]:
            b += f'<a class="ms" href="#{hr[0]}">'
        b += text(200, y + 5, lab, 15, anchor='end')
        xs = [sx(ra), sx(rn), sx(ro)] if near else [sx(ra), sx(ro)]
        b += f'<line x1="{min(xs):.1f}" y1="{y}" x2="{max(xs):.1f}" y2="{y}" stroke="{RULE}" stroke-width="2"/>'
        b += f'<rect x="{sx(ro) - 4:.1f}" y="{y - 4}" width="8" height="8" fill="#9a9283"/>'
        if near:
            b += f'<circle cx="{sx(rn):.1f}" cy="{y}" r="5" fill="#fffff8" stroke="{INK}" stroke-width="1.6"/>'
        b += f'<circle cx="{sx(ra):.1f}" cy="{y}" r="5.4" fill="{ACCENT}" stroke="#fffff8" stroke-width="1.2"/>'
        if hr and hr[0]:
            b += f'<rect x="20" y="{y - 12}" width="{x1 + 40 - 20:.0f}" height="24" fill="none" pointer-events="all"/></a>'
    ly = gbot + 48
    b += f'<circle cx="150" cy="{ly}" r="5.4" fill="{ACCENT}"/>' + text(160, ly + 5, 'ascenders', 13)
    if near:
        b += f'<circle cx="260" cy="{ly}" r="5" fill="#fffff8" stroke="{INK}" stroke-width="1.6"/>' + text(270, ly + 5, 'near-ascenders', 13)
    b += f'<rect x="{396 if near else 260}" y="{ly - 4}" width="8" height="8" fill="#9a9283"/>' + text((410 if near else 274), ly + 5, 'ordinary games' if near else 'average play', 13)
    return svg(W, ly + 16, b, t)


# ---- heatstrip: cells by level, one panel per cohort ----
def _mix(t):
    a, c = (245, 240, 232), (107, 44, 44)
    return '#%02x%02x%02x' % tuple(round(a[k] + (c[k] - a[k]) * t) for k in range(3))


def heatstrip(panels, cols, t, sub, marks=(), note=None, x0=151, span=590):
    """panels: [(title, rows, foot, footlabel)]; rows: [(label, values, vmax, fmt)]; foot: list of strings."""
    pitch = span / len(cols); cw = pitch - 2
    b = title(DW, t, sub)
    y = 54
    for pi, (head, rows, foot, footlabel) in enumerate(panels):
        b += text(10, y + 16, head, 14.5, ACCENT, weight=700)
        for ci, c in enumerate(cols):
            b += text(x0 + cw / 2 + ci * pitch, y + 32, c, 12, MUTED, 'middle')
        for ri, (lab, vals, vmax, fmt) in enumerate(rows):
            ry = y + 39 + ri * 26
            b += text(142, ry + 15.9, lab, 13.5, anchor='end')
            for ci, v in enumerate(vals):
                cx = x0 + ci * pitch
                if v is None:
                    b += f'<rect x="{cx:.1f}" y="{ry}" width="{cw:.1f}" height="24" fill="{PALE}" rx="2"/>' + text(cx + cw / 2, ry + 15.9, '-', 11.5, MUTED, 'middle')
                    continue
                tt = min(1, v / vmax)
                b += f'<rect x="{cx:.1f}" y="{ry}" width="{cw:.1f}" height="24" fill="{_mix(tt)}" rx="2"/>'
                if (pi, ri, ci) in marks:
                    b += f'<rect x="{cx:.1f}" y="{ry}" width="{cw:.1f}" height="24" fill="none" stroke="{INK}" stroke-width="1.5" rx="2"/>'
                b += text(cx + cw / 2, ry + 15.9, fmt.format(v), 11.5, '#fff' if tt > 0.56 else INK, 'middle')
        fy = y + 39 + len(rows) * 26 + 15
        b += text(142, fy, footlabel, 12, MUTED, 'end')
        for ci, s in enumerate(foot):
            b += text(x0 + cw / 2 + ci * pitch, fy, s, 11.5, MUTED, 'middle')
        y += 66 + len(rows) * 26
    ny = y + 8
    if note:
        b += text(10, ny, note, 12, MUTED, style='font-style="italic"')
    return svg(DW, ny + 14, b, t)
