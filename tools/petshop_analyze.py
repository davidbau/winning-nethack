#!/usr/bin/env python3
"""Pet shoplifting and container-theft detector over petshop_replay.py output.
usage: petshop_analyze.py REPLAY_DIR GAMES_DIR OUT.json"""
import os, re, sys, json, glob, collections
WALL = set('│─┌┐└┘├┤┬┴┼|-')
SPECIES = {'little dog': 'd', 'dog': 'd', 'large dog': 'd', 'jackal': 'd', 'kitten': 'f', 'housecat': 'f', 'large cat': 'f', 'pony': 'u', 'horse': 'u', 'warhorse': 'u'}
CONT = re.compile(r'\b(?:bag|sack|chest|large box|ice box|box|case)\b')
GREET = re.compile(r'Welcome(?: again)? to ([\w\' .-]+?)!|You enter ([\w\' .-]+?)(?: again)?!')
PICK = re.compile(r'^(.+?) picks up (.+?)\.(?:\s|$)')
DROP = re.compile(r'^(.+?) drops (.+?)\.(?:\s|$)')
HPICK = re.compile(r'^([a-zA-Z$]) - (.+?)(?:\.\s|\.$|$)')
SHOPT = r"(?:general store|used armor dealership|second-hand bookstore|liquor emporium|antique weapons outlet|delicatessen|jewelers|quality apparel and accessories|hardware store|rare books|health food store|lighting store)$"
NOVERBOSE = {'Jamiro', 'rsa', 'recuerdo', 'Hamfist'}


def norm(item):
    s = re.split(r'\.\s{1,2}[A-Z]', item)[0]
    s = re.sub(r'\s*\{[^}]*\}', '', s)
    s = re.sub(r'\s*\((?:unpaid|for sale|in total|being worn|weapon|alternate|on|lit)[^)]*\)', '', s)
    s = re.sub(r'\s*\(\d+ zorkmids?\)', '', s)
    s = re.sub(r'^(?:an?|the|\d+)\s+', '', s)
    s = re.sub(r'^(?:uncursed|cursed|blessed)\s+', '', s)
    s = re.sub(r'^[+-]\d+\s+', '', s)
    s = re.sub(r'\s*\(.*', '', s).strip().rstrip('.')
    s = re.sub(r'\b(\w+?)(?:es|s)\b(?= (?:labeled|called|of|named))', r'\1', s)
    return s


def price(item):
    m = re.search(r'\{buy (\d+)', item)
    return int(m.group(1)) if m else None


def footprint(rec):
    """flood fill the shop interior from beside the door on the greeting snapshot; returns frozenset of (x,y), truncated flag"""
    if not rec.get('hero') or not rec.get('map'): return None
    hx, hy = rec['hero']; rows = rec['map']  # rows[i] is screen row i+1
    def ch(x, y):
        i = y - 1
        return rows[i][x] if 0 <= i < len(rows) and 0 <= x < len(rows[i]) else None
    best = None
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        sx, sy = hx + dx, hy + dy; c = ch(sx, sy)
        if c is None or c in WALL or c in ' #': continue
        seen = {(sx, sy)}; st = [(sx, sy)]; trunc = False
        while st and len(seen) < 400:
            x, y = st.pop()
            for a in (-1, 0, 1):
                for b in (-1, 0, 1):
                    p = (x + a, y + b)
                    if p == (hx, hy) or p in seen: continue
                    c = ch(*p)
                    if c is None: trunc = True; continue
                    if c in WALL or c in ' #': continue
                    seen.add(p); st.append(p)
        if len(seen) >= 400: trunc = True
        if best is None or len(seen) > len(best[0]): best = (seen, trunc)
    if not best or len(best[0]) < 4 or best[1]: return None
    return frozenset(best[0])


def shop_of(p, shops):
    for k, s in shops.items():
        if tuple(p) in s['F']: return k
    return None


