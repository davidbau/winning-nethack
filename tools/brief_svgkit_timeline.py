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


def pie(cx, cy, r, share, fill=ACCENT):
    """Small pie: a pale disc with the share filled in clockwise from twelve o'clock."""
    b = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#fffff8" stroke="{fill}" stroke-width="1.4"/>'
    if share >= .995:
        return b + f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}"/>'
    a = 2 * math.pi * share
    x, y = cx + r * math.sin(a), cy - r * math.cos(a)
    return b + f'<path d="M{cx:.1f} {cy:.1f} L{cx:.1f} {cy - r:.1f} A{r} {r} 0 {1 if share > .5 else 0} 1 {x:.1f} {y:.1f} Z" fill="{fill}"/>'


def strip2(rows, surv, sub, W=700, x0=200, x1=670, tmax=70000, rh=21, S=.78):
    """Two panels on one turn axis. Top: survival curve, surv = [(turn, percent still playing)].
    Bottom: one row per milestone: a small pie at the ascender median filled to the share of
    ascenders who do it; bar for the middle half where known. rows: label, med, q1, q3, share (0..1).
    Turn labels sit under the top panel and under the bottom one."""
    X = lambda v: x0 + (x1 - x0) * v / tmax
    ph = 150; ytop = 20
    Y = lambda p: ytop + ph * (1 - p / 100)
    ymid = ytop + ph + 18          # turn labels between the panels
    top2 = ymid + 38
    ybot = top2 + len(rows) * rh - 8
    b = ''
    for a, c in ((0, 10000), (30000, tmax)):
        b += f'<rect x="{X(a):.1f}" y="{ytop - 6}" width="{X(c) - X(a):.1f}" height="{ph + 12}" fill="{PALE}"/>'
        b += f'<rect x="{X(a):.1f}" y="{top2 - 8}" width="{X(c) - X(a):.1f}" height="{ybot - top2 + 18}" fill="{PALE}"/>'
    for v in range(0, tmax + 1, 10000):
        b += f'<line x1="{X(v):.1f}" y1="{ytop - 6}" x2="{X(v):.1f}" y2="{ytop + ph + 6}" stroke="{RULE}" stroke-width=".6"/>'
        b += f'<line x1="{X(v):.1f}" y1="{top2 - 8}" x2="{X(v):.1f}" y2="{ybot + 10}" stroke="{RULE}" stroke-width=".6"/>'
        b += text(X(v), ymid, f'{v:,}', 12.5, MUTED, 'middle')
        b += text(X(v), ybot + 22, f'{v:,}', 12.5, MUTED, 'middle')
    b += text(x0 - 8, ymid, 'turn', 12.5, MUTED, 'end')
    b += text(x0 - 8, ybot + 22, 'turn', 12.5, MUTED, 'end')
    for p in (0, 25, 50, 75, 100):
        b += f'<line x1="{x0}" y1="{Y(p):.1f}" x2="{x1}" y2="{Y(p):.1f}" stroke="{RULE}" stroke-width=".6"/>'
        b += text(x0 - 8, Y(p) + 5, f'{p}%', 12.5, MUTED, 'end')
    for k, w in enumerate(('still playing', 'of games', 'past turn 100')):
        b += text(x0 - 50, ytop + ph / 2 - 12 + 17 * k, w, round(18*S,1) if k == 0 else round(16*S,1), INK if k == 0 else MUTED, 'end')
    pts = ' '.join(f'{X(t):.1f},{Y(p):.1f}' for t, p in surv)
    b += f'<polyline points="{pts}" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-linejoin="round"/>'
    b += text(X(5000), ytop + 22, 'early', 14.8, MUTED, 'middle', style='font-style="italic"') + text(X(20000), ytop + 22, 'midgame', 14.8, MUTED, 'middle', style='font-style="italic"') + text(X(50000), ytop + 22, 'lategame', 14.8, MUTED, 'middle', style='font-style="italic"')
    half = next(t for t, p in surv if p <= 50)
    b += f'<circle cx="{X(half):.1f}" cy="{Y(50):.1f}" r="4.5" fill="{ACCENT}"/>' + text(X(half) + 10, Y(50) - 10, f'50% at turn {half:,}', 14.8, INK)
    for t in (10000, 30000):
        pv = dict(surv)[t]
        b += f'<circle cx="{X(t):.1f}" cy="{Y(pv):.1f}" r="4.5" fill="{ACCENT}"/>' + text(X(t) + 10, Y(pv) - 10, f'{pv:.0f}%' if pv >= 10 else f'{pv:.1f}%', 14.8, INK)
    b += text(8, top2 - 16, 'Events in a typical ascension', 14.8, INK)
    for i, r in enumerate(rows):
        y = top2 + i * rh + 8
        row = text(x0 - 12, y + 5, r['label'], 15.6, INK, 'end')
        row += pie(X(r['med']), y, 7, r['share'])
        if r.get('q1') is not None:
            row = f'<line x1="{X(r["q1"]):.1f}" y1="{y}" x2="{X(r["q3"]):.1f}" y2="{y}" stroke="{ACCENT}" stroke-width="3.5" opacity=".4" stroke-linecap="round"/>' + row
        hit = f'<rect x="0" y="{y - rh / 2:.1f}" width="{W}" height="{rh}" fill="#fff" fill-opacity="0"/>'
        b += f'<a class="ms" href="#{r["href"]}">{hit}{row}</a>' if r.get('href') else row
    ly = ybot + 50
    b += text(8, ly + 5, 'pie: share of ascenders who do it', 13.3)
    cx = 250
    for sh in (.25, .5, .75, 1.0):
        b += pie(cx, ly, 7, sh) + text(cx + 13, ly + 5, f'{round(sh * 100)}%', 13.3, MUTED)
        cx += 58
    b += f'<line x1="470" y1="{ly}" x2="495" y2="{ly}" stroke="{ACCENT}" stroke-width="3.5" opacity=".4" stroke-linecap="round"/>' + text(502, ly + 5, 'middle half', 13.3)
    out = svg(W, ly + 20, b, 'Survival and milestones')
    return out
