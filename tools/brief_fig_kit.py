"""Figures for the kit chapters (14a speed and resistances, 16a escape and kill tools).
First-turn medians with the middle half for ascenders and near-ascenders, plus the share who have it at the end.
Reads data/kitmile-summary.json (tools/kitmile_analyze.py); writes brief/figures/kit-properties.svg and kit-tools.svg."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import text, svg, INK, ACCENT, MUTED, RULE
GREY = '#8a8478'
D = json.load(open('data/kitmile-summary.json'))['detail']

def row(key, label, near=True, share=True):
    d = D[key]; a = d['ascended']
    if key == 'bribe':
        q = a['dumplog_first_bribe']; n = d['near']['dumplog_first_bribe']
        out = dict(a=(q['q1'], q['med'], q['q3']), n=(n['q1'], n['med'], n['q3']))
    else:
        q = a['km']['cond']; n = d['near']['km']
        out = dict(a=(q['q1'], q['med'], q['q3']), n=(n['cond']['q1'], n['cond']['med'], n['cond']['q3']) if near and n['n_events'] >= 10 else None)
    out['label'] = label
    out['sh'] = (a['end_state']['share'], d['near']['end_state']['share']) if share else None
    return out

PROPS = [row('speed', 'Speed (very fast)'), row('reflect', 'Reflection'), row('freeact', 'Free action'), row('mr', 'Magic resistance')]
TOOLS = [row('wtele', 'Wand of teleportation'), row('poly', 'Polymorph yourself'), row('conflict', 'Ring of conflict'),
         row('charge', 'Read charging', share=False), row('wdeath', 'Wand of death'), row('bribe', 'Bribe a demon prince'),
         row('lifesave', 'Life saving')]
for rows in (PROPS, TOOLS): rows.sort(key=lambda r: r['a'][1])

W = 750; X0 = 200; X1 = 560; MAXT = 60000; RH = 34; TOP = 62
sx = lambda t: X0 + (X1 - X0) * t / MAXT

def fig(rows, name, label):
    h = TOP + RH * len(rows) + 34
    b = f'<circle cx="{X0 + 6}" cy="16" r="5" fill="{ACCENT}"/><line x1="{X0 - 6}" x2="{X0 + 18}" y1="16" y2="16" stroke="{ACCENT}" stroke-width="3" opacity=".45"/>'
    b += text(X0 + 26, 21, 'ascenders', 14)
    b += f'<line x1="{X0 + 120}" x2="{X0 + 144}" y1="16" y2="16" stroke="{GREY}" stroke-width="2" opacity=".6"/><circle cx="{X0 + 132}" cy="16" r="4.6" fill="#fff" stroke="{GREY}" stroke-width="2"/>'
    b += text(X0 + 152, 21, 'near-ascenders', 14)
    b += text(660, 24, 'have it at the end', 13, MUTED, 'middle')
    b += text(620, 44, 'asc.', 13, ACCENT, 'middle', 700) + text(700, 44, 'near', 13, GREY, 'middle', 700)
    for t in range(0, MAXT + 1, 10000):
        x = sx(t)
        b += f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{TOP - 6}" y2="{TOP + RH * len(rows) - 6}" stroke="{RULE}" stroke-width=".7"/>'
        b += text(x, TOP + RH * len(rows) + 12, f'{t // 1000},000' if t else '0', 12.5, MUTED, 'middle')
    b += text((X0 + X1) / 2, TOP + RH * len(rows) + 30, 'turn', 13, MUTED, 'middle')
    for i, r in enumerate(rows):
        y = TOP + i * RH + 12
        b += text(X0 - 14, y + 5, r['label'], 15, INK, 'end')
        q1, m, q3 = r['a']
        b += f'<line x1="{sx(q1):.1f}" x2="{sx(q3):.1f}" y1="{y - 4}" y2="{y - 4}" stroke="{ACCENT}" stroke-width="3.5" opacity=".45" stroke-linecap="round"/>'
        b += f'<circle cx="{sx(m):.1f}" cy="{y - 4}" r="5.2" fill="{ACCENT}"/>'
        if r['n']:
            q1, m, q3 = r['n']
            b += f'<line x1="{sx(q1):.1f}" x2="{sx(q3):.1f}" y1="{y + 8}" y2="{y + 8}" stroke="{GREY}" stroke-width="2.5" opacity=".6" stroke-linecap="round"/>'
            b += f'<circle cx="{sx(m):.1f}" cy="{y + 8}" r="4.6" fill="#fff" stroke="{GREY}" stroke-width="2"/>'
        if r['sh']:
            b += text(620, y + 5, f"{round(100 * r['sh'][0])}%", 15, ACCENT, 'middle', 700) + text(700, y + 5, f"{round(100 * r['sh'][1])}%", 15, GREY, 'middle')
    open(f'brief/figures/{name}.svg', 'w').write(svg(W, h, b, label))
    for r in rows: print(name, r['label'], r['a'], r['n'], r['sh'])

fig(PROPS, 'kit-properties', 'Speed, reflection, free action and magic resistance: when ascenders and near-ascenders first have them, and how many have them at the end')
fig(TOOLS, 'kit-tools', 'Escape and kill tools: when ascenders and near-ascenders first have them, and how many have them by the end')