def pet_cell(rec, name, highlight, shops, prefer_shop=True):
    sp = SPECIES.get(re.sub(r'^(?:The|Your)\s+', '', name).lower())
    cells = [c for c in rec['pets'] if (sp is None or c[0] == sp) and (c[3] == 'r' or not highlight)]
    if not cells: return None
    if rec.get('hero'):
        hx, hy = rec['hero']; cells.sort(key=lambda c: abs(c[1] - hx) + abs(c[2] - hy))
    if prefer_shop:
        for c in cells:
            if shop_of((c[1], c[2]), shops): return (c[1], c[2])
    return (cells[0][1], cells[0][2])


def analyse_piece(path):
    recs = [json.loads(l) for l in open(path)]
    highlight = any(c[3] == 'r' for r in recs if r['k'] == 'm' for c in r['pets'])
    shops = {}; loc = None; ev = []; visits = []; cur_name = None
    for i, r in enumerate(recs):
        if r['k'] == 'S':
            ev.append({'ev': 'menu', 't': r['t'], 'd': r['d'], 'scr': r['scr']}); continue
        if (r['loc'], r['d']) != loc:
            loc = (r['loc'], r['d']); shops = {}
        x = re.sub(r'^\W+', '', r['x'])
        g = GREET.search(r['x'])
        if g:
            nm = g.group(1) or g.group(2)
            if not re.search(SHOPT, nm): continue
            F = footprint(r)
            if visits and visits[-1]['shop'] == nm and visits[-1]['d'] == r['d'] and r['t'] - visits[-1]['t'] <= 2: continue
            visits.append({'t': r['t'], 'd': r['d'], 'xl': r['xl'], 'shop': nm, 'F': bool(F), 'idx': i, 'pet_seen_in': False})
            if F: shops[nm] = {'F': F, 'door': tuple(r['hero']), 't': r['t']}
            cur_name = nm
            continue
        hero = tuple(r['hero']) if r.get('hero') else None
        hs = shop_of(hero, shops) if hero else None
        for c in r['pets']:
            if c[3] == 'r' or not highlight:
                sn = shop_of((c[1], c[2]), shops)
                if sn:
                    for v in visits:
                        if v['shop'] == sn and v['d'] == r['d']: v['pet_seen_in'] = True
        m = PICK.match(x)
        if m and (m.group(1) in SPECIES or re.sub(r'^The ', '', m.group(1)) in SPECIES or True):
            nm = m.group(1)
            P = pet_cell(r, nm, highlight, shops) if shops else None
            if shops and P:
                ps = shop_of(P, shops)
                if ps:
                    for v in visits:
                        if v['shop'] == ps and v['d'] == r['d'] and v['t'] <= r['t']: v['pet_seen_in'] = True
                ev.append({'ev': 'pet_pick', 't': r['t'], 'd': r['d'], 'xl': r['xl'], 'name': nm, 'item': m.group(2), 'n': norm(m.group(2)), 'price': price(m.group(2)), 'shop': ps, 'hero_shop': hs, 'P': P, 'hl': highlight, 'x': x[:100]})
            continue
        m = DROP.match(x)
        if m and shops:
            nm = m.group(1); P = pet_cell(r, nm, highlight, shops)
            if P:
                ev.append({'ev': 'pet_drop', 't': r['t'], 'd': r['d'], 'name': nm, 'item': m.group(2), 'n': norm(m.group(2)), 'shop': shop_of(P, shops), 'hero_shop': hs, 'P': P, 'x': x[:100]})
            continue
        m = HPICK.match(x)
        if m and hero:
            ev.append({'ev': 'hero_pick', 't': r['t'], 'd': r['d'], 'letter': m.group(1), 'item': m.group(2), 'n': norm(m.group(2)), 'unpaid': 'unpaid' in x, 'shop': hs, 'x': x[:100]}); continue
        if re.match(r'^You drop ', x):
            ev.append({'ev': 'hero_drop', 't': r['t'], 'd': r['d'], 'item': x[9:], 'n': norm(x[9:]), 'shop': hs, 'x': x[:100]}); continue
        if re.search(r'You put .+ into |credit|You bought|You stole|You owe|Thank you for shopping|contents of|You sold|robbed|angry', x):
            ev.append({'ev': 'shk', 't': r['t'], 'd': r['d'], 'shop': hs, 'x': x[:160]})
    return {'visits': visits, 'ev': ev, 'highlight': highlight}


