#!/usr/bin/env python3
"""Gold audit, step 1: per-game event lists for pickups, drops, thefts, vault/dig signals and the
carried-gold rise steps (same stable-run logic as gold_ledger.py, which this file does not import
because that file runs its main() at import time).

usage: gold_audit_extract.py RAWDIR XLOG LEDGERDIR OUTDIR [NPROC]

Reads the per-piece raw logs and, for each game that has a ledger file, writes OUTDIR/<name>-<start>.json:
  pickups  every '$ - N gold pieces.' message that is a pickup (not a screen listing), with context flags
  drops    every 'You drop N gold pieces.' message with context flags
  thefts   falls labelled leprechaun/nymph theft
  signals  dig-through-wall, vault guard and vault sound messages
  steps    carried-gold rises (delta > 0) with the ledger label and the nearby messages
"""
import collections, json, os, re, sys
from multiprocessing import Pool

RAW, XLOG, LEDGER, OUT = sys.argv[1:5]
NPROC = int(sys.argv[5]) if len(sys.argv) > 5 else 3
os.makedirs(OUT, exist_ok=True)

# wall glyphs: unicode box drawing, ascii, and the cp437 bytes some pieces show as latin-1 letters
WALL = set('\u2502\u2500\u250c\u2510\u2514\u2518\u251c\u2524\u252c\u2534\u253c|-'
           '\u00b3\u00c4\u00da\u00bf\u00c0\u00d9\u00c3\u00b4\u00c2\u00c1\u00c5')
FLOORISH = set('.\u00b7\u00fa$@*()[]%?!=/"')

R_PICK = re.compile(r'\$ - (\d+) gold pieces?(?: \((\d+) in total\))?\.')
R_DROP = re.compile(r'You drop (\d+) gold pieces?')
R_THROW = re.compile(r'You throw (\d+) gold pieces?')
R_PUT = re.compile(r'You put (\d+) gold pieces? into (.+?)\.(?:\s|$)')
R_DOWHAT = re.compile(r'Do what with (?:your |the )?(.+?)\?')
R_KILL = re.compile(r'You (?:kill|destroy)|is killed|dies[.!]|is destroyed|You murderer')
R_THEFT = re.compile(r'purse feels lighter|steals? (?:some |your )?gold|stole \d+ gold|leprechaun hits|nymph')
SIG = [('opening', re.compile(r'You make an opening in the wall')),
       ('guard_enters', re.compile(r"Suddenly one of the Vault's|Someone else has entered the Vault")),
       ('hello', re.compile(r'Hello stranger, who are you')),
       ('stolen_vault', re.compile(r'all your gold was stolen from this vault')),
       ('guard_footsteps', re.compile(r'footsteps of a guard on patrol')),
       ('counting_money', re.compile(r'someone counting money')),
       ('guard_follow', re.compile(r'Please drop that gold and follow me|drop that hidden gold')),
       ('corridor_gone', re.compile(r'corridor disappears')),
       ('unearth', re.compile(r'You unearth|You dig up a grave|corpse')),
       ('coins_fountain', re.compile(r'you see coins glistening')),
       ('croesus', re.compile(r'Croesus|Magic Memory Vault')),
       ('throne_crash', re.compile(r'You destroy the throne')),
       ('picks_gold', re.compile(r'picks up (?:the |some )?gold')),
       ('sit_throne_gold', re.compile(r'Your purse feels (?:heavier|lighter)')),
       ('gold_golem', re.compile(r'gold golem')),
       ('room_zoo', re.compile(r"Welcome to David's treasure zoo")),
       ('room_court', re.compile(r'You enter an opulent (?:throne )?room')),
       ('room_leprehall', re.compile(r'You enter a leprechaun hall')),
       ('room_morgue', re.compile(r'You have an uncanny feeling|away!  \w+ away!')),
       ('room_beehive', re.compile(r'You enter a giant beehive')),
       ('room_cocknest', re.compile(r'You enter a disgusting nest')),
       ('room_barracks', re.compile(r'You enter a military barracks|You enter an abandoned barracks')),
       ('room_anthole', re.compile(r'You enter an anthole')),
       ('room_swamp', re.compile(r'It (?:looks|feels) rather (?:muddy|humid) down here')),
       ('covet_gold', re.compile(r'You find .* gold|gold pieces? (?:falls|fall) to the')),
       ]
