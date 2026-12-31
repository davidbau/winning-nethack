#!/usr/bin/env python3
"""Armor that ends up enchanted: share of games wearing each armor type in which the type reached +2 or better.

Data: data/armor-worn-lines.txt (the "(being worn)" inventory lines of every NAO dumplog, from `grep -H "(being worn)"`,
dumplogs of 5.0 ascensions and near-ascensions fetched by dumpgrab.py) and data/armor-ledger.json (worn pieces seen on screen
in the recordings, 663 games).
Per game and armor type: worn = the type is worn in the end-of-game inventory or appears in the ledger as a kept piece;
enchanted = a piece of that type is +2 or better in the end inventory or at last sight in the ledger, or the ledger saw a piece
rise within one wearing.  Types with 15+ games and 25%+ enchanted are drawn.  Unidentified shuffled appearances are dropped;
fixed unidentified names are merged into their types (see MERGE).
Outputs brief/figures/armor-enchanted.svg and data/armor-enchanted.json.
"""
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from armor_lib import slot_of, base, enchant
from brief_svgkit import dumbbell, wilson
ROOT = os.path.dirname(HERE)

MERGE = {'leather hat': 'elven leather helm', 'hard shoes': 'iron shoes', 'walking shoes': 'low boots', 'jackboots': 'high boots',
         'iron skull cap': 'orcish helm', 'hard hat': 'dwarvish iron helm', 'helm called telepathy': 'helm of telepathy',
         'boots called jumping': 'jumping boots', 'gloves called leather': 'leather gloves'}
# appearances that are shuffled among magic items each game: the real type cannot be told
DROP = {'hiking boots', 'snow boots', 'old gloves', 'padded gloves', 'fencing gloves', 'riding gloves', 'combat boots',
        'mud boots', 'buckled boots', 'riding boots', 'plumed helmet', 'etched helmet', 'crested helmet', 'visored helmet'}
SLOTS = ('body', 'cloak', 'shirt', 'helm', 'gloves', 'boots', 'shield')

def norm(n):
    n = re.sub(r'^(tempered|erodeproof|fixed)\s+', '', n)
    n = re.sub(r'^[+-]\d+\s+', '', n)
    if n.startswith('T-shirt'): return 'T-shirt'
    if n.startswith('Hawaiian shirt'): return 'Hawaiian shirt'
    if 'dragon scale' in n:
        if 'silver' in n: return 'silver dragon scale mail'
        if 'gray' in n or 'grey' in n: return 'gray dragon scale mail'
        return 'other dragon scale mail'
    return MERGE.get(n, n)

WIDGET = '''<style>
.wn.ae .row{grid-template-columns:minmax(0,38%) 1fr minmax(4.2em,auto)}
.wn.ae .track{background:#ebe5d9}
.wn.ae .track u{position:absolute;top:2px;height:3px;background:var(--ink);opacity:.55}
.wn.ae .track u:before,.wn.ae .track u:after{content:"";position:absolute;top:-2px;height:7px;width:1px;background:var(--ink)}
.wn.ae .track u:before{left:0}.wn.ae .track u:after{right:0}
.wn.ae .chips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px}
.wn.ae .chips button.on{background:var(--ink);color:#fffff8;border-color:var(--ink)}
.wn.ae .row small{display:block;font:11.5px system-ui;color:var(--muted)}
.wn.ae .more-note{margin-top:6px}
</style>
<details class="wn ae" id="wn-armor-enchanted"><summary><span class="title">Share of games enchanted, by armor<small></small></span>
@@TOP@@<span class="key">Share of games wearing the piece in which it ended at +2 or better. Open to see the rest, with 95% intervals.</span></summary>
<div class="panel"><div class="chips" role="group" aria-label="Armor slot"></div>@@REST@@</div></details>
<script>
document.addEventListener("DOMContentLoaded",function(){
var r=document.getElementById("wn-armor-enchanted");r.classList.add("live");
var box=r.querySelector(".chips"),rows=[].slice.call(r.querySelectorAll(".row")),cur="all";
var slots=["all"].concat(Array.from(new Set(rows.map(function(x){return x.dataset.slot}))));
var order=["all","body","cloak","shirt","helm","gloves","boots","shield"].filter(function(x){return slots.indexOf(x)>=0});
function show(){rows.forEach(function(x){x.hidden=!(cur=="all"||x.dataset.slot==cur)});
[].forEach.call(box.children,function(b){b.classList.toggle("on",b.dataset.s==cur)})}
order.forEach(function(s){var b=document.createElement("button");b.type="button";b.dataset.s=s;
b.textContent=s=="all"?"All slots":s[0].toUpperCase()+s.slice(1);b.onclick=function(){cur=s;show()};box.appendChild(b)});
show()});
</script>'''


