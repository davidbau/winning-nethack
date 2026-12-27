#!/usr/bin/env python3
"""Tables from the inferred getpos key sequences (farlook_keys_infer.py output) by group and account.

usage: farlook_keys_report.py INFER.jsonl LABELS.json XLOG OUT.json SCAN.jsonl [SCAN.jsonl ...]

Groups are the cmds-scan labels: ascended, near, other.  Account weighting: each statistic is computed per account and
the median is taken across accounts (accounts over the book's cohort caps, more than 100 games of 1,000+ turns or more
than 500 of 100+ turns, are left out).  Pooled counts are given next to them.  Rates are per 1,000 observed turns
(tools/cmds_scan.py rule), accounts with at least 3,000 observed turns.
"""
import collections, json, os, random, re, statistics, sys

GROUPS = ['ascended', 'near', 'other']
HOT = set('mMoOdDxXaAzZ')
SYMK = set('<>_{^\\')
PLAINK = set('hjklyubn')
BIGK = set('HJKLYUBN')
MIN_SHARE_N = 5          # farlooks an account needs to enter a share median
MIN_TURNS = 3000


def load_skip(xlogf):
    n1000 = collections.Counter(); n100 = collections.Counter()
    for l in open(xlogf, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' not in d or 'turns' not in d:
            continue
        t = int(d['turns'])
        if t >= 1000: n1000[d['name']] += 1
        if t >= 100: n100[d['name']] += 1
    return {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}


TERR_EXACT = {'stone', 'wall', 'doorway', 'broken door', 'open door', 'closed door', 'door', 'iron bars', 'tree',
              'floor of a room', 'dark part of a room', 'corridor', 'lit corridor', 'fountain', 'throne', 'sink', 'grave',
              'opulent throne', 'ice', 'air', 'cloudy area', 'fog/vapor cloud', 'unexplored area', 'unexplored', 'engraving',
              'headstone', 'raised drawbridge', 'lowered drawbridge', 'portcullis', 'shallow sea', 'moat', 'swamp', 'pond',
              'water', 'lava', 'molten lava', 'pool of water', 'altar', 'staircase up', 'staircase down', 'ladder up',
              'ladder down', 'branch staircase up', 'branch staircase down', 'branch ladder up', 'branch ladder down',
              'pit', 'spiked pit', 'hole', 'trap door', 'web', 'magic portal', 'land mine', 'vibrating square',
              'anti-magic field', 'level teleporter', 'squeaky board', 'bear trap', 'sleeping gas trap', 'a trap',
              'dungeon', 'drawbridge', 'wall of water', 'poison cloud', 'doorway (open)', 'bars', 'engraving in the corridor',
              'unlit area', 'dark area'}
MSG = re.compile(r'^(You |Pick |Where |Unknown |Can\'t |Move cursor|Tip|Done|There |It |The |Automatic|Using|Not |Limiting|Skipping|Z|--)')


def dclass(d):
    """terr / obj / mon / None (not an autodescribe line) for an autodescribe or farlook description."""
    d = d.strip()
    if not d or MSG.match(d):
        return None
    d = re.sub(r' \((no travel path|invalid target)\)', '', d)
    d = re.sub(r' <\d+,\d+>$', '', d)
    d = re.sub(r' \[\d+,\d+\]$', '', d)
    dl = d.lower()
    if dl in TERR_EXACT or dl.endswith(' trap') or dl.endswith(' altar') or dl.endswith(' staircase up') or dl.endswith(' staircase down') \
            or re.fullmatch(r'(lawful|neutral|chaotic|unaligned) altar.*', dl) or dl.endswith(' fountain'):
        return 'terr'
    if re.match(r'^(a|an|the|some|\d+) ', d) or dl in ('boulder', 'strange object', 'iron chain', 'iron ball') or d.endswith(' corpse'):
        return 'obj'
    return 'mon'


def flat(keys):
    return ''.join(k for k in keys if k != '?')


def feat(row, variant='a'):
    r = row[variant]
    keys = r['keys']
    ch = flat(keys)
    n = len(keys)
    if n == 0:
        first = 'self' if row['end'] == 'select' else 'abort'
    else:
        c = keys[0][0]
        first = c if c in HOT else ('plain' if c in PLAINK else 'big' if c in BIGK else '@' if c == '@' else 'sym' if c in SYMK else '?')
    return {'first': first, 'chars': ch, 'n': n, 'explained': r['unexplained'] == 0, 'merged': r['merged'] > 0}


def runs(ch, target):
    out = []; i = 0
    while i < len(ch):
        if ch[i] == target:
            j = i
            while j < len(ch) and ch[j] == target: j += 1
            out.append(j - i); i = j
        else:
            i += 1
    return out


def median(v):
    return statistics.median(v) if v else None


def quant(v, q):
    v = sorted(v)
    return v[min(len(v) - 1, int(q * len(v)))] if v else None


def main():
    infer, labf, xlogf, outf = sys.argv[1:5]
    scans = sys.argv[5:]
    lab = {x[0].split('/')[-1]: x for x in json.load(open(labf))}
    skip = set() if os.environ.get('FARLOOK_NOCAP') else load_skip(xlogf)
    # exposure
    turns = collections.Counter(); pieces = collections.Counter(); games = collections.defaultdict(set); acct_of = {}
    eps_by = {}
    for f in scans:
        for l in open(f):
            r = json.loads(l)
            L = lab.get(r['file'])
            if not L: continue
            g, a = L[1], L[2]
            if a in skip: continue
            turns[(g, a)] += r['turns']; pieces[g] += 1; games[g].add(L[3]); acct_of[(g, a)] = L[4]
            eps_by[r['file']] = {i: e for i, e in enumerate(r['eps'])}
    accts = {g: sorted({a for (gg, a) in turns if gg == g}) for g in GROUPS}
    rows = []
    for l in open(infer):
        r = json.loads(l)
        L = lab.get(r['file'])
        if not L or L[2] in skip: continue
        r['g'] = L[1]; r['acct'] = L[2]; r['role'] = L[4]
        rows.append(r)
    res = {'sample': {}, 'tables': {}}
    sample = {}
    for g in GROUPS:
        fl = [r for r in rows if r['g'] == g and r['kind'] == 'farlook' and r['end'] in ('select', 'esc')]
        fl1 = [r for r in fl if r['a']['n'] >= 1]
        tr = [r for r in rows if r['g'] == g and r['kind'] == 'travel' and r['end'] in ('tick', 'esc')]
        tr1 = [r for r in tr if r['a']['n'] >= 1]
        sample[g] = {'pieces': pieces[g], 'games': len(games[g]), 'accounts': len(accts[g]), 'observed_turns': sum(turns[(g, a)] for a in accts[g]),
                     'farlook': len(fl), 'farlook_accounts': len({r['acct'] for r in fl}),
                     'farlook_ge1step': len(fl1),
                     'farlook_ge1step_explained': sum(1 for r in fl1 if r['a']['unexplained'] == 0),
                     'farlook_ge1step_explained_single_keys': sum(1 for r in fl1 if r['a']['unexplained'] == 0 and r['a']['merged'] == 0),
                     'farlook_steps': sum(r['a']['n'] for r in fl), 'farlook_unexplained_steps': sum(r['a']['unexplained'] for r in fl),
                     'farlook_merged_steps': sum(r['a']['merged'] for r in fl),
                     'travel': len(tr), 'travel_ge1step': len(tr1), 'travel_ge1step_explained': sum(1 for r in tr1 if r['a']['unexplained'] == 0),
                     'travel_ge1step_explained_single_keys': sum(1 for r in tr1 if r['a']['unexplained'] == 0 and r['a']['merged'] == 0),
                     'travel_steps': sum(r['a']['n'] for r in tr), 'travel_unexplained_steps': sum(r['a']['unexplained'] for r in tr),
                     'travel_merged_steps': sum(r['a']['merged'] for r in tr)}
    res['sample'] = sample
    random.seed(7)

    def acct_group(g, kind, pred_rows):
        by = collections.defaultdict(list)
        for r in pred_rows:
            by[r['acct']].append(r)
        return by

    def stat(g, kind, pred, variant='a', denom=None, rate=False, min_n=MIN_SHARE_N):
        """pooled count, pooled share, account-median share (or rate per 1000 turns), n accounts used, 90% interval."""
        pool = [r for r in rows if r['g'] == g and r['kind'] == kind and r['end'] in (('select', 'esc') if kind == 'farlook' else ('tick', 'esc'))]
        if denom: pool = [r for r in pool if denom(r, variant)]
        by = collections.defaultdict(list)
        for r in pool: by[r['acct']].append(r)
        cnt = {a: sum(1 for r in v if pred(r, variant)) for a, v in by.items()}
        nn = {a: len(v) for a, v in by.items()}
        tot = sum(nn.values()); c = sum(cnt.values())
        if rate:
            use = [a for a in accts[g] if turns[(g, a)] >= MIN_TURNS]
            vals = {a: 1000.0 * cnt.get(a, 0) / turns[(g, a)] for a in use}
            pooled = 1000.0 * sum(cnt.get(a, 0) for a in use) / max(1, sum(turns[(g, a)] for a in use))
        else:
            use = [a for a in by if nn[a] >= min_n]
            vals = {a: cnt[a] / nn[a] for a in use}
            pooled = c / tot if tot else None
        meds = []
        ua = list(vals)
        if ua:
            for _ in range(300):
                meds.append(median([vals[random.choice(ua)] for _ in ua]))
        return {'count': c, 'of': tot, 'pooled': pooled, 'median': median(list(vals.values())), 'mean': (sum(vals.values()) / len(vals)) if vals else None, 'accounts': len(vals),
                'ci90': [quant(meds, .05), quant(meds, .95)] if meds else None,
                'acct_share_any': (sum(1 for a in vals if (cnt.get(a, 0) > 0)) / len(vals)) if vals else None, 'vals': vals}

    def strip(d):
        return {k: v for k, v in d.items() if k != 'vals'}

    F = lambda r, v: feat(r, v)
    preds = {
        'selects at the first cell (;. at once)': lambda r, v: F(r, v)['first'] == 'self',
        'ends at once with no cursor move (escape)': lambda r, v: F(r, v)['first'] == 'abort',
        'first key m': lambda r, v: F(r, v)['first'] == 'm',
        'first key M': lambda r, v: F(r, v)['first'] == 'M',
        'first key o': lambda r, v: F(r, v)['first'] == 'o',
        'first key O': lambda r, v: F(r, v)['first'] == 'O',
        'first key d or D': lambda r, v: F(r, v)['first'] in ('d', 'D'),
        'first key x or X': lambda r, v: F(r, v)['first'] in ('x', 'X'),
        'first key a or A': lambda r, v: F(r, v)['first'] in ('a', 'A'),
        'first key plain direction (hjklyubn)': lambda r, v: F(r, v)['first'] == 'plain',
        'first key 8-step (HJKLYUBN)': lambda r, v: F(r, v)['first'] == 'big',
        'first key @ or a symbol key (< > _ { ^ \\)': lambda r, v: F(r, v)['first'] in ('@', 'sym'),
        'first key unexplained': lambda r, v: F(r, v)['first'] == '?',
        'uses m (any m)': lambda r, v: 'm' in F(r, v)['chars'],
        'uses M': lambda r, v: 'M' in F(r, v)['chars'],
        'uses m or M': lambda r, v: 'm' in F(r, v)['chars'] or 'M' in F(r, v)['chars'],
        'uses o': lambda r, v: 'o' in F(r, v)['chars'],
        'uses O': lambda r, v: 'O' in F(r, v)['chars'],
        'uses o or O': lambda r, v: 'o' in F(r, v)['chars'] or 'O' in F(r, v)['chars'],
        'uses d or D': lambda r, v: any(c in 'dD' for c in F(r, v)['chars']),
        'uses x or X': lambda r, v: any(c in 'xX' for c in F(r, v)['chars']),
        'uses a or A': lambda r, v: any(c in 'aA' for c in F(r, v)['chars']),
        'uses < > _ { ^ or @': lambda r, v: any(c in SYMK or c == '@' for c in F(r, v)['chars']),
        'uses any list hotkey (m M o O d D x X a A z Z)': lambda r, v: any(c in HOT for c in F(r, v)['chars']),
        'uses any hotkey or jump key (list keys, < > _ { ^ \\, @)': lambda r, v: any(c in HOT or c in SYMK or c == '@' for c in F(r, v)['chars']),
        'uses an 8-step key (HJKLYUBN)': lambda r, v: any(c in BIGK for c in F(r, v)['chars']),
        'pure plain-key walk (hjklyubn only, >=1 move)': lambda r, v: F(r, v)['n'] >= 1 and F(r, v)['chars'] != '' and all(c in PLAINK for c in F(r, v)['chars']),
        'two or more moves, all one key class m': lambda r, v: len(F(r, v)['chars']) >= 2 and set(F(r, v)['chars']) == {'m'},
        'two or more moves, all one key class o': lambda r, v: len(F(r, v)['chars']) >= 2 and set(F(r, v)['chars']) == {'o'},
        'has a run mm or longer': lambda r, v: any(x >= 2 for x in runs(F(r, v)['chars'], 'm')),
        'has a run oo or longer': lambda r, v: any(x >= 2 for x in runs(F(r, v)['chars'], 'o')),
        'has a run mmm or longer': lambda r, v: any(x >= 3 for x in runs(F(r, v)['chars'], 'm')),
        'has a run ooo or longer': lambda r, v: any(x >= 3 for x in runs(F(r, v)['chars'], 'o')),
    }
    res['tables']['farlook_share'] = {}
    ge1 = lambda r, v: r[v]['keys'] != [] or True
    for name, p in preds.items():
        res['tables']['farlook_share'][name] = {g: {'a': strip(stat(g, 'farlook', p, 'a')), 'b': strip(stat(g, 'farlook', p, 'b'))} for g in GROUPS}
    # explained-only denominators for the headline hotkey shares
    expl = lambda r, v: r[v]['unexplained'] == 0
    res['tables']['farlook_share_explained_only'] = {}
    for name in ('uses m or M', 'uses o or O', 'uses any list hotkey (m M o O d D x X a A z Z)', 'first key m', 'first key o', 'pure plain-key walk (hjklyubn only, >=1 move)'):
        res['tables']['farlook_share_explained_only'][name] = {g: strip(stat(g, 'farlook', preds[name], 'a', denom=expl)) for g in GROUPS}
    # rates per 1000 observed turns
    rate_preds = {'any farlook (select or escape)': lambda r, v: True,
                  'farlook with >=1 cursor move': lambda r, v: F(r, v)['n'] >= 1,
                  'uses m or M': preds['uses m or M'], 'uses m': preds['uses m (any m)'], 'uses o or O': preds['uses o or O'], 'uses o': preds['uses o'],
                  'uses d or D': preds['uses d or D'], 'uses a or A': preds['uses a or A'],
                  'uses any list hotkey (m M o O d D x X a A z Z)': preds['uses any list hotkey (m M o O d D x X a A z Z)'],
                  'pure plain-key walk (hjklyubn only, >=1 move)': preds['pure plain-key walk (hjklyubn only, >=1 move)'],
                  'has a run mmm or longer': preds['has a run mmm or longer'], 'has a run ooo or longer': preds['has a run ooo or longer'],
                  'selects at the first cell (;. at once)': preds['selects at the first cell (;. at once)']}
    res['tables']['farlook_rate_per_1000_turns'] = {}
    for name, p in rate_preds.items():
        res['tables']['farlook_rate_per_1000_turns'][name] = {g: {'a': strip(stat(g, 'farlook', p, 'a', rate=True)), 'b': strip(stat(g, 'farlook', p, 'b', rate=True))} for g in GROUPS}
    # ratio ascended / other for m vs o rates, with account-resampled interval
    def ratio_ci(name, variant='a', other='other'):
        sa = stat('ascended', 'farlook', rate_preds[name], variant, rate=True)['vals']
        so = stat(other, 'farlook', rate_preds[name], variant, rate=True)['vals']
        va = list(sa.values()); vo = list(so.values())
        mean = lambda v: sum(v) / len(v)
        rs = []
        for _ in range(400):
            a = mean([random.choice(va) for _ in va]); o = mean([random.choice(vo) for _ in vo])
            if o > 0: rs.append(a / o)
        return {'ratio_of_account_means': (mean(va) / mean(vo)) if mean(vo) else None, 'ci90': [quant(rs, .05), quant(rs, .95)] if rs else None}
    res['tables']['ratio_ascended_over_other'] = {}
    for v in ('a', 'b'):
        for oth in ('other', 'near'):
            res['tables']['ratio_ascended_over_other']['%s vs %s' % (v, oth)] = {n: ratio_ci(n, v, oth) for n in ('uses m or M', 'uses o or O', 'any farlook (select or escape)', 'uses any list hotkey (m M o O d D x X a A z Z)')}
    # accounts that ever use a hotkey, among accounts with at least 20 farlooks
    res['tables']['accounts_ever_using'] = {}
    for name in ('uses m or M', 'uses o or O', 'uses any list hotkey (m M o O d D x X a A z Z)', 'has a run mm or longer', 'has a run oo or longer'):
        res['tables']['accounts_ever_using'][name] = {}
        for g in GROUPS:
            for v in ('a', 'b'):
                by = collections.defaultdict(list)
                for r in rows:
                    if r['g'] == g and r['kind'] == 'farlook' and r['end'] in ('select', 'esc'): by[r['acct']].append(r)
                use = {a: x for a, x in by.items() if len(x) >= 20}
                ever = sum(1 for x in use.values() if any(preds[name](r, v) for r in x))
                res['tables']['accounts_ever_using'][name].setdefault(g, {})[v] = {'accounts_with_20plus_farlooks': len(use), 'ever': ever}
    # run lengths of the same hotkey (pooled counts of maximal runs), plus accounts contributing
    res['tables']['run_lengths'] = {}
    for key in ('m', 'o', 'M', 'O', 'd', 'a'):
        res['tables']['run_lengths'][key] = {}
        for g in GROUPS:
            c = collections.Counter(); accs = set()
            for r in rows:
                if r['g'] != g or r['kind'] != 'farlook' or r['end'] not in ('select', 'esc'): continue
                rl = runs(feat(r)['chars'], key)
                for x in rl: c[min(x, 6)] += 1
                if rl: accs.add(r['acct'])
            res['tables']['run_lengths'][key][g] = {'runs': {str(k): c[k] for k in sorted(c)}, 'accounts': len(accs)}
    # role table (ascended): unit = account, role from the piece
    res['tables']['by_role'] = {}
    roles = sorted({r['role'] for r in rows if r['g'] == 'ascended'})
    for role in roles:
        out = {}
        for g in ('ascended', 'other'):
            pool = [r for r in rows if r['g'] == g and r['role'] == role and r['kind'] == 'farlook' and r['end'] in ('select', 'esc')]
            by = collections.defaultdict(list)
            for r in pool: by[r['acct']].append(r)
            use = {a: v for a, v in by.items() if len(v) >= MIN_SHARE_N}
            def sh(p):
                v = [sum(1 for r in x if p(r, 'a')) / len(x) for x in use.values()]
                return median(v)
            out[g] = {'farlooks': len(pool), 'accounts_total': len(by), 'accounts_used': len(use),
                      'uses m or M': sh(preds['uses m or M']), 'uses o or O': sh(preds['uses o or O']),
                      'any list hotkey': sh(preds['uses any list hotkey (m M o O d D x X a A z Z)']),
                      'pooled uses m or M': (sum(1 for r in pool if preds['uses m or M'](r, 'a')) / len(pool)) if pool else None,
                      'pooled uses o or O': (sum(1 for r in pool if preds['uses o or O'](r, 'a')) / len(pool)) if pool else None}
        res['tables']['by_role'][role] = out
    # T bands (shares only)
    res['tables']['by_turn_band'] = {}
    for lo, hi, nm in ((0, 3000, 'T<3000'), (3000, 10000, '3000-10000'), (10000, 10 ** 9, '10000+')):
        res['tables']['by_turn_band'][nm] = {}
        for g in GROUPS:
            pool = [r for r in rows if r['g'] == g and r['kind'] == 'farlook' and r['end'] in ('select', 'esc') and r['T'] is not None and lo <= r['T'] < hi]
            by = collections.defaultdict(list)
            for r in pool: by[r['acct']].append(r)
            use = {a: v for a, v in by.items() if len(v) >= 3}
            def sh(p):
                v = [sum(1 for r in x if p(r, 'a')) / len(x) for x in use.values()]
                return median(v)
            pl = lambda p: (sum(1 for r in pool if p(r, 'a')), len(pool))
            res['tables']['by_turn_band'][nm][g] = {'farlooks': len(pool), 'accounts_used': len(use),
                                                   'pooled uses m or M': pl(preds['uses m or M']), 'pooled uses o or O': pl(preds['uses o or O']),
                                                   'pooled any list hotkey': pl(preds['uses any list hotkey (m M o O d D x X a A z Z)']),
                                                   'uses m or M': sh(preds['uses m or M']), 'uses o or O': sh(preds['uses o or O']),
                                                   'any list hotkey': sh(preds['uses any list hotkey (m M o O d D x X a A z Z)'])}
    # travel
    tpreds = {
        'moves the cursor at all': lambda r, v: F(r, v)['n'] >= 1,
        'first key <': lambda r, v: feat(r, v)['chars'][:1] == '<',
        'first key >': lambda r, v: feat(r, v)['chars'][:1] == '>',
        'first key _': lambda r, v: feat(r, v)['chars'][:1] == '_',
        'first key m or M': lambda r, v: feat(r, v)['chars'][:1] in ('m', 'M'),
        'first key o or O': lambda r, v: feat(r, v)['chars'][:1] in ('o', 'O'),
        'first key d or D': lambda r, v: feat(r, v)['chars'][:1] in ('d', 'D'),
        'first key a or A': lambda r, v: feat(r, v)['chars'][:1] in ('a', 'A'),
        'first key @': lambda r, v: feat(r, v)['chars'][:1] == '@',
        'first key plain direction': lambda r, v: feat(r, v)['chars'][:1] != '' and feat(r, v)['chars'][0] in PLAINK,
        'first key 8-step': lambda r, v: feat(r, v)['chars'][:1] != '' and feat(r, v)['chars'][0] in BIGK,
        'uses m or M': preds['uses m or M'], 'uses o or O': preds['uses o or O'], 'uses d or D': preds['uses d or D'],
        'uses a or A': preds['uses a or A'], 'uses < or >': lambda r, v: any(c in '<>' for c in feat(r, v)['chars']),
        'uses _': lambda r, v: '_' in feat(r, v)['chars'],
        'uses any list hotkey (m M o O d D x X a A z Z)': preds['uses any list hotkey (m M o O d D x X a A z Z)'],
        'pure plain-key walk (hjklyubn only, >=1 move)': preds['pure plain-key walk (hjklyubn only, >=1 move)'],
        'uses an 8-step key (HJKLYUBN)': preds['uses an 8-step key (HJKLYUBN)'],
    }
    res['tables']['travel_share'] = {n: {g: strip(stat(g, 'travel', p, 'a', min_n=10)) for g in GROUPS} for n, p in tpreds.items()}
    res['tables']['travel_rate_per_1000_turns'] = {n: {g: strip(stat(g, 'travel', p, 'a', rate=True)) for g in GROUPS}
                                                   for n, p in {'any travel prompt (confirmed or escaped)': lambda r, v: True,
                                                                'uses m or M': tpreds['uses m or M'], 'uses o or O': tpreds['uses o or O'],
                                                                'uses < or >': tpreds['uses < or >'], 'uses _': tpreds['uses _']}.items()}
    # validation against autodescribe text
    val = collections.defaultdict(collections.Counter)
    selval = collections.Counter()
    for r in rows:
        if r['kind'] != 'farlook': continue
        ep = eps_by.get(r['file'], {}).get(r['i'])
        if not ep: continue
        keys = r['a']['keys']
        steps = ep['steps']
        if len(keys) != len(steps) - 1: continue
        for j, k in enumerate(keys):
            if len(k) != 1 or k == '?': continue
            d = dclass(steps[j + 1][2])
            if d is None: continue
            kc = k if k in HOT else ('plain' if k in PLAINK else 'big' if k in BIGK else 'other')
            val[kc][d] += 1
        if r['end'] == 'select' and ep.get('desc') and keys:
            d = dclass(ep['desc'][9:])
            lastc = [c for c in flat(keys) if c in HOT]
            lk = lastc[-1] if lastc else 'none'
            selval[(lk if lk in 'mMoOdDaA' else ('other hot' if lk != 'none' else 'plain only'), d)] += 1
    res['tables']['validation_autodescribe_by_key'] = {k: dict(v) for k, v in val.items()}
    res['tables']['validation_final_description'] = {'%s|%s' % k: v for k, v in selval.items()}
    json.dump(res, open(outf, 'w'), indent=1)
    return res


if __name__ == '__main__':
    main()
