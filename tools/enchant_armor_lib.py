"""Shared helpers for the enchant_armor_* scripts: game loading and merging of scan pieces, the enchant-armor gain
distribution of NetHack 5.0 (read.c seffect_enchant_armor), item parsing, account weighting."""
import collections, json, os, random, re, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ac_gainers_lib as L

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE2 = os.environ.get('ENCH_TABLE', os.path.join(HERE, '..', 'data', 'enchant-armor-table.json'))
SLOTS = ('body', 'cloak', 'shirt', 'helm', 'gloves', 'boots', 'shield')
PROOF_RE = re.compile(r'\b(?:rustproof|fireproof|corrodeproof|rotproof|tempered|fixed|erodeproof)\b')
_t2 = None


def table2():
    global _t2
    if _t2 is None:
        _t2 = {r['name']: r for r in json.load(open(TABLE2))}
    return _t2


def armor_info(text):
    """(slot, table row or None) for an item text; the row gives magic, elven, damageable."""
    r, _ = L.find_armor(text)
    if r is None:
        return None, None
    return r['slot'], table2().get(r['name'])


def enchant_of(text):
    m = re.search(r'(?<![\w])([+-]\d+)(?![\d:])', text)
    return int(m.group(1)) if m else None


def gain_dist(spe, magic, elven, blessed):
    """Distribution of the enchantment gained s by an uncursed or blessed scroll of enchant armor read on armor at spe
    (read.c seffect_enchant_armor, NetHack 5.0).  Returns (p_evaporate, {s: p}) where the dict is over the cases where
    the armor survives.  s = (4 - spe) / 2 with C truncation, +1 for elven armor, +1 for non-magic armor, +1 if blessed;
    s <= 0 gives 0 (or 1 with chance 1/spe when spe > 0); else rnd(s).  Above +3 (+5 elven) the armor evaporates
    with chance (spe - 1) / spe."""
    pev = 0.0; surv = 1.0
    if spe > (5 if elven else 3):
        pev = (spe - 1) / spe; surv = 1 - pev
    base = int((4 - spe) / 2)
    if elven:
        base += 1
    if not magic:
        base += 1
    if blessed:
        base += 1
    d = {}
    if base <= 0:
        p1 = 1.0 / spe if spe > 0 else 0.0
        d = {0: 1 - p1}
        if p1:
            d[1] = p1
    else:
        base = min(base, 11)
        d = {k: 1.0 / base for k in range(1, base + 1)}
    return pev, {k: v * surv for k, v in d.items()}


def max_uncursed_gain(spe, magic, elven):
    pev, d = gain_dist(spe, magic, elven, False)
    return max(d) if d else 0


def acct_mean(pairs):
    """pairs: [(account, value)] -> (mean over accounts of the account's mean, n accounts, n values)."""
    by = collections.defaultdict(list)
    for a, v in pairs:
        if v is not None:
            by[a].append(v)
    if not by:
        return None, 0, 0
    return statistics.mean(statistics.mean(v) for v in by.values()), len(by), sum(len(v) for v in by.values())


def acct_ratio(pairs):
    """pairs: [(account, numerator, denominator)] -> account-weighted ratio (mean over accounts with denominator > 0 of
    num/den), pooled ratio, n accounts, den total."""
    by = collections.defaultdict(lambda: [0, 0])
    for a, n, d in pairs:
        by[a][0] += n; by[a][1] += d
    use = {a: v for a, v in by.items() if v[1] > 0}
    if not use:
        return None, None, 0, 0
    pooled = sum(v[0] for v in use.values()) / sum(v[1] for v in use.values())
    return statistics.mean(v[0] / v[1] for v in use.values()), pooled, len(use), sum(v[1] for v in use.values())


