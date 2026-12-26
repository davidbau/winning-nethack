#!/usr/bin/env python3
"""Turn extracted message logs (events_extract.py) into per-game trick events.

usage: events_detect.py RAWDIR OUTDIR XLOG
Writes OUTDIR/<name>-<start>.jsonl (one event per line) and OUTDIR/pieces.json.
Every message pattern below was checked against the 5.0 C source (see events_verify.txt).
"""
import collections, json, os, re, sys

SKIP_PET_ACCOUNTS = {'Jamiro', 'rsa', 'recuerdo', 'Hamfist'}
WALL = set('│─┌┐└┘├┤┬┴┼|-')
PET = {'d', 'f', 'u'}

R = lambda p: re.compile(p)
SIMPLE = [
    # trick id, regex (searched in the message text)
    ('prayer', R(r'You begin praying to')),
    ('life_saving_used', R(r'^Your medallion (?:begins to glow|feels warm)')),
    ('stoning_start', R(r'You are slowing down\.|Your limbs are stiffening\.')),
    ('stoning_cure', R(r'You feel limber!')),
    ('charged_up', R(r'You feel charged up!')),
    ('magic_mapping', R(r'A map coalesces in your mind!')),
    ('wand_wrest', R(r'You wrest one last charge')),
    ('unicorn_gift', R(r'accepts your gift')),
    ('shop_sold', R(r'You sold .* for (\d+) gold piece')),
    ('shop_bought', R(r'You bought .* for (\d+) gold piece')),
    ('priest_protection', R(r'Thou hast been rewarded for thy devotion')),
    ('vault_guard', R(r"Suddenly one of the Vault's")),
    ('vault_opening', R(r'You make an opening in the wall')),
    ('grave_dig', R(r'You unearth a corpse|You\'ve disturbed a tomb|The grave is unoccupied|have violated the sanctity|despicable grave-robber|honorable dead')),
    ('scroll_earth', R(r'rumbles around you!|rumbles above you!')),
    ('troll_revive', R(r'(troll|Olog-hai)\S* rises from the dead|(troll|Olog-hai)\S* revives')),
    ('gray_stone_kick_thump', R(r'^Thump!')),
    ('loadstone_stuck', R(r'For some reason, you cannot drop the stone|stones? won.t leave your person')),
    ('gray_stone_pickup', R(r'^\w - (?:an? |\d+ )?(?:\w+ )?gray stones?\b')),
    ('dip_bless', R(r'glows light blue')),
    ('dip_uncurse', R(r'glows amber')),
    ('holy_water_made', R(r'potions? on the altar glows? light blue for a moment')),
    ('unholy_water_made', R(r'potions? on the altar glows? black for a moment')),
    ('engrave_prompt_other', R(r'What do you want to (?:write|engrave|scribble) (?:in|on|with)')),
    ('pet_picks_up', R(r'^(?!The |It |You |This |That |A |An )\S+(?: \S+)? picks up|^Your .* picks up')),
    ('pet_catches', R(r'^(?:Your [\w -]+|[A-Z]\w+) catches (?!fire|light)')),
    ('food_misses_pet', R(r'^The [\w -]*\b(?:tripe|ration|cram|lembas|meatball|egg|apple|banana|pancake|cake|meat|cookie|orange|pear|melon|carrot|biscuit|sandwich|jelly|tin|corpse)\b[\w -]* misses (?:your |[A-Z])')),
    ('self_poly_fail', R(r'You shudder for a moment')),
    ('wish_prompt', R(r'For what do you wish\?\s*(.*)')),
    ('genocide_prompt', R(r'do you want to genocide\?\s*(.*)')),
    ('write_prompt', R(r'What type of (?:scroll|spellbook) do you want to write\?\s*(.*)')),
    ('name_prompt', R(r'What do you want to call (.*?)\?\s*(.*)')),
    ('marker_dry', R(r'Your marker dries out!')),
    ('gold_pickup', R(r'^\$ - (\d+) gold pieces?')),
    ('drop_item', R(r'^You drop (.+?)\.?$')),
]
INTRINSIC = [
    ('poison_res', R(r'You feel (?:especially )?healthy\.')),
    ('telepathy', R(r'a strange mental acuity|in touch with the cosmos')),
    ('fire_res', R(r'a momentary chill')),
    ('cold_res', R(r'full of hot air')),
    ('sleep_res', R(r'wide awake')),
    ('shock_res', R(r'grounded in reality|health currently feels amplified')),
    ('teleportitis', R(r'very jumpy')),
    ('teleport_control', R(r'in control of yourself|centered in your personal space')),
]
PRAY_OUT = [('fixed', R(r'shimmering light')), ('pat_on_head', R(r'well-pleased|You feel that .* is (?:well-pleased|satisfied)')),
            ('hopeful', R(r'hopeful feeling|reconciliation')), ('smited', R(r'Thou hast angered me|Thou durst call upon me|Thou must relearn')),
            ('too_soon', R(r'You feel that .* is displeased\.'))]