def episodes(piece):
    """pair each pet pick-up inside a shop with what happened next"""
    ev = piece['ev']; out = []
    for i, e in enumerate(ev):
        if e['ev'] != 'pet_pick' or not e['shop']: continue
        hero_dropped_same = any(h['ev'] == 'hero_drop' and h['n'] == e['n'] and h['d'] == e['d'] and h['t'] <= e['t'] for h in ev[:i])
        buc = bool(re.match(r'(?:an? |the |\d+ )?(?:uncursed|blessed|cursed) ', e['item']))
        res = {'t': e['t'], 'd': e['d'], 'xl': e['xl'], 'shop': e['shop'], 'item': e['item'][:70], 'n': e['n'], 'price': e['price'],
               'container': bool(CONT.search(e['n'])), 'hero_item': hero_dropped_same, 'buc_known': buc, 'hero_outside_at_pick': e['hero_shop'] is None, 'outcome': 'no drop or retrieval seen'}
        # the pet drops the same thing
        dr = None
        for f in ev[i + 1:]:
            if f['t'] - e['t'] > 300: break
            if f['ev'] == 'pet_drop' and f['n'] == e['n']: dr = f; break
        if dr:
            res['drop_t'] = dr['t']
            if dr['shop']: res['outcome'] = 'dropped inside'
            else:
                res['outcome'] = 'dropped outside, not retrieved'
                for f in ev[i + 1:]:
                    if f['t'] - dr['t'] > 400: break
                    if f['t'] >= dr['t'] and f['ev'] == 'hero_pick' and f['n'] == e['n'] and not f['unpaid'] and not f['shop']:
                        res['outcome'] = 'THEFT: hero picked it up outside'; res['retrieve_t'] = f['t']; break
        else:
            for f in ev[i + 1:]:
                if f['t'] - e['t'] > 300: break
                if f['ev'] == 'hero_pick' and f['n'] == e['n'] and not f['unpaid'] and not f['shop']:
                    res['outcome'] = 'THEFT (no drop message seen): hero picked it up outside'; res['retrieve_t'] = f['t']; break
        out.append(res)
    return out


def main():
    rdir, gdir, out = sys.argv[1:4]
    meta = {}
    for f in glob.glob(gdir + '/*.json'):
        d = json.load(open(f)); meta[(d['name'], str(d['start']))] = d
    res = []
    for f in sorted(glob.glob(rdir + '/*.jsonl')):
        b = os.path.basename(f); m = re.match(r'(.+?)-(\d{9,10})', b)
        d = meta.get((m.group(1), m.group(2))) if m else None
        if not d: continue
        kind = 'ascended' if d['kind'] in ('asc', 'ascended') else 'near'
        p = analyse_piece(f)
        res.append({'game': m.group(1) + '|' + m.group(2), 'name': m.group(1), 'kind': kind, 'file': b, 'noverbose': m.group(1) in NOVERBOSE,
                    'highlight': p['highlight'], 'visits': p['visits'], 'episodes': episodes(p), 'ev': p['ev']})
    json.dump(res, open(out, 'w'))
    c = collections.Counter()
    for r in res:
        c['pieces'] += 1; c['visits'] += len(r['visits']); c['episodes'] += len(r['episodes'])
        for e in r['episodes']: c[e['outcome'].split(':')[0]] += 1
    print(dict(c))


if __name__ == '__main__': main()
