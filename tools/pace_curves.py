#!/usr/bin/env python3
"""Pace curves from v3_pace_scan.py output.

usage: pace_curves.py 'SCAN_GLOB' XLOG OUT.json OUT.md [PLAN.json]
  e.g. pace_curves.py 'out/pace.s*.jsonl' ~/nao/xlog500.txt data/pace-curves.json data/pace-curves.md

Groups (one game = one scanned ttyrec recorded from the start of its game; groups from rawn.group_of):
  ascended          games that ended 'ascended'
  ordinary_all      every ordinary game (not ascended, not a near-ascender) that reached the checkpoint
  ordinary_5k       the ordinary games whose xlog length is 5,000+ turns (the old table's definition: survivors)
  ordinary_15k      the ordinary games whose xlog length is 15,000+ turns (survivors of the long run)
Accounts: the book cohort's caps (tools/cohort_util.py), applied to every game by its account from the xlog:
  skip an account with more than 100 games of 1,000+ turns or more than 500 games of 100+ turns.
Weighting: the headline value at a checkpoint is the median (and quartiles, and mean) ACROSS ACCOUNTS of each
account's median over its games at that checkpoint, so one account with many games counts once.  The pooled
per-game median, mean and quartiles are written beside it.  A checkpoint takes the first status line with T in
[c, c+150) (v3_pace_scan.py), so a game that rests or counts through that window has no value there.
"""
import collections, glob, json, os, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn

CK = list(range(500, 30001, 500))
METRICS = collections.OrderedDict([('XL', 0), ('maxHP', 3), ('AC', 4), ('Dlvl', 1), ('maxDlvl', 5)])
GROUPS = ['ascended', 'ordinary_all', 'ordinary_5k', 'ordinary_15k']
KEY = [2000, 5000, 10000, 15000, 20000, 30000]
MIN_ACC = 5       # the .md prints a cell only with this many accounts


def quart(x):
    x = sorted(x)
    if len(x) < 2:
        return None, None
    q = statistics.quantiles(x, n=4, method='inclusive')
    return q[0], q[2]


def summ(vals):
    if not vals:
        return None
    q1, q3 = quart(vals)
    return {'median': statistics.median(vals), 'mean': round(statistics.fmean(vals), 3), 'q1': q1, 'q3': q3, 'n': len(vals)}


