#!/usr/bin/env python3
"""Second batch of farming detectors plus a same-text burst scan.

usage: extras_farms2.py RAWDIR XLOG OUT.json
"""
import json, os, re, sys, glob, collections, random
random.seed(11)
DET = {
 'sac_consumed': re.compile(r'Your sacrifice (?:is consumed in a (?:flash of light|plume of smoke|burst of flame)|collapses into a cloud|disappears)'),
 'sac_hopeful': re.compile(r'You have a hopeful feeling\.'),
 'sac_reconcile': re.compile(r'You have a feeling of reconciliation\.'),
 'sac_clover': re.compile(r'glimpse a four-leaf clover'),
 'gem_grateful': re.compile(r'gratefully accepts your gift\.'),
 'gem_hesitant': re.compile(r'hesitatingly accepts your gift\.'),
 'gem_gracious': re.compile(r'graciously accepts your gift\.'),
 'gem_junk': re.compile(r'is not interested in your junk\.'),
 'more_experienced': re.compile(r'You feel more experienced\.'),
 'theft': re.compile(r'steals [\w ,+-]+!|You gladly hand over|Your purse feels lighter|charms you'),
 'vault_guard': re.compile(r"Suddenly one of the Vault's \w+ enters!"),
 'sink_kick': re.compile(r'Klunk!|ooze gushes up from the drain|dish washer returns'),
 'earth_scroll': re.compile(r'avalanche of boulders materialize|rumbles (?:around|above) you'),
 'corpse_eaten': re.compile(r'You finish eating the ([\w\' -]+?) corpse'),
 'intrinsic': re.compile(r'You feel (?:especially )?healthy\.|a strange mental acuity|in touch with the cosmos|a momentary chill|full of hot air|wide awake|grounded in reality|health currently feels amplified'),
}
EPIS = {
 'repeated sacrifice (luck/gifts)': ('sac_consumed', 5, 1500),
 'gem throwing to unicorns': ('gem_any', 3, 500),
 'thief farming (steals)': ('theft', 3, 500),
 'sink kicking': ('sink_kick', 5, 300),
 'earth-scroll fort': ('earth_scroll', 2, 600),
 'corpse-eating loop (same species)': None,  # handled separately
 'intrinsic-eating loop': ('intrinsic', 3, 1000),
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
def episodes(pts, n, w):
    out = []; i = 0
    while i < len(pts):
        j = i
        while j + 1 < len(pts) and pts[j + 1][1] == pts[i][1] and pts[j + 1][0] - pts[i][0] <= w: j += 1
        if j - i + 1 >= n: out.append((pts[i][0], pts[j][0], j - i + 1, pts[i][1])); i = j + 1
        else: i += 1
    return out
def norm(t):
    t = re.sub(r'\d+', '#', t); t = re.sub(r'[│─┌┐└┘]+', ' ', t); return re.sub(r'\s+', ' ', t).strip()[:46]
def main():
    rawdir, xlogp, outp = sys.argv[1:4]
    x = load_xlog(xlogp)
    games = collections.defaultdict(list)
    for f in glob.glob(os.path.join(rawdir, '*.jsonl')):
        m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
        if m: games[(m.group(1), m.group(2))].append(f)
    R = {'groups': collections.Counter(), 'obs': collections.Counter(), 'gdet': collections.defaultdict(lambda: collections.defaultdict(int)),
         'cnt': collections.defaultdict(collections.Counter), 'eps': collections.defaultdict(list), 'samples': collections.defaultdict(list),
         'wraith': [], 'species': [], 'bursts': []}
    for k, fs in games.items():
        r = x.get(k); g = group(r) if r else None
        if not g: continue
        obs = 0; M = []; seen_pf = {}
        for f in fs:
            pf = os.path.basename(f)
            for l in open(f):
                try: e = json.loads(l)
                except Exception: continue
                if e['k'] == 'H':
                    if e.get('first_T') is not None and e.get('last_T') is not None and 0 <= e['last_T'] - e['first_T'] < 300000: obs += e['last_T'] - e['first_T']
                elif e['k'] == 'm' and e.get('t') is not None and e['t'] < 300000: M.append((e['t'], e.get('d'), e['x'], pf))
        if obs < 1000: continue
        R['groups'][g] += 1; R['obs'][g] += obs
        M.sort(key=lambda z: z[0]); gid = k[0] + '-' + k[1]
        seen = set(); hits = collections.defaultdict(list); species = collections.defaultdict(list)
        for i, (t, d, text, pf) in enumerate(M):
            for name, rx in DET.items():
                mm = rx.search(text)
                if not mm: continue
                if (name, t) in seen: continue
                seen.add((name, t)); hits[name].append((t, d))
                if name == 'corpse_eaten': species[mm.group(1)].append((t, d))
                if name == 'more_experienced':
                    ctx = ' '.join(z[2] for z in M[max(0, i - 25):i])
                    if 'wraith corpse' in ctx: hits['wraith_level'].append((t, d))
                if len(R['samples'][name]) < 300: R['samples'][name].append((pf, t, text[:110]))
        for name, hs in hits.items():
            R['cnt'][g][name] += len(hs); R['gdet'][g][name] += 1
        for name, hs in [(n, hits[n]) for n in ('gem_grateful', 'gem_hesitant', 'gem_gracious', 'gem_junk')]: pass
        gem = sorted(hits['gem_grateful'] + hits['gem_hesitant'] + hits['gem_gracious'] + hits['gem_junk'])
        if gem: R['cnt'][g]['gem_any'] += len(gem); R['gdet'][g]['gem_any'] += 1
        for en, spec in EPIS.items():
            if spec is None: continue
            dn, n, w = spec
            pts = gem if dn == 'gem_any' else sorted(p for p in hits.get(dn, []) if p[1] is not None)
            pts = [p for p in pts if p[1] is not None]
            for ep in episodes(pts, n, w): R['eps'][en].append((g, gid, ep))
        for sp, pts in species.items():
            pts = [p for p in pts if p[1] is not None]
            for ep in episodes(sorted(pts), 6, 1000): R['eps']['corpse-eating loop (same species)'].append((g, gid, ep + (sp,)))
        wr = [p for p in hits.get('wraith_level', [])]
        if wr: R['wraith'].append((g, gid, len(wr)))
        # same-text bursts: identical normalized text on one level within 300 turns (distinct turns)
        by = collections.defaultdict(list)
        for t, d, text, pf in M:
            if d is None: continue
            if text.startswith('What do you want') or '--More--' in text or text.startswith('You see here'): continue
            by[(d, norm(text))].append(t)
        for (d, nt), ts in by.items():
            ts = sorted(set(ts))
            if len(ts) < 12 or len(nt) < 6: continue
            i = 0; best = (0, 0, 0)
            for j in range(len(ts)):
                while ts[j] - ts[i] > 300: i += 1
                if j - i + 1 > best[0]: best = (j - i + 1, ts[i], ts[j])
            if best[0] >= 12: R['bursts'].append((best[0], g, gid, d, best[1], best[2], nt))
    R['bursts'].sort(reverse=True)
    out = {'groups': dict(R['groups']), 'obs': dict(R['obs']), 'cnt': {g: dict(v) for g, v in R['cnt'].items()},
           'gdet': {g: dict(v) for g, v in R['gdet'].items()}, 'eps': dict(R['eps']),
           'samples': {n: random.sample(v, min(10, len(v))) for n, v in R['samples'].items()},
           'wraith': R['wraith'], 'bursts': R['bursts'][:400]}
    json.dump(out, open(outp, 'w'), default=list)
    print(out['groups'], out['obs'])
if __name__ == '__main__': main()