R_SOLD = re.compile(r'You sold (.+?) for (\d+) gold pieces?')
R_BOUGHT = re.compile(r'You bought (.+?) for (\d+) gold pieces?')
R_CREDIT = re.compile(r'credit|refund|You get \d+ gold|gives you \d+')


def vault_geom(win, tol):
    """hero stands in a 2x2 floor block whose 12 surrounding cells are walls; tol = how many of the 8
    non-corner perimeter cells may be something else (a dug doorway or a corridor)."""
    if not win: return None
    H = len(win); hr = hc = None
    for r, row in enumerate(win):
        if '@' in row: hr, hc = r, row.index('@'); break
    if hr is None: return None
    best = None
    for r0 in (hr - 1, hr):
        for c0 in (hc - 1, hc):
            cells = [(r0, c0), (r0, c0 + 1), (r0 + 1, c0), (r0 + 1, c0 + 1)]
            ok = True
            for r, c in cells:
                if not (0 <= r < H and 0 <= c < len(win[r])): ok = False; break
                ch = win[r][c]
                if ch in WALL or ch == ' ' or ch in '+#<>_{^': ok = False; break
                if ch.isalpha() and ch != '@': ok = False; break
            if not ok: continue
            nonwall = 0; corner_bad = False; unseen = 0
            for r in range(r0 - 1, r0 + 3):
                for c in range(c0 - 1, c0 + 3):
                    if r0 <= r <= r0 + 1 and c0 <= c <= c0 + 1: continue
                    corner = r in (r0 - 1, r0 + 2) and c in (c0 - 1, c0 + 2)
                    if not (0 <= r < H and 0 <= c < len(win[r])):
                        nonwall += 1; continue
                    ch = win[r][c]
                    if ch in WALL: continue
                    if corner:
                        if ch == ' ': continue   # corners are never drawn when not in line of sight
                        corner_bad = True
                    nonwall += 1
            if not corner_bad and nonwall <= tol:
                best = nonwall if best is None else min(best, nonwall)
    return best


def process_piece(path, turns):
    L = []
    for l in open(path):
        try: L.append(json.loads(l))
        except Exception: pass
    hdr = L[0] if L and L[0].get('k') == 'H' else {}
    lim = turns + 300
    M = []; last = None
    for r in L:
        if r.get('k') != 'm': continue
        t = r.get('t')
        if t is None or not (0 <= t <= lim): continue
        key = (t, r.get('x', '')[:80], r.get('g'))
        if key == last: continue
        last = key
        M.append(r)
    return hdr, M


def stable_runs(M):
    idx = [i for i, r in enumerate(M) if r.get('g') is not None]
    runs = []; k = 0
    while k < len(idx):
        j = k
        while j + 1 < len(idx) and M[idx[j + 1]]['g'] == M[idx[k]]['g']: j += 1
        runs.append((idx[k], idx[j], M[idx[k]]['g'], j - k + 1))
        k = j + 1
    keep = []
    for n, (a, b, v, ln) in enumerate(runs):
        end = n == 0 or n == len(runs) - 1
        if ln >= 3 or (end and ln >= 2): keep.append((a, b, v))
    return keep


def recent(M, i, lo, dt=3, n=14):
    t = M[i]['t']
    return [M[j]['x'] for j in range(max(lo, i - n), i + 1) if abs(M[j]['t'] - t) <= dt]


def short(win, hero):
    """keep a 9-row, 17-column window around the hero for later inspection"""
    if not win: return None
    hr = hc = None
    for r, row in enumerate(win):
        if '@' in row: hr, hc = r, row.index('@'); break
    if hr is None: return None
    out = []
    for r in range(max(0, hr - 4), min(len(win), hr + 5)):
        row = win[r]; out.append(row[max(0, hc - 8): hc + 9])
    return out