def boot(pairs_fn, accounts, n=300, seed=3):
    """Bootstrap 5-95 percentile over accounts: pairs_fn(list of accounts) -> statistic."""
    rnd = random.Random(seed)
    accounts = list(accounts)
    vals = []
    for _ in range(n):
        v = pairs_fn([rnd.choice(accounts) for _ in accounts])
        if v is not None:
            vals.append(v)
    vals.sort()
    if len(vals) < 20:
        return None
    return [vals[int(0.05 * len(vals))], vals[int(0.95 * len(vals))]]


def load_games(scanfile, min_turns=1000):
    """Merge scan pieces into games.  Returns {key: game} with ev (merged, time ordered), cov (covered turns), iv (covered
    intervals), starts (first covered turn)."""
    games = {}
    for line in open(scanfile):
        r = json.loads(line)
        g = games.setdefault(r['key'], {'key': r['key'], 'name': r['name'], 'group': r['group'], 'role': r['role'],
                                        'turns': r['turns'], 'pieces': [], 'ev': []})
        pi = len(g['pieces'])
        g['pieces'].append({'id': r['id'], 'reader': r['reader'], 'first_T': r['first_T'], 'last_T': r['last_T'],
                            'layout': r['layout']})
        for e in r['ev']:
            if e[1] is None:
                continue
            g['ev'].append((e, r['reader'], pi))
    for g in games.values():
        g['ev'] = merge_events(g['ev'])
        g['cov'], g['starts'], g['iv'] = coverage(g)
        g['frac'] = g['cov'] / max(1, g['turns'])
    return games


SIGLEN = {'glow': 5, 'conf': 3, 'dip': 3, 'grease': 1, 'wear': 1, 'off': 1, 'wrow': 1, 'scr': 1, 'got': 1, 'dipq': 1,
          'write': 1, 'altar': 2, 'good': 1, 'merge': 1, 'wish': 0, 'read': 0, 'skin': 0, 'dress': 0}
ROWKINDS = ('wrow', 'scr', 'got')


def merge_events(evs):
    """evs: [(event, reader, piece)].  One real event is seen once per reader (and once per overlapping piece of a
    reader); two readers see it a turn apart at most.  An event matches an earlier kept event of the same kind and text
    if it comes from the other reader within 3 turns (the kept one is then left, or replaced by the tty copy when only
    that has the AC after the change) or from another piece of the same reader at the same turn.  Inventory-row events
    (wrow, scr, got) are state samples: the same row within 300 turns is one sample."""
    evs = sorted(evs, key=lambda x: (x[0][1], 0 if x[1] == 'tty' else 1))
    out = []; kept = collections.defaultdict(list)
    for e, rd, pi in evs:
        sig = (e[0], tuple(e[5:5 + SIGLEN.get(e[0], 1)]))
        dup = None
        for k in kept[sig]:
            ke, krd, kpi, used = out[k]
            if e[0] in ROWKINDS:
                if abs(ke[1] - e[1]) <= 300:
                    dup = k; break
            elif krd != rd and abs(ke[1] - e[1]) <= 3 and not used:
                dup = k; break
            elif krd == rd and kpi != pi and ke[1] == e[1]:
                dup = k; break
        if dup is not None:
            ke, krd, kpi, used = out[dup]
            if krd != rd:
                out[dup][3] = True
            if e[0] in ('glow', 'conf') and len(ke) < 11 and len(e) >= 11:
                out[dup][0] = e
            continue
        kept[sig].append(len(out))
        out.append([e, rd, pi, False])
    return [x[0] for x in out]


def coverage(g):
    """(covered turns, first covered turn, merged intervals) of a game's recorded pieces, clipped to the game length."""
    iv = []
    for p in g['pieces']:
        if p['first_T'] is None or p['last_T'] is None:
            continue
        a = p['first_T']; b = min(p['last_T'], g['turns'] + 50)
        if b > a:
            iv.append((a, b))
    iv.sort()
    merged = []
    for a, b in iv:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    tot = sum(b - a for a, b in merged)
    return min(tot, g['turns']), (merged[0][0] if merged else None), merged
