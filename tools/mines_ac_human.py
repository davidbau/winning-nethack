#!/usr/bin/env python3
"""Early armor class and the Mines in strong human play (teleport #3956, for #4180 step 6).

Strong = ascended or near-ascended games (tools/rawn.py group_of).  Three sources, each with its own denominator:
  dumplogs  ~/nao/dumplogs: the turn the game entered the Mines and reached Minetown (Major events; exact)
  rawN      ~/nao/events/rawN message tables (tty and curses pieces): the status-line AC at turn 2k, 5k, 10k and
            20k; "You kill the dwarf" lines
  ledger    data/armor-ledger.json (kept armor from inventory screens): first dwarvish iron helm and first
            dwarvish mithril-coat worn, and what the 100 turns before said (a dwarf's death, a purchase, a wish)

usage: mines_ac_human.py BRIEFING_DIR OUT.json
"""
import collections, glob, json, os, re, statistics, sys
BR = sys.argv[1]
sys.path.insert(0, os.path.join(BR, 'tools'))
import rawn
CK = (2000, 5000, 10000, 20000)
KILL = re.compile(r'You kill (?:the|a|an) (?:poor |peaceful |invisible )*dwar(?:f|f lord|f king|f lady|f queen|f leader|f ruler|ven lord)[!.]')
DIES = re.compile(r'[Dd]war(?:f|f lord|f king) is killed')
HELM = re.compile(r'dwarvish iron helm|hard hat'); COAT = re.compile(r'mithril')
def q(v):
    v = sorted(v)
    if not v: return None
    return [v[int((len(v) - 1) * p)] for p in (0.25, 0.5, 0.75)]
xl = {rawn.game_key(r): r for r in rawn.load_xlog()}
role_of = lambda k: xl[k]['role'] if k in xl else None
out = {}

# 1. dumplogs
mines = collections.defaultdict(list); town = collections.defaultdict(list); nd = collections.Counter(); never = collections.Counter()
for f in glob.glob(os.path.expanduser('~/nao/dumplogs/*.txt')):
    name, start = os.path.basename(f)[:-4].rsplit('.', 1)
    k = (name, start); r = xl.get(k) or xl.get((name, int(start))) if True else None
    if r is None: continue
    g = rawn.group_of(r)
    if g == 'ordinary': continue
    txt = open(f, errors='replace').read()
    nd[(g, r['role'])] += 1
    m = re.search(r'^\s*(\d+): entered the Gnomish Mines', txt, re.M)
    if m: mines[(g, r['role'])].append(int(m.group(1)))
    else: never[(g, r['role'])] += 1
    m = re.search(r'^\s*(\d+): reached Mine Town', txt, re.M)
    if m: town[(g, r['role'])].append(int(m.group(1)))
def by_role(d, roles=('Val', 'Arc', 'Mon', 'Wiz')):
    res = {}
    for role in roles + ('all',):
        for g in ('ascended', 'near', 'strong'):
            v = [x for (gg, rr), xs in d.items() if (role == 'all' or rr == role) and (g == 'strong' or gg == g) for x in xs]
            res['%s %s' % (role, g)] = {'n': len(v), 'q': q(v)}
    return res
out['dumplogs'] = {'games': {('%s %s' % k): n for k, n in sorted(nd.items())}, 'mines_entry': by_role(mines), 'minetown': by_role(town),
                   'no_mines_line': sum(never.values()), 'n': sum(nd.values()),
                   'mines_by_2000_strong_val': None}
for role in ('Val', 'Arc', 'Mon', 'Wiz', 'all'):
    v = [x for (gg, rr), xs in mines.items() if role == 'all' or rr == role for x in xs]
    n = sum(c for (gg, rr), c in nd.items() if role == 'all' or rr == role)
    out['dumplogs']['mines_by_turn ' + role] = {'n': n, **{str(c): sum(1 for x in v if x <= c) for c in (1000, 2000, 3000, 5000)}}

# 2. rawN
games = collections.defaultdict(list)
for e in rawn.iter_pieces(group=('ascended', 'near'), status_ok=True): games[tuple(e['game'])].append(e)
ac = collections.defaultdict(lambda: collections.defaultdict(list)); kills = {}; accounts = collections.defaultdict(set)
G = {}
for k, ps in games.items():
    ps.sort(key=lambda e: e['first_T']); role = ps[0]['role']; grp = ps[0]['group']
    # the stretch recorded from the start
    end = 0
    if ps[0]['first_T'] <= 300:
        end = ps[0]['last_T']
        for e in ps[1:]:
            if e['first_T'] <= end + 200: end = max(end, e['last_T'])
    rec = {'role': role, 'group': grp, 'from_start_to': end, 'ac': {}, 'kill': [], 'dies': [], 'msgs': []}
    seen = set()
    for e in ps:
        last = None
        for r in rawn.iter_messages(e['id']):
            t = r.get('t')
            if t is None: continue
            if r.get('ac') is not None:
                for c in CK:
                    if e['first_T'] <= c <= e['last_T'] and t <= c + 150 and (c not in rec['ac'] or t <= c): rec['ac'][c] = (r['ac'], t)
            x = r['x']
            if (t, x) in seen: continue
            if 'dwar' in x or 'hard hat' in x or 'bought' in x or 'wish' in x or 'mithril' in x:
                seen.add((t, x))
                for _ in KILL.findall(x): rec['kill'].append(t)
                for _ in DIES.findall(x): rec['dies'].append(t)
                rec['msgs'].append((t, r.get('d'), x[:200]))
    rec['ac'] = {c: v[0] for c, v in rec['ac'].items() if abs(v[1] - c) <= 600}
    G[k] = rec