GEM = re.compile(r'\b(ruby|sapphire|emerald|diamond|jacinth|amethyst|citrine|aquamarine|topaz|turquoise|opal|garnet|'
                 r'agate|jade|jet|obsidian|chrysoberyl|amber|zircon|fluorite|dilithium|worthless piece|gem|'
                 r'violet|blue|green|red|white|orange|yellow|black|gray|brown) (?:gem|stone|crystal|glass)|'
                 r'\b(ruby|sapphire|emerald|diamond|jacinth|amethyst|citrine|aquamarine|topaz|turquoise|black opal|'
                 r'opal|garnet|agate|jade|jet|obsidian|chrysoberyl|amber|zircon|fluorite|dilithium crystal|'
                 r'worthless piece of [\w ]+|gems?)\b', re.I)
R_FLOOR = re.compile(r'\$ - (\d+) gold pieces?(?: \((\d+) in total\))?')
R_OFFER = re.compile(r'How much will you offer(?: \(suggested: (\d+) or (\d+)\))?\?\s*(\d*)')
R_BOUGHT = re.compile(r'You bought (.+?) for (\d+) gold pieces?')
R_TIER = [re.compile(r'Thou hast been rewarded for thy devotion'), re.compile(r'Thy selfless generosity is deeply appreciated'),
          re.compile(r'Thou art indeed a pious individual|I bestow upon thee a blessing'), re.compile(r'Cheapskate'),
          re.compile(r'I thank thee for thy contribution'), re.compile(r'Thou shalt regret thine action')]
R_CHARGE = re.compile(r'charged \d+|You are charged|usage fee')
R_BRIBE = re.compile(r'bribe|You offer .* gold|demon')
LEDGER_SOLD = re.compile(r'You sold (.+?) for (\d+) gold pieces?')


def classify(M, i, lo, delta):
    x = M[i]['x']; R = recent(M, i, lo); joined = ' '.join(R)
    R1 = recent(M, i, lo, 1)
    if delta > 0:
        for s in R[::-1]:
            m = LEDGER_SOLD.search(s)
            if m:
                item = m.group(1)
                if re.match(r'the contents of', item): return 'sale: container contents', item
                return ('sale: gems' if GEM.search(item) else 'sale: other items'), item
        if re.search(r'for an ale', joined): return 'priest ale', None
        if any(re.search(r'\$ - \d+ gold pieces?', s) or 'gold pieces' in s for s in R):
            if any(re.search(r'Take out what|removing', s) for s in R1) or \
                    (any(R_DOWHAT.search(s) for s in R1) and not any('You see here' in s and 'gold' in s for s in R1)):
                return 'take-out of container', None
            if strict_vault_old(M[i].get('win')): return 'vault gold', None
            if any(R_KILL.search(s) for s in R): return 'monster drop (kill nearby)', None
            return 'floor gold', None
        if R_CREDIT.search(joined): return 'credit/refund', None
        return 'unlabelled rise', None
    return 'fall', None


def strict_vault_old(win):
    """the ledger's own vault test (box-drawing and ascii walls only), kept to reproduce its labels"""
    WALLOLD = set('\u2502\u2500\u250c\u2510\u2514\u2518\u251c\u2524\u252c\u2534\u253c|-')
    if not win: return None
    H = len(win); hr = hc = None
    for r, row in enumerate(win):
        if '@' in row: hr, hc = r, row.index('@'); break
    if hr is None: return None
    seen = {(hr, hc)}; stack = [(hr, hc)]
    while stack:
        r, c = stack.pop()
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                rr, cc = r + dr, c + dc
                if not (0 <= rr < H and 0 <= cc < len(win[rr])): return None
                ch = win[rr][cc]
                if (rr, cc) in seen: continue
                if ch in WALLOLD: continue
                if ch in ' +#<>_{^\\"': return False
                if ch.isalpha() and ch != '@': return False
                seen.add((rr, cc)); stack.append((rr, cc))
                if len(seen) > 4: return False
    return len(seen) == 4


def msg_amounts(R, pat):
    out = []
    for s in R:
        for m in re.finditer(pat, s): out.append(int(m.group(1)))
    return out


