#!/usr/bin/env python3
"""Analysis half of tools/soldier_scan.py.

    python3 tools/soldier_analyze.py RAW.json data/soldier-summary.json data/soldier-summary.md

Strong = ascended and near-ascended games of 1,000+ turns, accounts under the book caps; ordinary = the ordinary cohort of
data/ordinary-summary.md, same caps, capped accounts left out.  Every count comes from message text in partial recordings, so it is a lower
bound; rates are per 1,000 recorded turns of the same games.  Intervals are 5th to 95th percentiles of 1,000 account resamples (medians:
300); NOT DIFFERENT means the intervals overlap.  Windows: 'all' (every recorded turn) and 'early' (game turns 0 to 15,000).
"""
import sys, json, random, statistics, collections, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import foodsource_analyze as FA
from foodsource_analyze import Cohort, overlap, game_bins, obs_turns

NB = FA.NB
PLACES = ['ludios', 'castle', 'barracks', 'gehennom', 'other_1_10', 'other_11_24', 'other_25up', 'quest', 'planes', 'unknown']
PLACE_NAMES = collections.OrderedDict([
    ('ludios', 'Fort Ludios'), ('castle', 'the Castle'), ('barracks', 'a barracks level of the main dungeon (hero had entered the room)'),
    ('gehennom', 'Gehennom below the Castle'), ('other_1_10', 'elsewhere, Dlvl 1 to 10'), ('other_11_24', 'elsewhere, Dlvl 11 to 24'),
    ('other_25up', 'elsewhere, Dlvl 25+ (Castle depth not known for that game)'), ('quest', 'the Quest'), ('planes', 'the Astral Plane'),
    ('unknown', 'other planes / no level name')])
CLASSES = ['soldier', 'sergeant', 'lieutenant', 'captain']
GARRISON = ('ludios', 'castle')
RANDOM = ('gehennom', 'other_1_10', 'other_11_24', 'other_25up')
ARMOR = ('body', 'helmet', 'shield', 'boots', 'gloves', 'cloak')


def ksum(g, bins, pred):
    tot = 0
    for b in bins:
        e = g['ev'].get(str(b))
        if e:
            for k, v in e.items():
                if pred(k):
                    tot += v
    return tot


def P(*pre):
    """predicate: key == pre[0]|pre[1]|... prefix match on the first fields; '*' matches any field"""
    def f(k):
        parts = k.split('|')
        if len(parts) < len(pre):
            return False
        return all(p == '*' or (parts[i] in p if isinstance(p, (tuple, set, list)) else parts[i] == p) for i, p in enumerate(pre))
    return f


def num(pred):
    return lambda g, bins: ksum(g, bins, pred)


def median_count(co, seed=3, n=300):
    """median count per game among games with any, with account-resample interval"""
    per = {a: [x[0] for x in rows if x[0] >= 1] for a, rows in co.acc.items()}
    allr = [r for v in per.values() for r in v]
    if not allr:
        return None
    pt = statistics.median(allr)
    rnd = random.Random(seed)
    names = list(per)
    vals = []
    for _ in range(n):
        pool = []
        for _ in names:
            pool.extend(per[names[rnd.randrange(len(names))]])
        if pool:
            vals.append(statistics.median(pool))
    vals.sort()
    return [pt, vals[int(len(vals) * .05)], vals[int(len(vals) * .95)]]


def ratio_ci(co, scale=100.0, seed=13):
    """pooled sum(num)/sum(den) with account resamples; rows whose den is 0 add nothing"""
    if not co.A or co.ad.sum() <= 0:
        return None
    rnd = np.random.RandomState(seed)
    idx = rnd.randint(0, co.A, size=(NB, co.A))
    nn = co.an[idx].sum(1)
    dd = co.ad[idx].sum(1)
    ok = dd > 0
    v = np.sort(scale * nn[ok] / dd[ok])
    nd = 2 if scale >= 1000 else 1
    return [round(scale * co.an.sum() / co.ad.sum(), nd), round(float(v[int(len(v) * .05)]), nd), round(float(v[int(len(v) * .95)]), nd)]


def fmt(a, nd=2):
    if a is None:
        return 'n/a'
    f = ('%%.%df' % nd)
    return (f + ' (' + f + ' to ' + f + ')') % tuple(a)


def fmt1(a):
    return fmt(a, 1)


def fmtint(a):
    if a is None:
        return 'n/a'
    return '%d (%d to %d)' % tuple(round(x) for x in a)


