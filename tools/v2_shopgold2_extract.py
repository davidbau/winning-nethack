#!/usr/bin/env python3
# v2 copy of shopgold2_extract.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Shop events per game for the loop-free redo.  Runs on quadro.
Reads ~/nao/events/raw/<name>-<start>*.jsonl and ~/nao/events/gold/games/*.json (kind, name, start).
Writes ~/nao/events/shopgold2/events.json: {game: {kind, name, start, obs_by_d, ev: [...]}}
Event types: buy, buybag, sell, sellbag, cradd, crred, stole.  Each has t, d, xl, shop, text, amt."""
import glob, json, os, re, collections, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.expanduser('~/nao/events/v2/rawNs'); GAMES = os.path.expanduser('~/nao/events/v2/gold/games')
OUT = os.path.expanduser('~/nao/events/v2/shopgold2'); os.makedirs(OUT, exist_ok=True)
BOUGHT = re.compile(r'You bought (.+?) for (\d+) gold piece')
BAG = re.compile(r'the contents of |and its contents')
SOLD = re.compile(r'You sold (.+?) for (\d+) gold piece')
CRADD = re.compile(r'(?:(\d+) zorkmids added to your credit|You have established (\d+)\s*zorkmids credit)')
CRRED = re.compile(r'Your credit is reduced by (\d+)')
STOLE = re.compile(r'You stole (\d+) (?:zorkmids|gold pieces?) worth of merchandise')
GREET = re.compile(r"[Ww]elcome(?: again)? to ([A-Z][^!]*?'s [^!]*?)!")
NOTSHOP = re.compile(r'treasure zoo|temple|vault|Delphi|Fort|graveyard|beehive|barracks|throne|court|swamp|morgue|zoo', re.I)

def band(d):
    return None if d is None else '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15+'

def main():
    meta = {}
    for f in glob.glob(GAMES + '/*.json'):
        d = json.load(open(f)); meta[(d['name'], str(d['start']))] = 'ascended' if d['kind'] in ('asc', 'ascended') else 'near'
    out = {}
    for (name, start), kind in sorted(meta.items()):
        obs = collections.Counter(); ev = []; seen = set()
        pieces = []
        for f in glob.glob('%s/%s-%s*.jsonl' % (RAW, name, start)):
            hdr = None; M = []
            for l in open(f):
                try: r = json.loads(l)
                except Exception: continue
                if r.get('k') == 'H': hdr = r
                elif r.get('k') == 'm' and r.get('t') is not None: M.append(r)
            pieces.append(((hdr or {}).get('first_T') or 0, M))
        pieces.sort(key=lambda z: z[0])
        for _, M in pieces:
            gi = [i for i, r in enumerate(M) if r.get('g') is not None]
            for a, b in zip(gi, gi[1:]):
                gp = M[b]['t'] - M[a]['t']
                if 0 <= gp <= 300 and M[a].get('d') is not None: obs[M[a]['d']] += gp
            shop = None; shopd = None
            for m in M:
                x = m['x']; key = (m['t'], x[:60])
                if key in seen: continue
                seen.add(key)
                g = GREET.search(x)
                if g and not NOTSHOP.search(g.group(1)): shop = g.group(1); shopd = m['d']
                sh = shop if shopd == m['d'] else None
                base = dict(t=m['t'], d=m['d'], xl=m['xl'], shop=sh)
                for b in BOUGHT.finditer(x):
                    bag = bool(BAG.search(x[b.start():b.end() + 30]))
                    ev.append(dict(base, ty='buybag' if bag else 'buy', text=b.group(1), amt=int(b.group(2))))
                for s in SOLD.finditer(x):
                    bag = bool(re.match(r'the contents of|.*and its contents', s.group(1)))
                    ev.append(dict(base, ty='sellbag' if bag else 'sell', text=s.group(1), amt=int(s.group(2))))
                for c in CRADD.finditer(x):
                    ev.append(dict(base, ty='cradd', text='', amt=int(c.group(1) or c.group(2))))
                for c in CRRED.finditer(x):
                    ev.append(dict(base, ty='crred', text='', amt=int(c.group(1))))
                for c in STOLE.finditer(x):
                    ev.append(dict(base, ty='stole', text='', amt=int(c.group(1))))
        out[name + '|' + start] = dict(kind=kind, name=name, start=start, obs_by_d=dict(obs), ev=ev)
    json.dump(out, open(OUT + '/events.json', 'w'))
    print(len(out), 'games', sum(len(v['ev']) for v in out.values()), 'events')
main()
