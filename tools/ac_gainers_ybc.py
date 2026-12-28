#!/usr/bin/env python3
"""The AC decomposition of data/ac-gainers.md, run on a ybc panel (teleport #4179).

Same matched points (XL 3, 5, 8, 10; turn 3,000, 6,000, 10,000), same components
(P = 10 - AC = base + enchantment - erosion + rings of protection + amulet of guarding + other),
same slot table and the same action counts.

What differs from the human side:
- composition is the game's own worn kit (the analysis record's 'worn' rows: armor category, base AC,
  enchantment, greatest erosion), not an inventory screen, so every game that reaches a point is covered;
- AC and XL come from the game record's trajectory (one sample every 25 turns; the XL point is the first
  sample at that level);
- actions are counted from the screen: the top-line messages of the same tty scan the combat tables use
  (tools/combat_scan.py output), with the regexes of tools/ac_gainers_scan.py;
- each game is its own account.

usage: ac_gainers_ybc.py PANEL_DIR [OUT.json]
  PANEL_DIR holds games.jsonl and scan/<seed>.ttyrec.jsonl (teleport scripts/ybc-tactics-benchmark.py).
"""
import collections, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ac_gainers_scan import MSG_ALT  # noqa: E402
from ac_gainers_analyze import name_key  # noqa: E402

RX = re.compile(MSG_ALT.decode())
CAT = {0: 'body', 1: 'shield', 2: 'helm', 3: 'gloves', 4: 'boots', 5: 'cloak', 6: 'shirt'}
POINTS = [('XL3', 'xl', 3), ('XL5', 'xl', 5), ('XL8', 'xl', 8), ('XL10', 'xl', 10),
          ('T3000', 'turn', 3000), ('T6000', 'turn', 6000), ('T10000', 'turn', 10000)]
SLOTS = ['body', 'cloak', 'helm', 'gloves', 'boots', 'shield']


def worn_pieces(text):
    pieces = {}; rings = 0; guard = 0
    for part in text.split(';'):
        if not part:
            continue
        f = part.split('/')
        cat, name = int(f[0]), f[1]
        ac = int(f[2][2:]); spe = int(f[3][3:]); ero = int(f[7][1:])
        if cat == 9:
            if name == 'protection':
                rings += spe
            elif name == 'amulet of guarding':
                guard += 2
            continue
        pieces[CAT[cat]] = {'name': name, 'ac': ac, 'ench': spe, 'ero': ero}
    return pieces, rings, guard


def decompose(pieces, rings, guard, ac):
    P = 10 - ac
    base = sum(p['ac'] for p in pieces.values())
    ench = sum(p['ench'] for p in pieces.values())
    ero = -sum(min(p['ero'], p['ac']) for p in pieces.values())
    return {'P': P, 'base': base, 'ench': ench, 'ero': ero, 'rings': rings, 'guard': guard,
            'other': P - base - ench - ero - rings - guard, 'nslots': len(pieces), 'pieces': pieces}


def actions(msgs, t_end):
    c = collections.Counter(); wishes = []; gots = []
    for t, x in msgs:
        if t is None or t > t_end:
            continue
        if re.match(r'^[a-zA-Z$] - ', x):
            gots.append((t, x))
        for m in RX.finditer(x):
            g = m.groupdict()
            if g['EVAP']: c['enchant_evaporated'] += 1
            elif g['GLOW']:
                if g['GC'] == 'black': c['enchant_black'] += 1
                elif g['GV']: c['enchant_violent_zero'] += 1
                else: c['enchant_silver'] += 1
            elif g['REW']: c['priest_rewards'] += 1
            elif g['OFFER']: c['priest_offers'] += 1
            elif g['SPELL']: c['spell_protection_casts'] += 1
            elif g['WISH']: c['wishes'] += 1; wishes.append(t)
            elif g['BOUGHT']:
                c['shop_purchases_all'] += 1
                c['shop_purchases_armor'] += 1 if name_key(g['BI']) else 0
            elif g['WEAR']: c['wear_messages'] += 1
            elif g['PET']:
                if name_key(g['PI']): c['pet_armor_pickups'] += 1
    for w in wishes:
        if any(w <= t <= w + 3 and name_key(x[4:]) for t, x in gots):
            c['wishes_armor'] += 1
    return c


def load_msgs(path):
    out = []
    for line in open(path):
        r = json.loads(line)
        if r.get('k') == 'm':
            out.append((r['t'], r['x']))
    return out


def game_points(g, msgs):
    tr = g['heroTrajectory']; fi = {f: i for i, f in enumerate(tr['fields'])}
    samples = tr['samples']
    worn = [(r[0], r[2]) for r in g['analysis']['kit'] if r[1] == 'worn']
    out = {}
    for name, kind, k in POINTS:
        t = None
        if kind == 'xl':
            for s in samples:
                if s[fi['xpLevel']] >= k:
                    t = s[fi['turn']]; break
        elif samples and samples[-1][fi['turn']] >= k:
            t = k
        if t is None:
            continue
        ac = [s[fi['ac']] for s in samples if s[fi['turn']] <= t][-1]
        # the worn kit in force at t (rows are written on change)
        text = ''
        for wt, wtext in worn:
            if wt <= t: text = wtext
            else: break
        d = decompose(*worn_pieces(text), ac)
        out[name] = {'t': t, 'ac': ac, 'd': d, 'act': actions(msgs, t)}
    return out


def mean(xs):
    return sum(xs) / len(xs) if xs else None


def summarize(recs):
    n = len(recs)
    o = {'games': n}
    if not n:
        return o
    o['status_ac_median'] = statistics.median(r['ac'] for r in recs)
    o['components'] = {c: mean([r['d'][c] for r in recs]) for c in ('P', 'base', 'ench', 'ero', 'rings', 'guard', 'other')}
    o['slots_filled'] = mean([r['d']['nslots'] for r in recs])
    o['slots'] = {}
    for s in SLOTS:
        w = [r['d']['pieces'].get(s) for r in recs]
        o['slots'][s] = {'share': mean([1.0 if p else 0.0 for p in w]),
                         'mean_base_all': mean([p['ac'] if p else 0 for p in w]),
                         'mean_ench_net_all': mean([p['ench'] if p else 0 for p in w])}
    o['body_kinds'] = collections.Counter(r['d']['pieces']['body']['name'] for r in recs if 'body' in r['d']['pieces']).most_common(8)
    keys = set().union(*[r['act'] for r in recs])
    o['actions'] = {k: {'mean_per_game': mean([r['act'][k] for r in recs]),
                        'share_games_any': mean([1.0 if r['act'][k] else 0.0 for r in recs])} for k in sorted(keys)}
    return o


def main(panel, outj):
    games = [json.loads(l) for l in open(os.path.join(panel, 'games.jsonl'))]
    cells = {name: [] for name, _, _ in POINTS}
    for g in games:
        msgs = load_msgs(os.path.join(panel, 'scan', '%s.ttyrec.jsonl' % g['seed']))
        for name, rec in game_points(g, msgs).items():
            rec['seed'] = g['seed']
            cells[name].append(rec)
    res = {'meta': {'panel': panel, 'games': len(games), 'roles': collections.Counter(g['role'] for g in games)},
           'cells': {name: summarize(recs) for name, recs in cells.items()}}
    json.dump(res, open(outj, 'w'), indent=1, default=str)
    return res


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'data/ac-gainers-ybc.json')
