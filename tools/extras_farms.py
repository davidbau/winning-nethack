#!/usr/bin/env python3
"""Count farming-style behaviours in the event raw logs.

usage: extras_farms.py RAWDIR XLOG OUT.json
"""
import json, os, re, sys, glob, collections, random
random.seed(7)

DET = {
 'were_summon': re.compile(r'summons help!'),
 'were_hemmed': re.compile(r'You feel hemmed in\.'),
 'were_none': re.compile(r'But none comes\.'),
 'hero_were_call': re.compile(r'You call upon your brethren for help!'),
 'nurse_round': re.compile(r"hits!\s+\(I hope you don't mind\.\)"),
 'egg_hatch': re.compile(r'You see .{2,40} hatch\.|(?:drop|drops) (?:out of|from) your pack|drops? from your pack!|writhes? out of your pack'),
 'egg_lay': re.compile(r'You (?:lay|spawn) an egg\.'),
 'pudding_split': re.compile(r'divides as you hit it'),
 'pray': re.compile(r'You begin praying to'),
 'fountain_quaff': re.compile(r'Drink from the fountain\?'),
 'unicorn_gift': re.compile(r'(?:gratefully|graciously|hesitatingly) accepts your gift'),
 'charged': re.compile(r'You feel charged up!'),
 'kill': re.compile(r'\bYou (?:kill|destroy)\b'),
}
ROOMS = {
 'zoo': re.compile(r"Welcome to David's treasure zoo!"),
 'throne room': re.compile(r'You enter an opulent(?: throne)? room!'),
 'leprechaun hall': re.compile(r'You enter a leprechaun hall!'),
 'graveyard': re.compile(r'You have an uncanny feeling\.\.\.'),
 'beehive': re.compile(r'You enter a giant beehive!'),
 'cockatrice nest': re.compile(r'You enter a disgusting nest!'),
 'anthole': re.compile(r'You enter an anthole!'),
 'barracks': re.compile(r'You enter a military barracks!'),
}
WEAR_OFF = re.compile(r'You were wearing|You finish taking off|You are no longer wearing')
EPIS = {  # name -> (detector, min count, window turns)
 'werebeast summon farm': ('were_summon', 4, 300),
 'nurse dancing': ('nurse_round', 5, 100),
 'egg hatching bursts': ('egg_hatch', 3, 500),
 'pudding farm': ('pudding_split', 10, 300),
 'repeated prayer': ('pray', 3, 3000),
 'fountain quaffing': ('fountain_quaff', 5, 500),
 'gems to unicorns': ('unicorn_gift', 3, 500),
 'charging loop': ('charged', 3, 500),
}

def load_xlog(p):
    x = {}
    for line in open(p, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in r: x[(r['name'], r['starttime'])] = r
    return x
def group(r):
    if r['death'] == 'ascended': return 'ascended'
    a = r.get('achieveX', '')
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r.get('maxlvl', 0)) >= 20: return 'near'
    return None

def episodes(ts, n, w):
    """greedy: group sorted (t,d) points; an episode = >=n points on one level each within w turns of the first."""
    out = []; i = 0
    while i < len(ts):
        j = i
        while j + 1 < len(ts) and ts[j + 1][1] == ts[i][1] and ts[j + 1][0] - ts[i][0] <= w: j += 1
        if j - i + 1 >= n: out.append((ts[i][0], ts[j][0], j - i + 1, ts[i][1])); i = j + 1
        else: i += 1
    return out

