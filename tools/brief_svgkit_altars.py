"""Helpers for the altar, Mines and holy-water lead figures: a turn axis, dot-and-interval rows, jittered
strips, and a panel label. Same palette as svgkit.py. Ascenders filled in the accent colour, near-ascenders
hollow in the muted ink, highlights in the green."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, ACCENT, RULE, MUTED, PALE, GOOD, svg, text, title, esc
from brief_svgkit import OTHER

def fmt_k(v):
    return f'{v/1000:.0f}k' if v >= 1000 else f'{v:.0f}'

def axis(b, x0, x1, y, vmin, vmax, ticks, fmt=fmt_k, grid_to=None, label=None):
    """Draw a horizontal axis with ticks at (x0..x1) mapping vmin..vmax; returns the scale function."""
    sx = lambda v: x0 + (x1 - x0) * (v - vmin) / (vmax - vmin)
    out = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{MUTED}" stroke-width="1"/>'
    for t in ticks:
        out += f'<line x1="{sx(t):.1f}" y1="{y}" x2="{sx(t):.1f}" y2="{y + 4}" stroke="{MUTED}" stroke-width="1"/>'
        out += text(sx(t), y + 17, fmt(t), 11.5, MUTED, 'middle')
        if grid_to is not None:
            out += f'<line x1="{sx(t):.1f}" y1="{grid_to}" x2="{sx(t):.1f}" y2="{y}" stroke="{RULE}" stroke-width=".5" opacity=".7"/>'
    if label:
        out += text((x0 + x1) / 2, y + 34, label, 12.5, INK, 'middle')
    return out, sx

def dot(x, y, kind, r=4.6, title_=None):
    """kind: 'asc' filled accent, 'near' hollow muted, 'good' filled green, 'other' tan square (ordinary games)."""
    t = f'<title>{esc(title_)}</title>' if title_ else ''
    if kind == 'other':
        return f'<rect x="{x - r + .6:.1f}" y="{y - r + .6:.1f}" width="{2 * r - 1.2:.1f}" height="{2 * r - 1.2:.1f}" fill="{OTHER}" stroke="#fffff8" stroke-width="1">{t}</rect>'
    if kind == 'asc':
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{ACCENT}" stroke="#fffff8" stroke-width="1">{t}</circle>'
    if kind == 'good':
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GOOD}" stroke="#fffff8" stroke-width="1">{t}</circle>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - .4}" fill="none" stroke="{MUTED}" stroke-width="1.6">{t}</circle>'

def interval_row(sx, y, v, lo, hi, kind, n=None, xr=None, lab=None):
    """A value with an interval bar, and an optional n at the right edge xr."""
    col = ACCENT if kind == 'asc' else OTHER if kind == 'other' else MUTED
    o = f'<line x1="{sx(lo):.1f}" y1="{y}" x2="{sx(hi):.1f}" y2="{y}" stroke="{col}" stroke-width="3" opacity=".45" stroke-linecap="round"/>'
    o += dot(sx(v), y, kind, 5.4)
    if n is not None and xr is not None:
        o += text(xr, y + 4, f'n={n:,}', 11.5, MUTED, 'end')
    return o

def legend(x, y, items):
    """items: [(kind, label)] laid out left to right."""
    o = ''; cx = x
    for kind, lab in items:
        o += dot(cx, y, kind, 5)
        o += text(cx + 9, y + 4, lab, 12.5, INK)
        cx += 9 + 7.2 * len(lab) + 22
    return o

def panel_label(x, y, s):
    return text(x, y, s, 14, ACCENT, 'start', 700)
