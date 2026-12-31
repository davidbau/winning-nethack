"""Small, printable summaries and an optional, shared interactive layer."""
from html import escape
import json
from pathlib import Path

def load_data():
    """All views, in the order data/field/manifest.json gives, from the per-chart files in data/field/.

    tools/field_update.py refreshes those files; tools/field_reduce.py shows which views can be rebuilt
    from committed intermediates."""
    folder = Path('data/field')
    held = {}
    for chart in sorted(folder.glob('*.json')):
        if chart.name != 'manifest.json':
            held.update(json.loads(chart.read_text()))
    return {view: held[view] for view in json.loads((folder / 'manifest.json').read_text())['order']}


def check_data(data=None):
    """Invariants of the chart data, independent of the page."""
    data = data or DATA
    for view, rows in data.items():
        assert rows, view
    assert sum(n for _, n, _ in data['pair']) == data['offhand'][0][1] == 107
    assert sum(n for _, n, _ in data['offhand']) == 147
    for label, n, total in data['health'] + data['pair'] + data['offhand']:
        assert 0 <= n <= total and total > 0, label
    for row in data['dip'] + data['labels']:
        assert 1 <= row[5] <= row[4] <= row[6] <= row[8] and (row[7] is None or row[7] <= row[1])
    for row in data['armor']:
        if row[9] is not None:
            assert row[10] <= row[9] <= row[2]
    assert max(data['marker'], key=lambda r: r[1])[0] == 'enchant armor'
    assert max(data['marker'], key=lambda r: r[2])[0] == 'charging'


DATA = load_data()
CONFIG = {}


def summary(key, title, views, sort, caption, rows):
    CONFIG[key] = dict(views=views.split(), sort=sort)
    bars = []
    for name, width, value in rows:
        bars.append(f'<span class="row"><span>{escape(name)}</span>'
                    f'<span class="track"><i style="width:{width:.2f}%"></i></span>'
                    f'<b>{value}</b></span>')
    if key == 'water':       # shown open: no collapsed headline
        return (f'<div class="wn solo" id="wn-{key}"><div class="title">{title}</div>'
                '<div class="print-only">' + ''.join(bars) +
                '<span class="key">Median scrolls blessed with one bottle of holy water.</span></div>'
                '<div class="panel">Enable JavaScript to explore individual items.</div></div>')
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
    'water': summary('water', 'How many scrolls or potions per dip?', 'dip labels', 'Pile size',
                     'Pile size for three scroll types', piles()),
    'ink': summary('ink', 'Which scrolls do winners try to write?', 'marker', 'Events',
                   'Requests · Some fail or are cancelled.', top('marker', 1)),
    'saber': summary('saber', 'What goes in the other hand?', 'pair weapon armor', 'Share',
                     'Off-hand weapons of 147 winners fighting with two weapons.', shares('offhand')),
    'spell': summary('spell', 'Which spells are ready to cast?', 'ready cast learn refresh list gone',
                     'Share of wins', 'At ascension · Remembered with at most 30% failure.',
                     [(r[0], 100*r[2]/383, f'{r[2]/383:.0%}')
                      for r in sorted(DATA['ready'], key=lambda r: -r[2])[:3]]),
    'potion': summary('potion', 'Drinking at full HP', 'health pack belt blessed bless mix water',
                      'Share', 'Share of recorded drinks taken at full HP.', shares('health')),
}


def assets():
    data = json.dumps(dict(data=DATA, config=CONFIG), separators=(',', ':')).replace('<', r'\u003c')
    script = Path('brief/interactive/field.js').read_text()
    return f'<script id="field-data" type="application/json">{data}</script>\n<script>{script}</script>'
