#!/usr/bin/env python3
"""Monk boots and helms: worn, carried, seen and left, from game records and traces (teleport #3956).

No terminals are needed: worn and carried armor come from the record's kit rows (truth names), sightings
from the trace's message lines (YBC_BELIEF_DEBUG_MESSAGES=1), so a piece inside a pile the hero never
listed is not counted as seen.

usage: monk_feet_head.py PANEL_DIR ...     (each with PANEL_DIR.jsonl beside it)
"""
import json, re, sys, collections
SLOTN = {'2': 'helm', '4': 'boots'}
WORDS = {'boots': re.compile(r'\b(boots|shoes)\b'), 'helm': re.compile(r'\b(helm|helmet|hat|cap|fedora|cornuthaum)\b')}
MSG = re.compile(r'^n (\d+) message (?:\(screen\) )?(.*)')
SEE = re.compile(r'You see here ([^.]+)\.')
PICK = re.compile(r'(?:^|  )([a-zA-Z]) - ([^.]+)\.')
FAR = re.compile(r'^n (\d+) truth left (\S+) (\S+)')
EV = re.compile(r'^(wear-skip|wear-failed|remove-detrimental-armor|armor-trip-[a-z-]+|drop-excess|armor-pickup-load-drop|recover-floor-armor|swap-armor|decline-armor-pickup) (\d+)(.*)')
def rows(text):
    out = []
    for it in text.split(';'):
        f = it.split('/')
        if len(f) >= 8: out.append(dict(slot=f[0], name=f[1], ac=int(f[2][2:]), spe=int(f[3][3:]), k=f[4] == 'k1', buc=f[5], bk=f[6] == 'n1', ero=int(f[7][1:])))
    return out
def at(series, T):
    cur = []
    for t, r in series:
        if t > T: break
        cur = r
    return cur
tot = collections.Counter(); kinds = collections.defaultdict(collections.Counter); why = collections.defaultdict(collections.Counter)
nosee = collections.defaultdict(collections.Counter); better = collections.Counter(); examples = collections.defaultdict(list); spare_kinds = collections.defaultdict(collections.Counter); seenleft = collections.defaultdict(collections.Counter)
for panel in sys.argv[1:]:
    for line in open(panel.rstrip('/') + '.jsonl'):
        g = json.loads(line)
        worn, spare = [], []
        for t, k, v in g['analysis']['kit']:
            if k == 'worn': worn.append((t, rows(v)))
            if k == 'spare': spare.append((t, rows(v)))
        msgs = []; evs = []; seen = set(); far = []
        for l in open('%s/%d.log' % (panel, g['seed']), errors='replace'):
            m = MSG.match(l)
            if m:
                key = (m.group(1), m.group(2))
                if key not in seen: seen.add(key); msgs.append((int(m.group(1)), m.group(2)))
                continue
            m = FAR.match(l)
            if m: far.append((int(m.group(1)), m.group(2), m.group(3).replace('-', ' '))); continue
            m = EV.match(l)
            if m: evs.append((int(m.group(2)), m.group(1), m.group(3).strip()))
        for T in (5000, 10000):
            if g['turns'] < T: continue
            tot[T] += 1
            w = at(worn, T); s = at(spare, T)
            for sn, slot in SLOTN.items():
                mine = [r for r in w if r['slot'] == sn]
                if mine:
                    kinds[(T, slot)][mine[0]['name']] += 1
                    if slot == 'helm' and mine[0]['name'] == 'orcish helm':
                        tw = max(t for t, rs in worn if t <= T)
                        if [1 for r in s if r['slot'] == sn and r['name'] == 'dwarvish iron helm']: b = 'carries a dwarvish iron helm'
                        elif [1 for t, txt in msgs if t <= T and re.search(r'You see here an? [^.]*(dwarvish iron helm|hard hat)', txt)]: b = 'stood on a dwarvish iron helm (hard hat)'
                        elif [1 for t, _, x in far if t <= T and re.search('dwarvish iron helm|hard hat', x)]: b = 'saw one on the map'
                        else: b = 'none seen'
                        better[(T, b, 'worn helm %+d %s' % (mine[0]['spe'], 'cursed' if mine[0]['buc'].lower() == 'c' else ''))] += 1
                    continue
                kinds[(T, slot)]['(none)'] += 1
                if T != 5000: continue
                sp = [r for r in s if r['slot'] == sn]
                wore = [(t, r) for t, rs in worn if t <= T for r in rs if r['slot'] == sn]
                saw = [(t, x) for t, txt in msgs if t <= T for x in SEE.findall(txt) if WORDS[slot].search(x)]
                picked = [(t, x) for t, txt in msgs if t <= T for _, x in PICK.findall(txt) if WORDS[slot].search(x)]
                if sp:
                    r = sp[0]
                    reason = ('carries one: kind not known to the hero' if not r['k'] else
                              'carries one: known cursed' if r['bk'] and r['buc'].lower() == 'c' else
                              'carries one: kind known, enchantment %+d' % r['spe'] if r['spe'] < 0 else 'carries one: kind known, not worn')
                    for r in sp: spare_kinds[slot][r['name'] + ('' if r['k'] else ' (kind unknown)')] += 1
                elif wore: reason = 'wore one earlier, has none now'
                elif picked: reason = 'picked one up earlier, has none now'
                elif saw: reason = 'stood on one alone on its square, never picked it up'
                elif [1 for t, _, x in far if t <= T and WORDS[slot].search(x)]: reason = 'saw one on the map (top of a square), never stood on it'
                else:
                    reason = 'none seen on the map, none picked up'
                    ht = g['heroTrajectory']; tr = [dict(zip(ht['fields'], x)) for x in ht['samples'] if x[0] <= T]
                    mines = any(h.get('dnum') == 2 for h in tr); deep = max([h.get('depth', 0) for h in tr] or [0])
                    dw = sum(txt.count('You kill the dwarf') + txt.count('You kill the hill orc') + txt.count('You kill the Mordor orc') + txt.count('You kill the Uruk-hai') for t, txt in msgs if t <= T)
                    nosee[slot][('in the Mines' if mines else 'never in the Mines', 'deepest %d' % deep if deep < 5 else 'deepest 5+', 'dwarves and orcs killed: %s' % (dw if dw < 3 else '3+'))] += 1
                why[slot][reason] += 1
                if len(examples[(slot, reason)]) < 12:
                    last = (wore[-1][0], wore[-1][1]['name']) if wore else (picked[-1] if picked else (saw[-1] if saw else None))
                    examples[(slot, reason)].append((g['seed'], [r['name'] for r in sp], last))
                if reason.startswith('stood on'):
                    for t, x in saw: seenleft[slot][re.sub(r'^(an?|the) ', '', x)] += 1
print('heroes alive', dict(tot))
for key in sorted(kinds): print(key, kinds[key].most_common())
for slot in why:
    print('\n%s: none worn at T5000, by what the record shows' % slot)
    for r, n in why[slot].most_common(): print('  %3d %s   e.g. %s' % (n, r, examples[(slot, r)][:12] if "none seen" not in r else ""))
    print('  spares carried:', spare_kinds[slot].most_common())
    print('  seen and left:', seenleft[slot].most_common())
    print('  none seen, where the hero had been:', sorted(nosee[slot].items(), key=lambda kv: -kv[1]))
print('\nwearing an orcish helm: a dwarvish iron helm in reach?')
for k, n in sorted(better.items(), key=lambda kv: (kv[0][0], -kv[1])): print('  %3d %s' % (n, k))