def widget(keep, cap):
    from brief_svgkit import wilson
    def row(r, detail):
        p, lo, hi = wilson(r[3], r[2])
        small = ''
        return (f'<span class="row" data-slot="{r[1]}"><span>{cap(r[0])}{small}</span>'
                f'<span class="track"><i style="width:{p:.1f}%"></i><u style="left:{lo:.1f}%;width:{hi - lo:.1f}%"></u></span>'
                f'<b>{p:.0f}%</b></span>')
    cut = [r[0] for r in keep].index('speed boots') + 1
    return (WIDGET.replace('@@TOP@@', ''.join(row(r, False) for r in keep[:cut]))
            .replace('@@REST@@', ''.join(row(r, True) for r in keep[cut:])))


def main():
    L = json.load(open(os.path.join(ROOT, 'data/armor-ledger.json')))
    ledger = {(g['name'], g['start']): g for g in L}
    dl = collections.defaultdict(dict)                 # (name, start) -> type -> (slot, best enchant)
    for ln in open(os.path.join(ROOT, 'data/armor-worn-lines.txt'), errors='replace'):
        f, t = ln.rstrip('\n').split(':', 1)
        m = re.match(r'(.+)\.(\d+)\.txt$', f)
        t = re.sub(r'^\s*\w - ', '', t.strip())
        t = re.sub(r'\btempered\s+', '', t)
        nm = base(t); n = norm(nm)
        sl = slot_of(n) or slot_of(nm)
        if sl not in SLOTS or nm in DROP: continue
        e = enchant(t)
        d = dl[(m[1], m[2])]
        d[n] = (sl, max(d.get(n, (sl, -9))[1], e if e is not None else 0))
    games = set(dl) | set(ledger)
    worn, ench, slot = collections.Counter(), collections.Counter(), {}
    for key in games:
        mx, rise = {}, set()
        g = ledger.get(key)
        if g:
            for s, ps in g['kept'].items():
                for p in ps:
                    n = p['name']
                    if n in DROP or n == 'mithril-coat': continue    # the ledger does not tell elven from dwarvish mithril
                    n = norm(n); slot[n] = s
                    v = [x for x in (p.get('ench0'), p.get('ench1')) if x is not None]
                    mx[n] = max([mx.get(n, -99)] + v)
                    if p.get('ench0') is not None and p.get('ench1') is not None and p['ench1'] > p['ench0']: rise.add(n)
        for n, (sl, e) in dl.get(key, {}).items():
            slot[n] = sl; mx[n] = max(mx.get(n, -99), e)
        for n, m in mx.items():
            worn[n] += 1
            if m >= 2 or n in rise: ench[n] += 1
    rows = [(n, slot[n], worn[n], ench[n]) for n in worn if worn[n] >= 15]
    rows.sort(key=lambda r: (-r[3] / r[2], -r[2], r[0]))
    keep = [r for r in rows if r[3] / r[2] >= .25]
    out = dict(games=len(games), with_dumplog=len(dl), with_ledger=len(ledger),
               types=[dict(type=r[0], slot=r[1], games=r[2], enchanted=r[3], pct=round(100 * r[3] / r[2], 1)) for r in rows])
    json.dump(out, open(os.path.join(ROOT, 'data/armor-enchanted.json'), 'w'), indent=1)
    def cell(r):
        p, lo, hi = wilson(r[3], r[2])
        return (p, lo, hi, r[2])
    cap = lambda s: s[0].upper() + s[1:]
    svg = dumbbell([(cap(r[0]), cell(r), None) for r in keep], 'Armor that ends up enchanted',
                   'Share of games wearing the armor in which it reached +2 or better. Bars show 95% intervals.',
                   hi=100, step=25, single='strong players', show_n=False,
                   note='Strong players: ascenders and near-ascenders. Armor worn in at least 15 games and enchanted in at least a quarter of them.')
    open(os.path.join(ROOT, 'brief/figures/armor-enchanted.svg'), 'w').write(svg)
    open(os.path.join(ROOT, 'brief/interactive/armor-enchanted.html'), 'w').write(widget(keep, cap))
    print(len(games), 'games;', len(rows), 'types;', len(keep), 'drawn')
    for r in keep: print('  %-28s %3d games %3d  %3.0f%%' % (r[0], r[2], r[3], 100 * r[3] / r[2]))

main()
