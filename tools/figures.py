"""Write the data figures to figures/*.svg from data/analysis.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import hbars, dots, hist, svg, text, title, ACCENT, INK, MUTED, RULE

D = json.load(open('data/analysis.json')); os.makedirs('figures', exist_ok=True)
def put(name, s): open(f'figures/{name}.svg', 'w').write(s)
n = D['committed']

# how far do games get
rows = [(f['label'], f['pct']) for f in D['funnel']]
put('funnel', hbars(rows, 'How far games get', f'share of {n:,} games that lasted 1,000+ turns', max_v=80, label_w=200,
    note='Achievements recorded by the game. Bigroom exists in only some dungeons.'))

# games played, by role
put('roles-games', hbars([(k, v['committed']) for k, v in sorted(D['roles'].items(), key=lambda x: -x[1]['committed'])],
    'Games played', f'by role; {n:,} games that lasted 1,000+ turns', max_v=5000, label_w=120, unit='', fmt='{:,.0f}', bar_h=16, gap=5))

# adjusted rates: a typical player of the pool, with the raw rate as a hollow circle
A = json.load(open('data/adjusted.json'))
CODE = {v['code']: k for k, v in D['roles'].items()}
def adjusted(key, raw_of, title_, sub, hi, note):
    rr = A[key]['roles']
    rows = []
    for code, v in rr.items():
        name = CODE[code]; R_ = D['roles'][name]
        rows.append((name, v['rate'], v['lo'], v['hi'], R_['committed'], raw_of(R_)))
    rows.sort(key=lambda r: -r[1])
    return dots(rows, title_, sub, hi=hi, note=note)
put('roles-medusa', adjusted('med', lambda r: r['medusa_pct'], 'Chance of killing Medusa, by role',
    'a typical player of the pool; line is a 95% interval, hollow circle is the raw rate', 10,
    'Adjusted for who plays each role and for practice.'))
put('roles-ascend', adjusted('asc', lambda r: 100 * r['ascended'] / r['committed'], 'Chance of ascending, by role',
    'a typical player of the pool; line is a 95% interval, hollow circle is the raw rate', 5.6,
    'Adjusted for who plays each role and for practice.'))

# where games end
ml = dict((int(a), b) for a, b in D['maxlvl_hist']); tot = sum(ml.values())
reach = lambda d: 100 * sum(v for k, v in ml.items() if k >= d) / tot
put('depth-reached', hbars([(f'Dlvl {d}+', reach(d)) for d in (2, 4, 6, 8, 10, 12, 15, 20, 25, 30, 40)],
    'How deep games go', 'share of games that reach at least this depth, counting any branch', max_v=100, label_w=100))

# what kills
for b_, v in D['killers'].items():
    pass
bands = ['D1-4', 'D5-8', 'D9-12', 'D13-24']
for b_ in bands:
    v = D['killers'][b_]; put(f'killers-{b_}', hbars([(k, 100 * c / v['deaths']) for k, c in v['top'][:8]],
        f'What kills you on {b_.replace("D", "Dlvl ")}', f'share of the {v["deaths"]:,} deaths on those levels', max_v=15, label_w=130, unit='%', bar_h=16, gap=5))

# ascensions
t = D['ascensions']['turns']
bins = [(f'{lo // 1000}k', sum(lo <= x < lo + 10000 for x in t)) for lo in range(10000, 160000, 10000)]
bins[-1] = (bins[-1][0], bins[-1][1] + sum(x >= 160000 for x in t))
put('ascension-turns', hist(bins, 'How long an ascension takes', f'game turns in {len(t)} ascensions', xlabel='turns (thousands)', ylabel='games',
    mark=[(int(sorted(t)[len(t) // 2] // 10000) - 1, f'median {sorted(t)[len(t) // 2]:,}')]))
w = D['ascensions']['wishes']; wb = [(str(i), w.get(str(i), 0)) for i in range(0, 14)]
put('ascension-wishes', hist(wb, 'Wishes made by ascenders', f'{len(t)} ascensions', xlabel='wishes in the game', ylabel='games',
    note=f'{D["ascensions"]["wishless"]} ascenders never made a wish.'))
print('ok')

# chapter-specific figures: tools/fig_*.py, each run as a script from the repo root
import glob, runpy
for p in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'fig_*.py'))):
    runpy.run_path(p)


# a typical successful game against the unsuccessful ones, and how pace relates to winning
TL = json.load(open('data/timeline.json'))
W_, L_, top = 800, 150, 120
rh = 38; X0, XW, XM = L_, 330, 70000
GREY = '#8a8478'
sx = lambda t: X0 + XW * t / XM
h = top + len(TL['rows']) * rh + 40
b = title(W_, 'A successful game and an unsuccessful one, milestone by milestone',
          f"Bars: the middle half of games; dot: median. Brown: {TL['n_asc']} ascensions. Grey: {TL['n_other']} deep games that did not ascend")
for g in range(0, XM + 1, 10000):
    b += f'<line x1="{sx(g):.1f}" y1="{top - 12}" x2="{sx(g):.1f}" y2="{top + len(TL["rows"]) * rh - 10}" stroke="{RULE}" stroke-width=".6"/>'
    b += text(sx(g), top - 16, f'{g // 1000}k', 11.5, MUTED, 'middle')
cx0 = 548
for j, lab in enumerate(['Faster', 'Typical', 'Slower']):
    b += text(cx0 + j * 78 + 34, top - 32, lab, 12.5, INK, 'middle', 700)
b += text(cx0 + 117, top - 56, 'Share of games that ascended', 12, MUTED, 'middle', style='font-style="italic"')
b += text(cx0 + 117, top - 14, 'by pace at this milestone', 11.5, MUTED, 'middle')
for i, r in enumerate(TL['rows']):
    y = top + i * rh + 8
    b += text(L_ - 10, y + 8, r['label'], 14, anchor='end')
    for yy, col, q in ((y, ACCENT, r), (y + 14, GREY, r['other'])):
        if not q: continue
        if 'p10' in q:
            b += f'<line x1="{sx(q["p10"]):.1f}" y1="{yy}" x2="{sx(q["p90"]):.1f}" y2="{yy}" stroke="{col}" stroke-width="1.4" opacity=".55"/>'
        b += f'<rect x="{sx(q["p25"]):.1f}" y="{yy - 5}" width="{sx(q["p75"]) - sx(q["p25"]):.1f}" height="10" fill="{col}" opacity=".4"/>'
        b += f'<circle cx="{sx(q["med"]):.1f}" cy="{yy}" r="4" fill="{col}"/>'
    if r['key'] != 'end':
        for j, k in enumerate(['fast', 'typical', 'slow']):
            c = r['bins'][k]; tot = c['asc'] + c['other']; pc = 100 * c['asc'] / tot
            a = max(0, min(1, (pc - 25) / 45))
            b += f'<rect x="{cx0 + j * 78}" y="{y - 6}" width="70" height="24" rx="3" fill="{ACCENT}" opacity="{0.10 + 0.55 * a:.2f}"/>'
            b += text(cx0 + j * 78 + 35, y + 11, f'{pc:.0f}%', 13, INK, 'middle', 600)
b += text(L_, h - 10, "Faster and slower are against the ascenders' quartiles. Games that died before a milestone are not in its grey bar.", 11.5, MUTED, style='font-style="italic"')
put('ascension-timeline', svg(W_, h, b, 'A successful game and an unsuccessful one'))
