#!/usr/bin/env python3
"""Replay ttyrecs and print the screen at sampled detections (spot checks).
usage: armorbuy_spot.py EVDIR LIBDIR OUT.txt NPROC [seed]
Families (detections): reluct, petpick (dungeon), altar flash, petpick after hero drop (arranged), wear before buy (shop try-on), theft pick.
Rejections: monster picks up armor (not a pet), hero drops armor with pet adjacent but no pet interaction afterwards."""
import sys, os, json, glob, re, random, multiprocessing
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armorbuy_lib as L
EVDIR, LIB, OUT, NP = sys.argv[1:5]; NP = int(NP); seed = int(sys.argv[5]) if len(sys.argv) > 5 else 2
sys.path.insert(0, LIB)
import events_extract as ee
RAW = os.path.expanduser('~/nao/events/raw'); CACHE = os.path.expanduser('~/nao/ttyrec-cache')
rnd = random.Random(seed)
ev = {}
for f in glob.glob(EVDIR + '/*.json'):
    d = json.load(open(f)); ev[(d['name'], d['start'])] = d
def petlike(s): return not re.match(r'^(?:The|A|An|It|You|Invisible|This|That)\b', s.strip())
fam = {k: [] for k in ('reluct', 'petpick_dungeon', 'altar_flash', 'petpick_after_drop', 'shop_try_on', 'monster_pick', 'drop_pet_adj_nofollow')}
for g, d in ev.items():
    if g[0] in ('Jamiro', 'rsa', 'recuerdo', 'Hamfist'): continue
    E = d['events']
    for i, e in enumerate(E):
        if e['ev'] == 'reluct' and petlike(e['subj']) and L.is_armor(e['item']): fam['reluct'].append((g, e, 'reluctantly'))
        elif e['ev'] == 'petpick' and petlike(e['subj']):
            pre = [x for x in E if x['ev'] == 'drop' and L.stem(x['item']) == L.stem(e['item']) and 0 <= e['t'] - x['t'] <= 100]
            (fam['petpick_after_drop'] if pre else fam['petpick_dungeon']).append((g, e, 'picks up'))
        elif e['ev'] == 'petpick': fam['monster_pick'].append((g, e, 'picks up'))
        elif e['ev'] == 'flash' and e.get('arm'): fam['altar_flash'].append((g, e, 'flash as'))
        elif e['ev'] == 'bought' and 'being worn' in e['item']: fam['shop_try_on'].append((g, e, 'You bought'))
        elif e['ev'] == 'drop' and any(abs(a) <= 1 and abs(b) <= 1 for a, b in e['pets']):
            st = L.stem(e['item'])
            if not any(x['ev'] in ('petpick', 'reluct') and 0 <= x['t'] - e['t'] <= 60 for x in E): fam['drop_pet_adj_nofollow'].append((g, e, 'You drop'))
want = {'reluct': 3, 'petpick_dungeon': 3, 'altar_flash': 2, 'petpick_after_drop': 4, 'shop_try_on': 3, 'monster_pick': 5, 'drop_pet_adj_nofollow': 5}
jobs = []
for k, n in want.items():
    rnd.shuffle(fam[k]); 
    for g, e, pat in fam[k][:n]: jobs.append((k, g, e, pat))
def piece_for(g, t):
    for f in glob.glob(RAW + '/%s-%s*.jsonl' % g):
        with open(f) as fh: h = json.loads(fh.readline())
        if h.get('first_T') is not None and h['first_T'] - 2 <= t <= h['last_T'] + 2:
            base = h['file']
            for c in (base, base + '.bz2'):
                p = os.path.join(CACHE, c)
                if os.path.exists(p): return p
    return None
def do(job):
    k, g, e, pat = job; p = piece_for(g, e['t'])
    if not p: return (k, g, e, 'no ttyrec piece found')
    ctx = ee.Ctx(); got = None
    for ts, chunk in ee.records(p):
        ctx.stream.feed(chunk)
        if 22 in ctx.screen.dirty or 23 in ctx.screen.dirty: ctx.status()
        if 0 in ctx.screen.dirty:
            r0 = ctx.line(0)
            if re.search(pat, r0) and ctx.T is not None and abs(ctx.T - e['t']) <= 2:
                ctx.find_hero()
                hx, hy = ctx.hero if ctx.hero else (40, 10)
                y0 = max(1, hy - 4); y1 = min(21, hy + 4); x0 = max(0, hx - 30); x1 = min(80, hx + 30)
                rows = [ctx.line(y)[x0:x1].rstrip() for y in range(y0, y1 + 1)]
                got = {'row0': r0.rstrip(), 'rows': rows, 'status': [ctx.line(22).rstrip(), ctx.line(23).rstrip()], 'hero': ctx.hero, 'T': ctx.T}
                break
        ctx.screen.dirty.clear()
    return (k, g, e, got)
if __name__ == '__main__':
    with multiprocessing.Pool(NP) as pool: out = pool.map(do, jobs)
    with open(OUT, 'w') as fh:
        for k, g, e, got in out:
            fh.write('=' * 74 + '\n%s | %s|%s | T%s Dlvl %s | %s %s\n' % (k, g[0], g[1], e['t'], e['d'], e['ev'], (e.get('subj', '') + ' ' + e.get('item', ''))[:70]))
            if isinstance(got, dict):
                fh.write(got['row0'] + '\n'); fh.write('\n'.join(got['rows']) + '\n'); fh.write('\n'.join(got['status']) + '\n')
            else: fh.write(str(got) + '\n')
    print(len(out), 'spot checks written')
