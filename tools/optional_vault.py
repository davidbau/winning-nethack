#!/usr/bin/env python3
"""Part A: does an ascender go after a vault whose presence they know of (heard)?

Evidence of a vault on a level (sounds.c dosounds, level has_vault, 1 chance in 200 per turn):
  'You hear someone counting gold coins.'  vault holds gold, hero outside it
  'You hear someone searching.'            vault empty, hero outside it
  'You hear the footsteps of a guard on patrol.'  vault present (also while the hero is inside)
Unit: (game, level key loc).  Outcome from the same game and level:
  heist      vault_visits() of gold_audit_analyze (gold taken inside a closed 2x2 room), after the first sound
  heist_first  the vault was robbed before the first sound was heard (not counted as pursuit of a known vault)
  opening    'You make an opening in the wall.' on the level without a heist
  digging    other dig messages on the level after the first evidence (could be digging down)
  ignored    none of those, with >= MINOBS observed turns on the level after the first evidence
  short      too little observation after the first evidence
usage: optional_vault.py RAWDIR AUDITDIR LEDGERDIR DUMPDIR OUT.json
"""
import collections, glob, json, os, random, re, statistics as st, sys
RAW, AUD, LED, DUMP, OUT = sys.argv[1:6]
sys.argv = [sys.argv[0], AUD, LED, '/tmp/gaud_out']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gold_audit_analyze as A

MINOBS = 300
EV = {'count': re.compile(r'You hear someone counting gold coins'),
      'search': re.compile(r'You hear someone searching'),
      'foot': re.compile(r'You hear the footsteps of a guard on patrol')}
OPEN = re.compile(r'You make an opening in the wall')
DIG = re.compile(r'You (?:start|begin|continue) (?:digging|chipping|chewing)|You dig a pit in the|You dig a hole through the|'
                 r'You succeed in cutting away|You cut through|You loosen a rock|You hit the (?:wall|rock) with all your might')
TOOL = re.compile(r'pick-axe|dwarvish mattock|wand of digging', re.I)
WIELD = re.compile(r'(?:You are now wielding|You now wield|You are wielding) .*(?:pick-axe|dwarvish mattock)', re.I)
random.seed(5)

def key(f):
    m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
    return (m.group(1), m.group(2)) if m else None

games = collections.defaultdict(list)
for f in sorted(glob.glob(RAW + '/*.jsonl')):
    k = key(f)
    if k: games[k].append(f)

G = A.load_games()
vis = {}
for g in G:
    vis[(g['name'], str(g['start']))] = {v['loc']: v for v in A.vault_visits(g)}
meta = {}
for f in glob.glob(LED + '/*.json'):
    d = json.load(open(f)); meta[(d['name'], str(d['start']))] = d

def tool_in_dump(name, start):
    p = os.path.join(DUMP, '%s.%s.txt' % (name, start))
    if not os.path.exists(p): return None
    t = open(p, errors='replace').read()
    inv = t[t.find('Inventory:'):t.find('Background:')] if 'Inventory:' in t else t
    return bool(TOOL.search(inv))

rows = []; heist_levels = 0; heist_with_sound = 0; per_game = {}
for k, files in games.items():
    d = meta.get(k)
    if not d: continue
    kind = 'ascended' if d['kind'] in ('asc', 'ascended') else 'near'
    stays = collections.defaultdict(list)       # loc -> [(t0, t1)]
    ev = {}                                      # loc -> dict(first_t, kinds, xl, d)
    opening = collections.defaultdict(list); digs = collections.defaultdict(list); tool_msg = False
    for f in files:
        cur = None
        for line in open(f):
            try: e = json.loads(line)
            except Exception: continue
            if e.get('k') != 'm' or e.get('t') is None or e.get('loc') is None: continue
            loc, t, x = e['loc'], e['t'], e['x']
            if cur is None or cur[0] != loc:
                cur = [loc, t, t]; stays[loc].append(cur)
            else: cur[2] = t
            if WIELD.search(x) or DIG.search(x): tool_msg = True
            for nm, rx in EV.items():
                if rx.search(x) and 'Hallu' not in e.get('cd', []):
                    z = ev.setdefault(loc, {'first_t': t, 'kinds': set(), 'xl': e.get('xl'), 'd': e.get('d')})
                    z['kinds'].add(nm); z['first_t'] = min(z['first_t'], t)
            if OPEN.search(x): opening[loc].append(t)
            elif DIG.search(x): digs[loc].append(t)
    heists = vis.get(k, {})
    for loc, v in heists.items():
        heist_levels += 1
        if loc in ev: heist_with_sound += 1
    tl = tool_in_dump(*k)
    per_game[k] = (kind, tl, tool_msg)
    for loc, z in ev.items():
        te = z['first_t']
        obs = sum(max(0, t1 - max(t0, te)) for _l, t0, t1 in stays[loc] if t1 >= te)
        h = loc in heists
        op = any(True for t in opening[loc])
        dg = any(t >= te for t in digs[loc])
        if h and heists[loc]['t0'] < te: out = 'heist_first'
        elif h: out = 'heist'
        elif op: out = 'opening'
        elif dg: out = 'digging'
        elif obs >= MINOBS: out = 'ignored'
        else: out = 'short'
        rows.append(dict(game=k[0], start=k[1], kind=kind, role=d.get('role'), loc=loc, d=z['d'], xl=z['xl'], kinds=sorted(z['kinds']),
                         first_t=te, obs_after=obs, outcome=out, tool=bool(tl) or tool_msg, tool_dump=tl,
                         heist_gold=sum(p['amt'] for p in heists[loc]['pk']) if h else 0,
                         heist_before_sound=(h and heists[loc]['t0'] < te),
                         heist_dt=(heists[loc]['t0'] - te) if h else None,
                         open_dt=min((t - te for t in opening[loc]), key=abs) if op else None))
json.dump({'rows': rows, 'heist_levels': heist_levels, 'heist_with_sound': heist_with_sound}, open(OUT, 'w'))
print(len(rows), 'known vault levels;', heist_levels, 'heist levels,', heist_with_sound, 'of them with a sound')