def main():
    rawdir, xlogp, outp = sys.argv[1:4]
    x = load_xlog(xlogp)
    games = collections.defaultdict(list)
    for f in glob.glob(os.path.join(rawdir, '*.jsonl')):
        m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
        if m: games[(m.group(1), m.group(2))].append(f)
    res = {'groups': collections.Counter(), 'obs': collections.Counter(), 'det': collections.defaultdict(collections.Counter),
           'gamesdet': collections.defaultdict(lambda: collections.defaultdict(set)),
           'episodes': collections.defaultdict(list), 'rooms': collections.defaultdict(list), 'samples': collections.defaultdict(list),
           'scum': [], 'nurse': []}
    for k, fs in games.items():
        r = x.get(k)
        if not r: continue
        g = group(r)
        if not g: continue
        obs = 0; M = []; L = []
        for f in fs:
            for l in open(f):
                try: e = json.loads(l)
                except Exception: continue
                if e['k'] == 'H':
                    if e.get('first_T') is not None and e.get('last_T') is not None and 0 <= e['last_T'] - e['first_T'] < 300000: obs += e['last_T'] - e['first_T']
                elif e['k'] == 'm' and e.get('t') is not None and e['t'] < 300000: M.append((e['t'], e.get('d'), e['x'], e.get('hp'), e.get('mhp'), e.get('xl'), os.path.basename(f)))
                elif e['k'] == 'L' and e.get('t') is not None and e['t'] < 300000: L.append((e['t'], tuple(e['from']), tuple(e['to'])))
        if obs < 1000: continue
        res['groups'][g] += 1; res['obs'][g] += obs
        M.sort(key=lambda z: z[0])
        seen = set(); hits = collections.defaultdict(list)
        for t, d, text, hp, mhp, xl, pf in M:
            for name, rx in DET.items():
                if rx.search(text):
                    key = (name, t)
                    if key in seen: continue
                    seen.add(key); hits[name].append((t, d, hp, mhp, xl))
                    if name != 'kill' and len(res['samples'][name]) < 400: res['samples'][name].append((pf, t, text[:120]))
        for name, hs in hits.items():
            res['det'][g][name] += len(hs); res['gamesdet'][g][name].add(k[0] + '-' + k[1])
        # episodes
        for en, (dn, n, w) in EPIS.items():
            pts = [(t, d) for t, d, *_ in hits.get(dn, []) if d is not None]
            for ep in episodes(pts, n, w): res['episodes'][en].append((g, k[0], k[1], ep))
        # nurse details
        pts = [(t, d) for t, d, *_ in hits.get('nurse_round', []) if d is not None]
        for ep in episodes(pts, 5, 100):
            mm = [h for h in hits['nurse_round'] if ep[0] <= h[0] <= ep[1]]
            a, b = mm[0], mm[-1]
            off = any(WEAR_OFF.search(m[2]) for m in M if ep[0] - 80 <= m[0] <= ep[0])
            res['nurse'].append((g, k[0], ep, a[3], b[3], a[2], b[2], off, a[4]))
        # special rooms: entry then kills on that level until level change
        ents = []
        for t, d, text, hp, mhp, xl, pf in M:
            for rn, rx in ROOMS.items():
                if rx.search(text): ents.append((t, d, rn, xl))
        seen_r = set()
        for t, d, rn, xl in ents:
            if (d, rn, t // 100) in seen_r: continue
            seen_r.add((d, rn, t // 100))
            nxt = [lt for lt, fr, to in L if lt > t]
            end = min(nxt) if nxt else t + 2000
            kills = len({h[0] for h in hits.get('kill', []) if t <= h[0] <= min(end, t + 3000)})
            res['rooms'][rn].append((g, k[0], t, d, xl, kills))
        # stair scumming: A->B->A->B ... >= 8 transitions within 600 turns
        Ls = sorted(L)
        i = 0
        while i < len(Ls):
            pair = frozenset((Ls[i][1], Ls[i][2])); j = i
            while j + 1 < len(Ls) and frozenset((Ls[j + 1][1], Ls[j + 1][2])) == pair and Ls[j + 1][0] - Ls[i][0] <= 600: j += 1
            if j - i + 1 >= 8: res['scum'].append((g, k[0], Ls[i][0], j - i + 1, sorted(str(p) for p in pair))); i = j + 1
            else: i += 1
    out = {'groups': dict(res['groups']), 'obs': dict(res['obs']),
           'det': {g: dict(v) for g, v in res['det'].items()},
           'gamesdet': {g: {n: len(s) for n, s in v.items()} for g, v in res['gamesdet'].items()},
           'episodes': {en: v for en, v in res['episodes'].items()}, 'rooms': dict(res['rooms']),
           'samples': {n: random.sample(v, min(10, len(v))) for n, v in res['samples'].items()},
           'scum': res['scum'], 'nurse': res['nurse']}
    json.dump(out, open(outp, 'w'), default=list)
    print(out['groups'], out['obs'])

if __name__ == '__main__': main()
