#!/usr/bin/env python3
"""Numbers and write-up for the hidden-passage search check, from ybccheck_search_scan.py output.
usage: ybccheck_search.py SCAN.json OUT.json OUT.md
Groups: ascended, near, strong (both), ordinary.  Quartiles are inclusive.  Every count is a lower bound: only counted searches ('20s')
are visible (see the scan docstring).  The first part is computed from the rules of the game (nethack-c/upstream rnd.c rnl, detect.c dosearch0)."""
import json, sys, statistics, collections, math

scan = json.load(open(sys.argv[1]))
GAMES = scan['games']
GROUPS = [('ascended', lambda g: g['kind'] == 'ascended'), ('near', lambda g: g['kind'] == 'near'),
          ('strong', lambda g: g['kind'] in ('ascended', 'near')), ('ordinary', lambda g: g['kind'] == 'ordinary')]


def pct(a, b):
    return round(100 * a / b, 1) if b else None


def dist(v):
    v = sorted(v)
    if not v:
        return None
    q = statistics.quantiles(v, n=4, method='inclusive') if len(v) > 1 else [v[0]] * 3
    return dict(n=len(v), median=statistics.median(v), q1=q[0], q3=q[2], max=v[-1], mean=round(sum(v) / len(v), 2))


# ---- mechanics ----------------------------------------------------------------------------------------------------
def rnl_zero(x, luck):
    """P(rnl(x) == 0) as in rnd.c (x <= 15)"""
    adj = (abs(luck) + 1) // 3 * (1 if luck > 0 else -1 if luck < 0 else 0)
    if adj == 0:
        return 1 / x
    a = abs(adj)
    if adj > 0:
        return (1 / (37 + a)) * (1 / x) + ((36 + a) / (37 + a)) * (min(adj + 1, x) / x)
    return (1 / (37 + a)) * (1 / x)          # bad luck: i - adj >= 1 unless the 1 in (37+a) skips the adjustment


MECH = []
for label, luck, fund in [('Luck 0', 0, 0), ('Luck -1', -1, 0), ('Luck -2..-4', -3, 0), ('Luck +1', 1, 0), ('Luck +2..+4', 3, 0), ('Luck +5..+7', 6, 0),
                          ('Luck +8..+10', 9, 0), ('Luck +11..+13', 12, 0), ('lenses, Luck 0', 0, 2), ('lenses, Luck +3', 3, 2), ('lenses, Luck -3', -3, 2)]:
    p = rnl_zero(7 - fund, luck)
    MECH.append(dict(label=label, per_search=round(p, 4), per_search_trap=round(rnl_zero(8, luck), 4),
                     miss15=round((1 - p) ** 15, 4), miss30=round((1 - p) ** 30, 4),
                     median_searches=(math.ceil(math.log(0.5) / math.log(1 - p)) if p < 1 else 1),
                     n90=math.ceil(math.log(0.1) / math.log(1 - p)), n99=math.ceil(math.log(0.01) / math.log(1 - p))))


def band(d):
    if d is None:
        return 'x'
    return '1-2' if d <= 2 else '3-4' if d <= 4 else '5-9' if d <= 9 else '10+'


BANDS = ['1-2', '3-4', '5-9', '10+']
out = dict(mechanics=MECH, excluded=scan['excluded'], capped_accounts=scan['capped_accounts'])
md = []


def acct_median(gs, f):
    """median over accounts of f(account games) (accounts with at least 3000 observed turns)"""
    by = collections.defaultdict(list)
    for g in gs:
        by[g['name']].append(g)
    vals = []
    for n, a in by.items():
        t = sum(sum(g['dturns'].values()) for g in a)
        if t >= 3000:
            vals.append(f(a, t))
    return (statistics.median(vals) if vals else None), len(vals)