CORPSE = R(r'(?:eating|finish eating|eat) the ([\w\' -]+?) corpse|This ([\w\' -]+?) corpse (?:tastes|is)|([\w\' -]+?) corpse')


def load_pieces(rawdir):
    games = collections.defaultdict(list)
    for f in os.listdir(rawdir):
        m = re.match(r'(.+?)-(\d{9,10})(?:-(\d{4}-\d\d-\d\d\.\d\d_\d\d_\d\d(?:\.\d+)?))?\.ttyrec(?:\.bz2)?\.jsonl$', f)
        if m: games[(m.group(1), m.group(2))].append((m.group(3) or '', f))
    return games


def wallish(c): return c in WALL or c == ' '


def vault_like(win, hx):
    """True if the hero stands in a closed region of at most 6 floor cells (2x2 vault)."""
    if not win: return None
    H = len(win); hr = None
    for r, row in enumerate(win):
        if '@' in row: hr = r; hc = row.index('@'); break
    if hr is None: return None
    seen = {(hr, hc)}; stack = [(hr, hc)]
    while stack:
        r, c = stack.pop()
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                rr, cc = r + dr, c + dc
                if not (0 <= rr < H and 0 <= cc < len(win[rr])): return False
                ch = win[rr][cc]
                if (rr, cc) in seen or wallish(ch): continue
                if ch in '+#':  # door or corridor: not closed
                    return False
                seen.add((rr, cc)); stack.append((rr, cc))
                if len(seen) > 6: return False
    return len(seen) >= 3


def ctx(rec):
    return {'t': rec['t'], 'd': rec.get('d'), 'xl': rec.get('xl'), 'hp': rec.get('hp'), 'mhp': rec.get('mhp'), 'ac': rec.get('ac'),
            'hg': rec.get('hg')}