class Report:
    def __init__(self, S, O):
        self.S, self.O = S, O
        self.out = collections.OrderedDict()

    def count_row(self, key, label, pred, win='all'):
        """share of games with any, median count per game among games with any, pooled count per 1,000 recorded turns"""
        n = num(pred)
        cs, co = Cohort(self.S, n, None, win), Cohort(self.O, n, None, win)
        s, o = cs.summary(), co.summary()
        row = dict(label=label, win=win,
                   strong=dict(games=s['games'], accounts=s['accounts'], games_with=s['games_with'], total=s['total'], share_any=s['share_any'],
                               median_count=median_count(cs), per_1000=s['pooled_per_1000']),
                   ordinary=dict(games=o['games'], accounts=o['accounts'], games_with=o['games_with'], total=o['total'], share_any=o['share_any'],
                                 median_count=median_count(co), per_1000=o['pooled_per_1000']),
                   verdict_share=overlap(s['share_any'], o['share_any']), verdict_rate=overlap(s['pooled_per_1000'], o['pooled_per_1000']))
        self.out[key] = row
        return row

    def ratio_row(self, key, label, numer, denom, win='all', scale=100.0):
        n, d = num(numer), num(denom)
        cs, co = Cohort(self.S, n, d, win), Cohort(self.O, n, d, win)
        rs, ro = ratio_ci(cs, scale), ratio_ci(co, scale)
        row = dict(label=label, win=win, strong=dict(num=float(cs.an.sum()), den=float(cs.ad.sum()), ratio=rs, accounts=cs.A),
                   ordinary=dict(num=float(co.an.sum()), den=float(co.ad.sum()), ratio=ro, accounts=co.A), verdict=overlap(rs, ro))
        self.out[key] = row
        return row