for gname, sel in GROUPS:
    gs = [g for g in GAMES if sel(g)]
    R = {}
    R['games'] = len(gs)
    R['accounts'] = len({g['name'] for g in gs})
    R['turns_observed'] = sum(sum(g['dturns'].values()) for g in gs)
    tb = collections.Counter()
    for g in gs:
        for d, t in g['dturns'].items():
            tb[band(int(d))] += t
    R['turns_by_band'] = dict(tb)
    # finds
    F = {}
    for b in BANDS:
        fs = [(g, x) for g in gs for x in g['finds'] if isinstance(x['d'], int) and band(x['d']) == b]
        gw = {g['name'] + g['start'] for g, x in fs}
        aw = {g['name'] for g, x in fs}
        F[b] = dict(finds=len(fs), doors=sum(1 for g, x in fs if x['kind'] == 'door'), passages=sum(1 for g, x in fs if x['kind'] == 'passage'),
                    games_with=len(gw), pct_games=pct(len(gw), len(gs)), accounts_with=len(aw), pct_accounts=pct(len(aw), R['accounts']),
                    per_1000_turns=round(1000 * len(fs) / tb[b], 2) if tb[b] else None)
    R['finds'] = F
    # levels 1 and 2: share of levels (game, dlvl) visited that had a find
    lv = collections.defaultdict(lambda: [0, 0])
    for gi, g in enumerate(gs):
        for s in g['stays']:
            if s['d'] in (1, 2):
                e = lv[(gi, s['d'])]
                e[0] = 1
                e[1] += s['finds']
    for d in (1, 2):
        vis = [v for (gi, dd), v in lv.items() if dd == d]
        R['level%d_with_find' % d] = dict(levels=len(vis), with_find=sum(1 for v in vis if v[1] > 0), pct=pct(sum(1 for v in vis if v[1] > 0), len(vis)))
    # levels 1-2 with a find, split by role: Archeologist and Ranger have the Searching intrinsic from XL 1
    AUTO = ('Arc', 'Ran')
    rl = {}
    for tag, test in (('autosearch_roles', lambda g: g['role'] in AUTO), ('other_roles', lambda g: g['role'] not in AUTO)):
        lv2 = collections.defaultdict(lambda: 0)
        seen = set()
        for gi, g in enumerate(gs):
            if not test(g):
                continue
            for s_ in g['stays']:
                if s_['d'] in (1, 2):
                    seen.add((gi, s_['d']))
                    lv2[(gi, s_['d'])] += s_['finds']
        rl[tag] = dict(levels=len(seen), with_find=sum(1 for v in lv2.values() if v > 0), pct=pct(sum(1 for v in lv2.values() if v > 0), len(seen)),
                       games=sum(1 for g in gs if test(g)))
    R['dlvl12_find_by_role'] = rl
    # finds on Dlvl 1-2: kind and whether a counted search was seen at that square
    f12 = [x for g in gs for x in g['finds'] if isinstance(x['d'], int) and x['d'] <= 2]
    f3 = [x for g in gs for x in g['finds'] if isinstance(x['d'], int) and x['d'] >= 3]
    R['finds_with_counted_search'] = dict(dlvl12=pct(sum(1 for x in f12 if x['spot']), len(f12)), dlvl3plus=pct(sum(1 for x in f3 if x['spot']), len(f3)), n12=len(f12), n3=len(f3))
    # counted commands
    eps = [(g, e) for g in gs for e in g['episodes']]
    st = [e for g, e in eps if e['stationary'] and e['gap'] is not None and e['gap'] >= 1]
    R['count_episodes'] = dict(all=len(eps), stationary=len(st), pct_stationary=pct(len(st), len(eps)))
    Nc = collections.Counter(e['N'] for e in st)
    R['count_N_top'] = Nc.most_common(10)
    R['count_N_dist'] = dist([e['N'] for e in st])
    R['stationary_hp_full_pct'] = pct(sum(1 for e in st if e['hpfull']), len(st))
    tot = sum(sum(g['dturns'].values()) for g in gs)
    R['stationary_per_1000_turns'] = round(1000 * len(st) / tot, 2) if tot else None
    med, na = acct_median(gs, lambda a, t: 1000 * sum(1 for g in a for e in g['episodes'] if e['stationary'] and e['gap'] is not None and e['gap'] >= 1) / t)
    R['stationary_per_1000_turns_acct_median'] = dict(median=round(med, 2) if med is not None else None, accounts=na)
    # spots
    spots = []
    for gi, g in enumerate(gs):
        for s in g['stays']:
            for sp in s['spots']:
                spots.append((g, s, sp))
    R['spots'] = len(spots)
    for tag, flt in [('all', lambda g, s, sp: True), ('hp_full', lambda g, s, sp: sp['hp_full'])]:
        pass
    SP = {}
    for b in BANDS:
        for hp in ('all', 'hp_full'):
            sel2 = [(g, s, sp) for g, s, sp in spots if band(s['d']) == b and (hp == 'all' or sp['hp_full'])]
            fnd = [x for x in sel2 if x[2]['found']]
            nf = [x for x in sel2 if not x[2]['found']]
            SP['%s/%s' % (b, hp)] = dict(spots=len(sel2), found=len(fnd), pct_found=pct(len(fnd), len(sel2)),
                                         effort_found=dist([x[2]['effort'] for x in fnd]), effort_notfound=dist([x[2]['effort'] for x in nf]),
                                         effort_all=dist([x[2]['effort'] for x in sel2]),
                                         effort_found_hi=dist([x[2]['effort_hi'] for x in fnd]), effort_notfound_hi=dist([x[2]['effort_hi'] for x in nf]),
                                         pct_notfound_hi_15plus=pct(sum(1 for x in nf if x[2]['effort_hi'] >= 15), len(nf)),
                                         pct_notfound_hi_30plus=pct(sum(1 for x in nf if x[2]['effort_hi'] >= 30), len(nf)),
                                         pct_notfound_15plus=pct(sum(1 for x in nf if x[2]['effort'] >= 15), len(nf)),
                                         pct_notfound_30plus=pct(sum(1 for x in nf if x[2]['effort'] >= 30), len(nf)),
                                         found_within=dict((k, pct(sum(1 for x in fnd if x[2]['effort_hi'] <= k), len(fnd))) for k in (5, 7, 10, 15, 20, 30)))
    R['spot_stats'] = SP
    # waste on Dlvl 1-2: games with a full-HP counted search spot
    gw = 0
    gw_any = 0
    for g in gs:
        sp12 = [sp for s in g['stays'] if s['d'] <= 2 for sp in s['spots']]
        gw_any += 1 if sp12 else 0
        gw += 1 if any(sp['hp_full'] for sp in sp12) else 0
    accs = collections.defaultdict(lambda: [0, 0])
    for g in gs:
        a = accs[g['name']]
        a[0] += 1
        if any(sp['hp_full'] for s in g['stays'] if s['d'] <= 2 for sp in s['spots']):
            a[1] += 1
    R['accounts_with_dlvl12_spot'] = dict(accounts=len(accs), with_spot=sum(1 for a in accs.values() if a[1]), pct=pct(sum(1 for a in accs.values() if a[1]), len(accs)),
                                          median_share_of_own_games=round(100 * statistics.median([a[1] / a[0] for a in accs.values()]), 1))
    R['games_with_dlvl12_counted_spot'] = dict(any=gw_any, pct_any=pct(gw_any, len(gs)), hp_full=gw, pct_hp_full=pct(gw, len(gs)))
    W = {}
    for b in BANDS:
        sp_b = [sp for g, s, sp in spots if band(s['d']) == b]
        sp_bf = [sp for sp in sp_b if sp['hp_full']]
        W[b] = dict(effort_turns=sum(sp['effort'] for sp in sp_b), effort_turns_hp_full=sum(sp['effort'] for sp in sp_bf),
                    per_1000_turns=round(1000 * sum(sp['effort'] for sp in sp_b) / tb[b], 1) if tb[b] else None,
                    per_1000_turns_hp_full=round(1000 * sum(sp['effort'] for sp in sp_bf) / tb[b], 1) if tb[b] else None,
                    spots_per_1000_turns_hp_full=round(1000 * len(sp_bf) / tb[b], 2) if tb[b] else None)
    R['effort_rate'] = W
    R['effort_rate_note'] = 'low estimate of search turns'
    # per-game search turns on Dlvl 1-2 (full-HP spots), among games that had one
    per_game = []
    per_game_hi = []
    for g in gs:
        e2 = sum(sp['effort_hi'] for s in g['stays'] if s['d'] <= 2 for sp in s['spots'] if sp['hp_full'])
        if e2:
            per_game_hi.append(e2)
        e = sum(sp['effort'] for s in g['stays'] if s['d'] <= 2 for sp in s['spots'] if sp['hp_full'])
        if e:
            per_game.append(e)
    R['dlvl12_effort_per_game_with_spot'] = dist(per_game)
    R['dlvl12_effort_per_game_with_spot_hi'] = dist(per_game_hi)
    # stuck stays: Dlvl 3+, 60+ counted search turns in one stay
    stuck = [s for g in gs for s in g['stays'] if s['d'] >= 3 and s['effort'] >= 60]
    big = dict(stays=len(stuck))
    if stuck:
        big['found_after'] = pct(sum(1 for s in stuck if s['finds'] > 0), len(stuck))
        big['kick_find'] = pct(sum(1 for s in stuck if s['kickfinds'] > 0), len(stuck))
        big['dug_wall'] = pct(sum(1 for s in stuck if s['digwall'] > 0), len(stuck))
        big['fell_through'] = pct(sum(1 for s in stuck if s['fall'] > 0), len(stuck))
        big['kick_hurt'] = pct(sum(1 for s in stuck if s['ouch'] > 0), len(stuck))
        none = [s for s in stuck if not (s['finds'] or s['kickfinds'] or s['digwall'] or s['fall'])]
        big['none_of_these'] = pct(len(none), len(stuck))
        nx = [s for s in stuck if s['same_piece_next'] and s['next_d'] is not None]
        big['left_deeper'] = pct(sum(1 for s in nx if s['next_d'] > s['d']), len(nx))
        big['left_shallower'] = pct(sum(1 for s in nx if s['next_d'] < s['d']), len(nx))
        big['effort'] = dist([s['effort'] for s in stuck])
        big['turns_in_stay'] = dist([s['t1'] - s['t0'] for s in stuck if 0 <= s['t1'] - s['t0'] < 20000])
    sf = [s for g in gs for s in g['stays'] if s['d'] >= 3 and sum(sp['effort'] for sp in s['spots'] if sp['hp_full']) >= 60]
    big['stays_hp_full_60plus'] = len(sf)
    if sf:
        big['hp_full_found_after'] = pct(sum(1 for s in sf if s['finds'] > 0), len(sf))
        big['hp_full_dug_or_fell'] = pct(sum(1 for s in sf if s['digwall'] or s['fall']), len(sf))
        big['hp_full_none'] = pct(sum(1 for s in sf if not (s['finds'] or s['kickfinds'] or s['digwall'] or s['fall'])), len(sf))
    R['stuck_stays_60plus'] = big
    # scuffed engravings that mark a hidden closet
    EG = {}
    for kind, lo, hi, lab in (('aerarium', 1, 14, 'ad aerarium, Dlvl 1-14 (teleporter closet beside a vault)'), ('aerarium', 15, 99, 'ad aerarium, Dlvl 15+ (level-teleporter closet)'),
                              ('vlad', 6, 99, 'Vlad was here (trap door closet)')):
        ev = [(g, e) for g in gs for e in g['engr'] if e['kind'] == kind and lo <= e['d'] <= hi]
        EG[lab] = dict(engravings=len(ev), games=len({g['name'] + g['start'] for g, e in ev}), found_next_to=pct(sum(1 for g, e in ev if e['found']), len(ev)),
                       counted_search_there=pct(sum(1 for g, e in ev if e['searched']), len(ev)))
    R['marker_engravings'] = EG
    # kick-found secret doors and kick injuries, whole game
    R['kickfinds'] = sum(s['kickfinds'] for g in gs for s in g['stays'])
    R['kick_hurt_messages'] = sum(s['ouch'] for g in gs for s in g['stays'])
    R['games_with_kickfind'] = pct(sum(1 for g in gs if any(s['kickfinds'] for s in g['stays'])), len(gs))
    out[gname] = R

