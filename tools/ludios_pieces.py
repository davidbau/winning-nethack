"""Find ttyrec pieces whose status line says 'Fort Ludios' and replay the stays at native size.
usage (on quadro, with scene_render importable): ludios_pieces.py SHARD NSHARDS OUT.json"""
import os, re, sys, json, glob, bz2, collections, zlib
sys.path.insert(0, os.path.expanduser('~/nao/tools'))
sys.path.insert(0, '/tmp')
import scene_render as S
SH, NS, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
CACHE = os.path.expanduser('~/nao/ttyrec-cache')
x = {}; cnt = collections.Counter()
for line in open(os.path.expanduser('~/nao/xlog500.txt'), errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r and 'turns' in r and int(r['turns']) >= 1000:
        cnt[r['name']] += 1; x[(r['name'], r['starttime'])] = r
def group(r):
    if cnt[r['name']] > 100: return None
    a = r.get('achieveX', ''); t = int(r['turns'])
    if r['death'] == 'ascended': return 'asc'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r.get('maxlvl', 0)) >= 20: return 'near'
    if t >= 5000: return 'ord'
    return None
LUD = re.compile(rb'Fort Ludios\s*\$:')
ST = {'T': re.compile(r'T:(\d+)'), 'hp': re.compile(r'HP:(\d+)\((\d+)\)'), 'ac': re.compile(r'AC:(-?\d+)'),
      'xl': re.compile(r'Xp:(\d+)'), 'g': re.compile(r'\$:(\d+)')}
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
def rows(scr):
    return [''.join(scr.buffer[r][c].data for c in range(S.COLS)).rstrip() for r in range(S.ROWS)]
def status(scr):
    # bottom-most St: line, location+numbers on the next line
    for r in range(S.ROWS - 2, 0, -1):
        l = ''.join(scr.buffer[r][c].data for c in range(S.COLS))
        if 'St:' in l and 'Dx:' in l:
            l2 = ''.join(scr.buffer[r + 1][c].data for c in range(S.COLS)); return r, l2
    return None, ''
def parse(l2):
    d = {}
    m = ST['T'].search(l2); d['T'] = int(m.group(1)) if m else None
    m = ST['hp'].search(l2); d['hp'], d['mhp'] = (int(m.group(1)), int(m.group(2))) if m else (None, None)
    m = ST['ac'].search(l2); d['ac'] = int(m.group(1)) if m else None
    m = ST['xl'].search(l2); d['xl'] = int(m.group(1)) if m else None
    m = ST['g'].search(l2); d['g'] = int(m.group(1)) if m else None
    return d
res = {}
files = sorted(glob.glob(CACHE + '/*.ttyrec*'))
for i, f in enumerate(files):
    if zlib.crc32(os.path.basename(f).encode()) % NS != SH: continue
    b = os.path.basename(f)
    m = re.match(r'(.+?)-(\d{9,10})(?:-|\.)', b)
    if not m: continue
    r = x.get((m.group(1), m.group(2)))
    if not r: continue
    g = group(r)
    if not g: continue
    op = bz2.open if f.endswith('.bz2') else open
    try:
        raw = op(f, 'rb').read()
    except Exception: continue
    if not LUD.search(raw): continue
    rp = S.Replay(f); inl = False; cur = None; seen = set(); lastmsg = ''; stays = []
    for n, (ts, data) in enumerate(S.records(f)):
        rp.feed(data)
        if not inl and b'Fort Ludios' not in data: continue
        sr, l2 = status(rp.screen)
        here = l2.lstrip().startswith('Fort Ludios')
        if here and not inl:
            d = parse(l2); cur = dict(entry=d, ev={}, rations=[], golds=[], msgs=[], first_T=d['T'], gain=0, gmax=d['g'] or 0, gprev=d['g'] or 0, conds=[])
            stays.append(cur); inl = True
        if inl:
            top = ' '.join(rows(rp.screen)[:2]).strip()
            T = parse(l2)['T']
            if top and top != lastmsg:
                lastmsg = top
                if len(cur['msgs']) < 400: cur['msgs'].append((T, top[:110]))
                for k, p in PAT.items():
                    mm = p.search(top)
                    if not mm: continue
                    if k == 'ration': cur['rations'].append((T, mm.group(1), mm.group(2), top[:90]))
                    elif k == 'gold': cur['golds'].append((T, int(mm.group(1)), top[:60]))
                    else:
                        cur['ev'][k] = cur['ev'].get(k, 0) + 1
                        cur.setdefault('ex', {}).setdefault(k, top[:100])
            pl = parse(l2); cur['last'] = pl
            if pl['g'] is not None:
                if pl['g'] > cur['gprev']: cur['gain'] += pl['g'] - cur['gprev']
                cur['gprev'] = pl['g']; cur['gmax'] = max(cur['gmax'], pl['g'])
            for c in ('Lev', 'Fly', 'Ride', 'Burdened', 'Stressed', 'Strained', 'Blind', 'Conf', 'Stun'):
                if re.search(r'\b' + c + r'\b', l2) and c not in cur['conds']: cur['conds'].append(c)
            if not here and l2.strip():
                cur['exit'] = parse(l2); cur['to'] = l2.strip()[:30]; inl = False
    if stays:
        res[b] = dict(grp=g, role=r['role'], turns=int(r['turns']), death=r['death'], key=m.group(1) + '|' + m.group(2), stays=stays)
json.dump(res, open(OUT, 'w'))
print(SH, 'pieces with stays', len(res))
