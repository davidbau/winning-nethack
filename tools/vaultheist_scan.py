#!/usr/bin/env python3
"""First vault heist per game.  Runs on quadro.
usage: vaultheist_scan.py OUT.json
Reads rawN (ascenders, near-ascenders: tty, curses and legacy pieces) and the ordinary pieces (v2/rawOrd, v2/rawOrdC),
scans each piece's message records for vault sounds, wall openings, vault-guard messages and gold pickups, and for the
ascender and near-ascender games adds the ledger-based vault visits (gold_audit_analyze.vault_visits) from the v2 audit.
Output: one record per game with pieces (first_T, last_T, layout), levels with sounds, openings, guard messages,
raw pickup clusters (2x2 box of hero positions, amounts >= 51) and ledger visits."""
import collections, glob, json, os, re, sys
OUT = sys.argv[1]
EV = os.path.expanduser('~/nao/events')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], EV + '/v2/gold/audit/games', EV + '/v2/gold/games', '/tmp/gaud_out_vh']
import gold_audit_analyze as A

SND = {'count': re.compile(r'You hear someone counting gold coins'), 'search': re.compile(r'You hear someone searching'),
       'foot': re.compile(r'You hear the footsteps of a guard on patrol')}
OPEN = re.compile(r'You make an opening in the wall')
DIGH = re.compile(r'You dig a hole through|You dig a pit in the')
GUARD = re.compile(r"Suddenly one of the Vault's? guards enters|Hello stranger, who are you|Most likely all your gold was stolen|Please drop that gold and follow me|You follow the guard|You are not alone|Your gold is gone|Vault's guard")
PICK = re.compile(r'\$ - (\d+) gold pieces?')

def scan_piece(path):
    P = {'first_T': None, 'last_T': None, 'snd': [], 'open': [], 'dig': [], 'guard': [], 'pk': [], 'g': []}
    lastg = None
    for line in open(path):
        try: e = json.loads(line)
        except Exception: continue
        if e.get('k') != 'm' or e.get('t') is None: continue
        t, x, loc = e['t'], e['x'], e.get('loc')
        if P['first_T'] is None: P['first_T'] = t
        P['last_T'] = t
        g = e.get('g')
        if g is not None and g != lastg: P['g'].append((t, g, loc)); lastg = g
        if loc is None: continue
        for nm, rx in SND.items():
            if rx.search(x) and 'Hallu' not in e.get('cd', []): P['snd'].append((loc, t, nm, e.get('d'), e.get('xl')))
        if OPEN.search(x): P['open'].append((loc, t, x[:90]))
        if DIGH.search(x): P['dig'].append((loc, t, x[:90]))
        if GUARD.search(x): P['guard'].append((loc, t, x[:90]))
        m = PICK.search(x)
        if m: P['pk'].append((loc, t, e.get('d'), e.get('xl'), int(m.group(1)), e.get('hero'), e.get('g'), x[:90]))
    return P

games = {}
man = json.load(open(EV + '/rawN/MANIFEST.json'))
def gget(key, group, role, game_turns, death):
    return games.setdefault(key, {'name': key[0], 'start': key[1], 'group': group, 'role': role, 'game_turns': game_turns, 'death': death, 'pieces': []})
for e in man:
    key = tuple(e['game'])
    g = gget(key, e['group'], e['role'], e.get('game_turns'), e.get('death'))
    P = scan_piece(os.path.join(EV, 'rawN', e['path']))
    P.update(id=e['id'], layout=e['layout_class'], status_ok=e['status_ok'])
    g['pieces'].append(P)
# ordinary pieces
op = json.load(open(EV + '/v2/ord_pieces.json'))
xl = {}
for l in open(os.path.expanduser('~/nao/xlog500.txt')):
    d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
    xl[(d['name'], d['starttime'])] = d
for layout, dirn in (('tty', 'rawOrd'), ('curses', 'rawOrdC')):
    for pid in op.get(layout, []):
        m = re.match(r'(.+?)-(\d{9,10})', pid)
        if not m: continue
        key = (m.group(1), m.group(2)); fn = os.path.join(EV, 'v2', dirn, pid + '.jsonl')
        if not os.path.exists(fn): continue
        d = xl.get(key, {})
        g = gget(key, 'ordinary', d.get('role'), int(d['turns']) if d.get('turns') else None, d.get('death'))
        P = scan_piece(fn); P.update(id=pid, layout=layout, status_ok=True); g['pieces'].append(P)
# ledger visits for ascenders / near
G = A.load_games()
for g in G:
    key = (g['name'], str(g['start']))
    if key in games:
        games[key]['visits'] = [{'t0': v['t0'], 't1': v['t1'], 'loc': v['loc'], 'd': v['d'], 'amt': sum(p['amt'] for p in v['pk']),
                                 'xl': v['pk'][0]['xl'], 'box': v['box'], 'geom': v['geom'], 'n': len(v['pk'])} for v in A.vault_visits(g)]
        games[key]['has_ledger'] = True
json.dump(list(games.values()), open(OUT, 'w'))
print(len(games), 'games', sum(1 for g in games.values() if g.get('has_ledger')), 'with ledger')
