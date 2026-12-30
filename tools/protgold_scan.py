#!/usr/bin/env python3
"""Where the gold comes from before the first protection purchase: per-game ledger from the message tables.

Run on minisforum (Python 3 stdlib only; reads /share/u/davidbau/nao and the neighbouring tools/gold_ledger.py):
    python3 protgold_scan.py OUT.json        (a few minutes, 16 workers)
then  python3 tools/protgold_analyze.py OUT.json data/protgold-summary.json data/protgold-summary.md   (repository root)

Cohort, pieces, coverage and curses de-dup follow tools/ordering_scan.py: games of 1,000+ turns, capped accounts left out, strong = ascenders +
near-ascenders (rawN pieces, dumplog for exact Mines and Minetown turns and the Minetown level), ordinary = rawN/rawOrd/rawOrdC pieces.
Only games whose recording runs unbroken from the start (first record by turn 300, gaps of 300 turns or less) up to the first protection purchase
('Thou hast been rewarded for thy devotion', priest.c) are kept; everything is counted from turn 1 to the offer prompt of that purchase.

Gold gained is read from the status-line gold (tools/gold_ledger.py stable_runs: a value must persist over three readings) and each rise is given
to the messages in the window between two stable values: '$ - N gold pieces' pickups (labelled by context: monster drop = a kill within 3 turns,
vault = the vault-heist detector of tools/ordinary_vault.py raw_heists or a closed 2x2 window, dug out = a dig message within 3 turns, own gold
re-picked = gold the hero dropped on that level, loot of a floor chest or box = 'loot it' / 'You carefully open', take-out of the hero's own
container = internal move, not a gain), 'You sold ... for N gold pieces' sales, and a remainder with no message ('cause not found').
Falls are labelled with gold_ledger.classify (donation, put into container, drop, shop purchase, theft, ...).
Mines gold is the gold gained between the last descent from Dlvl 2-4 that leads to the purchase level and the purchase (3 or 4 levels below the
branch is Minetown), plus, for games with a dumplog, from the exact first Mines entry until the hero is back above the branch level.
"""
import collections, glob, json, multiprocessing, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAO = '/share/u/davidbau/nao'
OUT = sys.argv[1]
src = open(os.path.join(HERE, 'gold_ledger.py')).read()
exec(src[src.index('WALL = set('):src.index('def process_game')])   # strict_vault, stable_runs, classify, verify, regexes (no duplication)

R_PICK = re.compile(r'\$ - (\d+) gold pieces?(?: \((\d+) in total\))?\s*[.]')
R_PRIZE = re.compile(r'Thou hast been rewarded for thy devotion')
R_LOOT = re.compile(r'loot it|You carefully open|You open the|You unlock|There is an? .* here, loot')
R_DIG = re.compile(r'You dig|You succeed in cutting away|You cut through|You loosen a rock|You make an opening|chipping|digging')
R_KILLN = re.compile(r'You (?:kill|destroy|murderer)|[Yy]ou (?:kill|destroy) (?:the |an? )?([a-z ,\-]+?)[!.]|The ([a-z ,\-]+?) (?:is killed|dies|is destroyed)')
R_PICK_LOOSE = re.compile(r'\$ - (\d+) gold pieces?')
R_HELLO = re.compile(r'Hello,? stranger')
R_SOLDN = re.compile(r'You sold (.+?) for (\d+) gold pieces?')


def xlog_rows():
    rows = {}
    per = collections.Counter(); per100 = collections.Counter()
    for l in open(NAO + '/xlog500.txt', errors='replace'):
        r = dict(f.split('=', 1) for f in l.rstrip('\n').split('\t') if '=' in f)
        if 'name' not in r or 'turns' not in r: continue
        rows[(r['name'], r['starttime'])] = r
        if int(r['turns']) >= 1000: per[r['name']] += 1
        per100[r['name']] += 1
    return {k: r for k, r in rows.items() if int(r['turns']) >= 1000 and per[k[0]] <= 100 and per100[k[0]] <= 500}


def group_of(r):
    if r['death'] == 'ascended': return 'ascended'
    ach = set(r.get('achieveX', '').split(','))
    return 'near' if ({'defeated_medusa', 'entered_gehennom'} & ach or int(r['maxlvl']) >= 20) else 'ordinary'