json.dump(out, open(sys.argv[2], 'w'), indent=1)

# ---- markdown -----------------------------------------------------------------------------------------------------
def fmt(d):
    return 'n/a' if not d else '%s (%s to %s)' % (d['median'], d['q1'], d['q3'])


def fmt2(lo, hi):
    return 'n/a' if not lo else '%s to %s (quartiles up to %s)' % (lo['median'], hi['median'], hi['q3'])


L = []
L.append('# Hidden passages and searching (YBC check, search group)\n')
L.append('Candidate 1 of the Yendorbound list: none on Dlvl 1-2; 1/7 per adjacent square per search; 15 searches miss 10%, 30 miss 1%; the automated player starved on Dlvl 3 searching one wall about 85 times.\n')
L.append('## Mechanics (NetHack 5.0 source)\n')
L.append('''- `dosearch0` (detect.c) looks at the eight squares around you. For a secret door or secret corridor the test is `rnl(7 - fund)`, found when it returns 0; `fund` is 0 normally, +2 with worn lenses (not blind), plus the enchantment of a wielded artifact with the searching property, capped at 5. For an unseen trap the test is `rnl(8)`: 1/8 at Luck 0, and lenses do not help. Hidden monsters are found by `mfind0`, with no roll there. The 1/7 is per hidden square per search and Luck 0.
- `rnl(x)` with x of 15 or less adjusts the roll by Luck/3 (rounded away from zero): Luck 2 to 4 shifts by 1, 5 to 7 by 2, up to 4 at Luck 11 to 13; the adjustment is skipped 1 time in 37 or more. Positive Luck raises the chance, negative Luck of -2 or worse removes it (Luck -1 changes nothing). A Luck penalty is therefore a serious cost to a search: at Luck -3 each search finds a door about 0.4% of the time.
- Autosearch (the Searching intrinsic: Archeologists and Rangers from XL 1, Monks at XL 9, Rogues and Tourists at XL 10, rings of searching, some artifacts) runs the same routine every turn with the same chance, so an Archeologist or Ranger finds hidden things just by walking past; it never finds hidden monsters. A counted search stops as soon as something is found.
- Generation (`mklev.c`): a room door is secret only when `maybe_sdoor(8)` (depth over 2, then 1 in 8); a corridor square is secret only when `maybe_sdoor(100)` (depth over 2, then 1 in 100). So the doors and corridors that connect the rooms and stairs of Dlvl 1 and 2 are never hidden. Special levels do not use these routines. Dlvl 1 and 2 are ordinary room-and-corridor levels.
- What can still be hidden on Dlvl 1-2: niches (`makeniche`, any depth), a one-square closet above the top wall of an ordinary room. A quarter of ordinary niches have a secret corridor square and a secret door (two things to find); the rest have an open niche square behind a wall that is a secret door 80% of the time and an ordinary door 20% of the time; one niche in seven has no door at all and holds a scroll of teleportation (sometimes bars and a corpse). The closet holds nothing else: the trapdoor niche needs Dlvl 6 or deeper, the level-teleporter niche Dlvl 16 or deeper. A vault gets a teleport-trap closet one time in three (`makevtele`: secret corridor and secret door at any depth). The themed room Mausoleum has an inner closet with a secret door 20% of the time. None of these lies on the way between the stairs.
- Dead ends are common without anything hidden: `join` makes extra corridors with `nxcor` and each corridor step stops with chance 1 in 35, so blind corridors exist on every level (Dlvl 1 and 2 included).
- Kicking: a kicked secret door opens with `rn2(30) < (St+Dx+Cn)/3`, about 50% at 16; a secret corridor the same; a miss costs HP ("That hurts!"). Only one square per kick.
''')
L.append('Exact odds per search for one hidden square, computed from the rnl formula (per_search_trap is the unseen-trap test):\n')
L.append('| case | per search | trap per search | miss after 15 | miss after 30 | median searches | 90% by | 99% by |\n|---|---|---|---|---|---|---|---|')
for m in MECH:
    L.append('| %s | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %d | %d | %d |' % (m['label'], 100 * m['per_search'], 100 * m['per_search_trap'], 100 * m['miss15'], 100 * m['miss30'], m['median_searches'], m['n90'], m['n99']))
