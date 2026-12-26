#!/usr/bin/env python3
"""Second-pass detectors that need map or attribute evidence from the raw logs.

usage: events_fix.py EVENTS_DIR PIECES_JSON
Reads EVENTS_DIR/raw, writes EVENTS_DIR/fix/<game>.jsonl and EVENTS_DIR/fix_precision.json.
Replaces: pet_trip (uses the pet highlight where the player has one), pet_picks_up, food_misses_pet,
vault visits (strict closed 2x2 room), gray stone kicks.  Adds pet_death.
"""
import collections, json, os, re, sys

WALL = set('│─┌┐└┘├┤┬┴┼|-')
RIDERS = {'Famine', 'Death', 'Pestilence'}
FOODS = r'(?:tripe ration|food ration|cram ration|lembas wafer|C-ration|K-ration|meatball|meat ring|egg|apple|banana|pancake|fortune cookie|cream pie|candy bar|carrot|melon|pear|orange|sprig of wolfsbane|clove of garlic|slime mold|lump of royal jelly|corpse|tin|huge chunk of meat|meat stick|kelp frond|eucalyptus leaf|tripe|glob of [\w ]+)'
MISS = re.compile(r'^The ' + FOODS + r'(?: named [\w ]+)? misses (your [\w -]+|[A-Z][\w\' .-]*?)[.!]')
PICK = re.compile(r'^(?!The |It )([A-Z][\w\'.-]*(?: [A-Z][\w.-]*)?) picks up ')
CATCH = re.compile(r'^([A-Z][\w\'.-]*(?: [A-Z][\w.-]*)?|Your [\w -]+) catches the ')


def strict_vault(win):
    """hero inside a closed 4-cell region (2x2), every neighbour cell a wall glyph"""
    if not win: return None
    H = len(win); hr = hc = None
    for r, row in enumerate(win):
        if '@' in row: hr, hc = r, row.index('@'); break
    if hr is None: return None
    seen = {(hr, hc)}; stack = [(hr, hc)]; border = set()
    while stack:
        r, c = stack.pop()
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                rr, cc = r + dr, c + dc
                if not (0 <= rr < H and 0 <= cc < len(win[rr])): return None
                ch = win[rr][cc]
                if (rr, cc) in seen: continue
                if ch in WALL: border.add(ch); continue
                if ch in ' +#<>_{^\\"': return False
                if ch.isalpha() and ch != '@': return False
                seen.add((rr, cc)); stack.append((rr, cc))
                if len(seen) > 4: return False
    return len(seen) == 4


def ctx(r):
    return {'t': r.get('t'), 'd': r.get('d'), 'xl': r.get('xl'), 'hp': r.get('hp'), 'mhp': r.get('mhp'), 'ac': r.get('ac')}