def dumplog(path):
    t = open(path, errors='replace').read()
    ev = {}
    for ln in t.split('\n'):
        mm = re.match(r'\s*(\d+): (.*)$', ln)
        if not mm: continue
        tu, s = int(mm.group(1)), mm.group(2)
        if s == 'entered the Gnomish Mines': ev.setdefault('M', tu)
        elif s == 'reached Mine Town': ev.setdefault('T', tu)
    d = {}; lvl = None; sect = None
    for ln in t.split('\n'):
        ms = re.match(r" (The Dungeons of Doom|Gehennom|The Gnomish Mines|The Quest|Fort Ludios|Vlad's Tower|Sokoban|The Elemental Planes)[^:]*:", ln)
        if ms: sect = ms.group(1)
        mm = re.match(r'\s+Level (\d+):', ln)
        if mm: lvl = int(mm.group(1))
        if sect == 'The Dungeons of Doom' and 'Stairs down to The Gnomish Mines' in ln: d['branch'] = lvl
        if sect == 'The Gnomish Mines' and 'temple' in ln: d['minetown'] = lvl
    return ev, d


def load_pieces(path):
    L = []
    for l in open(path):
        try: L.append(json.loads(l))
        except Exception: pass
    return L


def merged_stream(paths):
    """Records of all pieces of a game in turn order; consecutive duplicates (curses re-display) dropped; an overlapping piece is cut where an earlier one already reached."""
    ps = []
    for p in paths:
        L = load_pieces(p)
        M = [r for r in L if r.get('k') == 'm' and r.get('t') is not None]
        if M: ps.append((M[0]['t'], M[-1]['t'], M))
    ps.sort(key=lambda p: (p[0], p[1]))
    cov = [[a, b] for a, b, _ in ps]
    hi = -1; out = []; last = None
    for a, b, M in ps:
        for r in M:
            if r['t'] < hi: continue
            key = (r['t'], r['x'][:80], r.get('g'))
            if key == last: continue
            last = key; out.append(r)
        hi = max(hi, b)
    return out, cov


def prefix_cov(cov):
    cov = sorted(cov)
    if not cov or cov[0][0] > 300: return -1
    end = cov[0][1]
    for a, b in cov[1:]:
        if a <= end + 300: end = max(end, b)
        else: break
    return end


def offer_info(M, i):
    m = R_OFFER.search(M[i]['x'])
    j = i; offer = m.group(3); sug = (m.group(1), m.group(2))
    while j + 1 < len(M) and R_OFFER.search(M[j + 1]['x']) and abs(M[j + 1]['t'] - M[i]['t']) <= 2:
        j += 1; mm = R_OFFER.search(M[j]['x'])
        if mm.group(3): offer = mm.group(3)
        if mm.group(1): sug = (mm.group(1), mm.group(2))
    return j, (int(offer) if offer else None), sug