def process_game(name, st, files, rawdir, outdir, kind, role, turns):
    pieces = []; recs = []
    for _, f in sorted(files):
        L = [json.loads(l) for l in open(os.path.join(rawdir, f))]
        h = L[0]; body = L[1:]
        lim = turns + 300
        tv = [r['t'] for r in L[1:] if r['k'] in ('m', 'L') and r.get('t') is not None and 0 <= r['t'] <= lim]
        pieces.append({'file': f, 'first_T': min(tv) if tv else None, 'last_T': max(tv) if tv else None})
        for r in L[1:]:
            if r.get('t') is not None and not (0 <= r['t'] <= lim): r['t'] = None
        # backfill dlvl inside the piece: before first known dlvl use the first known value
        known = next((r['d'] for r in body if r['k'] == 'm' and r.get('d')), None)
        for r in body:
            if r['k'] == 'm' and r.get('d') is None and r.get('t') is not None: r['d'] = known
        for r in body:
            r['_piece'] = f
        recs.append((h, body))
    ev = []
    def add(trick, rec, **detail):
        e = ctx(rec); e.update(trick=trick, x=rec['x'][:110], **detail); ev.append(e)
    pet_hist = []
    for h, body in recs:
        msgs = [r for r in body if r['k'] == 'm' and r['t'] is not None]
        # dedupe consecutive identical (t,x)
        seen = set(); uniq = []
        for r in msgs:
            key = (r['t'], r['x'][:80])
            if key in seen: continue
            seen.add(key); uniq.append(r)
        msgs = uniq
        vault_open_t = None
        last_corpse = (None, None)
        for i, r in enumerate(msgs):
            x = r['x']
            for tid, rx in SIMPLE:
                m = rx.search(x)
                if not m: continue
                if tid in ('gold_pickup',):
                    amt = int(m.group(1)); win = r.get('win')
                    vl = vault_like(win, r.get('hx')) if win else None
                    add('gold_pickup', r, amount=amt, vault=vl)
                elif tid in ('shop_sold', 'shop_bought'):
                    add(tid, r, amount=int(m.group(1)))
                elif tid == 'prayer':
                    out = 'unknown'
                    for q in msgs[i + 1:i + 8]:
                        for lab, rr in PRAY_OUT:
                            if rr.search(q['x']): out = lab; break
                        if out != 'unknown': break
                    add('prayer', r, outcome=out, nb=len([c for c in r['nb'] if c[0].isalpha() and c[0] not in PET]))
                elif tid in ('wish_prompt', 'genocide_prompt', 'write_prompt'):
                    add(tid, r, text=m.group(1).strip())
                elif tid == 'name_prompt':
                    add(tid, r, what=m.group(1).strip(), text=m.group(2).strip())
                elif tid == 'drop_item':
                    add(tid, r, item=m.group(1))
                elif tid == 'engrave_prompt_other':
                    pass
                elif tid == 'pet_picks_up':
                    if not re.match(r'^\W?\w?The ', x): add(tid, r, text=x[:80])
                else:
                    add(tid, r, text=x[:80])
            if re.search(r'write in the dust here\?|write in the dust\?', x) and re.search(r'[Ee]lbereth', x):
                hostile = [c for c in r['nb'] if c[0].isalpha() and c[0] not in PET and c[0] != '@']
                add('elbereth', r, hostile_adjacent=len(hostile))
            for tid, rx in INTRINSIC:
                if rx.search(x):
                    cor = None
                    for q in reversed(msgs[max(0, i - 10):i]):
                        mm = re.search(r"(?:eating|finish eating|eat) the ([\w' -]+?) corpse|This ([\w' -]+?) corpse", q['x'])
                        if mm: cor = (mm.group(1) or mm.group(2)); break
                    add('intrinsic_' + tid, r, corpse=cor)
        for r in body:
            if r['k'] == 'L':
                pet_hist.append(r)
    # pets: level changes
    pet_events = []
    for r in pet_hist:
        if r['hallu']: continue
        before = [tuple(c[:3]) for c in r['before'] if c[0] in PET]
        if not before: continue
        after_all = []
        for item in r['after']:
            tt, near = item[0], item[1]
            after_all += [tuple(c[:3]) for c in near if c[0] in PET and (abs(c[3]) <= 4 and abs(c[4]) <= 4)]
        with_pet = any(b[:2] in [a[:2] for a in after_all] for b in before)
        pet_events.append({'t': r['t'], 'from': r['from'], 'to': r['to'], 'with_pet': with_pet,
                           'hilite': any(('u' in b[2] or 'r' in b[2]) for b in before)})
    for pe in pet_events:
        e = {'t': pe['t'], 'd': pe['to'][1], 'trick': 'pet_trip', 'with_pet': pe['with_pet'], 'hilite': pe['hilite'], 'from': pe['from'], 'to': pe['to']}
        ev.append(e)
    with open(os.path.join(outdir, f'{name}-{st}.jsonl'), 'w') as fh:
        for e in sorted(ev, key=lambda e: (e['t'] if e['t'] is not None else -1)):
            fh.write(json.dumps(e, separators=(',', ':')) + '\n')
    return {'game': f'{name}-{st}', 'kind': kind, 'role': role, 'pieces': pieces, 'events': len(ev)}


def main():
    rawdir, outdir, xlog = sys.argv[1:4]
    os.makedirs(outdir, exist_ok=True)
    x = {}
    for line in open(xlog, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in r: x[(r['name'], r['starttime'])] = r
    games = load_pieces(rawdir); out = []
    for (name, st), files in sorted(games.items()):
        r = x.get((name, st))
        if not r: continue
        a = r.get('achieveX', '')
        kind = 'ascended' if r['death'] == 'ascended' else 'near'
        info = process_game(name, st, files, rawdir, outdir, kind, r['role'], int(r['turns']))
        info.update(turns=int(r['turns']), maxlvl=int(r['maxlvl']), death=r['death'][:30], name=name)
        out.append(info)
    json.dump(out, open(os.path.join(outdir, 'pieces.json'), 'w'))
    print(len(out), 'games', sum(g['events'] for g in out), 'events')


if __name__ == '__main__':
    main()
