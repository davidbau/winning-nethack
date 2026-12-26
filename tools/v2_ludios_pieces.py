#!/usr/bin/env python3
"""Fort Ludios stays from the rawN message tables (tty and curses pieces alike), in the format of ludios_pieces.py's output,
so ludios_analyze.py runs unchanged.  ludios_pieces.py replays ttyrecs and reads the status line from fixed screen rows,
which fails on curses; here the status 'loc' parsed by the extractor says where the hero is.
usage: v2_ludios_pieces.py LABELS.json OUT_DIR     (writes OUT_DIR/p3_0.json)
A stay starts at the first message record whose loc is 'Fort Ludios' and ends at the next record with another loc."""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn
labf, outd = sys.argv[1:3]
xl = {rawn.game_key(r): r for r in rawn.load_xlog()}
cnt = collections.Counter(r['name'] for r in xl.values() if int(r['turns']) >= 1000)
def group(r):
    if cnt[r['name']] > 100: return None
    a = r.get('achieveX', ''); t = int(r['turns'])
    if r['death'] == 'ascended': return 'asc'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r.get('maxlvl', 0)) >= 20: return 'near'
    if t >= 5000: return 'ord'
    return None
PAT = {
 'dizzy': re.compile(r'You feel dizzy for a moment'),
 'hidden': re.compile(r'You find a hidden (?:door|passage)'),
 'killsol': re.compile(r'You (?:kill|destroy) (?:the |an? )?(soldier|sergeant|lieutenant|captain)'),
 'killdrag': re.compile(r'You (?:kill|destroy) the \w+ dragon'),
 'croesus': re.compile(r'Croesus'),
 'ration': re.compile(r'\b(\d+|an?) (?:\w+ )?([KC])-rations?'),
 'gold': re.compile(r'(\d+) gold pieces?'),
 'eel': re.compile(r'giant eel'),
 'water': re.compile(r'fall into the water|crawl out of the water|You drown'),
 'mine': re.compile(r'KAABLAMM'),
 'boulder': re.compile(r'Now you can cross it|fills a pit|fills the moat|plugs the'),
 'floats': re.compile(r'You float up|You start flying|You are no longer (?:levitating|flying)|You (?:begin|continue) (?:to )?(?:float|fly)'),
 'ice': re.compile(r'\bice\b|freezes|turns to ice'),
 'throne': re.compile(r'throne'),
}
def st(r): return dict(T=r['t'], hp=r.get('hp'), mhp=r.get('mhp'), ac=r.get('ac'), xl=r.get('xl'), g=r.get('g'))
res = {}
for p, kind, acct, game, role in json.load(open(labf)):
    b = os.path.basename(p)
    name, start = game.rsplit('-', 1)
    r = xl.get((name, start))
    if not r: continue
    g = group(r)
    if not g: continue
    hdr = open(p).readline()
    if 'Fort Ludios' not in open(p).read(): continue
    inl = False; cur = None; stays = []; seen = set(); lastmsg = None
    for l in open(p):
        if '"k":"m"' not in l[:12] and '"k": "m"' not in l[:12]: continue
        e = json.loads(l)
        if e.get('loc') is None: continue
        here = e['loc'] == 'Fort Ludios'
        if here and not inl:
            d = st(e); cur = dict(entry=d, ev={}, rations=[], golds=[], msgs=[], first_T=d['T'], gain=0, gmax=d['g'] or 0, gprev=d['g'] or 0, conds=[])
            stays.append(cur); inl = True; seen = set()
        if inl and not here:
            cur['exit'] = st(e); cur['to'] = ('Dlvl:%s' % e.get('d')) if e.get('d') is not None else e['loc']; inl = False; continue
        if not inl: continue
        T = e['t']; top = e['x']
        if (T, top) not in seen:
            seen.add((T, top))
            if len(cur['msgs']) < 400: cur['msgs'].append((T, top[:110]))
            for k, pt in PAT.items():
                mm = pt.search(top)
                if not mm: continue
                if k == 'ration': cur['rations'].append((T, mm.group(1), mm.group(2), top[:90]))
                elif k == 'gold': cur['golds'].append((T, int(mm.group(1)), top[:60]))
                else:
                    cur['ev'][k] = cur['ev'].get(k, 0) + 1
        cur['last'] = st(e)
        if e.get('g') is not None:
            if e['g'] > cur['gprev']: cur['gain'] += e['g'] - cur['gprev']
            cur['gprev'] = e['g']; cur['gmax'] = max(cur['gmax'], e['g'])
        for c in e.get('cd') or []:
            if c in ('Lev', 'Fly', 'Ride', 'Burdened', 'Stressed', 'Strained', 'Blind', 'Conf', 'Stun') and c not in cur['conds']: cur['conds'].append(c)
    if stays:
        res[b] = dict(grp=g, role=r['role'], turns=int(r['turns']), death=r['death'], key=name + '|' + start, stays=stays)
os.makedirs(outd, exist_ok=True)
json.dump(res, open(os.path.join(outd, 'p3_0.json'), 'w'))
print('pieces with stays', len(res))