def process_game(key, g, paths, dumpdir):
    M, cov = merged_stream(paths)
    Tc = prefix_cov(cov)
    out = dict(g, cov=cov, Tc=Tc)
    if Tc < 0 or not M: return out
    # all rewarded messages (recorded purchases), first one inside the unbroken prefix
    prizes = []
    for i, r in enumerate(M):
        if R_PRIZE.search(r['x']) and (not prizes or r['t'] - prizes[-1][0] > 3): prizes.append((r['t'], i))
    out['purchases_recorded'] = [p[0] for p in prizes]
    if not prizes or prizes[0][0] > Tc: return out
    tp, ip = prizes[0]
    # the offer prompt that led to it
    io = None
    for i in range(ip, max(-1, ip - 60), -1):
        if R_OFFER.search(M[i]['x']) and M[i]['t'] >= tp - 6:
            io = i
            while io - 1 >= 0 and R_OFFER.search(M[io - 1]['x']) and abs(M[io - 1]['t'] - M[io]['t']) <= 2: io -= 1
            break
    if io is None: return out
    j, offer, sug = offer_info(M, io)
    if not sug[0]: return out
    cut = io
    P = M[:cut + 1]
    out['purchase'] = dict(t=tp, t_prompt=M[io]['t'], d=M[io].get('d'), xl=M[io].get('xl'), g=M[io].get('g'), s1=int(sug[0]), s2=int(sug[1]), offer=offer)
    # earlier priest contacts (refused or small offers) before the purchase
    contacts = []
    for i in range(cut):
        if R_OFFER.search(M[i]['x']):
            jj, off, sg = offer_info(M, i)
            if sg[0] and (not contacts or M[i]['t'] - contacts[-1]['t'] > 3):
                contacts.append(dict(t=M[i]['t'], d=M[i].get('d'), xl=M[i].get('xl'), g=M[i].get('g'), s2=int(sg[1]), offer=off))
    out['earlier_contacts'] = contacts
    # level, XL and gold timelines
    dl = []; xl = []; last_d = None; last_x = None
    for r in P:
        d = r.get('d')
        if d is not None and d != last_d: dl.append([r['t'], d]); last_d = d
        x = r.get('xl')
        if x is not None and x != last_x: xl.append([r['t'], x]); last_x = x
    out['dl'] = dl; out['xlt'] = xl
    # the descent that began the trek to the purchase level (Dlvl 2-4 -> next)
    dp = out['purchase']['d']
    ov = g.get('ov') or {}; evd = g.get('ev') or {}
    def last_descent(b):
        for n in range(len(dl) - 1, 0, -1):
            if dl[n - 1][1] == b and dl[n][1] == b + 1 and all(x[1] > b for x in dl[n:]):
                return dict(t=dl[n][0], b=b)
        return None
    trek = None; town = None
    if ov.get('branch'):                      # dumplog: the branch level and the Minetown level are known
        if dp == ov.get('minetown'):
            trek = town = last_descent(ov['branch'])
    elif dp is not None:                      # ordinary: Minetown is 3 or 4 levels below the branch (Dlvl 2-4); the smaller branch level that fits
        for b in (dp - 4, dp - 3):
            if 2 <= b <= 4 and last_descent(b):
                trek = town = last_descent(b); break
    out['trek'] = trek; out['minetown_trek'] = bool(town)
    ex = []
    wins = []
    if town: wins.append([town['t'], M[io]['t'] + 1, town['b']])
    if evd.get('M') is not None and ov.get('branch'):
        b = ov['branch']; t0 = evd['M']; t1 = None
        for t, d in dl:
            if t > t0 + 5 and d <= b: t1 = t; break
        wins.append([t0 - 3, t1 if t1 is not None else M[io]['t'] + 1, b])
    def in_mines(t, d):
        return any(a <= t < z and d is not None and d > b for a, z, b in wins)
    # gold runs
    runs = stable_runs(P)
    # pickups with positions for the vault detector
    picks = []
    for i, r in enumerate(P):
        m = R_PICK.search(r['x'])
        if m and 'Take out' not in r['x']:
            picks.append((r.get('loc'), r['t'], int(m.group(1)), tuple(r['hero']) if r.get('hero') else None))
    heist_t = vault_heists(picks)
    # opening gold
    og = None
    for r in P[:80]:
        if r.get('g') is not None and r['t'] <= 10 and r.get('hero'): og = r['g']; break
    if og is None and runs: og = runs[0][2]
    out['opening_gold'] = og
    ev = []; cont = []; falls = []; dropped = collections.defaultdict(int)
    samples = [[P[a]['t'], v] for a, b, v in runs]
    cur = runs[0] if runs else None
    unobs = 0
    sold_seen = set()
    for n in range(1, len(runs)):
        a0, a1, v0 = cur; b0, b1, v1 = runs[n]
        r0, r1 = P[a1], P[b0]
        gap = r1['t'] - r0['t']
        if gap < 0 or gap > 300:
            unobs += max(0, gap); cur = runs[n]; ev.append(dict(t=r1['t'], d=r1.get('d'), label='unobserved gap', amt=v1 - v0, gap=gap)); continue
        delta = v1 - v0
        if delta == 0: cur = runs[n]; continue
        cur = runs[n]
        d = r1.get('d') or r0.get('d')
        if delta < 0:
            label, _ = classify(P, b0, a1, delta)
            amt = -delta
            if not verify(label, amt, v0, v1, recent(P, b0, a1)): label = 'unlabelled fall'
            e = dict(t=r1['t'], d=d, xl=r1.get('xl'), label=label, amt=-amt, x=P[b0]['x'][:100])
            if label == 'put into container':
                cn = None
                for s in recent(P, b0, a1)[::-1]:
                    mm = R_PUT.search(s)
                    if mm: cn = norm_container(mm.group(2)); break
                e['cont'] = cn
                cont.append([r1['t'], -0, amt, cn])
            if label == 'dropped': dropped[r1.get('loc')] += amt
            falls.append(e)
            continue
        # a rise: share it between the messages in the window a1..b0 (and the few records before a1 that carry the pickup)
        lo = max(0, a1 - 3)
        items = []
        for i in range(lo, b0 + 1):
            r = P[i]; x = r['x']
            m = R_PICK.search(x)
            if m and not R_CONTENTS.search(x):
                items.append((i, 'pick', int(m.group(1)), r))
            ms = R_SOLDN.search(x)
            if ms:
                items.append((i, 'sold', int(ms.group(2)), r, ms.group(1)))
        used = 0; got = []
        def take_items(items):
            nonlocal used
            for it in items:
                i = it[0]; r = it[3]; amt = min(it[2], delta - used)
                if amt <= max(1, 0.01 * delta) and used > 0: continue
                if amt <= 0: break
                if it[1] == 'sold':
                    lab = 'sale: container contents' if re.match(r'the contents of', it[4]) else ('sale: gems' if GEM.search(it[4]) else 'sale: other items')
                else:
                    lab = classify_pick(P, i, lo if lo < i else i, r, heist_t, dropped, in_mines, wins)
                used += amt
                got.append((i, lab, amt, r))
        take_items(items)
        if delta - used > max(2, 0.02 * delta):
            # menu lines ('$ - N gold pieces' without the closing period) in the window
            loose = []
            for i in range(lo, b0 + 1):
                m = R_PICK_LOOSE.search(P[i]['x'])
                if m and not R_PICK.search(P[i]['x']) and not R_CONTENTS.search(P[i]['x']): loose.append((i, 'pick', int(m.group(1)), P[i]))
            take_items(loose)
        rest0 = delta - used
        if rest0 > max(2, 0.02 * delta):
            # container work near the rise (take out of the hero's bag, or loot of a floor chest) without a pickup message
            near = [P[i]['x'] for i in range(max(0, a1 - 12), min(len(P), b0 + 5)) if abs(P[i]['t'] - r1['t']) <= 8]
            if any(R_LOOT.search(x) for x in near) and any(re.search(r'Take out what|removing|loot', x) for x in near):
                got.append((b0, 'loot of a floor chest or box', rest0, r1)); used += rest0
            elif any(re.search(r'Take out what|Do what with the|removing|take out', x) for x in near):
                got.append((b0, 'take-out of own container', rest0, r1)); used += rest0
        for i, lab, amt, r in got:
            if lab == 'floor gold' and dropped.get(r.get('loc'), 0) > 0:
                # gold the hero dropped on this level and picked up again is not new gold
                take = min(amt, dropped[r.get('loc')]); dropped[r.get('loc')] -= take
                ev.append(dict(t=r['t'], d=r.get('d'), xl=r.get('xl'), label='own dropped gold re-picked', amt=take, x=r['x'][:100], mines=bool(in_mines(r['t'], r.get('d')))))
                amt -= take
                if amt <= 0: continue
            e = dict(t=r['t'], d=r.get('d'), xl=r.get('xl'), label=lab, amt=amt, x=r['x'][:100], mines=bool(in_mines(r['t'], r.get('d'))))
            if lab.startswith('monster drop'): e['mon'] = last_kill(P, i)
            ev.append(e)
            if lab == 'take-out of own container': cont.append([r['t'], amt, 0, None])
        rest = delta - used
        if rest > max(2, 0.02 * delta):
            ev.append(dict(t=r1['t'], d=d, xl=r1.get('xl'), label='cause not found', amt=rest, x=P[b0]['x'][:100], mines=bool(in_mines(r1['t'], d))))
    out['events'] = ev; out['falls'] = falls; out['cont'] = cont; out['samples'] = samples; out['unobserved_turns'] = unobs
    out['heists'] = sorted(heist_t.values())
    # gold-on-hand at the prompt: the status line; plus the last stable run before it
    out['gold_run_before'] = runs[-1][2] if runs else None
    out['mines_windows'] = wins
    out['credit_msgs'] = sum(1 for r in P if re.search(r'added to your credit|[Cc]redit is erased|[Cc]redit is reduced', r['x']))
    out['cov_turns'] = sum(b - a for a, b in cov)
    # first Dlvl-2 arrival
    return out