L.append('')
L.append('## Human data\n')
L.append('Method: ' + (open(__file__).read().split('"""')[1].split('Method')[0] if False else 'see tools/ybccheck_search_scan.py. Games of 1,000+ turns, capped accounts left out; strong = ascenders and near-ascenders (message tables rawN), ordinary = the ordinary cohort (5,000+ turn games that ended above Dlvl 20 without Gehennom). A counted search is seen as "Count: N" on the message line followed by a message from the same square. Searches without a count are not visible, so every number is a lower bound on searching and the shares are shares of counted searching.') + '\n')
L.append('| group | games | accounts | observed turns |\n|---|---|---|---|')
for gname, _ in GROUPS:
    R = out[gname]
    L.append('| %s | %d | %d | %s |' % (gname, R['games'], R['accounts'], format(R['turns_observed'], ',')))
L.append('')
L.append('### Hidden doors and passages found (messages "You find a hidden door." / "passage.")\n')
L.append('| group | band | finds (door/passage) | games with a find | accounts with a find | finds per 1,000 turns |\n|---|---|---|---|---|---|')
for gname, _ in GROUPS:
    for b in BANDS:
        f = out[gname]['finds'][b]
        L.append('| %s | Dlvl %s | %d (%d/%d) | %s%% | %s%% | %s |' % (gname, b, f['finds'], f['doors'], f['passages'], f['pct_games'], f['pct_accounts'], f['per_1000_turns']))
