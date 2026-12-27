#!/usr/bin/env python3
"""Part B: fountains and sinks seen (by glyph) versus interacted with.

usage: optional_fs.py FEATDIR RAWDIR LEDGERDIR OUT.json
Unit = (game, level key loc, cell x, y).  A cell is SEEN when optional_replay.py drew a '{' there in the right colour,
WALKED when the hero's cursor stood on it, and INTERACTED when a quaff/dip/sink message is logged with the hero on the
cell (sink kicks: hero within one cell).  Also per level (game, loc): any feature seen, any interaction.
"""
import bisect, collections, glob, json, os, re, sys
FEAT, RAW, LED, OUT = sys.argv[1:5]
FQ = re.compile(r'Drink from the fountain\?')
FD = re.compile(r'(?:Dip|dip) .*into the fountain\?')
FR = re.compile(r'This (?:tepid|cool) water|cool draught refreshes|water moccasin|water demon|water nymph|Far below you, you see coins glistening|Grateful for .* release|A freezing mist rises|From the murky depths, a hand reaches up|The fountain disappears|The fountain dries up|You wash your .* in the fountain')
SQ = re.compile(r'Drink from the sink\?')
SD = re.compile(r'(?:Dip|dip) .*into the sink\?')
SR = re.compile(r'You drop .* down the drain|The sink glows|Eek!  There|You find a ring in the sink|Some dirty water backs up|The sink seems quite dirty|You pour .* down the drain|You wash your .* in the sink|a hand reaches up\.\.\. --oops--|You hear the ring bouncing')
SK = re.compile(r'Klunk!')
EXC = re.compile(r'(?:Dip|dip) .*long sword.* into the fountain\?|From the murky depths, a hand reaches up to bless the sword|A freezing mist rises')

def key(f):
    m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
    return (m.group(1), m.group(2)) if m else None
meta = {}
for f in glob.glob(LED + '/*.json'):
    d = json.load(open(f)); meta[(d['name'], str(d['start']))] = d
rawf = collections.defaultdict(list); featf = collections.defaultdict(list)
for f in sorted(glob.glob(RAW + '/*.jsonl')):
    k = key(f)
    if k: rawf[k].append(f)
for f in sorted(glob.glob(FEAT + '/*.json')):
    k = key(f)
    if k: featf[k].append(f)

units = []; games = {}
for k, files in rawf.items():
    d = meta.get(k)
    if not d: continue
    kind = 'ascended' if d['kind'] in ('asc', 'ascended') else 'ordinary' if d['kind'] == 'ordinary' else 'near'   # 'ordinary': ordinary_fs_run.sh
    ts = []; xls = []; inter = collections.defaultdict(list)   # (loc,kind,x,y) -> list of (t, type, text)
    exc = []; sinkkick = []
    for f in files:
        for line in open(f):
            try: e = json.loads(line)
            except Exception: continue
            if e.get('k') != 'm' or e.get('t') is None or e.get('loc') is None: continue
            ts.append(e['t']); xls.append(e.get('xl'))
            x = e['x']; hero = e.get('hero'); loc = e['loc']
            if EXC.search(x): exc.append((e['t'], e.get('xl'), x[:80]))
            if not hero: continue
            hx, hy = hero
            for typ, rx in (('quaff', FQ), ('dip', FD), ('result', FR)):
                if rx.search(x): inter[(loc, 'fountain', hx, hy)].append((e['t'], typ, x[:80]))
            for typ, rx in (('quaff', SQ), ('dip', SD), ('result', SR)):
                if rx.search(x): inter[(loc, 'sink', hx, hy)].append((e['t'], typ, x[:80]))
            if SK.search(x): sinkkick.append((loc, hx, hy, e['t'], x[:60]))
    feats = {}; stood = collections.defaultdict(list)
    for f in featf.get(k, []):
        j = json.load(open(f))
        for loc, dl, kd, x, y, t, fg, nT, lT in j['feats']:
            if t is None: continue
            kk = (loc, kd, x, y)
            if kk not in feats: feats[kk] = [loc, dl, t, fg, nT]
            else:
                feats[kk][4] += nT
                if t < feats[kk][2]: feats[kk][2] = t
        for loc, kd, x, y, t in j['stood']: stood[(loc, kd, x, y)].append(t)
    # sink kicks count for a sink cell within one step of the hero
    for kk in list(feats):
        if kk[1] == 'sink':
            for loc, hx, hy, t, x in sinkkick:
                if loc == kk[0] and abs(hx - kk[2]) <= 1 and abs(hy - kk[3]) <= 1: inter[kk].append((t, 'kick', x))
    tx = sorted(zip(ts, xls), key=lambda z: z[0])
    tt = [a for a, b in tx]
    for kk, (loc, dl, t, fg, nT) in feats.items():
        if t is None or nT < 3: continue
        i = bisect.bisect_left(tt, t); xl = None
        for j in range(max(0, i - 3), min(len(tx), i + 4)):
            if tx[j][1] is not None: xl = tx[j][1]; break
        iv = inter.get(kk, [])
        units.append(dict(game=k[0], start=k[1], kind=kind, role=d.get('role'), loc=loc, d=dl, feat=kk[1], x=kk[2], y=kk[3], first_T=t, xl=xl,
                          walked=bool(stood.get(kk)), nT=nT, inter=sorted({typ for _, typ, _ in iv}), n_inter=len(iv), texts=[z[2] for z in iv[:3]]))
    games[k] = dict(kind=kind, role=d.get('role'), exc=exc, pieces=len(featf.get(k, [])))
json.dump({'units': units, 'games': {'|'.join(k): v for k, v in games.items()}}, open(OUT, 'w'))
print(len(units), 'seen features in', len(games), 'games')