def classify_pick(P, i, lo, r, heist_t, dropped, in_mines, wins):
    R = recent(P, i, max(0, i - 14))
    R1 = recent(P, i, max(0, i - 14), 1)
    joined = ' '.join(R)
    loc = r.get('loc')
    if any(re.search(r'Take out what|removing', s) for s in R1) or (any(R_DOWHAT.search(s) for s in R1) and not any('You see here' in s and 'gold' in s for s in R1)):
        if any(R_LOOT.search(s) for s in R):
            return 'loot of a floor chest or box'
        return 'take-out of own container'
    if loc in heist_t and abs(r['t'] - heist_t[loc]) <= 20:
        return 'vault'
    if strict_vault(r.get('win')): return 'vault'
    if any(R_KILL.search(s) for s in R): return 'monster drop'
    if any(R_DIG.search(s) for s in R): return 'dug out'
    return 'floor gold'


def last_kill(P, i):
    for j in range(i, max(-1, i - 14), -1):
        if abs(P[j]['t'] - P[i]['t']) > 3: break
        m = re.search(r'You (?:kill|destroy) (?:the |an? )?([A-Za-z ,\-\']+?)[!.]|The ([A-Za-z ,\-\']+?) (?:is killed|dies|is destroyed)', P[j]['x'])
        if m: return (m.group(1) or m.group(2)).strip()
    return None