def main():
    ev_dir, pieces = sys.argv[1:3]
    G = json.load(open(pieces)); out = os.path.join(ev_dir, 'fix'); os.makedirs(out, exist_ok=True)
    prec = collections.Counter()
    for g in G:
        recs = []
        for p in sorted(g['pieces'], key=lambda p: (p['first_T'] is None, p['first_T'] or 0)):
            f = os.path.join(ev_dir, 'raw', p['file'] if p['file'].endswith('.jsonl') else p['file'] + '.jsonl')
            if os.path.exists(f):
                for l in open(f):
                    try: recs.append(json.loads(l))
                    except ValueError: pass
        ms = []; seen = set()
        for r in recs:
            if r.get('k') == 'm' and r.get('t') is not None:
                key = (r['t'], r['x'][:60])
                if key in seen: continue
                seen.add(key); ms.append(r)
        ev = []
        # --- pet highlight in this game?
        flagged = total = 0
        for r in recs:
            if r.get('k') == 'L' and not r.get('hallu') and r['t'] is not None and r['t'] < 6000:
                for c in r['before']:
                    if c[0] in 'dfu':
                        total += 1; flagged += ('u' in c[2] or 'r' in c[2])
        hilite = total >= 3 and flagged / total >= 0.8
        # --- pet trips
        for r in recs:
            if r.get('k') != 'L' or r.get('hallu') or r['t'] is None: continue
            to = r['to']
            if not to or not to[1]: continue
            dfu_before = {tuple(c[:2]) for c in r['before'] if c[0] in 'dfu'}
            after_dfu = set()
            for item in r['after']:
                after_dfu |= {tuple(c[:2]) for c in item[1] if c[0] in 'dfu' and abs(c[3]) <= 4 and abs(c[4]) <= 4}
            orig = bool(dfu_before) and bool(dfu_before & after_dfu)
            if hilite:
                hb = {(c[0], c[1]) for c in r['before'] if 'u' in c[2] or 'r' in c[2]}
                ha = set()
                for item in r['after']:
                    ha |= {(c[0], c[1]) for c in item[1] if ('u' in c[2] or 'r' in c[2]) and abs(c[3]) <= 4 and abs(c[4]) <= 4}
                if hb:
                    w = bool(hb & ha)
                    ev.append({'t': r['t'], 'd': to[1], 'trick': 'pet_trip_h', 'with_pet': w, 'kind': sorted(hb)[0][0]})
                    if dfu_before:
                        prec['pet_trip: detections in highlight games'] += 1
                        prec['pet_trip: detected with-pet agrees with highlight'] += (orig == w)
                        if orig:
                            prec['pet_trip: with-pet detections (highlight games)'] += 1
                            prec['pet_trip: with-pet confirmed by highlight'] += w
                else:
                    if dfu_before: prec['pet_trip: highlight game, dfu before but no flagged cell (hostile or unmarked)'] += 1
            elif dfu_before:
                ev.append({'t': r['t'], 'd': to[1], 'trick': 'pet_trip_u', 'with_pet': orig, 'kind': sorted(dfu_before)[0][0]})
        # --- pet names from catches / picks up repeated in this game
        names = collections.Counter()
        for r in ms:
            m = PICK.match(re.sub(r'^\W+', '', r['x']))
            if m and m.group(1) not in RIDERS: names[m.group(1)] += 1
        petnames = {n for n, c in names.items() if c >= 2}
        for r in ms:
            x = re.sub(r'^\W+', '', r['x'])
            m = PICK.match(x)
            if m and m.group(1) in petnames:
                e = ctx(r); e.update(trick='pet_picks_up2', x=x[:90]); ev.append(e)
            m = CATCH.match(x)
            if m:
                e = ctx(r); e.update(trick='pet_catches2', x=x[:90]); ev.append(e)
            m = MISS.match(x)
            if m:
                e = ctx(r); e.update(trick='food_misses_pet2', x=x[:90]); ev.append(e)
            if re.search(r'You have a sad feeling for a moment, then it passes', x):
                e = ctx(r); e.update(trick='pet_death', x=x[:60]); ev.append(e)
        # --- vault visits
        gp = [r for r in ms if re.match(r'^\$ - (\d+) gold pieces?', re.sub(r'^[^\w$]+', '', r['x'])) and r.get('win')]
        pickups = []
        for r in gp:
            v = strict_vault(r['win'])
            prec['vault: windows checked'] += 1
            prec['vault: strict 2x2'] += bool(v)
            if v:
                amt = int(re.search(r'\$ - (\d+)', r['x']).group(1)); pickups.append((r['t'], r['d'], amt, r))
        openings = [(r['t'], r['d']) for r in ms if re.search(r'You make an opening in the wall', r['x'])]
        guards = [r['t'] for r in ms if re.search(r"Suddenly one of the Vault's", r['x'])]
        pickups.sort(key=lambda z: z[0]); visit = None
        for t, d, amt, r in pickups + [(None, None, 0, None)]:
            if visit and (t is None or d != visit['d'] or t - visit['t_last'] > 250):
                v = visit
                v['caught'] = any(v['t0'] - 20 <= gt <= v['t_last'] + 300 for gt in guards)
                v['dug_in'] = any(v['t0'] - 400 <= ot <= v['t0'] and od == v['d'] for ot, od in openings)
                e = {'t': v['t0'], 'd': v['d'], 'xl': v['xl'], 'hp': v['hp'], 'mhp': v['mhp'], 'ac': v['ac'], 'trick': 'vault_visit',
                     'gold': v['gold'], 'caught': v['caught'], 'dug_in': v['dug_in']}
                ev.append(e); visit = None
            if t is None: break
            if visit is None:
                visit = dict(t0=t, t_last=t, d=d, gold=0, xl=r.get('xl'), hp=r.get('hp'), mhp=r.get('mhp'), ac=r.get('ac'))
            visit['gold'] += amt; visit['t_last'] = t
        # --- gray stone kicks: Thump! only counts when a gray stone was just seen
        for i, r in enumerate(ms):
            if re.match(r'^(?:You kick [\w ]*stone[\w ]*\.\s+)?Thump!', re.sub(r'^\W+', '', r['x'])):
                prev = [q['x'] for q in ms[max(0, i - 12):i] if q['t'] is not None and r['t'] - q['t'] <= 30]
                if any(re.search(r'gray stone|loadstone|stone called', q) for q in prev) or re.search(r'stone', r['x']):
                    e = ctx(r); e.update(trick='gray_stone_kick2', x=r['x'][:80]); ev.append(e)
        # --- dedupe same trick within 3 turns for non-prompt tricks
        ev.sort(key=lambda e: (e['trick'], e['t'] if e['t'] is not None else -1))
        res = []; last = {}
        for e in ev:
            k = e['trick']
            if e['t'] is not None and k in ('pet_catches2', 'food_misses_pet2', 'pet_death') and k in last and 0 <= e['t'] - last[k] <= 3: continue
            last[k] = e['t'] if e['t'] is not None else -99; res.append(e)
        with open(os.path.join(out, g['game'] + '.jsonl'), 'w') as fh:
            for e in res: fh.write(json.dumps(e) + '\n')
        prec['games'] += 1; prec['highlight games'] += hilite
    json.dump(prec, open(os.path.join(ev_dir, 'fix_precision.json'), 'w'), indent=1)
    print(dict(prec))


main()
