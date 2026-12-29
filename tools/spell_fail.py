#!/usr/bin/env python3
"""Force bolt failures before 10k (teleport #3956): the Fail % the spell menu showed at each force bolt attempt,
and how often attempts failed, strong/ordinary NAO vs ybc; for ybc also the armor worn at each attempt (the
game record's kit "worn" timeline, read after play) and whether it is metal in the slots spell.c charges
(body armor, a helm other than the helm of brilliance, any shield, gloves, boots; a robe halves the body-armor
charge).  An attempt = a cast whose Pw drop was 5 (cast) or 2 ("You fail to cast the spell correctly": half
of 5), with the menu showing force bolt.
usage: spell_fail.py OUT.json ARMOR_MAT.json YBC_GAMES.jsonl COHORT=SCANDIR[:IDLIST] ..."""
import json, os, re, sys, glob, collections, bisect
TMAX = 10000
SLOT = {0: 'body armor', 1: 'shield', 2: 'helm', 3: 'gloves', 4: 'boots', 5: 'cloak', 6: 'shirt'}


def attempts(path):
    recs = [json.loads(l) for l in open(path)][1:]
    out = []
    for i, r in enumerate(recs):
        if r['k'] != 'C' or r['t'] is None or r['t'] >= TMAX or r.get('fb_fail') is None: continue
        near = '  '.join(q['x'] for q in recs[max(0, i - 12):i + 12] if q['k'] == 'm' and q['t'] is not None and r['t'] <= q['t'] <= r['t'] + 2)
        failed = 'fail to cast the spell correctly' in near
        if failed and r['drop'] in (2, 3): out.append((r['t'], r['fb_fail'], True))
        elif not failed and r['drop'] == 5 and re.search(r'The spell (?:hits|misses)|Boing!|In what direction\?', near): out.append((r['t'], r['fb_fail'], False))
    return out


def band(f):
    return '0%' if f == 0 else '1-9%' if f < 10 else '10-24%' if f < 25 else '25-49%' if f < 50 else '50%+'


def main():
    outp, matp, gamesp = sys.argv[1:4]
    MAT = json.load(open(matp))
    res = {}
    worn = {}
    for l in open(gamesp):
        g = json.loads(l)
        tl = [(k[0], k[2]) for k in g['analysis']['kit'] if k[1] == 'worn']
        worn[str(g['seed'])] = tl
    for arg in sys.argv[4:]:
        coh, _, rest = arg.partition('=')
        d, _, idl = rest.partition(':')
        ids = set(l.strip() for l in open(idl)) if idl else None
        files = [f for f in glob.glob(d + '/*.jsonl') if ids is None or os.path.basename(f)[:-6] in ids]
        A = collections.Counter(); B = collections.defaultdict(collections.Counter); W = collections.defaultdict(collections.Counter)
        for f in files:
            seed = os.path.basename(f).split('.')[0]
            tl = worn.get(seed) if coh == 'ybc' else None
            ts = [t for t, _ in tl] if tl else None
            for t, sf, failed in attempts(f):
                A['attempts'] += 1; A['failed'] += failed
                B[band(sf)]['attempts'] += 1; B[band(sf)]['failed'] += failed
                if tl:
                    j = bisect.bisect_right(ts, t) - 1
                    items = [e.split('/') for e in tl[j][1].split(';') if e] if j >= 0 else []
                    metal = []
                    robe = any(x[1] == 'robe' for x in items)
                    for x in items:
                        if not x[0].isdigit() or int(x[0]) not in SLOT: continue
                        m = MAT.get(x[1]); sl = SLOT[int(x[0])]
                        if sl == 'shield': metal.append('shield:' + x[1])
                        elif m and m['metal'] and sl in ('body armor', 'helm', 'gloves', 'boots') and x[1] != 'helm of brilliance':
                            metal.append(sl + ':' + x[1])
                    key = '+'.join(sorted(m_.split(':')[0] for m_ in metal)) or 'none'
                    W[key]['attempts'] += 1; W[key]['failed'] += failed
                    for m_ in metal: W['item ' + m_]['attempts'] += 1; W['item ' + m_]['failed'] += failed
                    if robe: W['robe worn']['attempts'] += 1; W['robe worn']['failed'] += failed
        res[coh] = {'attempts': A['attempts'], 'failed': A['failed'],
                    'by_shown_fail': {k: dict(v) for k, v in sorted(B.items())},
                    'shown_fail_share': {k: round(100 * v['attempts'] / max(1, A['attempts']), 1) for k, v in sorted(B.items())},
                    'by_metal_worn': {k: dict(v) for k, v in sorted(W.items(), key=lambda kv: -kv[1]['attempts'])}}
    json.dump(res, open(outp, 'w'), indent=1)
    print(json.dumps(res, indent=1)[:5000])


if __name__ == '__main__':
    main()