L.append('')
L.append('Levels visited on Dlvl 1 and 2 where a hidden door or passage was found:\n')
L.append('| group | Dlvl 1 | Dlvl 2 |\n|---|---|---|')
for gname, _ in GROUPS:
    R = out[gname]
    L.append('| %s | %s%% of %d | %s%% of %d |' % (gname, R['level1_with_find']['pct'], R['level1_with_find']['levels'], R['level2_with_find']['pct'], R['level2_with_find']['levels']))
L.append('')
L.append('Dlvl 1 and 2 levels with a find, by whether the role searches by itself from XL 1 (Archeologist, Ranger):\n')
L.append('| group | Archeologist/Ranger | other roles |\n|---|---|---|')
for gname, _ in GROUPS:
    r = out[gname]['dlvl12_find_by_role']
    L.append('| %s | %s%% of %d levels (%d games) | %s%% of %d levels (%d games) |' % (gname, r['autosearch_roles']['pct'], r['autosearch_roles']['levels'], r['autosearch_roles']['games'], r['other_roles']['pct'], r['other_roles']['levels'], r['other_roles']['games']))
L.append('')
L.append('### Engravings that mark a hidden closet\n')
L.append('A closet with a teleport or trap door trap has a dust engraving on the room square just inside its secret door ("ad aerarium" for teleport and level-teleport, "Vlad was here" for a trap door). Reading it is the cue to search there. Engravings are scuffed by walking, so the matcher takes any read text of the same length with 55% of the letters intact. "Found next to" = a hidden door or passage was reported within one square of the engraving square in the next 400 turns.\n')
L.append('| group | engraving | seen | games | found next to it | counted search on the square |\n|---|---|---|---|---|---|')
for gname, _ in GROUPS:
    for lab, v in out[gname]['marker_engravings'].items():
        if v['engravings']:
            L.append('| %s | %s | %d | %d | %s%% | %s%% |' % (gname, lab, v['engravings'], v['games'], v['found_next_to'], v['counted_search_there']))
