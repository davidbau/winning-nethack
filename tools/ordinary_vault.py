#!/usr/bin/env python3
"""Vault levels heard and what followed, from message tables: the rule of optional_vault.py with the heist found by the raw detector.
usage: ordinary_vault.py scan RAWDIR GAMESDIR OUT.json KIND   (KIND names the group: ascended / near come from the games' own kind field)
       ordinary_vault.py tables ROWS.json [ROWS.json ...] -- OUT.json GROUPNAME KIND [KIND ...]
scan: for every game with a file in GAMESDIR (json with name, start, kind, role) and its pieces in RAWDIR, the levels (loc) where a vault sound was
heard, with the same outcome rule as tools/optional_vault.py: heist (the raw detector: three or more pickups of 51+ gold on the level within 15
turns of each other, hero positions in one 2x2 block; the ledger detector of optional_vault.py is not available for ordinary games),
heist_first (robbed before the first sound; dropped), opening ('You make an opening in the wall'), digging (other dig messages after the sound),
ignored (300+ observed turns on that level after the sound, nothing done), short (less).  Rows have the fields of data/v2/optional-vault-rows.json.
tables: the rule of v2_optional_vault_analyze.py: an attempt counts only within 6,000 turns of the first sound; share pursued = (heist + opening) /
decidable levels (not 'short'); 90% interval from 1,500 resamples of accounts (seed 3); bands of the first sound's Dlvl as in the figure."""
import collections, glob, json, os, random, re, sys

EV = {'count': re.compile(r'You hear someone counting gold coins'), 'search': re.compile(r'You hear someone searching'),
      'foot': re.compile(r'You hear the footsteps of a guard on patrol')}
OPEN = re.compile(r'You make an opening in the wall')
DIG = re.compile(r'You (?:start|begin|continue) (?:digging|chipping|chewing)|You dig a pit in the|You dig a hole through the|'
                 r'You succeed in cutting away|You cut through|You loosen a rock|You hit the (?:wall|rock) with all your might')
PICK = re.compile(r'\$ - (\d+) gold pieces?')
MINOBS = 300; WIN = 6000

def key(f):
    m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
    return (m.group(1), m.group(2)) if m else None

def raw_heists(pk):
    """pk: [(loc, t, amount, hero)] -> {loc: t0 of the last heist on the level} (the optional_vault.py dict keeps the last visit per level)"""
    pk = sorted((p for p in pk if p[2] >= 51), key=lambda p: p[1]); cls = []; cur = []
    for p in pk:
        if cur and (p[0] != cur[-1][0] or p[1] - cur[-1][1] > 15): cls.append(cur); cur = []
        cur.append(p)
    if cur: cls.append(cur)
    out = {}
    for c in cls:
        pos = {tuple(p[3]) for p in c if p[3]}
        if len(pos) >= 3 and len(c) >= 3 and max(a for a, b in pos) - min(a for a, b in pos) <= 1 and max(b for a, b in pos) - min(b for a, b in pos) <= 1:
            out[c[0][0]] = c[0][1]
    return out

