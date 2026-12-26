#!/usr/bin/env python3
"""Gold-over-time ledger for ascender and near-ascender recording pieces.

usage: gold_ledger.py RAWDIR XLOG OUTDIR

Reads the per-piece raw logs (events_extract.py output), one record per message with the
status-line gold 'g'.  For every game it writes OUTDIR/<name>-<start>.json with
  - carried gold samples (cleaned), observed windows per piece
  - every rise and fall in carried gold, labelled by the message that caused it
  - container operations and balances anchored by content screens
  - priest contacts (suggested price, offer, outcome tier, protection or not)
  - big spends with the sources of gold since the previous big spend or the start of the piece
Message strings were checked against pickup.c, priest.c, shk.c.
"""
import collections, json, os, re, sys

RAW, XLOG, OUT = sys.argv[1:4]
DUMP = sys.argv[4] if len(sys.argv) > 4 else os.path.expanduser('~/nao/dumplogs')
os.makedirs(OUT, exist_ok=True)

WALL = set('│─┌┐└┘├┤┬┴┼|-')


def strict_vault(win):
    """hero inside a closed 4-cell region (2x2), every neighbour cell a wall glyph"""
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
                if ch in WALL: continue
                if ch in ' +#<>_{^\\"': return False
                if ch.isalpha() and ch != '@': return False
                seen.add((rr, cc)); stack.append((rr, cc))
                if len(seen) > 4: return False
    return len(seen) == 4


GEM = re.compile(r'\b(ruby|sapphire|emerald|diamond|jacinth|amethyst|citrine|aquamarine|topaz|turquoise|opal|garnet|'
                 r'agate|jade|jet|obsidian|chrysoberyl|amber|zircon|fluorite|dilithium|worthless piece|gem|'
                 r'violet|blue|green|red|white|orange|yellow|black|gray|brown) (?:gem|stone|crystal|glass)|'
                 r'\b(ruby|sapphire|emerald|diamond|jacinth|amethyst|citrine|aquamarine|topaz|turquoise|black opal|'
                 r'opal|garnet|agate|jade|jet|obsidian|chrysoberyl|amber|zircon|fluorite|dilithium crystal|'
                 r'worthless piece of [\w ]+|gems?)\b', re.I)

R_FLOOR = re.compile(r'\$ - (\d+) gold pieces?(?: \((\d+) in total\))?')
R_PUT = re.compile(r'You put (\d+) gold pieces? into (.+?)\.(?:\s|$)')
R_DROP = re.compile(r'You drop (\d+) gold pieces?')
R_SOLD = re.compile(r'You sold (.+?) for (\d+) gold pieces?')
R_BOUGHT = re.compile(r'You bought (.+?) for (\d+) gold pieces?')
R_OFFER = re.compile(r'How much will you offer(?: \(suggested: (\d+) or (\d+)\))?\?\s*(\d*)')
R_TIER = [('protection', re.compile(r'Thou hast been rewarded for thy devotion')),
          ('generous', re.compile(r'Thy selfless generosity is deeply appreciated')),
          ('pious', re.compile(r'Thou art indeed a pious individual|I bestow upon thee a blessing')),
          ('cheapskate', re.compile(r'Cheapskate')),
          ('thanks', re.compile(r'I thank thee for thy contribution')),
          ('regret', re.compile(r'Thou shalt regret thine action'))]
R_DOWHAT = re.compile(r'Do what with (?:your |the )?(.+?)\?')
R_CONTENTS = re.compile(r'Contents of (?:your |the )?(.+?):')
R_BARE_GOLD = re.compile(r'^[\u2502 ]*(\d+) gold pieces?[\u2502 ]*$')
R_KILL = re.compile(r'You (?:kill|destroy)|is killed|dies[.!]|is destroyed|You murderer')
R_THEFT = re.compile(r'purse feels lighter|steals? (?:some |your )?gold|stole \d+ gold|leprechaun hits|nymph')
R_CREDIT = re.compile(r'credit|refund|You get \d+ gold|gives you \d+')
R_CHARGE = re.compile(r'charged \d+|You are charged|usage fee')
R_BRIBE = re.compile(r'bribe|You offer .* gold|demon')


