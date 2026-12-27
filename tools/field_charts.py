"""Small, printable summaries and an optional, shared interactive layer."""
from html import escape
import json
from pathlib import Path

DATA = json.loads(Path('data/field-charts.json').read_text())
CONFIG = {}


def summary(key, title, views, sort, caption, rows):
    CONFIG[key] = dict(views=views.split(), sort=sort)
    bars = []
    for name, width, value in rows:
        bars.append(f'<span class="row"><span>{escape(name)}</span>'
                    f'<span class="track"><i style="width:{width:.2f}%"></i></span>'
                    f'<b>{value}</b></span>')
    return (f'<details class="wn" id="wn-{key}"><summary>'
            f'<span class="title">{title}<small></small></span>'
            + ''.join(bars) + f'<span class="key">{caption}</span></summary>'
            '<div class="panel">Enable JavaScript to explore individual items.</div></details>')


def top(key, column):
    rows = sorted(DATA[key], key=lambda r: (-r[column], -r[2], -r[1], r[0]))[:3]
    return [(r[0], 100*r[column]/rows[0][column], r[column]) for r in rows]


def shares(key):
    return [(name, 100*n/d, f'{n/d:.0%}') for name, n, d in DATA[key]]


def piles():
    sizes = {r[0]: r[4] for r in DATA['dip']}
    items = ['blank paper', 'enchant armor', 'genocide']
    return [(s, 100*sizes[s]/max(sizes[t] for t in items), f'{sizes[s]:g}') for s in items]


FIGURES = {
    'water': summary('water', 'How many scrolls per dip?', 'dip bless labels', 'Median pile',
                     'Median pile for three scroll types', piles()),
    'ink': summary('ink', 'What do winners write?', 'marker', 'Events',
                   'Requests by name · Switch to games to see which scroll leads.', top('marker', 1)),
    'armor': summary('armor', 'Which armor gets enchanted?', 'armor weapon', 'Games',
                     'Winning games · Check which pieces were still worn at the end.', top('armor', 2)),
    'saber': summary('saber', 'What goes in the other hand?', 'pair weapon armor', 'Share',
                     'Dual-wielding winners · See the main weapons paired with a saber.', shares('offhand')),
    'spell': summary('spell', 'Which spells are ready to cast?', 'ready cast learn refresh list gone',
                     'Share of wins', 'At ascension · Remembered with at most 30% failure.',
                     [(r[0], 100*r[2]/383, f'{r[2]/383:.0%}')
                      for r in sorted(DATA['ready'], key=lambda r: -r[2])[:3]]),
    'potion': summary('potion', 'Drinking at full HP', 'health pack belt blessed bless mix water',
                      'Share', 'Share of drinks · Explore bottles kept, blessed or mixed.', shares('health')),
}


def assets():
    data = json.dumps(dict(data=DATA, config=CONFIG), separators=(',', ':')).replace('<', r'\u003c')
    script = Path('brief/interactive/field.js').read_text()
    return f'<script id="field-data" type="application/json">{data}</script>\n<script>{script}</script>'
