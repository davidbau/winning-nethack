#!/usr/bin/env python3
"""Which floor armor the player met and what became of it (teleport #4179), from tools/floor_armor_scan.py.

Per piece (a recording, or one ybc game), each `[` cell first drawn on a level is followed until the game ends:
- stood on: the hero later stood on that square (the game then lists what is there, so the piece is named);
- picked up: while or after the hero stood there, a pick-up row ("x - ...") printed before the `[` left the map;
- passed by: never stood on.
For ybc games with armor trace lines (scripts/ybc-armor-slot-census.py's extract format), a passed-by `[` is
split further: walked toward by an armor router (fetch-armor, armor-scout, gear-pile) or never routed; a
stood-on `[` left behind is split into judged and declined (decline-armor-pickup) or left unjudged.
Grouped by group (ascended, near, ordinary, ybc), role and depth band of the level; also per level visited
and per 1,000 turns observed.

usage: floor_armor_analyze.py NAO_SCANDIR YBC_SCANDIR OUT.json [YBC_PANEL_DIR=TRACE_EXTRACT ...]
  TRACE_EXTRACT: grep -H of the ybc trace lines fetch-armor, armor-scout, gear-pile, decline-armor-pickup.
  NAO pieces are the tty pieces of combat_analyze.cohort_pieces(); ybc roles come from each panel's games.jsonl.
"""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_analyze as ca

PICK = re.compile(r'^[a-zA-Z$] - ')
BANDS = (('Dlvl 1-4', 1, 4), ('Dlvl 5-9', 5, 9), ('Dlvl 10-14', 10, 14), ('Dlvl 15+', 15, 999))
COLNO = 80


def band(d):
    for name, lo, hi in BANDS:
        if d is not None and lo <= d <= hi: return name
    return None


ROUTE_KINDS = ('fetch-armor', 'armor-scout', 'gear-pile')


def piece_stats(path, fetch_cells=None):
    """fetch_cells: for ybc, {'route': {dlvl: cells a router walked toward}, 'decline': {dlvl: cells whose
    armor ybc judged and declined}} (game cell index y*80+x), else None."""
    recs = [json.loads(l) for l in open(path)]
    hdr = recs[0]
    cells = {}          # (d, x, y) -> {'t', 'stood', 'picked'}
    hero = collections.defaultdict(list)   # d -> [(t, x, y)]
    stood_at = {}       # (d, x, y) -> last stand time
    levels = set()
    pending_pick = None
    for r in recs[1:]:
        k = r['k']
        if k == 'S':
            key = (r['d'], r['h'][0], r['h'][1])
            levels.add(r['d'])
            hero[r['d']].append((r['t'], r['h'][0], r['h'][1]))
            if key in cells and not cells[key]['picked']:
                cells[key]['stood'] = True
                pending_pick = key
            else:
                pending_pick = None
        elif k == 'A':
            for x, y in r['add']:
                cells.setdefault((r['d'], x, y), {'t': r['t'], 'stood': False, 'picked': False, 'pickrow': False})
            for x, y in r['del']:
                c = cells.get((r['d'], x, y))
                if c and c['stood'] and c['pickrow']: c['picked'] = True
        elif k == 'm' and pending_pick and PICK.match(r['x']):
            cells[pending_pick]['pickrow'] = True
    out = collections.defaultdict(collections.Counter)
    for (d, x, y), c in cells.items():
        b = band(d)
        if b is None: continue
        o = out[b]
        o['armor_drawn'] += 1
        if c['picked']: o['picked_up'] += 1
        cell = (y - 1) * COLNO + (x + 1)
        if c['stood']:
            o['stood_on'] += 1
            if fetch_cells is not None and not c['picked']:
                o['stood_declined' if cell in fetch_cells['decline'].get(d, ()) else 'stood_left_unjudged'] += 1
        else:
            o['passed_by'] += 1
            near = min((max(abs(hx - x), abs(hy - y)) for t, hx, hy in hero.get(d, ()) if t >= c['t']), default=99)
            o['passed_within_20' if near <= 20 else 'passed_beyond_20'] += 1
            if fetch_cells is not None:
                o['passed_routed' if cell in fetch_cells['route'].get(d, ()) else 'passed_never_routed'] += 1
    for d in levels:
        b = band(d)
        if b: out[b]['levels'] += 1
    turns = (hdr['last_T'] or 0) - (hdr['first_T'] or 0)
    return out, turns, sorted(l for l in levels if l is not None)


def fetch_targets(extract, seed, scan_path):
    """Router targets and declined squares by Dlvl: each trace line carries the turn and the cell; the Dlvl at
    that turn comes from the scan's hero squares."""
    lines = [l for l in extract.get(seed, []) if l[0] in ROUTE_KINDS + ('decline-armor-pickup',)]
    res = {'route': collections.defaultdict(set), 'decline': collections.defaultdict(set)}
    if not lines: return res
    dl = []
    for l in open(scan_path):
        r = json.loads(l)
        if r.get('k') == 'S': dl.append((r['t'], r['d']))
    j = 0
    for l in sorted(lines, key=lambda l: int(l[1])):
        t, cell = int(l[1]), int(l[2])
        while j + 1 < len(dl) and dl[j + 1][0] <= t: j += 1
        if dl: res['decline' if l[0] == 'decline-armor-pickup' else 'route'][dl[j][1]].add(cell)
    return res


def main(nao_dir, ybc_dir, outp, *panels):
    pieces = []
    for p in ca.cohort_pieces():
        f = os.path.join(nao_dir, p['id'] + '.jsonl')
        if os.path.exists(f): pieces.append((p['group'], p['role'], f, None))
    for spec in panels:
        pdir, extract_path = spec.split('=')
        role_of = {str(g['seed']): g['role'][:3].capitalize() for g in map(json.loads, open(os.path.join(pdir, 'games.jsonl')))}
        extract = collections.defaultdict(list)
        for line in open(extract_path):
            fn, rest = line.rstrip('\n').split(':', 1)
            extract[fn.split('.')[0]].append(rest.split(' '))
        for seed, role in role_of.items():
            f = os.path.join(ybc_dir, seed + '.ttyrec.jsonl')
            if os.path.exists(f): pieces.append(('ybc', role, f, fetch_targets(extract, seed, f)))
    agg = collections.defaultdict(collections.Counter)
    for group, role, f, fetch in pieces:
        st, turns, _ = piece_stats(f, fetch if group == 'ybc' else None)
        for b, c in st.items():
            for k in (group + ' | all', group + ' | ' + role):
                agg[k + ' | ' + b].update(c)
                agg[k + ' | all depths'].update(c)
        for k in (group + ' | all', group + ' | ' + role):
            agg[k + ' | all depths']['pieces'] += 1
            agg[k + ' | all depths']['turns'] += turns
    res = {}
    for k, c in sorted(agg.items()):
        o = dict(c)
        n = c['armor_drawn']
        if c['levels']: o['armor_per_level'] = round(n / c['levels'], 2)
        if c['turns']: o['armor_per_1000_turns'] = round(1000 * n / c['turns'], 2)
        if n:
            o['share_stood_on'] = round(c['stood_on'] / n, 3)
            o['share_picked_up'] = round(c['picked_up'] / n, 3)
        res[k] = o
    json.dump(res, open(outp, 'w'), indent=1)
    for k, o in res.items():
        if '| all depths' in k or '| all |' in k: print(k, json.dumps(o))


if __name__ == '__main__':
    main(*sys.argv[1:])