def scan(RAW, LED, OUT):
    games = collections.defaultdict(list)
    for f in sorted(glob.glob(RAW + '/*.jsonl')):
        k = key(f)
        if k: games[k].append(f)
    meta = {}
    for f in glob.glob(LED + '/*.json'):
        d = json.load(open(f)); meta[(d['name'], str(d['start']))] = d
    rows = []; nhl = 0
    for k, files in games.items():
        d = meta.get(k)
        if not d: continue
        kind = 'ascended' if d['kind'] in ('asc', 'ascended') else 'ordinary' if d['kind'] == 'ordinary' else 'near'
        stays = collections.defaultdict(list); ev = {}; opening = collections.defaultdict(list); digs = collections.defaultdict(list); pk = []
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
                for nm, rx in EV.items():
                    if rx.search(x) and 'Hallu' not in e.get('cd', []):
                        z = ev.setdefault(loc, {'first_t': t, 'kinds': set(), 'xl': e.get('xl'), 'd': e.get('d')})
                        z['kinds'].add(nm); z['first_t'] = min(z['first_t'], t)
                if OPEN.search(x): opening[loc].append(t)
                elif DIG.search(x): digs[loc].append(t)
                m = PICK.search(x)
                if m: pk.append((loc, t, int(m.group(1)), e.get('hero')))
        heists = raw_heists(pk)
        nhl += len(heists)
        for loc, z in ev.items():
            te = z['first_t']
            obs = sum(max(0, t1 - max(t0, te)) for _l, t0, t1 in stays[loc] if t1 >= te)
            h = loc in heists; op = bool(opening[loc]); dg = any(t >= te for t in digs[loc])
            if h and heists[loc] < te: out = 'heist_first'
            elif h: out = 'heist'
            elif op: out = 'opening'
            elif dg: out = 'digging'
            elif obs >= MINOBS: out = 'ignored'
            else: out = 'short'
            rows.append(dict(game=k[0], start=k[1], kind=kind, role=d.get('role'), loc=loc, d=z['d'], xl=z['xl'], kinds=sorted(z['kinds']), first_t=te, obs_after=obs,
                             outcome=out, heist_dt=(heists[loc] - te) if h else None, open_dt=min((t - te for t in opening[loc]), key=abs) if op else None))
    json.dump({'rows': rows, 'heist_levels': nhl}, open(OUT, 'w'))
    print(len(rows), 'known vault levels;', nhl, 'heist levels')

def dband(d): return None if d is None else '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15-19' if d <= 19 else '20+'
def fix(r):
    r = dict(r)
    if r['outcome'] == 'heist' and abs(r['heist_dt']) > WIN: r['outcome'] = 'ignored' if r['obs_after'] >= 300 else 'short'
    if r['outcome'] == 'opening' and abs(r['open_dt']) > WIN: r['outcome'] = 'ignored' if r['obs_after'] >= 300 else 'short'
    return r
def tables(rowfiles, out, name, kinds):
    random.seed(3)
    R = [fix(r) for f in rowfiles for r in json.load(open(f))['rows'] if r['outcome'] != 'heist_first' and r['kind'] in kinds]
    def rate(S, num): dec = [r for r in S if r['outcome'] != 'short']; return sum(r['outcome'] in num for r in dec), len(dec)
    def ci(S, num):
        by = collections.defaultdict(list)
        for r in S: by[r['game']].append(r)
        accs = list(by); v = []
        for _ in range(1500):
            pick = [r for a in random.choices(accs, k=len(accs)) for r in by[a]]
            n, d = rate(pick, num)
            if d: v.append(n / d)
        v.sort(); return (v[int(.05 * len(v))], v[int(.95 * len(v))]) if v else (None, None)
    def cell(S, num=('heist', 'opening')):
        n, d = rate(S, num)
        if not d: return None
        lo, hi = ci(S, num)
        return dict(k=n, n=d, pct=round(100 * n / d, 1), lo=round(100 * lo, 1), hi=round(100 * hi, 1), accounts=len({r['game'] for r in S if r['outcome'] != 'short'}))
    res = {'group': name, 'kinds': kinds, 'all levels': cell(R), 'heist only': cell(R, ('heist',)), 'opening only': cell(R, ('opening',)),
           'known levels': len(R), 'accounts_with_known_level': len({r['game'] for r in R})}
    for b in ('1-4', '5-9', '10-14', '15-19', '20+'): res[b] = cell([r for r in R if dband(r['d']) == b])
    res['10+'] = cell([r for r in R if r['d'] is not None and r['d'] >= 10])
    json.dump(res, open(out, 'w'), indent=1)
    print(name, {k: ('%s/%s=%s (%s-%s)' % (v['k'], v['n'], v['pct'], v['lo'], v['hi']) if isinstance(v, dict) else v) for k, v in res.items()})

if __name__ == '__main__':
    if sys.argv[1] == 'scan': scan(*sys.argv[2:5])
    else:
        i = sys.argv.index('--'); tables(sys.argv[2:i], sys.argv[i + 1], sys.argv[i + 2], sys.argv[i + 3:])
