#!/usr/bin/env python3
"""Worn boots, gloves and other armor by whether a pet or an altar tested it first, and how often it was cursed
(teleport #4179).  Same piece matching as armorbuy_buc.py's buc_by_test, restricted to games recorded from the
start (ledger first_T <= FIRST_T_MAX) and pieces first seen worn before turn TMAX, so a test before the
recording began cannot hide.  A "stuck" message ("You can't.  ... cursed") is put on the slot of the cursed piece
worn at that turn, when there is one.
usage: armorbuy_buc_slot.py EVDIR SLOTS.json OUT.json [TMAX=10000] [FIRST_T_MAX=10]"""
import sys, os, json, glob, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armorbuy_lib as L
EVDIR, SLOTS, OUT = sys.argv[1:4]
TMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 10000
FIRST = int(sys.argv[5]) if len(sys.argv) > 5 else 10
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
            label = 'tested' if (alt or pet) else 'shop try-on' if p.get('unpaid') else 'untested'
            T[key + (label,)]['n'] += 1; T[key + (label,)][b] += 1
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
