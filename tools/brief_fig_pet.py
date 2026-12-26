"""Pet chapter figure: share of ascenders accompanied by a pet when going down, by Dlvl.
Reads data/pet-accompany-raw.json (tools/pet_accompany.py, run on quadro), writes data/pet-accompany.json,
data/pet-accompany.md and brief/figures/pet-accompany.svg."""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import text, title, svg, INK, ACCENT, MUTED, RULE
MIN_N = 15
raw = json.load(open('data/pet-accompany-raw.json'))
rows = []
by = sorted(raw['by_dlvl']['all'].items(), key=lambda kv: int(kv[0]))
def row(label, d, c):
    n = c['n']; o = c.get('orig', 0); w = c.get('new', 0)
    return {'dlvl': d, 'label': label, 'n': n, 'original': o, 'new': w, 'none': c.get('none', 0),
            'adjacent_before': c.get('adj', 0),
            'pct_original': round(100 * o / n, 1), 'pct_new': round(100 * w / n, 1),
            'pct_any': round(100 * (o + w) / n, 1)}
deep = collections.Counter()
for d, c in by:
    if c['n'] >= MIN_N:
        rows.append(row('20+' if int(d) == 20 else d, int(d), c))
out = {'definition': 'every descent from each Dlvl by an ascender game (pet highlighted); accompanied = flagged pet adjacent at departure and within 4 squares on arrival (pet_trip_h test)',
       'games_total': raw['games_total'], 'games_highlight': raw['games_highlight'], 'games_highlight_fromstart': raw['games_highlight_fromstart'],
       'min_n': MIN_N, 'rows': rows, 'dropped_n_below_min': {d: c['n'] for d, c in raw['by_dlvl']['all'].items() if c['n'] < MIN_N and int(d) < 20},
       'fromstart_only': {d: c for d, c in raw['by_dlvl']['start'].items() if int(d) <= 14}}
json.dump(out, open('data/pet-accompany.json', 'w'), indent=1)
md = ['# Pet accompaniment by Dlvl (ascenders)', '',
      f"Ascender and near-ascender games in rawN (PET_GROUPS=ascended,near) (tty and curses layouts): {raw['games_total']}; pet drawn highlighted in {raw['games_highlight']} of them; in the others a pet is a following monster in a game with a pet-only message of its species, or just after a magic whistle (PET_COMBINED=1). "
      'Unit: one count per game and level: 1 if any descent from that Dlvl to a deeper level had a pet along, first or later (PET_ANY=1, PET_POOL=20, EVERY=1 in tools/pet_accompany.py; Dlvl 20 and deeper count as one level); original pet counts over new pet. Accompanied: a highlighted adjacent monster at departure and a highlighted monster within 4 squares on arrival (the pet_trip_h test, tools/events_fix.py). '
      'Original pet: letter lineage of the starting pet (Cav/Ran/Sam d, Wiz f, Kni u in 5.0 role.c; others the first highlighted d/f seen by Dlvl 4) while no death message (sad feeling, Your X is killed, shrieks of anguish) has been seen and the pet was with the hero or left on the level the hero is leaving. Any other accompanying pet is new. '
      f'Levels 20 and deeper are one row, 20+.', '',
      '| Dlvl | n | original | new | no pet | pet adjacent before | % original | % new |', '|---|---|---|---|---|---|---|---|']
for r in rows:
    md.append(f"| {r['label']} | {r['n']} | {r['original']} | {r['new']} | {r['none']} | {r['adjacent_before']} | {r['pct_original']} | {r['pct_new']} |")
md += ['', 'Games not recorded from the start assume the first starting-lineage pet seen is the original; the from-start-only counts are in the json.']
open('data/pet-accompany.md', 'w').write('\n'.join(md) + '\n')

W = 700; x0 = 52; x1 = 680; top = 92; H = 190
NEWC = '#c4a882'
nb = len(rows); bw = (x1 - x0) / nb
b = title(W, 'Your pet leaves you quickly', 'Share of games that took a pet down at least once, by level')
b += f'<rect x="{x0}" y="46" width="11" height="11" fill="{ACCENT}" rx="2"/>' + text(x0 + 16, 56, 'your original pet', 12.5)
b += f'<rect x="{x0 + 140}" y="46" width="11" height="11" fill="{NEWC}" rx="2"/>' + text(x0 + 156, 56, 'a new pet', 12.5)
for v in (0, 25, 50, 75, 100):
    y = top + H - H * v / 100
    b += f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{RULE}" stroke-width="1"/>' + text(x0 - 6, y + 4, f'{v}%', 11, MUTED, 'end')
for i, r in enumerate(rows):
    x = x0 + i * bw + 2; w = bw - 4; y = top + H
    for key, col in (('pct_original', ACCENT), ('pct_new', NEWC)):
        h = H * r[key] / 100
        if h > 0:
            y -= h
            b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{col}"/>'
    if r['dlvl'] in (1, 5, 10, 15) or r['label'] == '20+':
        b += text(x + w / 2, top + H + 15, r['label'], 11, MUTED, 'middle')
b += text((x0 + x1) / 2, top + H + 33, 'Dlvl the hero goes down from', 12, MUTED, 'middle')
b += text(x0, top + H + 52, 'Ascender and near-ascender games; one count per game and level; 20+ pools every deeper level.', 11.5, MUTED, style='font-style="italic"')
open('brief/figures/pet-accompany.svg', 'w').write(svg(W, top + H + 62, b, 'Share of descents accompanied by their original pet or a new pet when going down, by Dlvl'))
for r in rows: print(r['dlvl'], r['n'], r['pct_original'], r['pct_new'])