L.append('')
L.append('### Counted searching (stationary "Count: N" episodes)\n')
L.append('| group | counted episodes | stand still | per 1,000 turns | per-account median | typical N | median N (quartiles) | at full HP |\n|---|---|---|---|---|---|---|---|')
for gname, _ in GROUPS:
    R = out[gname]
    L.append('| %s | %d | %d (%s%%) | %s | %s (%d accts) | %s | %s | %s%% |' % (gname, R['count_episodes']['all'], R['count_episodes']['stationary'], R['count_episodes']['pct_stationary'],
             R['stationary_per_1000_turns'], R['stationary_per_1000_turns_acct_median']['median'], R['stationary_per_1000_turns_acct_median']['accounts'],
             ', '.join('%d:%d' % (n, c) for n, c in R['count_N_top'][:5]), fmt(R['count_N_dist']), R['stationary_hp_full_pct']))
L.append('')
L.append('### Search spots (one square, one stay on a level)\n')
L.append('Effort = counted search turns at that square, as a range: the low end credits each episode min(N, turns to the next message), the high end credits min(N, turns until the next count, the find, or the hero leaving the square). Found = a hidden door or passage was reported from that square. Dlvl 3 and up mixes the main dungeon with the Mines and other branches (the tables do not record the branch), so unfound spots there include places where nothing could be hidden.\n')
L.append('| group | band | spots | found | effort when found, median low to high | found within 7 / 15 / 30 turns (high estimate) | effort when not found, median low to high | not-found spots at 15+ / 30+ turns (high estimate) |\n|---|---|---|---|---|---|---|---|')
for gname, _ in GROUPS:
    for b in BANDS:
        s = out[gname]['spot_stats']['%s/all' % b]
        if not s['spots']:
            continue
        fw = s['found_within']
        L.append('| %s | %s | %d | %s%% | %s | %s%% / %s%% / %s%% | %s | %s%% / %s%% |' % (gname, b, s['spots'], s['pct_found'], fmt2(s['effort_found'], s['effort_found_hi']), fw[7], fw[15], fw[30], fmt2(s['effort_notfound'], s['effort_notfound_hi']),
                 s['pct_notfound_hi_15plus'], s['pct_notfound_hi_30plus']))
L.append('')
L.append('Spots at full HP only (so not resting to heal):\n')
L.append('| group | band | spots | found | effort when not found, median (quartiles) |\n|---|---|---|---|---|')
for gname, _ in GROUPS:
    for b in BANDS:
        s = out[gname]['spot_stats']['%s/hp_full' % b]
        if s['spots']:
            L.append('| %s | %s | %d | %s%% | %s |' % (gname, b, s['spots'], s['pct_found'], fmt2(s['effort_notfound'], s['effort_notfound_hi'])))