def norm_container(name):
    n = name.lower().strip()
    n = re.sub(r'^(?:an?|the|your)\s+', '', n)
    n = re.sub(r'\s+', ' ', n)
    return n[:48]


def load_xlog():
    x = {}
    for line in open(XLOG, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in r: x[(r['name'], r['starttime'])] = r
    return x


def band(d):
    if not d: return 'unk'
    return '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15-19' if d <= 19 else '20-24' if d <= 24 else '25-29' if d <= 29 else '30+'


def stage(t):
    return min(int(t // 10000), 7) * 10  # 0,10,...,70 (thousands of turns)


def process_piece(path, turns):
    L = []
    for l in open(path):
        try: L.append(json.loads(l))
        except Exception: pass
    hdr = L[0] if L and L[0].get('k') == 'H' else {}
    lim = turns + 300
    M = []
    last = None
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
    """Status-line gold is garbled while menus overlay the screen and the turn counter stalls.
    Keep only values that persist over at least 3 consecutive gold samples (2 at the ends of a piece);
    returns list of (first_index, last_index, value) for the kept runs."""
    idx = [i for i, r in enumerate(M) if r.get('g') is not None]
    runs = []
    k = 0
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
    """messages up to index i, at most n back, never before index lo, within dt turns of M[i]"""
    t = M[i]['t']
    return [M[j]['x'] for j in range(max(lo, i - n), i + 1) if abs(M[j]['t'] - t) <= dt]


def classify(M, i, lo, delta):
    x = M[i]['x']; R = recent(M, i, lo); joined = ' '.join(R)
    R1 = recent(M, i, lo, 1)
    if delta > 0:
        for s in R[::-1]:
            m = R_SOLD.search(s)
            if m:
                item = m.group(1)
                if re.match(r'the contents of', item): return 'sale: container contents', item
                return ('sale: gems' if GEM.search(item) else 'sale: other items'), item
        if re.search(r'for an ale', joined): return 'priest ale', None
        if any(re.search(r'\$ - \d+ gold pieces?', s) or 'gold pieces' in s for s in R):
            if any(re.search(r'Take out what|removing', s) for s in R1) or \
                    (any(R_DOWHAT.search(s) for s in R1) and not any('You see here' in s and 'gold' in s for s in R1)):
                return 'take-out of container', None
            if strict_vault(M[i].get('win')): return 'vault gold', None
            if any(R_KILL.search(s) for s in R): return 'monster drop (kill nearby)', None
            return 'floor gold', None
        if R_CREDIT.search(joined): return 'credit/refund', None
        return 'unlabelled rise', None
    if any(R_BOUGHT.search(s) for s in R): return 'shop purchase', None
    if any(R_OFFER.search(s) or any(p.search(s) for _, p in R_TIER) or 'contribution for the temple' in s for s in R) \
            or any(re.search(r'priest', s) for s in R):
        return 'priest donation', None
    if any(R_PUT.search(s) for s in R): return 'put into container', None
    if any(R_DROP.search(s) for s in R): return 'dropped', None
    if any(R_THEFT.search(s) for s in R): return 'theft (leprechaun/nymph)', None
    if any(R_CHARGE.search(s) for s in R): return 'shop fees/usage', None
    if any(R_BRIBE.search(s) for s in R): return 'bribe (probable)', None
    if any(re.search(r'You pay|You paid|pay\?|bill', s) for s in R): return 'shop purchase', None
    return 'unlabelled fall', None


def msg_amounts(R, pat):
    out = []
    for s in R:
        for m in re.finditer(pat, s): out.append(int(m.group(1)))
    return out


def verify(label, amt, v0, v1, R):
    """a label is kept only when a message in the window states this amount; otherwise the change is
    unexplained (possible status-line glitch)"""
    if label in ('floor gold', 'vault gold', 'monster drop (kill nearby)', 'take-out of container'):
        pk = msg_amounts(R, r'\$ - (\d+) gold pieces?')
        tot = msg_amounts(R, r'\((\d+) in total\)')
        if v1 in tot: return True
        return any(abs(sum(pk[:k]) - amt) <= max(2, 0.02 * amt) for k in range(1, len(pk) + 1)) or amt in pk
    if label.startswith('sale'):
        return amt in msg_amounts(R, r'for (\d+) gold pieces?') or amt in msg_amounts(R, r'(\d+) gold pieces?')
    if label == 'put into container':
        pu = msg_amounts(R, r'You put (\d+) gold pieces?')
        return amt in pu or (amt in msg_amounts(R, r'(\d+) gold pieces?'))
    if label == 'dropped':
        return amt in msg_amounts(R, r'You drop (\d+) gold pieces?')
    if label == 'shop purchase':
        return amt in msg_amounts(R, r'for (\d+) gold pieces?') or amt in msg_amounts(R, r'(\d+) zorkmids')
    return True


def infer_tier(offer, sug2):
    """C: offer in [2Sq,3Sq) is protection; the prompt shows Sq and 2Sq, so [sug2, 1.5*sug2)"""
    if not offer or not sug2: return None
    s1 = sug2 / 2.0
    if offer < s1: return 'low'
    if offer < sug2: return 'pious'
    if offer < 1.5 * sug2: return 'protection?'
    return 'generous'


def parse_dumplog(path):
    """final carried gold and gold inside each container from the dumplog"""
    if not os.path.exists(path): return None
    out = {'carried': 0, 'containers': {}}
    cur = None
    for line in open(path, errors='replace'):
        m = re.match(r'\s+\$ - (\d+) gold pieces', line)
        if m: out['carried'] = int(m.group(1)); continue
        m = re.match(r'Contents of (.+?):\s*$', line)
        if m: cur = norm_container(m.group(1)); out['containers'][cur] = out['containers'].get(cur, 0); continue
        if cur is not None:
            m = re.match(r'\s+(\d+) gold pieces?\s*$', line)
            if m: out['containers'][cur] += int(m.group(1)); continue
            if not line.startswith('  '): cur = None
    return out


def process_game(name, st, files, kind, role, turns, rec, dumpdir):
    G = {'name': name, 'start': st, 'kind': kind, 'role': role, 'turns': turns, 'pieces': [],
         'rise': collections.Counter(), 'fall': collections.Counter(),
         'rise_band': collections.defaultdict(collections.Counter),
         'rise_stage': collections.defaultdict(collections.Counter),
         'fall_stage': collections.defaultdict(collections.Counter),
         'sold': [], 'big': [], 'priest': [], 'container': {}, 'gold_samples': [], 'unobs_gap_turns': 0}
    cont = collections.defaultdict(lambda: {'put': 0, 'take': 0, 'anchors': [], 'bal': None, 'looks': 0,
                                            'first_seen_t': None})
    for path in files:
        hdr, M = process_piece(path, turns)
        if not M: continue
        ts = [r['t'] for r in M]
        piece = {'file': os.path.basename(path), 'first_T': min(ts), 'last_T': max(ts), 'obs_turns': 0}
        runs = stable_runs(M)
        piece['n_runs'] = len(runs)
        if len(runs) < 2:
            G['pieces'].append(piece); continue
        piece['open_gold'] = runs[0][2]; piece['close_gold'] = runs[-1][2]
        ob = collections.Counter(); since = collections.Counter(); opening = runs[0][2]
        gi = [i for i, r in enumerate(M) if r.get('g') is not None]
        for p0, p1 in zip(gi, gi[1:]):
            gp = M[p1]['t'] - M[p0]['t']
            if 0 <= gp <= 300:
                ob[band(M[p0].get('d'))] += gp; piece['obs_turns'] += gp
        cur_container = None
        cur = runs[0]
        cum = collections.Counter()    # external inflow by source since the piece started (container moves excluded)
        cumout = collections.Counter()
        for n in range(1, len(runs)):
            a0, a1, v0 = cur; b0, b1, v1 = runs[n]
            r0, r1 = M[a1], M[b0]
            gap = r1['t'] - r0['t']
            for j in range(a1, b0 + 1):
                x = M[j]['x']
                m = R_DOWHAT.search(x)
                if m: cur_container = norm_container(m.group(1))
            if gap < 0 or gap > 300:
                cur = runs[n]; continue
            delta = v1 - v0
            if delta == 0:
                cur = runs[n]; continue
            # uncorroborated jumps: a big change inside a few turns with no gold-related message is a status glitch
            label, item = classify(M, b0, a1, delta)
            amt = abs(delta)
            if not verify(label, amt, v0, v1, recent(M, b0, a1)):
                label = 'unlabelled rise' if delta > 0 else 'unlabelled fall'
            if label.startswith('unlabelled') and amt >= 200 and n < len(runs) - 1 and (M[b1]['t'] - M[b0]['t']) < 20:
                G['glitch_skipped'] = G.get('glitch_skipped', 0) + 1
                continue       # short-lived unexplained value: status-line glitch, keep the trusted balance
            cur = runs[n]
            d = r1.get('d') or r0.get('d')
            if delta > 0:
                G['rise'][label] += amt
                G['rise_band'][band(d)][label] += amt
                G['rise_stage'][stage(r1['t'])][label] += amt
                since[label] += amt
                if label != 'take-out of container': cum[label] += amt
                if label.startswith('sale'):
                    G['sold'].append({'t': r1['t'], 'd': d, 'what': (item or '')[:50], 'amt': amt, 'cls': label})
                if label == 'take-out of container' and cur_container:
                    c = cont[cur_container]; c['take'] += amt
                    if c['first_seen_t'] is None: c['first_seen_t'] = r1['t']
                    if c['bal'] is not None: c['bal'] = max(0, c['bal'] - amt)
            else:
                G['fall'][label] += amt
                G['fall_stage'][stage(r1['t'])][label] += amt
                if label != 'put into container': cumout[label] += amt
                if label == 'put into container':
                    cn = None
                    for s in recent(M, b0, a1)[::-1]:
                        m = R_PUT.search(s)
                        if m: cn = norm_container(m.group(2)); break
                    cn = cn or cur_container
                    if cn:
                        c = cont[cn]; c['put'] += amt
                        if c['first_seen_t'] is None: c['first_seen_t'] = r1['t']
                        if c['bal'] is not None: c['bal'] += amt
                if amt >= 500:
                    G['big'].append({'t': r1['t'], 'd': d, 'xl': r1.get('xl'), 'label': label, 'amt': amt,
                                     'on_hand_before': v0, 'since_prev_big': dict(since), 'opening_gold_of_piece': opening,
                                     'cum_ext_in': dict(cum), 'cum_ext_out': dict(cumout), 'piece_open_gold': runs[0][2],
                                     'piece_starts_at_game_start': piece['first_T'] <= 100,
                                     'container_known': sum(c['bal'] for c in cont.values() if c['bal'] is not None)})
                    since = collections.Counter(); opening = v1
            if len(G['gold_samples']) < 6000:
                G['gold_samples'].append((r1['t'], v1))
        piece['obs_by_band'] = dict(ob)
        # container contents screens
        last_do = None
        for i, r in enumerate(M):
            x = r['x']
            mdo = R_DOWHAT.search(x)
            if mdo: last_do = norm_container(mdo.group(1))
            m = R_CONTENTS.search(x)
            hn = norm_container(m.group(1)) if m else (last_do if re.search(r'Take out what\?', x) else None)
            if hn is None: continue
            c = cont[hn]; c['looks'] += 1
            if c['first_seen_t'] is None: c['first_seen_t'] = r['t']
            for j in range(i + 1, min(len(M), i + 60)):
                if abs(M[j]['t'] - r['t']) > 2: break
                mm = re.match(r'^\W*(?:\$\W*)?(\d+) gold pieces?\W*$', M[j]['x'])
                if mm:
                    c['bal'] = int(mm.group(1)); c['anchors'].append((r['t'], c['bal'], 'menu')); break
        # priest contacts
        for i, r in enumerate(M):
            m = R_OFFER.search(r['x'])
            if not m: continue
            j = i; offer = m.group(3); sug = (m.group(1), m.group(2))
            while j + 1 < len(M) and R_OFFER.search(M[j + 1]['x']) and abs(M[j + 1]['t'] - r['t']) <= 2:
                j += 1; mm = R_OFFER.search(M[j]['x'])
                if mm.group(3): offer = mm.group(3)
                if mm.group(1): sug = (mm.group(1), mm.group(2))
            if not sug[0]: continue
            tier = None
            for k in range(j, min(len(M), j + 30)):
                if abs(M[k]['t'] - r['t']) > 5: break
                for tn, rx in R_TIER:
                    if rx.search(M[k]['x']): tier = tn; break
                if tier: break
            off = int(offer) if offer else None; s2 = int(sug[1])
            if G['priest'] and abs(G['priest'][-1]['t'] - r['t']) <= 3 and G['priest'][-1]['suggested2'] == s2: continue
            gb = None
            for a, b, v in runs:
                if M[b]['t'] <= r['t'] and (M[b]['t'] >= r['t'] - 600 or True): gb = v
                if M[a]['t'] > r['t']: break
            G['priest'].append({'t': r['t'], 'd': r.get('d'), 'xl': r.get('xl'), 'suggested': int(sug[0]), 'suggested2': s2,
                                'offer': off, 'tier': tier, 'tier_inferred': infer_tier(off, s2), 'gold_before': gb,
                                'container_known': sum(c['bal'] for c in cont.values() if c['bal'] is not None),
                                'piece_first_T': piece['first_T'], 'piece_open_gold': runs[0][2]})
        G['pieces'].append(piece)
    dl = parse_dumplog(os.path.join(dumpdir, f'{name}.{st}.txt'))
    G['dumplog'] = dl
    G['container'] = {k: dict(v, anchors=v['anchors'][:40]) for k, v in cont.items()}
    for k in ('rise', 'fall'): G[k] = dict(G[k])
    G['rise_band'] = {k: dict(v) for k, v in G['rise_band'].items()}
    G['rise_stage'] = {k: dict(v) for k, v in G['rise_stage'].items()}
    G['fall_stage'] = {k: dict(v) for k, v in G['fall_stage'].items()}
    return G


def main():
    x = load_xlog()
    games = collections.defaultdict(list)
    for f in sorted(os.listdir(RAW)):
        m = re.match(r'(.+?)-(\d{9,10})', f)
        if m: games[(m.group(1), m.group(2))].append(os.path.join(RAW, f))
    n = 0
    for (name, st), files in games.items():
        r = x.get((name, st))
        if not r: continue
        a = r.get('achieveX', '')
        kind = 'ascended' if r['death'] == 'ascended' else 'near' if ('defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20) else None
        if not kind: continue
        G = process_game(name, st, sorted(files), kind, r.get('role'), int(r['turns']), r, DUMP)
        G['xlog_gold'] = int(r.get('gold', 0) or 0); G['maxlvl'] = int(r['maxlvl'])
        G['wish_cnt'] = r.get('wish_cnt')
        json.dump(G, open(os.path.join(OUT, f'{name}-{st}.json'), 'w'))
        n += 1
    print('games', n)


main()