def cell(sel):
    res = {}
    for c in CK:
        v = [g['ac'][c] for g in sel if c in g['ac']]
        res[str(c)] = {'n': len(v), 'q': q(v), 'mean': round(statistics.mean(v), 2) if v else None}
    return res
out['ac'] = {}
for role in ('Val', 'Arc', 'Mon', 'Wiz', 'all'):
    for g in ('ascended', 'near', 'strong'):
        sel = [x for x in G.values() if (role == 'all' or x['role'] == role) and (g == 'strong' or x['group'] == g)]
        out['ac']['%s %s' % (role, g)] = cell(sel)
out['dwarves'] = {}
for role in ('Val', 'Arc', 'Mon', 'Wiz', 'all'):
    for g in ('ascended', 'near', 'strong'):
        sel = [x for x in G.values() if (role == 'all' or x['role'] == role) and (g == 'strong' or x['group'] == g) and x['from_start_to'] >= 5000]
        n5 = [sum(1 for t in x['kill'] if t <= 5000) for x in sel]; d5 = [sum(1 for t in x['dies'] if t <= 5000) for x in sel]
        first = [min(x['kill']) for x in sel if x['kill'] and min(x['kill']) <= 5000]
        out['dwarves']['%s %s' % (role, g)] = {'games_recorded_start_to_5000': len(sel), 'killed_by_hero_by_5000': {'q': q(n5), 'mean': round(statistics.mean(n5), 2) if n5 else None, 'any': sum(1 for n in n5 if n)},
            'killed_by_others_seen_by_5000_mean': round(statistics.mean(d5), 2) if d5 else None, 'first_kill_turn_q': q(first)}

# 3. ledger
led = json.load(open(os.path.join(BR, 'data', 'armor-ledger.json')))
out['ledger'] = {}
src = collections.Counter(); src_ex = collections.defaultdict(list)
for what, rx, slot in (('dwarvish iron helm', HELM, 'helm'), ('mithril-coat (dwarvish or elven)', COAT, 'body')):
    for role in ('Val', 'Arc', 'Mon', 'Wiz', 'all'):
        res = {}
        for c in (2000, 5000, 10000):
            sel = [g for g in led if (role == 'all' or g['role'] == role) and g['first_T'] <= 300 and g['last_T'] >= c]
            got = [min(p['t_on'] for p in g['kept'].get(slot, []) if rx.search(p['name'])) for g in sel if any(rx.search(p['name']) for p in g['kept'].get(slot, []))]
            res[str(c)] = {'games': len(sel), 'worn_by_then': sum(1 for t in got if t <= c)}
        sel = [g for g in led if (role == 'all' or g['role'] == role) and g['first_T'] <= 300]
        first = [min(p['t_on'] for p in g['kept'].get(slot, []) if rx.search(p['name'])) for g in sel if any(rx.search(p['name']) for p in g['kept'].get(slot, []))]
        res['first_turn_q'] = q(first); res['games_from_start'] = len(sel); res['ever_in_recording'] = len(first)
        out['ledger']['%s %s' % (what, role)] = res
    for g in led:
        if g['first_T'] > 300: continue
        ps = [p for p in g['kept'].get(slot, []) if rx.search(p['name'])]
        if not ps: continue
        p = min(ps, key=lambda p: p['t_on']); k = (g['name'], g['start']); rec = G.get(k) or G.get((g['name'], str(g['start'])))
        if rec is None: src[(what, 'no message table')] += 1; continue
        near = [(t, d, x) for t, d, x in rec['msgs'] if p['t_on'] - 150 <= t <= p['t_on'] + 5]
        txt = ' '.join(x for _, _, x in near)
        if 'For what do you wish' in txt and rx.search(txt): s = 'wish'
        elif re.search(r'You bought[^.]*(' + rx.pattern + ')', txt) or re.search('(' + rx.pattern + r')[^.]*\(unpaid', txt): s = 'bought'
        elif KILL.search(txt) or DIES.search(txt): s = 'a dwarf died in the 150 turns before'
        elif re.search(r'[Dd]war(f|f lord|f king)\b(?! zombie| mummy| corpse)', txt): s = 'a dwarf was on screen in the 150 turns before, no death line'
        else: s = 'no dwarf line near'
        src[(what, s)] += 1
        if len(src_ex[(what, s)]) < 4: src_ex[(what, s)].append([g['name'], p['t_on'], p['d'], near[-3:]])
out['source'] = {'%s: %s' % k: n for k, n in sorted(src.items())}
out['source_examples'] = {'%s: %s' % k: v for k, v in src_ex.items()}
out['rawn_games'] = {'n': len(G), 'by': dict(collections.Counter('%s %s' % (g['role'], g['group']) for g in G.values() if g['role'] in ('Val', 'Arc', 'Mon', 'Wiz')))}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
for k in ('dumplogs', 'ac', 'dwarves', 'ledger', 'source', 'rawn_games'): print(k, json.dumps(out[k])[:6000]); print()
print('kills by 5000 per game, Val strong:', sorted(sum(1 for t in x['kill'] if t <= 5000) for x in G.values() if x['role'] == 'Val' and x['from_start_to'] >= 5000))
print('kills by 5000 per game, all strong:', sorted(sum(1 for t in x['kill'] if t <= 5000) for x in G.values() if x['from_start_to'] >= 5000)[-25:])
print('any dwarf death (hero or other) by 5000, Val strong:', sum(1 for x in G.values() if x['role'] == 'Val' and x['from_start_to'] >= 5000 and [t for t in x['kill'] + x['dies'] if t <= 5000]))
print(json.dumps(out['source_examples'])[:3000])
