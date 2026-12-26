"""Helpers for the timeline strip and the opening figure (chapters 00 and 02): wilson() and strip().
strip() draws one row per milestone on a turn axis: the ascender median with its middle half, a hollow
circle where only a median is known, a diamond for the near-ascender median, and three text columns."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import svg, text, title, INK, ACCENT, RULE, MUTED, PALE


def wilson(k, n, z=1.96):
    """Wilson interval for k of n, as fractions (lo, hi)."""
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def strip(rows, t, sub, note=None, note2=None, W=940, x0=220, x1=690, tmax=70000, rh=21.2):
    """rows: dicts with label, med, q1, q3 (optional), share, lb, n, near, near_note, dim (bool)."""
    X = lambda v: x0 + (x1 - x0) * v / tmax
    top = 92; H = top + len(rows) * rh + 118
    b = title(W, t, sub)
    ybot = top + len(rows) * rh - 8
    # shading: before 10,000, between 10,000 and 30,000, after 30,000
    for a, c, name in ((0, 10000, 'before 10,000'), (10000, 30000, '10,000 to 30,000'), (30000, tmax, 'after 30,000')):
        if name != '10,000 to 30,000':
            b += f'<rect x="{X(a):.1f}" y="{top - 6}" width="{X(c) - X(a):.1f}" height="{ybot - top + 14}" fill="{PALE}"/>'
        b += text((X(a) + X(c)) / 2, top - 14, name, 12, MUTED, 'middle', style='font-style="italic"')
    for v in range(0, tmax + 1, 10000):
        b += f'<line x1="{X(v):.1f}" y1="{top - 6}" x2="{X(v):.1f}" y2="{ybot + 8}" stroke="{RULE}" stroke-width=".6"/>'
        b += text(X(v), ybot + 24, f'{v:,}', 11.5, MUTED, 'middle')
    b += text((x0 + x1) / 2, ybot + 42, 'turn (the T on the status line)', 12.5, INK, 'middle')
    cs, cl, cn = 790, 868, 932
    b += text(cs, top - 24, 'all', 12, MUTED, 'end') + text(cs, top - 12, 'ascenders', 12, MUTED, 'end')
    b += text(cl, top - 24, 'seen in good', 12, MUTED, 'end') + text(cl, top - 12, 'recordings', 12, MUTED, 'end')
    b += text(cn, top - 12, 'games', 12, MUTED, 'end')
    for i, r in enumerate(rows):
        y = top + i * rh + 7
        dim = r.get('dim')
        lab = MUTED if dim else INK
        b += text(212, y + 4, r['label'], 13.5, lab, 'end')
        if r.get('near') is not None:
            nx = X(r['near'])
            b += f'<path d="M{nx:.1f} {y - 4.5:.1f} L{nx + 4.5:.1f} {y:.1f} L{nx:.1f} {y + 4.5:.1f} L{nx - 4.5:.1f} {y:.1f}z" fill="#fffff8" stroke="{MUTED}" stroke-width="1.3"/>'
            if r.get('near_note'):
                b += text(nx + 8, y + 4, r['near_note'], 11, MUTED)
        if r.get('q1') is not None:
            b += f'<line x1="{X(r["q1"]):.1f}" y1="{y}" x2="{X(r["q3"]):.1f}" y2="{y}" stroke="{ACCENT}" stroke-width="3" opacity=".5" stroke-linecap="round"/>'
            b += f'<circle cx="{X(r["med"]):.1f}" cy="{y}" r="4.8" fill="{ACCENT}" stroke="#fffff8" stroke-width="1.2"/>'
        else:
            b += f'<circle cx="{X(r["med"]):.1f}" cy="{y}" r="4.8" fill="#fffff8" stroke="{ACCENT}" stroke-width="1.6"/>'
        b += text(cs, y + 4, r.get('share', '-'), 12.5, MUTED, 'end')
        b += text(cl, y + 4, r.get('lb', '-'), 12.5, MUTED, 'end')
        b += text(cn, y + 4, r.get('n', '-'), 12.5, MUTED, 'end')
    ly = ybot + 62
    b += f'<line x1="150" y1="{ly}" x2="170" y2="{ly}" stroke="{ACCENT}" stroke-width="3" opacity=".5" stroke-linecap="round"/><circle cx="160" cy="{ly}" r="4.8" fill="{ACCENT}"/>'
    b += text(178, ly + 4, 'ascenders: median and middle half', 12.5)
    b += f'<circle cx="400" cy="{ly}" r="4.8" fill="#fffff8" stroke="{ACCENT}" stroke-width="1.6"/>' + text(410, ly + 4, 'median only (no spread known)', 12.5)
    b += f'<path d="M628 {ly - 4.5} L632.5 {ly} L628 {ly + 4.5} L623.5 {ly}z" fill="#fffff8" stroke="{MUTED}" stroke-width="1.3"/>' + text(640, ly + 4, 'near-ascenders, median', 12.5)
    for k, s in enumerate(x for x in (note, note2) if x):
        b += text(8, ly + 26 + 14 * k, s, 11, MUTED, style='font-style="italic"')
    H = ly + 26 + 14 * 2 + 4
    return svg(W, H, b, t)
