#!/usr/bin/env python3
"""Worn boots, gloves and other armor by whether a pet or an altar tested it first, and how often it was cursed
(teleport #4179).  Same piece matching as armorbuy_buc.py's buc_by_test, restricted to games recorded from the
start (ledger first_T <= FIRST_T_MAX) and pieces first seen worn before turn TMAX, so a test before the
recording began cannot hide.  A "stuck" message ("You can't.  ... cursed") is put on the slot of the cursed piece
worn at that turn, when there is one.

Test routes, checked in this order before the piece was worn:
- altar: an altar flash or "no flash" message naming the piece's stem, from 800 turns before its pickup;
- pet carry: a pet picked up an item of the same stem within 500 turns before the pickup;
- pet step: a pet's glyph (drawn highlighted, so hilite_pet games only) stood on the square where the hero later
  picked the piece up, within 500 turns before the pickup, with no "moves only reluctantly" that turn or the next.
  This needs the combat scans (SCANDIR, tools/combat_scan.py output named NAME-START*.jsonl); stepping onto a
  cursed item's square is what draws the reluctance message, so a step without one shows the item not cursed.
  The piece may not yet have been on that square at the time of the step, so this counts an upper bound.
  Only games with hilite_pet on (the event extract's hl) count pet steps; elsewhere a pet is not told apart.
usage: armorbuy_buc_slot.py EVDIR SLOTS.json OUT.json [TMAX=10000] [FIRST_T_MAX=10] [SCANDIR]"""
import sys, os, json, glob, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armorbuy_lib as L
EVDIR, SLOTS, OUT = sys.argv[1:4]
TMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 10000
FIRST = int(sys.argv[5]) if len(sys.argv) > 5 else 10
SCANDIR = sys.argv[6] if len(sys.argv) > 6 else None


def pet_squares(name, start):
    """(d, x, y) -> sorted turns a highlighted pet glyph stood there, from the game's combat scan pieces."""
    out = collections.defaultdict(list)
    for f in glob.glob(os.path.join(SCANDIR, '%s-%s*.jsonl' % (name, start))):
        for line in open(f):
            r = json.loads(line)
            if r['k'] != 'P' or r.get('h') is None: continue
            for m in r['mon']:
                if 'u' in m[2] or 'r' in m[2]:
                    out[(r['d'], r['h'][0] + m[3], r['h'][1] + m[4])].append(r['t'])
    return out
NOVERBOSE = {'Jamiro', 'rsa', 'recuerdo', 'Hamfist'}


def buc_of(raw):
    r = raw.lower()
    if re.search(r'\buncursed\b', r): return 'uncursed'
    if re.search(r'\bcursed\b', r): return 'cursed'
    if re.search(r'\bblessed\b', r): return 'blessed'
    return 'unknown'


MUNDANE_BOOTS = re.compile(r'low boots|walking shoes|high boots|jackboots|iron shoes|hard shoes')


def group_of(slot, raw=''):
    """boots split by look: mundane (low, high, iron: the wear rule allows these) or a randomized look."""
    if slot == 'boots': return 'boots mundane' if MUNDANE_BOOTS.search(raw.lower()) else 'boots magic look'
    return slot if slot == 'gloves' else 'other'


ev = {}
for f in glob.glob(EVDIR + '/*.json'):
    d = json.load(open(f)); ev[(d['name'], d['start'])] = d
T = collections.defaultdict(collections.Counter)
games = collections.Counter()
for G in json.load(open(SLOTS)):
    g = (G['name'], str(G['start']))
    if not G.get('slots') or g not in ev or g[0] in NOVERBOSE or (G.get('first_T') or 99) > FIRST: continue
    E = ev[g]['events']; k = ev[g]['kind']
    games[k] += 1
    picks = [e for e in E if e['ev'] == 'pick' and not e.get('worn')]
    cursed_spans = []
    pets_at = pet_squares(*g) if SCANDIR else {}
    reluct = {e['t'] for e in E if e['ev'] == 'reluct'}
    if SCANDIR: games[k + ' with hilite_pet' if ev[g].get('hl') else k + ' without hilite_pet'] += 1
    for slot, sts in G['slots'].items():
        for s in sts:
            if s['left_cens'] or s['t_first'] >= TMAX: continue
            tf = s['t_first']; key = (k, group_of(slot, s['raw']))
            b = buc_of(s['raw'])
            if b == 'cursed': cursed_spans.append((s.get('t_on') or tf, tf + (s.get('tenure') or 0), group_of(slot, s['raw'])))
            pk = [e for e in picks if e['letter'] == s['L'] and L.slot_of(e['item']) == slot and tf - 6000 <= e['t'] <= tf + 3]
            if not pk:
                T[key + ('starting or not recorded',)]['n'] += 1; T[key + ('starting or not recorded',)][b] += 1; continue
            p = pk[-1]; st = L.stem(p['item']); tp = p['t']
            alt = any(e['ev'] in ('flash', 'altarok') and L.stem(e['item']) == st and tp - 800 <= e['t'] <= tf for e in E)
            pet = any(e['ev'] == 'petpick' and L.stem(e['item']) == st and tp - 500 <= e['t'] <= tp + 3 for e in E)
            step = SCANDIR and ev[g].get('hl') and p.get('hero') and any(tp - 500 <= t <= tp and t not in reluct and t + 1 not in reluct
                                                     for t in pets_at.get((p['d'], p['hero'][0], p['hero'][1]), ()))
            label = ('altar' if alt else 'pet carry' if pet else 'pet step' if step
                     else 'shop try-on' if p.get('unpaid') else 'untested')
            T[key + (label,)]['n'] += 1; T[key + (label,)][b] += 1
            if SCANDIR: T[key + (label,)]['in_hilite_pet_games'] += bool(ev[g].get('hl'))
    for e in E:
        if e['ev'] != 'stuck' or e['t'] >= TMAX: continue
        on = [c for a, z, c in cursed_spans if a - 3 <= e['t'] <= z + 3]
        T[(k, on[0] if len(set(on)) == 1 else 'unattributed', 'stuck')]['n'] += 1
res = {'games': dict(games), 'tmax': TMAX, 'first_t_max': FIRST}
for kk, v in sorted(T.items()):
    o = dict(v)
    known = v['cursed'] + v['uncursed'] + v['blessed']
    if known: o['cursed_of_known'] = round(v['cursed'] / known, 3)
    res[' | '.join(kk)] = o
json.dump(res, open(OUT, 'w'), indent=1)
for kk, v in res.items(): print(kk, v)