L.append('')
L.append('### Searching where nothing needed to be hidden (Dlvl 1-2)\n')
L.append('| group | games with a full-HP counted search spot on Dlvl 1-2 (accounts) | search turns per 1,000 turns at full HP, low estimate: Dlvl 1-2 / 3-4 / 5-9 | per game that did it, median search turns low to high | finds per such level |\n|---|---|---|---|---|')
for gname, _ in GROUPS:
    R = out[gname]
    e = R['effort_rate']
    L.append('| %s | %s%% (any HP %s%%; %s%% of accounts) | %s / %s / %s | %s | %s%% of Dlvl 1 levels, %s%% of Dlvl 2 |' % (gname, R['games_with_dlvl12_counted_spot']['pct_hp_full'], R['games_with_dlvl12_counted_spot']['pct_any'], R['accounts_with_dlvl12_spot']['pct'],
             e['1-2']['per_1000_turns_hp_full'], e['3-4']['per_1000_turns_hp_full'], e['5-9']['per_1000_turns_hp_full'], fmt2(R['dlvl12_effort_per_game_with_spot'], R['dlvl12_effort_per_game_with_spot_hi']),
             R['level1_with_find']['pct'], R['level2_with_find']['pct']))
L.append('')
L.append('### How strong players and ordinary players get out when stuck (Dlvl 3+, stays with 60 or more counted search turns, low estimate)\n')
L.append('| group | stays | later found a hidden door/passage | kicked one open | dug through rock or wall | fell through a trap door or hole | kicked a wall and hurt | none of these seen | median search turns (quartiles) | left deeper / shallower |\n|---|---|---|---|---|---|---|---|---|---|')
for gname, _ in GROUPS:
    b = out[gname]['stuck_stays_60plus']
    if b['stays']:
        L.append('| %s | %d | %s%% | %s%% | %s%% | %s%% | %s%% | %s%% | %s | %s%% / %s%% |' % (gname, b['stays'], b['found_after'], b['kick_find'], b['dug_wall'], b['fell_through'], b['kick_hurt'], b['none_of_these'], fmt(b['effort']), b['left_deeper'], b['left_shallower']))
L.append('')
L.append('Same, counting only searches that began at full HP: ' + '; '.join('%s %d stays, %s%% later found one, %s%% dug or fell, %s%% none seen' % (g, out[g]['stuck_stays_60plus'].get('stays_hp_full_60plus', 0), out[g]['stuck_stays_60plus'].get('hp_full_found_after'), out[g]['stuck_stays_60plus'].get('hp_full_dug_or_fell'), out[g]['stuck_stays_60plus'].get('hp_full_none')) for g, _ in GROUPS) + '.\n')
L.append('Kick-opened secret doors/passages over all games (messages "You kick open a secret door/passage!", "Your kick uncovers a secret door!"):\n')
for gname, _ in GROUPS:
    R = out[gname]
    L.append('- %s: %d messages, %s%% of games; "That hurts!" %d' % (gname, R['kickfinds'], R['games_with_kickfind'], R['kick_hurt_messages']))
L.append('')
L.append('Finds that came with a counted search from that square: ' + '; '.join('%s Dlvl 1-2 %s%% of %d, Dlvl 3+ %s%% of %d' % (g, out[g]['finds_with_counted_search']['dlvl12'], out[g]['finds_with_counted_search']['n12'], out[g]['finds_with_counted_search']['dlvl3plus'], out[g]['finds_with_counted_search']['n3']) for g, _ in GROUPS) + '. The rest were found with uncounted presses, autosearch, or a count whose messages were not seen.\n')
ex_c = [(g['kind'], e) for g in GAMES for e in g['episodes'] if e['nxt'] and e['nxt'].startswith('You find') and e['d'] >= 3][:3]
ex_f = [(g['kind'], x) for g in GAMES for x in g['finds'] if isinstance(x['d'], int) and x['d'] <= 2][:3]
L.append('### Example lines\n')
for kind, e in ex_c:
    L.append('- Dlvl %d (%s): `Count: %d` then `%s`' % (e['d'], kind, e['N'], e['nxt']))
for kind, x in ex_f:
    L.append('- Dlvl %d (%s), turn %d: `%s`' % (x['d'], kind, x['t'], x['x']))
