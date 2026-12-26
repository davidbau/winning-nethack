#!/usr/bin/env python3
"""For every livelog milestone of every game, attach the nearest raw message record (depth, hp, max hp, ac, xl).

usage: late2_milestones.py TIMELINE_JSON RAWDIR OUT_JSONL

A milestone is a livelog event (entered Gehennom, killed a demon lord, Vlad, Wizard, Candelabrum, Book, invocation, Amulet,
planes ...).  The livelog turn is exact; the nearest raw record within TOL turns (default 150) gives the screen state, so
only games whose recording covers that turn get a state.  dt is the distance in turns (0 = same turn).
"""
import json, os, re, sys, glob, collections

TOL = 150
KEEP = {'entered_gehennom', 'killed_asmodeus', 'killed_juiblex', 'killed_baalzebub', 'killed_orcus', 'killed_yeenoghu',
        'killed_demogorgon', 'killed_dispater', 'killed_geryon', 'vlad', 'candelabrum', 'book', 'bell', 'invocation', 'priest',
        'amulet', 'planes', 'plane_earth', 'plane_air', 'plane_fire', 'plane_water', 'astral', 'wizard_kill', 'rider_kill',
        'lifesave', 'ascended', 'medusa', 'croesus'}


def main():
    tl = json.load(open(sys.argv[1])); rawdir = sys.argv[2]; out = open(sys.argv[3], 'w')
    files = collections.defaultdict(list)
    for f in glob.glob(os.path.join(rawdir, '*.jsonl')):
        m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
        if m: files[m.group(1) + '|' + m.group(2)].append(f)
    for key, g in tl.items():
        recs = []
        for f in files.get(key, []):
            for l in open(f):
                try: e = json.loads(l)
                except Exception: continue
                if e.get('k') == 'm' and e.get('t') is not None and e.get('hp') is not None:
                    recs.append((e['t'], e.get('d'), e.get('loc'), e.get('hp'), e.get('mhp'), e.get('ac'), e.get('xl'), e.get('hg')))
        recs.sort(key=lambda r: r[0])
        ts = [r[0] for r in recs]
        import bisect
        for t, tag, info in g['ev']:
            if tag not in KEEP: continue
            row = dict(game=key, kind=g['kind'], name=g['name'], role=g['role'], tag=tag, t=t, info=str(info)[:60])
            if recs:
                i = bisect.bisect_left(ts, t)
                best = None
                for j in (i - 1, i):
                    if 0 <= j < len(recs):
                        dt = abs(recs[j][0] - t)
                        if best is None or dt < best[0]: best = (dt, recs[j])
                if best and best[0] <= TOL:
                    r = best[1]
                    row.update(dt=best[0], d=r[1], loc=r[2], hp=r[3], mhp=r[4], ac=r[5], xl=r[6], hg=r[7])
            out.write(json.dumps(row) + '\n')
    out.close()


if __name__ == '__main__':
    main()