def verify(label, amt, v0, v1, R):
    if label in ('floor gold', 'vault gold', 'monster drop (kill nearby)', 'take-out of container'):
        pk = msg_amounts(R, r'\$ - (\d+) gold pieces?')
        tot = msg_amounts(R, r'\((\d+) in total\)')
        if v1 in tot: return True
        return any(abs(sum(pk[:k]) - amt) <= max(2, 0.02 * amt) for k in range(1, len(pk) + 1)) or amt in pk
    if label.startswith('sale'):
        return amt in msg_amounts(R, r'for (\d+) gold pieces?') or amt in msg_amounts(R, r'(\d+) gold pieces?')
    return True


def process_game(args):
    name, st, files, kind, turns = args
    G = {'name': name, 'start': st, 'kind': kind, 'turns': turns, 'pickups': [], 'drops': [], 'thefts': [],
         'signals': [], 'steps': [], 'sales': [], 'puts': [], 'obs_turns': 0}
    seen = set()
    for path in files:
        hdr, M = process_piece(path, turns)
        if not M: continue
        gi = [i for i, r in enumerate(M) if r.get('g') is not None]
        for p0, p1 in zip(gi, gi[1:]):
            gp = M[p1]['t'] - M[p0]['t']
            if 0 <= gp <= 300: G['obs_turns'] += gp
        first_T = min(r['t'] for r in M)
        for i, r in enumerate(M):
            x = r.get('x', '')
            key = (r['t'], x[:60], tuple(r['hero']) if r.get('hero') else None)
            m = R_PICK.search(x)
            if m:
                if key in seen: continue
                seen.add(key)
                R = recent(M, i, max(0, i - 14)); R1 = recent(M, i, max(0, i - 14), 1)
                takeout = any(re.search(r'Take out what|removing|Take something out', s) for s in R1) or \
                    (any(R_DOWHAT.search(s) for s in R1) and not any('You see here' in s and 'gold' in s for s in R1))
                w = r.get('win')
                nbl = [c[0] for c in (r.get('nb') or [])]
                G['pickups'].append({
                    't': r['t'], 'd': r.get('d'), 'loc': r.get('loc'), 'xl': r.get('xl'), 'amt': int(m.group(1)),
                    'tot': int(m.group(2)) if m.group(2) else None, 'g': r.get('g'), 'hero': r.get('hero'),
                    'takeout': bool(takeout), 'kill': any(R_KILL.search(s) for s in R),
                    'geom0': vault_geom(w, 0), 'geom1': vault_geom(w, 1), 'geom2': vault_geom(w, 2),
                    'win': short(w, r.get('hero')) if (vault_geom(w, 2) is not None or int(m.group(1)) >= 1000) else None,
                    'nb_letters': ''.join(sorted(set(c for c in nbl if c.isalpha()))),
                    'piece_first_T': first_T, 'ctx': [s[:90] for s in R[-6:]]})
                continue
            m = R_DROP.search(x)
            if m:
                if key in seen: continue
                seen.add(key)
                R = recent(M, i, max(0, i - 14))
                joined = ' '.join(R)
                nbl = [c[0] for c in (r.get('nb') or [])]
                G['drops'].append({
                    't': r['t'], 'd': r.get('d'), 'loc': r.get('loc'), 'xl': r.get('xl'), 'amt': int(m.group(1)),
                    'g': r.get('g'), 'hero': r.get('hero'),
                    'shop': bool(re.search(r'shopkeeper|Thank you|credit|You owe|debt|Welcome to|for shopping', joined)),
                    'pet_adj': any(c in 'dfu' for c in nbl), 'lep_adj': 'l' in nbl, 'nymph_adj': 'n' in nbl,
                    'altar': bool(re.search(r'altar', joined)), 'ctx': [s[:90] for s in R[-6:]]})
                continue
            m = R_PUT.search(x)
            if m and key not in seen:
                seen.add(key)
                cn = re.sub(r'^(?:an?|the|your)\s+', '', m.group(2).lower().strip())[:40]
                G['puts'].append({'t': r['t'], 'd': r.get('d'), 'loc': r.get('loc'), 'amt': int(m.group(1)), 'cont': cn,
                                  'hero': r.get('hero')})
                continue
            m = R_THROW.search(x)
            if m and key not in seen:
                seen.add(key)
                G['drops'].append({'t': r['t'], 'd': r.get('d'), 'loc': r.get('loc'), 'xl': r.get('xl'),
                                   'amt': int(m.group(1)), 'g': r.get('g'), 'hero': r.get('hero'), 'thrown': True,
                                   'shop': False, 'pet_adj': False, 'lep_adj': False, 'nymph_adj': False,
                                   'altar': False, 'ctx': [x[:90]]})
                continue
            for sn, rx in SIG:
                if rx.search(x):
                    k2 = (r['t'], sn)
                    if k2 in seen: break
                    seen.add(k2)
                    G['signals'].append({'t': r['t'], 'd': r.get('d'), 'loc': r.get('loc'), 'hero': r.get('hero'),
                                         'kind': sn, 'x': x[:100]})
                    break
            ms = R_SOLD.search(x)
            if ms:
                k2 = (r['t'], 'sold', ms.group(2))
                if k2 not in seen:
                    seen.add(k2)
                    G['sales'].append({'t': r['t'], 'd': r.get('d'), 'what': ms.group(1)[:60], 'amt': int(ms.group(2))})
        # carried-gold rises, exactly as gold_ledger.py: label, verify, skip short-lived unexplained jumps
        runs = stable_runs(M)
        if len(runs) < 2: continue
        cur = runs[0]
        for n in range(1, len(runs)):
            a0, a1, v0 = cur; b0, b1, v1 = runs[n]
            r0, r1 = M[a1], M[b0]
            gap = r1['t'] - r0['t']
            if gap < 0 or gap > 300:
                cur = runs[n]; continue
            delta = v1 - v0
            if delta == 0:
                cur = runs[n]; continue
            R = recent(M, b0, a1)
            if delta > 0:
                label, item = classify(M, b0, a1, delta)
                if not verify(label, delta, v0, v1, R): label = 'unlabelled rise'
                if label == 'unlabelled rise' and delta >= 200 and n < len(runs) - 1 and (M[b1]['t'] - M[b0]['t']) < 20:
                    continue
                G['steps'].append({'t': r1['t'], 'd': r1.get('d') or r0.get('d'), 'loc': r1.get('loc'), 'xl': r1.get('xl'),
                                   'v0': v0, 'v1': v1, 'amt': delta, 'label': label, 'item': item,
                                   'msgs': [s2[:100] for s2 in R[-10:]], 'persist': M[b1]['t'] - M[b0]['t'],
                                   'geom0': vault_geom(M[b0].get('win'), 0), 'geom1': vault_geom(M[b0].get('win'), 1),
                                   'hero': r1.get('hero')})
            else:
                if any(R_THEFT.search(s2) for s2 in R) and not any(R_DROP.search(s2) or R_PUT.search(s2) for s2 in R):
                    G['thefts'].append({'t': r1['t'], 'd': r1.get('d') or r0.get('d'), 'loc': r1.get('loc'), 'amt': -delta})
            cur = runs[n]
    for k in ('pickups', 'drops', 'signals', 'steps', 'sales', 'thefts', 'puts'):
        G[k].sort(key=lambda e: e['t'])
    json.dump(G, open(os.path.join(OUT, f'{name}-{st}.json'), 'w'))
    return name, len(G['pickups']), len(G['drops'])


def main():
    todo = []
    games = collections.defaultdict(list)
    for f in sorted(os.listdir(RAW)):
        m = re.match(r'(.+?)-(\d{9,10})', f)
        if m: games[(m.group(1), m.group(2))].append(os.path.join(RAW, f))
    for f in sorted(os.listdir(LEDGER)):
        if not f.endswith('.json'): continue
        d = json.load(open(os.path.join(LEDGER, f)))
        key = (d['name'], str(d['start']))
        if key in games:
            todo.append((d['name'], str(d['start']), sorted(games[key]), d['kind'], int(d['turns'])))
    with Pool(NPROC) as p:
        n = 0
        for res in p.imap_unordered(process_game, todo, chunksize=4):
            n += 1
    print('games', n)


if __name__ == '__main__':
    main()