def vault_heists(picks):
    """tools/ordinary_vault.py raw_heists: three or more pickups of 51+ gold on one level within 15 turns of each other, hero positions in one 2x2 block -> {loc: t0}"""
    pk = sorted((p for p in picks if p[2] >= 51), key=lambda p: p[1]); cls = []; cur = []
    for p in pk:
        if cur and (p[0] != cur[-1][0] or p[1] - cur[-1][1] > 15): cls.append(cur); cur = []
        cur.append(p)
    if cur: cls.append(cur)
    out = {}
    for c in cls:
        pos = {p[3] for p in c if p[3]}
        if len(pos) >= 3 and len(c) >= 3 and max(a for a, b in pos) - min(a for a, b in pos) <= 1 and max(b for a, b in pos) - min(b for a, b in pos) <= 1:
            out[c[0][0]] = c[0][1]
    return out


def work(args):
    key, g, paths, dumpdir = args
    try:
        return process_game(key, g, paths, dumpdir)
    except Exception as e:
        import traceback
        return dict(g, error=traceback.format_exc()[-400:])


def main():
    X = xlog_rows()
    paths = collections.defaultdict(list)
    raw = NAO + '/events/rawN/'
    for e in json.load(open(raw + 'MANIFEST.json')):
        if e['layout_class'] not in ('tty', 'curses') or not e.get('status_ok'): continue
        key = tuple(e['game'])
        if key in X: paths[key].append(raw + e['path'])
    for sub in ('rawOrd', 'rawOrdC'):
        for p in glob.glob(NAO + '/events/v2/' + sub + '/*.jsonl'):
            m = re.match(r'(.+)-(\d{9,10})(?:-\d{4}-\d\d-\d\d\..*)?\.ttyrec', os.path.basename(p))
            if not m: continue
            key = (m.group(1), m.group(2))
            if key in X and group_of(X[key]) == 'ordinary': paths[key].append(p)
    jobs = []
    for key, ps in paths.items():
        r = X[key]
        g = dict(key=key[0] + '|' + key[1], name=key[0], start=key[1], group=group_of(r), role=r['role'], race=r.get('race'), align=r.get('align'),
                 turns=int(r['turns']), death=r['death'], xlog_gold=r.get('gold'))
        f = NAO + '/dumplogs/%s.%s.txt' % key
        if g['group'] != 'ordinary' and os.path.exists(f):
            g['ev'], g['ov'] = dumplog(f)
        jobs.append((key, g, ps, None))
    with multiprocessing.Pool(16) as pool:
        res = pool.map(work, jobs, chunksize=4)
    json.dump(res, open(OUT, 'w'))
    c = collections.Counter((g['group'], 'purchase' in g, 'error' in g) for g in res)
    print(len(res), dict(c))


if __name__ == '__main__':
    main()