def build_games(scan_glob, xlogf):
    """Returns (GAMES, skip, skipped, recs): GAMES['start'|'chain'] = [(account, group, turns, {checkpoint: fields})]."""
    xl = rawn.load_xlog(xlogf)
    n1000 = collections.Counter(r['name'] for r in xl if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in xl if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    recs = {}
    for f in sorted(glob.glob(os.path.expanduser(scan_glob))):
        for l in open(f):
            r = json.loads(l)
            recs[r['id']] = r
    bykey = collections.defaultdict(list)
    for r in recs.values():
        bykey[r['key']].append(r)
    skipped = collections.Counter()
    # one entry per game: (account, group, game turns, {c: fields}) in two modes
    #   start: the piece recorded from the start (first T <= 300) only
    #   chain: that piece followed by later pieces of the same game that continue it (first T within 100 turns before
    #          to 500 turns after the previous piece's last T); max Dlvl carries over from the earlier pieces
    GAMES = {'start': [], 'chain': []}
    for key, ps in bykey.items():
        ps.sort(key=lambda r: r['date'])
        first = [r for r in ps if r['first_T'] is not None and r['first_T'] <= 300]
        if not first:
            skipped['no piece recorded from the start'] += 1; continue
        r0 = first[0]
        if r0['name'] in skip:
            skipped['account over the cohort caps (' + r0['group'] + ')'] += 1; continue
        ck0 = {int(c): v for c, v in r0['ck'].items()}
        GAMES['start'].append((r0['name'], r0['group'], r0['turns'], ck0))
        ck = dict(ck0); base = r0['maxD_end']; last = r0['last_T']; used = {r0['id']}
        while True:
            nxt = [r for r in ps if r['id'] not in used and r['first_T'] is not None and last - 100 <= r['first_T'] <= last + 500 and r['last_T'] > last]
            if not nxt:
                break
            r = nxt[0]; used.add(r['id'])
            for c, v in r['ck'].items():
                c = int(c)
                if c not in ck:
                    v = list(v); v[5] = max(v[5], base); ck[c] = v
            base = max(base, r['maxD_end']); last = r['last_T']
        GAMES['chain'].append((r0['name'], r0['group'], r0['turns'], ck))
    return GAMES, skip, skipped, recs


def main(scan_glob, xlogf, out_json, out_md, planf=None):
    GAMES, skip, skipped, recs = build_games(scan_glob, xlogf)
    res = {'checkpoints': CK, 'modes': {}, 'meta': {
        'scan_pieces': len(recs), 'games_with_a_start_piece': len(GAMES['start']), 'skipped': dict(skipped), 'capped_accounts': len(skip),
        'headline': 'median across accounts of per-account medians; quartiles and mean across the same account medians',
        'checkpoint_rule': 'first status line with T in [c, c+150) in a piece recorded from the start (first T <= 300)'}}
    for mode in ('start', 'chain'):
        data = {g: {m: {c: collections.defaultdict(list) for c in CK} for m in METRICS} for g in GROUPS}
        games = collections.Counter(); acc_games = {g: collections.defaultdict(int) for g in GROUPS}
        for name, grp, turns, cks in GAMES[mode]:
            gs = ['ascended'] if grp == 'ascended' else ['ordinary_all'] + (['ordinary_5k'] if turns >= 5000 else []) + (['ordinary_15k'] if turns >= 15000 else [])
            for g in gs:
                games[g] += 1; acc_games[g][name] += 1
                for c in CK:
                    v = cks.get(c)
                    if v is None:
                        continue
                    for m, i in METRICS.items():
                        if v[i] is not None:
                            data[g][m][c][name].append(v[i])
        out = {'games_per_group': dict(games), 'accounts_per_group': {g: len(acc_games[g]) for g in GROUPS}, 'groups': {}}
        for g in GROUPS:
            out['groups'][g] = {}
            for m in METRICS:
                out['groups'][g][m] = {}
                for c in CK:
                    byacc = data[g][m][c]
                    pooled = [v for vs in byacc.values() for v in vs]
                    accmed = [statistics.median(vs) for vs in byacc.values()]
                    out['groups'][g][m][str(c)] = {'accounts': summ(accmed), 'games': summ(pooled)}
        res['modes'][mode] = out
    res['meta']['jsonl_pieces_used'] = sum(1 for r in recs.values() if r['reader'] == 'jsonl' and r['first_T'] is not None and r['first_T'] <= 300 and r['name'] not in skip)
    if planf:
        res['meta']['plan_skipped'] = json.load(open(planf))['skipped']
    json.dump(res, open(out_json, 'w'), indent=1)
    write_md(res, out_md)
    print({m: (res['modes'][m]['games_per_group'], res['modes'][m]['accounts_per_group']) for m in res['modes']}, dict(skipped), 'capped accounts', len(skip))


def fmt(x):
    if x is None:
        return '-'
    return ('%d' % x) if float(x).is_integer() else ('%.1f' % x)


def cell(s):
    if not s or s['accounts'] is None or s['accounts']['n'] < MIN_ACC:
        return '-'
    a = s['accounts']
    return '%s (%s to %s)%s' % (fmt(a['median']), fmt(a['q1']), fmt(a['q3']), '*' if a['n'] < 10 else '')


def ncell(s):
    if not s or s['games'] is None:
        return '0/0'
    return '%d/%d' % (s['games']['n'], s['accounts']['n'])


def mean_cell(s):
    if not s or s['accounts'] is None or s['accounts']['n'] < MIN_ACC:
        return '-'
    return '%.1f' % s['accounts']['mean']


def key_tables(G, L, level='###'):
    for m in METRICS:
        L += ['%s %s' % (level, m), '', '| Turn | ' + ' | '.join('%s median (q1 to q3) | n' % SHORT[g] for g in GROUPS) + ' |', '|---|' + '---|---|' * len(GROUPS)]
        for c in KEY:
            L.append('| %d | ' % c + ' | '.join('%s | %s' % (cell(G[g][m][str(c)]), ncell(G[g][m][str(c)])) for g in GROUPS) + ' |')
        L.append('')


SHORT = {'ascended': 'asc', 'ordinary_all': 'all ord', 'ordinary_5k': 'ord 5k+', 'ordinary_15k': 'ord 15k+'}
NAMES = {'ascended': 'Ascenders', 'ordinary_all': 'Average play (all ordinary games)', 'ordinary_5k': 'Ordinary, games of 5,000+ turns',
         'ordinary_15k': 'Ordinary, games of 15,000+ turns'}


def write_md(res, path):
    S = res['modes']['start']; C = res['modes']['chain']; G = S['groups']; meta = res['meta']
    L = ['# Pace curves: status every 500 turns, ascenders against average play', '',
         'Generated by tools/v3_pace_scan.py (scan) and tools/pace_curves.py (this file).  Values are read from the tty status line at the first status update with T in [c, c+150) of a ttyrec recorded from the start of its game.', '',
         '## Definitions', '',
         '- **Ascenders**: games that ended "ascended".  **Average play**: every ordinary game (not ascended, not a near-ascender: no Medusa kill, no Gehennom, max depth under 20) that reached the checkpoint, whatever its final length.  The 5k+ and 15k+ columns are the survivors-only variants: ordinary games whose whole length is 5,000+ or 15,000+ turns, so a game that died early is not in them at any checkpoint.',
         '- **Accounts**: the book cohort caps are applied to every game: an account with more than 100 games of 1,000+ turns or more than 500 games of 100+ turns is skipped (%d accounts in the xlog).' % meta['capped_accounts'],
         '- **Weighting**: each cell is the median across accounts of each account\'s median over its games at that checkpoint (quartiles across the same account medians), so no account counts more than once.  The pooled per-game numbers are in data/pace-curves.json (`games`).  `n` columns are games/accounts.  A cell with fewer than %d accounts is shown as `-`; `*` marks 5 to 9 accounts (an interval of a handful of accounts is not a spread).' % MIN_ACC,
         '- **Metrics**: XL is the Xp: field; max HP is the (n) after HP; AC; Dlvl is the current level; max Dlvl is the deepest level shown so far (valid because the piece starts at the beginning of the game).  Max HP is read from the parenthesised field when it is repainted and raised to HP when HP exceeds it (see the scanner).',
         '- **Two samples.**  The main tables use only the piece of each game that was recorded from the start (first T of 300 or less), as the v2 analysis did.  The chained tables near the end add the later pieces of the same game that continue it (first T within 100 turns before to 500 turns after the previous piece ended), so the late turns have more games; max Dlvl carries over from the earlier pieces, and a gap in the recording can hide a level.', '',
         '## Sample (recorded-from-start pieces)', '',
         '| Group | games | accounts | games, chained | accounts, chained |', '|---|---|---|---|---|']
    for g in GROUPS:
        L.append('| %s | %d | %d | %d | %d |' % (NAMES[g], S['games_per_group'].get(g, 0), S['accounts_per_group'][g], C['games_per_group'].get(g, 0), C['accounts_per_group'][g]))
    L += ['', 'Games dropped: ' + '; '.join('%s: %d' % kv for kv in sorted(meta['skipped'].items())) + '.', '']
    L += ['## Key turns, pieces recorded from the start (account medians; n = games/accounts)', '']
    key_tables(G, L)
    L += ['## Every 500 turns, pieces recorded from the start', '']
    for m in METRICS:
        L += ['### %s: median (q1 to q3) across accounts, and n games/accounts' % m, '',
              '| Turn | ' + ' | '.join('%s | n' % SHORT[g] for g in GROUPS) + ' |', '|---|' + '---|---|' * len(GROUPS)]
        for c in res['checkpoints']:
            L.append('| %d | ' % c + ' | '.join('%s | %s' % (cell(G[g][m][str(c)]), ncell(G[g][m][str(c)])) for g in GROUPS) + ' |')
        L += ['', '### %s: mean across accounts of the account medians' % m, '',
              '| Turn | ' + ' | '.join(SHORT[g] for g in GROUPS) + ' |', '|---|' + '---|' * len(GROUPS)]
        for c in res['checkpoints']:
            L.append('| %d | ' % c + ' | '.join(mean_cell(G[g][m][str(c)]) for g in GROUPS) + ' |')
        L.append('')
    L += ['## Key turns, chained pieces (later pieces of a game added)', '']
    key_tables(C['groups'], L)

    def n(g, m, c, grp=G):
        s = grp[g][m][str(c)]
        return '%d games from %d accounts' % (s['games']['n'], s['accounts']['n']) if s and s['games'] else 'no games'
    ps = meta.get('plan_skipped', {})
    L += ['## Caveats', '',
          '- **Few ascender pieces cover late turns.**  Ascender games at the XL checkpoint, recorded from the start: %s at 2,000; %s at 10,000; %s at 20,000; %s at 30,000.  Chained: %s at 20,000; %s at 30,000.  The cache mostly holds one early piece or the later pieces of an ascension; the curve past 20,000 rests on a few accounts (cells with fewer than %d accounts are blank, 5 to 9 are starred).' % (n('ascended', 'XL', 2000), n('ascended', 'XL', 10000), n('ascended', 'XL', 20000), n('ascended', 'XL', 30000), n('ascended', 'XL', 20000, C['groups']), n('ascended', 'XL', 30000, C['groups']), MIN_ACC),
          '- **Survivorship.**  A game is counted at a checkpoint only if its recording reaches that turn.  Average play therefore thins fast: %s at 5,000, %s at 10,000, %s at 20,000.  The average-play curve after about 5,000 turns is the curve of the games that lived that long, and the 5k+ and 15k+ columns show how much that selection raises every metric.  Ascenders are survivors by definition.' % (n('ordinary_all', 'XL', 5000), n('ordinary_all', 'XL', 10000), n('ordinary_all', 'XL', 20000)),
          '- **Truncated recordings.**  Many cached ttyrecs hold only the first part of a game, so a game can be missing from late checkpoints because its recording ended, not because the character died: ordinary games of 5,000+ turns number %d, but %d of them have a value at 5,000.  The ordinary curve at 10,000 and later therefore rests on the few long recordings.' % (S['games_per_group']['ordinary_5k'], G['ordinary_5k']['XL']['5000']['games']['n']),
          '- **Interface.**  Games are read from the tty status line.  Ordinary games played in the curses interface, a few odd terminal sizes and ttyrecs with no readable status are left out unless the v2 message-table replay exists for them (%s pieces left out in all, ascenders and ordinary; the v2 replay was used for %d pieces).  Curses players may differ from tty players.' % (ps.get('layout not tty and no rawN piece', 'unknown'), meta['jsonl_pieces_used']),
          '- **Missed checkpoints.**  A checkpoint needs a status update with T in a 150-turn window.  A game that spends the whole window resting, searching with a count or in a long fight has no value at that checkpoint.',
          '- **Snapshot fields.**  Each field is the last value shown on the status line when T first reaches the window.  Checked against the v2 message-table reader on 117 games: max HP 100%, XL 99%, AC 99.6%, Dlvl 98% identical.  Current HP is not reported because it varies within a turn.',
          '- **Account weighting.**  An account median gives an account with one game the same weight as one with many; the pooled per-game numbers in the JSON differ most where a few prolific accounts dominate.',
          '- **Max Dlvl** is the deepest Dlvl: value seen so far; a level shown only briefly can be missed.',
          '- **Account caps.**  Applied from the xlog (xlog500.txt) game counts per account, to both groups.', '']
    open(path, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main(*sys.argv[1:6])