L.append('- Kick: `Crash!  You kick open a secret passage!`; scuffed marker: `You read: "ad a?rariur".`; stopped count: `You stop searching.`')
L.append('')
S_, O_ = out['strong'], out['ordinary']
sp34, sp59 = S_['spot_stats']['3-4/hp_full'], S_['spot_stats']['5-9/hp_full']
L.append('## Verdict\n')
L.append('''**PARTLY SUPPORTED.**

- Supported from the source: 1/7 per search per hidden square at Luck 0 (and at Luck -1 or +1); 15 searches miss 9.9%%, 30 miss 1.0%%. Luck +2 or better roughly doubles it (28%% at +2 to +4, 42%% at +5 to +7); Luck -2 or worse takes it to 0.4%% per search, so searching is hopeless while Luck is bad; lenses raise it to 1/5 (miss 3.5%% after 15). Unseen traps are found at 1/8 (Luck 0) and lenses do not help.
- Not as stated: room doors and corridors that connect the stairs are never hidden on Dlvl 1-2, but hidden closets are not rare there. %s%% of Dlvl 1 levels and %s%% of Dlvl 2 levels a strong player visited had a hidden door or passage found (ordinary players %s%% and %s%%); for Archeologists and Rangers, who search by themselves, %s%% of those levels. Nothing on the route between the stairs needs it.
- Human budget: for strong-player counted-search spots at full HP on Dlvl 3-4 that found a hidden thing, %s%% of the finds came within 15 counted turns and %s%% within 30 (single square at Luck 0: 90%% and 99%%). Of counted-search spots that found nothing, %s%% (Dlvl 3-4) to %s%% (5-9) ran past 15 turns and %s%% to %s%% ran past 30 for strong players: at least a third of the unsuccessful searching went on after the point where a hidden square would have been found with 99%% probability.
- Waste on Dlvl 1-2: %s%% of strong-player games (%s%% of accounts) had a full-HP counted search on Dlvl 1 or 2, %s%% of ordinary games (%s%% of accounts); %s%% and %s%% of those spots found something. Ordinary players put %s search turns per 1,000 turns into Dlvl 1-2 against %s for strong players (low estimate, full HP); strong players search more on Dlvl 5-9 (%s per 1,000 turns).
- When stuck (Dlvl 3+, 60 or more counted turns in one stay): strong players later found a hidden door or passage in %s%% of those stays (ordinary %s%%), dug through or fell in %s%% (%s%%), kicked one open in %s%% of stays; %s%% (%s%%) show none of these and left another way, mostly deeper (%s%%). Kicking is not a habit: %d kick-opened secret doors in %d strong games against %d "That hurts!" messages.
''' % (S_['level1_with_find']['pct'], S_['level2_with_find']['pct'], O_['level1_with_find']['pct'], O_['level2_with_find']['pct'], S_['dlvl12_find_by_role']['autosearch_roles']['pct'],
        sp34['found_within'][15], sp34['found_within'][30], S_['spot_stats']['3-4/all']['pct_notfound_hi_15plus'], S_['spot_stats']['5-9/all']['pct_notfound_hi_15plus'], S_['spot_stats']['3-4/all']['pct_notfound_hi_30plus'], S_['spot_stats']['5-9/all']['pct_notfound_hi_30plus'],
        S_['games_with_dlvl12_counted_spot']['pct_hp_full'], S_['accounts_with_dlvl12_spot']['pct'], O_['games_with_dlvl12_counted_spot']['pct_hp_full'], O_['accounts_with_dlvl12_spot']['pct'],
        S_['spot_stats']['1-2/hp_full']['pct_found'], O_['spot_stats']['1-2/hp_full']['pct_found'], O_['effort_rate']['1-2']['per_1000_turns_hp_full'], S_['effort_rate']['1-2']['per_1000_turns_hp_full'], S_['effort_rate']['5-9']['per_1000_turns_hp_full'],
        S_['stuck_stays_60plus']['found_after'], O_['stuck_stays_60plus']['found_after'], S_['stuck_stays_60plus']['dug_wall'] + S_['stuck_stays_60plus']['fell_through'], O_['stuck_stays_60plus']['dug_wall'] + O_['stuck_stays_60plus']['fell_through'], S_['stuck_stays_60plus']['kick_find'],
        S_['stuck_stays_60plus']['none_of_these'], O_['stuck_stays_60plus']['none_of_these'], S_['stuck_stays_60plus']['left_deeper'], S_['kickfinds'], S_['games'], S_['kick_hurt_messages']))
L.append('''Caveats: only counted searches are visible; the tables record no branch, so Dlvl 3 and up includes the Mines and other branches where no passage can be hidden; "found" needs the message to appear at the same square as the count; resting with a count looks the same as searching (full-HP rows reduce this); curses re-display filtering can drop a repeated message within 30 turns.

Proposed book text (chapter 16-dungeon.md or 14-luck.md): "Each search finds a hidden door or passage next to you about one time in seven. Fifteen searches in one spot miss it 10% of the time and thirty miss 1%, so if thirty found nothing, go somewhere else. Bad Luck (-2 or worse) makes searching close to useless; worn lenses raise the chance to one in five." and "On Dlvl 1 and 2 the doors and corridors between the stairs are never hidden. Only dead-end closets are, and a scuffed engraving reading 'ad aerarium' marks one with a teleport trap that goes into the vault; search there."
''')
open(sys.argv[3], 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