def md_count_table(rows, title):
    L = ['### ' + title, '',
         '| row | strong: games with any | ordinary: games with any | strong: median per game among those | ordinary | strong per 1,000 turns | ordinary per 1,000 turns | verdict (share) | verdict (rate) |',
         '|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        s, o = r['strong'], r['ordinary']
        L.append('| %s | %s%% (%s) | %s%% (%s) | %s | %s | %s | %s | %s | %s |' % (
            r['label'], '%.0f' % s['share_any'][0] if s['share_any'] else 'n/a', ('%.0f to %.0f' % tuple(s['share_any'][1:])) if s['share_any'] else '',
            '%.0f' % o['share_any'][0] if o['share_any'] else 'n/a', ('%.0f to %.0f' % tuple(o['share_any'][1:])) if o['share_any'] else '',
            fmt(s['median_count'], 0) if s['median_count'] else 'n/a', fmt(o['median_count'], 0) if o['median_count'] else 'n/a',
            fmt(s['per_1000']), fmt(o['per_1000']), r['verdict_share'], r['verdict_rate']))
    return L + ['']


def md_ratio_table(rows, title, unit):
    L = ['### ' + title, '', '| row | strong (numerator/denominator) | ordinary (numerator/denominator) | verdict |', '|---|---|---|---|']
    for r in rows:
        s, o = r['strong'], r['ordinary']
        ff = (lambda a: fmt(a, 2)) if 'per 1,000' in unit else fmt1
        L.append('| %s | %s%s (%d/%d) | %s%s (%d/%d) | %s |' % (r['label'], ff(s['ratio']), unit, s['num'], s['den'], ff(o['ratio']), unit, o['num'], o['den'], r['verdict']))
    return L + ['']


def boot_median(vals_by_acc, seed=21, n=300):
    allv = [v for a in vals_by_acc.values() for v in a]
    if not allv:
        return None
    pt = statistics.median(allv)
    rnd = random.Random(seed)
    names = list(vals_by_acc)
    out = []
    for _ in range(n):
        pool = []
        for _ in names:
            pool.extend(vals_by_acc[names[rnd.randrange(len(names))]])
        if pool:
            out.append(statistics.median(pool))
    out.sort()
    return [pt, out[int(len(out) * .05)], out[int(len(out) * .95)], len(allv)]


def main(raw, outj, outm):
    d = json.load(open(raw))
    G = d['games']
    S = [g for g in G if g['kind'] == 'strong']
    O = [g for g in G if g['kind'] == 'ordinary' and not g['capped']]
    ASC = [g for g in S if g['group'] == 'ascended']
    R = Report(S, O)
    sold = lambda *pl: P('kill', tuple(pl) if pl else '*', '*')
    md = ['# Do strong players seek out soldiers?', '',
          'Tools: `tools/soldier_scan.py` (scan on minisforum) and `tools/soldier_analyze.py`. Numbers: `data/soldier-summary.json`.', '',
          'Cohorts as in `data/foodsource-summary.md`: strong = ascended and near-ascended games of 1,000+ turns, accounts under the book caps (%d games, %d accounts; %d ascended); '
          'ordinary = the ordinary cohort of `data/ordinary-summary.md`, same caps, capped accounts left out (%d games, %d accounts). '
          'Recorded turns: strong %s, ordinary %s. Recordings are partial, so every count is a lower bound and every rate is per 1,000 recorded turns of the same games. '
          'Intervals are 5th to 95th percentiles of 1,000 account resamples (300 for medians). NOT DIFFERENT means the intervals overlap. '
          '"early" = game turns 0 to 15,000. A soldier-class monster is a soldier, sergeant, lieutenant or captain; "soldier ant" is not one. '
          'Watchmen (watchman, watch captain) are counted apart.' % (
              len(S), len({g['name'] for g in S}), len(ASC), len(O), len({g['name'] for g in O}),
              format(sum(g['observed'] for g in S), ','), format(sum(g['observed'] for g in O), ',')), '']
    js = collections.OrderedDict()
    js['cohorts'] = dict(strong_games=len(S), strong_accounts=len({g['name'] for g in S}), ascended_games=len(ASC), ordinary_games=len(O),
                         ordinary_accounts=len({g['name'] for g in O}), strong_recorded_turns=sum(g['observed'] for g in S),
                         ordinary_recorded_turns=sum(g['observed'] for g in O), castle_depth_known_strong=sum(1 for g in S if g['castle']))

    # ---------------------------------------------------------------- 1. kills by place
    rows = []
    for win in ('all', 'early'):
        rows.append(R.count_row('kills_all_' + win, 'all soldier-class kills (%s)' % win, sold(), win))
    for p in PLACES:
        if p in ('planes', 'unknown'):
            continue
        rows.append(R.count_row('kills_' + p, 'soldier-class kills in ' + PLACE_NAMES[p], sold(p)))
    rows.append(R.count_row('kills_elsewhere', 'soldier-class kills in the Quest, the Astral Plane and unnamed levels', sold('quest', 'planes', 'unknown')))
    rows.append(R.count_row('kills_garrison', 'Ludios or Castle (the two fixed garrisons)', sold(*GARRISON)))
    rows.append(R.count_row('kills_random_barracks', 'everything except Ludios and the Castle', sold('barracks', 'gehennom', 'other_1_10', 'other_11_24', 'other_25up', 'quest', 'planes', 'unknown')))
    rows.append(R.count_row('kills_random_early', 'everything except Ludios and the Castle (early)', sold('barracks', 'gehennom', 'other_1_10', 'other_11_24', 'other_25up', 'quest', 'planes', 'unknown'), 'early'))
    rows.append(R.count_row('kills_random_only', 'random generation only (not Ludios, Castle, barracks, Quest, planes)', sold(*RANDOM)))
    for c in CLASSES:
        rows.append(R.count_row('kills_class_' + c, 'kills of ' + c + 's', P('kill', '*', c)))
    for w in ('watchman', 'watch captain'):
        rows.append(R.count_row('wkill_' + w.replace(' ', '_'), 'WATCH: kills of ' + w + 's', P('wkill', w)))
    rows.append(R.count_row('petkills', 'soldier-class monsters killed by a pet or other monster ("The soldier is killed!")', P('petkill', '*')))
    md += ['## 1. Soldier-class kills, by where', ''] + md_count_table(rows, 'Kills per game and per 1,000 recorded turns')
    js['q1_kill_rows'] = {r_['label']: r_ for r_ in rows}
    # share of strong kills by place
    tot = {p: sum(ksum(g, game_bins(g, 'all'), sold(p)) for g in S) for p in PLACES}
    totS = sum(tot.values())
    totO = {p: sum(ksum(g, game_bins(g, 'all'), sold(p)) for g in O) for p in PLACES}
    shares = []
    for p in PLACES:
        gp = [g for g in S if ksum(g, game_bins(g, 'all'), sold(p)) > 0]
        shares.append((p, tot[p], ratio_ci(Cohort(S, num(sold(p)), num(sold()), 'all')), len(gp), totO[p]))
    md += ['### Share of all recorded soldier-class kills, by place (pooled, account-resampled)', '',
           '| place | strong kills | share of strong kills | strong games with a kill there | ordinary kills |', '|---|---|---|---|---|']
    for p, n, sh, ng, no in shares:
        md.append('| %s | %d | %s%% | %d | %d |' % (PLACE_NAMES[p], n, fmt1(sh), ng, no))
    md += ['', 'Total: strong %d soldier-class kills, in %d of %d games; ordinary %d, in %d of %d games.' % (
        totS, sum(1 for g in S if ksum(g, game_bins(g, 'all'), sold()) > 0), len(S), sum(totO.values()), sum(1 for g in O if ksum(g, game_bins(g, 'all'), sold()) > 0), len(O)), '']
    js['q1_kill_place_share'] = {p: dict(kills=n, share=sh, games=ng, ordinary_kills=no) for p, n, sh, ng, no in shares}
    # per-game: how many strong games kill soldiers only in the garrisons
    only_g = sum(1 for g in S if ksum(g, game_bins(g, 'all'), sold()) > 0 and ksum(g, game_bins(g, 'all'), sold(*GARRISON)) == ksum(g, game_bins(g, 'all'), sold()))
    anyk = sum(1 for g in S if ksum(g, game_bins(g, 'all'), sold()) > 0)
    nogar = sum(1 for g in S if ksum(g, game_bins(g, 'all'), sold('barracks', 'gehennom', 'other_1_10', 'other_11_24', 'other_25up')) > 0)
    md += ['Of the %d strong games with a soldier-class kill, %d killed only in Ludios or the Castle; %d killed at least one soldier somewhere that is neither (a barracks level, Gehennom, or random generation on a main-dungeon level).' % (anyk, only_g, nogar), '']
    js['q1_only_garrison_games'] = dict(any_kill=anyk, only_garrison=only_g, some_outside=nogar)


    # exposure per recorded turn spent in the same kind of place
    erows = []
    for p in ('other_1_10', 'other_11_24', 'other_25up', 'gehennom', 'ludios', 'castle'):
        tb = P('tb', p)
        erows.append(R.ratio_row('kt_' + p, 'kills per 1,000 recorded turns spent in ' + PLACE_NAMES[p], P('kill', p, '*'), tb, scale=1000.0))
        erows.append(R.ratio_row('at_' + p, 'soldier attack messages per 1,000 recorded turns spent in ' + PLACE_NAMES[p], P('att', p), tb, scale=1000.0))
    erows.append(R.ratio_row('kt_early_1_10', 'kills per 1,000 recorded turns at Dlvl 1 to 10 (early window)', P('kill', 'other_1_10', '*'), P('tb', 'other_1_10'), win='early', scale=1000.0))
    erows.append(R.ratio_row('kt_early_11_24', 'kills per 1,000 recorded turns at Dlvl 11 to 24 (early window)', P('kill', 'other_11_24', '*'), P('tb', 'other_11_24'), win='early', scale=1000.0))
    md += md_ratio_table(erows, 'Soldier kills and attacks per 1,000 recorded turns spent in that kind of place (removes the difference in how deep each group gets)', ' per 1,000')
    js['q1_exposure'] = {r_['label']: r_ for r_ in erows}
    tspent = {}
    for nm, C in (('strong', S), ('ordinary', O)):
        tspent[nm] = {p: sum(ksum(g, game_bins(g, 'all'), P('tb', p)) for g in C) for p in ('other_1_10', 'other_11_24', 'other_25up', 'gehennom', 'ludios', 'castle', 'barracks')}
    js['q1_turns_spent'] = tspent
    md += ['Recorded turns spent (measured between consecutive messages 200 turns or less apart): ' + '; '.join('%s: %s' % (nm, ', '.join('%s %s' % (p, format(v, ',')) for p, v in t.items())) for nm, t in tspent.items()), '']
    # Ludios and Castle: of the games recorded there
    gl = [g for g in S if ksum(g, game_bins(g, 'all'), P('msg', 'ludios')) > 0]
    gc = [g for g in S if ksum(g, game_bins(g, 'all'), P('msg', 'castle')) > 0]
    def frac(C, pred):
        return sum(1 for g in C if ksum(g, game_bins(g, 'all'), pred) > 0)
    js['q1_garrisons'] = dict(ludios_games=len(gl), ludios_killed=frac(gl, sold('ludios')), ludios_entered_barracks=frac(gl, P('barracks_enter', 'ludios')),
                              castle_games=len(gc), castle_killed=frac(gc, sold('castle')), castle_entered_barracks=frac(gc, P('barracks_enter', 'castle')))
    J = js['q1_garrisons']
    md += ['Of the strong games with recorded messages in Fort Ludios (%d), %d killed a soldier-class monster there and %d got the barracks entry message. '
           'Of those with recorded messages on the Castle level (%d), %d killed one and %d got the Castle barracks entry message.' % (
               J['ludios_games'], J['ludios_killed'], J['ludios_entered_barracks'], J['castle_games'], J['castle_killed'], J['castle_entered_barracks']), '']

    # ---------------------------------------------------------------- 2. barracks visits
    rows = []
    rows.append(R.count_row('bar_enter_main', 'entered "a military barracks" on a main-dungeon level (entries, every walk-in counts)', P('barracks_enter', 'main')))
    rows.append(R.count_row('bar_enter_castle', 'entered the Castle barracks (entries)', P('barracks_enter', 'castle')))
    rows.append(R.count_row('bar_enter_ludios', 'entered the Ludios barracks (entries)', P('barracks_enter', 'ludios')))
    rows.append(R.count_row('bar_enter_aband', 'entered an abandoned barracks (no soldiers)', P('barracks_enter', 'abandoned')))
    rows.append(R.count_row('bar_kill_main', 'killed a soldier on a main-dungeon barracks level after entering', sold('barracks')))
    md += ['## 2. Barracks visits', ''] + md_count_table(rows, 'Entry message counts per game and per 1,000 recorded turns')
    js['q2_rows'] = {r_['label']: r_ for r_ in rows}
    # visits grouped by level
    def levels(C):
        out = []
        for g in C:
            seen = {}
            for v in g['visits']:
                if v['place'] != 'main' or v['abandoned']:
                    continue
                if v['loc'] not in seen:
                    seen[v['loc']] = dict(g=g, first=v, entries=0, kills=0)
                seen[v['loc']]['entries'] += 1
                seen[v['loc']]['kills'] += v['kills']
            out += list(seen.values())
        return out
    LS, LO = levels(S), levels(O)
    r2 = {}
    for nm, L in (('strong', LS), ('ordinary', LO)):
        gm = {}
        for x in L:
            gm.setdefault(x['g']['name'], []).append(x)
        n = len(L)
        fought = sum(1 for x in L if x['kills'] > 0)
        dl = {a: [x['first']['d'] for x in v if x['first']['d'] is not None] for a, v in gm.items()}
        # first entry per game
        fg = {}
        for x in L:
            fg.setdefault((x['g']['name'], x['g']['start']), []).append(x['first'])
        fd = {}
        ft = {}
        for (a, st), vs in fg.items():
            v0 = min(vs, key=lambda v: v['t'])
            fd.setdefault(a, []).append(v0['d'])
            ft.setdefault(a, []).append(v0['t'])
        noatt = sum(1 for x in L if not x['first']['att_before'])
        dig = sum(1 for x in L if x['first']['dig'])
        sa = {a: [x['first']['since_arrival'] for x in v] for a, v in gm.items()}
        kills = sum(x['kills'] for x in L)
        r2[nm] = dict(levels=n, games=len(fg), accounts=len(gm), levels_with_kill=fought, kills=kills, entries=sum(x['entries'] for x in L),
                      first_dlvl=boot_median(fd), first_turn=boot_median(ft), no_attack_before=noatt, dug_in=dig, since_arrival=boot_median(sa))
    js['q2_levels'] = r2
    md += ['### Main-dungeon barracks levels (distinct levels per game; entry message on that level)', '',
           '| | strong | ordinary |', '|---|---|---|']
    def cell(k, f=lambda x: str(x)):
        return [f(r2['strong'][k]), f(r2['ordinary'][k])]
    for lab, k in (('games that entered a military barracks (recorded)', 'games'), ('barracks levels entered', 'levels'), ('entry messages in total', 'entries'),
                   ('levels where the hero then killed at least one soldier-class monster', 'levels_with_kill'),
                   ('soldier-class kills on those levels', 'kills'), ('levels first entered with no soldier attack in the 30 turns before (not chased in)', 'no_attack_before'),
                   ('levels where the hero had dug (message) in the 80 turns before entering', 'dug_in')):
        md.append('| %s | %s | %s |' % tuple([lab] + cell(k)))
    for lab, k in (('median Dlvl of the first barracks entry', 'first_dlvl'), ('median game turn of the first barracks entry', 'first_turn'),
                   ('median turns on the level before the first entry message', 'since_arrival')):
        md.append('| %s | %s | %s |' % (lab, ' '.join(['%.0f (%.0f to %.0f, n=%d)' % tuple(r2['strong'][k])]) if r2['strong'][k] else 'n/a',
                                       '%.0f (%.0f to %.0f, n=%d)' % tuple(r2['ordinary'][k]) if r2['ordinary'][k] else 'n/a'))
    md += ['']
    sk = sum(x['kills'] for x in LS)
    md += ['Strong players killed %d soldier-class monsters on %d barracks levels: %.1f per barracks level entered, %.1f per level where they fought at all.' % (
        sk, len(LS), sk / max(1, len(LS)), sk / max(1, r2['strong']['levels_with_kill'])), '']
    # barracks entered per recorded level at Dlvl 15 to 28 (random barracks start at depth 15)
    lvl = {}
    for nm, C in (('strong', S), ('ordinary', O)):
        n_lv = n_lv_big = 0
        bar = 0
        for g in C:
            for loc, (ns, t0, t1) in g['lv'].items():
                n_lv += 1
                if ns >= 10 and t1 - t0 >= 100:
                    n_lv_big += 1
            bar += len({v['loc'] for v in g['visits'] if v['place'] == 'main' and not v['abandoned'] and v['d'] is not None and 15 <= v['d'] <= 28})
        lvl[nm] = dict(levels_seen=n_lv, levels_10_msgs_100_turns=n_lv_big, barracks_levels_entered=bar)
    js['q2_per_level'] = lvl
    md += ['Recorded main-dungeon levels at Dlvl 15 to 28 (Castle excluded when its depth is known): strong %d levels seen, %d with 10+ messages over 100+ turns; barracks entered on %d of them (%.1f%% of the %d). '
           'Ordinary: %d levels seen, %d barracks. A level at that depth gets a barracks about 5%% of the time (mklev.c: Dlvl 15+, 1 in 4 after the shop, court, leprechaun hall, zoo, temple, beehive, morgue and ant hole chances fail; some rooms cannot be made), '
           'so a hero who walked every level would enter one in about 5%%.' % (
               lvl['strong']['levels_seen'], lvl['strong']['levels_10_msgs_100_turns'], lvl['strong']['barracks_levels_entered'],
               100.0 * lvl['strong']['barracks_levels_entered'] / max(1, lvl['strong']['levels_10_msgs_100_turns']), lvl['strong']['levels_10_msgs_100_turns'],
               lvl['ordinary']['levels_seen'], lvl['ordinary']['barracks_levels_entered']), '']
    any_bar = sum(1 for g in S if any(not v['abandoned'] for v in g['visits']))
    js['q2_any_barracks_games'] = any_bar
    md += ['Strong games with any "military barracks" entry message (main dungeon, Castle or Ludios): %d of %d (%.1f%%).' % (any_bar, len(S), 100.0 * any_bar / len(S)), '']
    # ---------------------------------------------------------------- 3. encounters
    md += ['## 3. Fight or flee: encounters with soldier-class monsters', '',
           'An encounter is a run of contact messages (a soldier attacks you, you attack a soldier, you kill a soldier) with gaps of 40 turns or less. '
           '"Soldier first" = the first contact message is a soldier attack; "hero first" = you struck first (a sleeping soldier, a barracks raid, a soldier met and attacked). '
           'Outcomes: killed (at least one kill in the encounter), fought (you struck, no kill), no reply (soldier attacks only: you never struck back), '
           'fled (level changed within 20 turns of the last message with no kill).', '']
    groups = collections.OrderedDict([('all places', P('ep', '*', '*', '*')), ('Fort Ludios and the Castle', P('ep', GARRISON, '*', '*')),
                                      ('a barracks level', P('ep', 'barracks', '*', '*')), ('random generation (Gehennom, other levels)', P('ep', RANDOM, '*', '*'))])
    def ep(first, outcome='*'):
        return lambda grp: P('ep', grp, first, outcome)
    rows = []
    js['q3'] = {}
    for gname, gp in groups.items():
        pl = {'all places': '*', 'Fort Ludios and the Castle': GARRISON, 'a barracks level': 'barracks', 'random generation (Gehennom, other levels)': RANDOM}[gname]
        r_ = []
        r_.append(R.count_row('ep_all_' + gname, '%s: encounters' % gname, P('ep', pl, '*', '*')))
        r_.append(R.count_row('ep_sf_' + gname, '%s: encounters begun by a soldier attack' % gname, P('ep', pl, 'soldier', '*')))
        r_.append(R.count_row('ep_hf_' + gname, '%s: encounters begun by the hero' % gname, P('ep', pl, 'hero', '*')))
        rows += r_
    md += md_count_table(rows, 'Encounters per game and per 1,000 recorded turns')
    js['q3']['rows'] = {r_['label']: r_ for r_ in rows}
    rrows = []
    for gname in groups:
        pl = {'all places': '*', 'Fort Ludios and the Castle': GARRISON, 'a barracks level': 'barracks', 'random generation (Gehennom, other levels)': RANDOM}[gname]
        rrows.append(R.ratio_row('epo_killed_' + gname, '%s: soldier attacked first, you killed one' % gname, P('ep', pl, 'soldier', 'killed'), P('ep', pl, 'soldier', '*')))
        rrows.append(R.ratio_row('epo_fought_' + gname, '%s: soldier attacked first, you struck but killed none' % gname, P('ep', pl, 'soldier', 'fought'), P('ep', pl, 'soldier', '*')))
        rrows.append(R.ratio_row('epo_none_' + gname, '%s: soldier attacked first, you never struck back' % gname, P('ep', pl, 'soldier', 'none'), P('ep', pl, 'soldier', '*')))
        rrows.append(R.ratio_row('epo_fled_' + gname, '%s: soldier attacked first, level changed within 20 turns (fled)' % gname, P('ep_fled', pl, 'soldier'), P('ep', pl, 'soldier', '*')))
        rrows.append(R.ratio_row('epo_hero_' + gname, '%s: hero struck first, share of all encounters' % gname, P('ep', pl, 'hero', '*'), P('ep', pl, '*', '*')))
    md += md_ratio_table(rrows, 'What happens in an encounter (percent of encounters, pooled over games)', '%')
    js['q3']['ratios'] = {r_['label']: r_ for r_ in rrows}
    krows = []
    for gname in groups:
        pl = {'all places': '*', 'Fort Ludios and the Castle': GARRISON, 'a barracks level': 'barracks', 'random generation (Gehennom, other levels)': RANDOM}[gname]
        krows.append(R.ratio_row('kpa_' + gname, '%s: soldier-class kills per 100 soldier attack messages' % gname, P('kill', pl, '*'), P('att', pl), scale=100.0))
    md += md_ratio_table(krows, 'Kills per soldier attack message (exposure)', ' per 100')
    js['q3']['kills_per_attack'] = {r_['label']: r_ for r_ in krows}

    # ---------------------------------------------------------------- 4. rations
    rows = []
    for win in ('all', 'early'):
        rows.append(R.count_row('rat_old_' + win, 'K- or C-ration picked up within 12 turns of a kill of anything starting "soldier" (the first detector, includes soldier ants) (%s)' % win, P('ratbug', '*'), win))
        rows.append(R.count_row('rat_strict_' + win, 'K- or C-ration picked up within 12 turns of a soldier-class kill on the same level (%s)' % win, P('rat', '*', '*', 'after_kill'), win))
    rows.append(R.count_row('rat_strict_events', 'same, counting pickup events rather than rations', P('rat_ev', '*')))
    rows.append(R.count_row('rat_any', 'any K- or C-ration pickup (not from a shop), kill or not', P('rat', '*', '*', '*')))
    for p in ('ludios', 'castle', 'barracks', 'gehennom', 'other_1_10', 'other_11_24', 'other_25up'):
        rows.append(R.count_row('rat_strict_' + p, 'K-/C-rations picked up within 12 turns of a soldier-class kill, in ' + PLACE_NAMES[p], P('rat', '*', p, 'after_kill')))
    rows.append(R.count_row('rat_strict_outside_garrison', 'same, anywhere except Ludios and the Castle', P('rat', '*', ('barracks', 'gehennom', 'other_1_10', 'other_11_24', 'other_25up', 'quest', 'planes', 'unknown'), 'after_kill')))
    md += ['## 4. Rations from soldiers', '',
           'K-ration and C-ration have generation probability 0 in the object table, so they exist only on soldier-class monsters (makemon.c: soldier-class monsters get a K-ration 1 time in 3 and a C-ration 1 time in 2), '
           'in wishes and in bones. Pickups that are not within 12 turns of a kill include re-pickups of dropped or stashed stacks, so "any pickup" overstates new rations.', '']
    md += md_count_table(rows, 'Ration pickups per game and per 1,000 recorded turns (rations counted as items)')
    js['q4_rows'] = {r_['label']: r_ for r_ in rows}
    # where do the ration pickups happen (strong)
    def place_totals(C, pat_after):
        t = collections.Counter()
        for g in C:
            for b, e in g['ev'].items():
                for k, v in e.items():
                    f = k.split('|')
                    if f[0] == 'rat' and (pat_after is None or f[3] == pat_after):
                        t[f[2]] += v
        return t
    ta, tn = place_totals(S, 'after_kill'), place_totals(S, None)
    tas = place_totals(ASC, 'after_kill')
    md += ['### Where strong players pick up K-/C-rations (items; every recorded turn)', '', '| place | after a soldier-class kill (12 turns) | all pickups | ascenders only: after a kill |', '|---|---|---|---|']
    for p in PLACES:
        md.append('| %s | %d | %d | %d |' % (PLACE_NAMES[p], ta[p], tn[p], tas[p]))
    md += ['| total | %d | %d | %d |' % (sum(ta.values()), sum(tn.values()), sum(tas.values())), '']
    js['q4_place_items'] = dict(after_kill=dict(ta), all_pickups=dict(tn), ascended_after_kill=dict(tas))
    # end inventories
    inv = [g for g in ASC if g['dump'] and g['dump']['has_inv']]
    kc = [g['dump']['K'] + g['dump']['C'] for g in inv]
    carriers = [x for x in kc if x > 0]
    gm = collections.defaultdict(list)
    for g in inv:
        if g['dump']['K'] + g['dump']['C'] > 0:
            gm[g['name']].append(g['dump']['K'] + g['dump']['C'])
    rnd = np.random.RandomState(3)
    accs = sorted({g['name'] for g in inv})
    byacc = {a: [g for g in inv if g['name'] == a] for a in accs}
    shs = []
    for _ in range(NB):
        pick = [byacc[accs[i]] for i in rnd.randint(0, len(accs), len(accs))]
        n_ = sum(len(x) for x in pick)
        shs.append(100.0 * sum(1 for x in pick for g in x if g['dump']['K'] + g['dump']['C'] > 0) / n_)
    shs.sort()
    inv_k = sum(g['dump']['K'] for g in inv)
    inv_c = sum(g['dump']['C'] for g in inv)
    ge10 = sum(1 for x in kc if x >= 10)
    # ascenders carrying rations by whether a soldier-class kill was recorded
    killed_rec = [g for g in inv if ksum(g, game_bins(g, 'all'), sold()) > 0]
    js['q4_inventory'] = dict(ascended_with_inventory=len(inv), carrying_K_or_C=len(carriers), share=[round(100.0 * len(carriers) / len(inv), 1), round(shs[int(NB * .05)], 1), round(shs[int(NB * .95)], 1)],
                              median_items_among_carriers=statistics.median(carriers) if carriers else None, total_K=inv_k, total_C=inv_c, carrying_10_or_more=ge10,
                              carriers_with_recorded_soldier_kill=sum(1 for g in killed_rec if g['dump']['K'] + g['dump']['C'] > 0), games_with_recorded_soldier_kill=len(killed_rec))
    J = js['q4_inventory']
    md += ['### K- and C-rations in the end-of-game inventories (ascenders with a dumplog inventory)', '',
           '%d ascended games have an end inventory; %d (%.0f%%, %.0f to %.0f) carry at least one K- or C-ration (including those in containers). Median %s items among carriers; %d K-rations and %d C-rations in total; %d games carry 10 or more. '
           'In %d of the %d carrying games a soldier-class kill is also in the recorded part of the game (the recording is partial, so the others are not evidence against a soldier source).' % (
               len(inv), len(carriers), J['share'][0], J['share'][1], J['share'][2], J['median_items_among_carriers'], inv_k, inv_c, ge10, J['carriers_with_recorded_soldier_kill'], len(carriers)), '']

    # ---------------------------------------------------------------- 5. gear
    rows = []
    for w in ('wand', 'bugle', 'whistle'):
        rows.append(R.count_row('gear_' + w, 'picked up a %s within 5 turns of a soldier-class kill (same level)' % w, P('gear', w)))
    for a in ARMOR:
        rows.append(R.count_row('gear_' + a, 'picked up %s armor within 5 turns of a soldier-class kill' % a, P('gear', a)))
    rows.append(R.count_row('gear_armor_any', 'any of body armor, helmet, shield, boots, gloves, leather cloak', P('gear', ARMOR)))
    md += ['## 5. Armor, wands and bugles from soldiers', '',
           'Armor matched by name or unidentified appearance among what soldiers are given (ring mail, studded leather armor, leather armor, helmet or dented pot, small or large shield, low or high boots, leather gloves, leather cloak); '
           'wands are any wand picked up in the window, so they may be floor items. Window: 5 turns after a kill, same level, any place.', '']
    md += md_count_table(rows, 'Pickups per game and per 1,000 recorded turns')
    js['q5_rows'] = {r_['label']: r_ for r_ in rows}
    rr = [R.ratio_row('gear_armor_per_kill', 'armor pieces picked up within 5 turns, per 100 soldier-class kills', P('gear', ARMOR), sold(), scale=100.0),
          R.ratio_row('gear_wand_per_kill', 'wands picked up within 5 turns, per 100 soldier-class kills', P('gear', 'wand'), sold(), scale=100.0),
          R.ratio_row('gear_armor_share', 'share of all soldier-style armor pickups that came within 5 turns of a soldier-class kill', P('gear', ARMOR), P('pickall', ARMOR), scale=100.0)]
    md += md_ratio_table(rr, 'Gear per soldier kill', '')
    js['q5_ratios'] = {r_['label']: r_ for r_ in rr}

    # ---------------------------------------------------------------- examples
    ex = collections.defaultdict(list)
    for g in S:
        for k, v in g['ex'].items():
            for e in v:
                ex[k].append((g['name'], g['group'], e))
    md += ['## Verbatim messages (strong games; the level name or Dlvl is the status line at that message)', '']
    js['examples'] = {}
    for k in ('enter', 'abandoned', 'att', 'kill_barracks', 'kill_ludios', 'kill_castle', 'kill_other_1_10', 'kill_other_11_24', 'kill_gehennom', 'ration_after_kill', 'gear_body', 'gear_helmet', 'gear_gloves', 'gear_boots', 'gear_shield', 'gear_bugle', 'gear_wand'):
        seen, picked = set(), []
        for a, grp, e in ex.get(k, []):
            if a in seen or len(e[2]) > 90:
                continue
            seen.add(a)
            picked.append((e[1], e[2], e[3]))
            if len(picked) == 3:
                break
        js['examples'][k] = picked
        for loc, txt, prev in picked:
            md.append('- %s, level %s: "%s"%s' % (k, loc, txt, ('  (previous message: "%s")' % prev) if prev and len(prev) < 80 else ''))
    md += ['']
    json.dump(js, open(outj, 'w'), indent=1, default=lambda o: o if not hasattr(o, 'tolist') else o.tolist())
    open(outm, 'w').write('\n'.join(md) + '\n')
    return js


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
