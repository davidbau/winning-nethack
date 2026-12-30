#!/usr/bin/env python3
"""Analysis half of tools/were_scan.py.

    python3 tools/were_scan.py analyze OUT.json data/were-summary.json data/were-summary.md

Shares and rates carry 5th to 95th percentile intervals of 1,000 resamples of accounts (the unit is the account, so one prolific player cannot
dominate); NOT DIFFERENT where the strong and ordinary intervals overlap.  The early game is Dlvl 1 to 10 and XL 1 to 9 at the first line that names
the werecreature.
"""
import json, collections, random, statistics, re, sys

KILLER = re.compile(r'were(?:jackal|rat|wolf)|jackal|rat\b|wolf|warg|coyote|fox')
EARLY = lambda e: e['d'] is not None and e['xl'] is not None and e['d'] <= 10 and e['xl'] <= 9
COH = ('strong', 'ordinary')
NB = 1000


def boot(units, n=NB, seed=5, nd=1):
    """units: list of (account, num, den).  Returns [point, lo, hi] of 100*sum(num)/sum(den) over account resamples."""
    by = collections.defaultdict(lambda: [0, 0])
    for a, num, den in units:
        by[a][0] += num; by[a][1] += den
    accts = list(by)
    D = sum(v[1] for v in by.values())
    if not accts or not D:
        return None
    pt = 100.0 * sum(v[0] for v in by.values()) / D
    rnd = random.Random(seed)
    vals = []
    for _ in range(n):
        h = t = 0
        for _ in accts:
            v = by[accts[rnd.randrange(len(accts))]]
            h += v[0]; t += v[1]
        if t: vals.append(100.0 * h / t)
    vals.sort()
    return [round(pt, nd), round(vals[int(len(vals) * .05)], nd), round(vals[min(len(vals) - 1, int(len(vals) * .95))], nd)]


def bootk(units, k, **kw):
    """as boot but scaled to events per k denominators"""
    r = boot(units, nd=8, **kw)
    return None if r is None else [round(v * k / 100.0, 2) for v in r]


def share(items, pred, den=None):
    """items: list of (account, obj); den: optional predicate for the denominator"""
    units = [(a, 1 if pred(o) else 0, 1) for a, o in items if den is None or den(o)]
    r = boot(units)
    n = sum(u[1] for u in units); N = len(units)
    return dict(pct=r[0] if r else None, lo=r[1] if r else None, hi=r[2] if r else None, n=n, N=N)


def mean_ratio(items, numf, denf):
    units = [(a, numf(o), denf(o)) for a, o in items]
    r = boot(units, nd=8) if units else None
    return dict(val=round(r[0] / 100, 3) if r else None, lo=round(r[1] / 100, 3) if r else None, hi=round(r[2] / 100, 3) if r else None,
                num=sum(u[1] for u in units), den=sum(u[2] for u in units))


def med(vals):
    vals = [v for v in vals if v is not None]
    if not vals: return None
    q = statistics.quantiles(vals, n=4) if len(vals) >= 4 else [None, statistics.median(vals), None]
    return dict(median=round(statistics.median(vals), 2), q1=round(q[0], 2) if q[0] is not None else None, q3=round(q[2], 2) if q[2] is not None else None, n=len(vals))


def fmt(c):
    if c is None or c.get('pct') is None: return 'n/a'
    return '%.1f%% (%.1f to %.1f); %d of %d' % (c['pct'], c['lo'], c['hi'], c['n'], c['N'])


def verdict(a, b, hi_word='strong higher', lo_word='strong lower'):
    if a is None or b is None or a.get('pct') is None or b.get('pct') is None: return ''
    if a['lo'] > b['hi']: return hi_word
    if a['hi'] < b['lo']: return lo_word
    return 'NOT DIFFERENT'


def fm(m):
    if m is None: return 'n/a'
    return '%s (IQR %s to %s); n %d' % (m['median'], m['q1'], m['q3'], m['n'])


def analyze(inp, outj, outm):
    D = json.load(open(inp))
    G = {c: [g for g in D['games'] if g['kind'] == c] for c in COH}
    R = {}
    MD = []

    def row(label, cells, v=''):
        MD.append('| %s | %s | %s | %s |' % (label, cells[0], cells[1], v))

    def header(title, note=''):
        MD.append('\n### %s\n' % title)
        if note: MD.append(note + '\n')
        MD.append('| | strong | ordinary | verdict |\n|---|---|---|---|')

    # --------------------------------------------------------------- units
    ENC = {c: [(g['name'], dict(e, role=g['role'], game=g, died=bool(e['died'] and KILLER.search(g['death'] or ''))))
               for g in G[c] for e in g['encs'] if EARLY(e)] for c in COH}
    DEC = {c: [(a, d) for a, e in ENC[c] for d in e['decs']] for c in COH}
    first_enc = {c: [(g['name'], g['encs'][0]) for g in G[c] if g['encs']] for c in COH}

    # --------------------------------------------------------------- 1 encounters
    R['cohort'] = {c: dict(games=len(G[c]), accounts=len({g['name'] for g in G[c]}), recorded_turns=sum(g['total'] for g in G[c]),
                           early_turns=sum(g['early'] for g in G[c]), median_game_turns=statistics.median([g['turns'] for g in G[c]]),
                           early_encounters=len(ENC[c]), all_encounters=sum(len(g['encs']) for g in G[c]), early_decisions=len(DEC[c])) for c in COH}
    T1 = {}
    for c in COH:
        gs = [g for g in G[c] if g['early'] >= 1000]
        T1[c] = dict(
            games_with_1000_early_turns=len(gs),
            games_with_early_encounter=share([(g['name'], g) for g in gs], lambda g: any(EARLY(e) for e in g['encs'])),
            per_10000_early_turns=bootk([(g['name'], sum(1 for e in g['encs'] if EARLY(e)), g['early']) for g in G[c] if g['early'] > 0], 10000),
            species={sp: share(ENC[c], lambda e, sp=sp: e['species'] == sp) for sp in ('werejackal', 'wererat', 'werewolf')},
            first_seen_dlvl=med([e['d'] for a, e in first_enc[c]]), first_seen_xl=med([e['xl'] for a, e in first_enc[c]]),
            first_seen_xl_le4=share(first_enc[c], lambda e: e['xl'] is not None and e['xl'] <= 4, den=lambda e: e['xl'] is not None),
            first_seen_dlvl_le4=share(first_enc[c], lambda e: e['d'] is not None and e['d'] <= 4, den=lambda e: e['d'] is not None),
            xl_at_encounter=med([e['xl'] for a, e in ENC[c]]), dlvl_at_encounter=med([e['d'] for a, e in ENC[c]]),
            first_form_animal=share(ENC[c], lambda e: e['first_form'] == 'animal', den=lambda e: e['first_form'] is not None),
            howls_per_10000_turns=bootk([(g['name'], g['howls'], g['total']) for g in G[c] if g['total'] > 0], 10000))
    R['encounters'] = T1
    header('1. Encounters in the early game (Dlvl 1 to 10, XL 1 to 9)', 'Encounter = werecreature-naming messages with gaps of at most 30 turns. Games with 1,000+ recorded early turns for the share row.')
    row('games', ['%d (%d accounts)' % (R['cohort'][c]['games'], R['cohort'][c]['accounts']) for c in COH])
    row('recorded early turns', [str(R['cohort'][c]['early_turns']) for c in COH])
    row('early encounters', [str(R['cohort'][c]['early_encounters']) for c in COH])
    row('games (1,000+ early turns) with an early encounter', [fmt(T1[c]['games_with_early_encounter']) for c in COH], verdict(T1['strong']['games_with_early_encounter'], T1['ordinary']['games_with_early_encounter']))
    pr = [T1[c]['per_10000_early_turns'] for c in COH]
    row('early encounters per 10,000 recorded early turns [point, lo, hi]', [str(x) for x in pr], 'NOT DIFFERENT' if pr[0][1] <= pr[1][2] and pr[1][1] <= pr[0][2] else ('strong higher' if pr[0][1] > pr[1][2] else 'strong lower'))
    for sp in ('werejackal', 'wererat', 'werewolf'):
        row('species: ' + sp, [fmt(T1[c]['species'][sp]) for c in COH], verdict(T1['strong']['species'][sp], T1['ordinary']['species'][sp]))
    row('first seen: median Dlvl (first encounter in the recording, any depth)', [fm(T1[c]['first_seen_dlvl']) for c in COH])
    row('first seen: median XL', [fm(T1[c]['first_seen_xl']) for c in COH])
    row('first seen at XL 4 or lower', [fmt(T1[c]['first_seen_xl_le4']) for c in COH], verdict(T1['strong']['first_seen_xl_le4'], T1['ordinary']['first_seen_xl_le4']))
    row('first seen at Dlvl 4 or higher up (Dlvl 1 to 4)', [fmt(T1[c]['first_seen_dlvl_le4']) for c in COH], verdict(T1['strong']['first_seen_dlvl_le4'], T1['ordinary']['first_seen_dlvl_le4']))
    row('first line shows the animal form', [fmt(T1[c]['first_form_animal']) for c in COH], verdict(T1['strong']['first_form_animal'], T1['ordinary']['first_form_animal']))

    # --------------------------------------------------------------- 2 outcome
    T2 = {}
    for c in COH:
        E = ENC[c]
        T2[c] = dict(
            n=len(E),
            hero_kill=share(E, lambda e: e['kill'] == 'hero'),
            hero_kill_melee=share(E, lambda e: e['kill'] == 'hero' and e['kill_by'] == 'melee'),
            hero_kill_ranged=share(E, lambda e: e['kill'] == 'hero' and e['kill_by'] == 'ranged'),
            pet_or_other_kill=share(E, lambda e: e['kill'] == 'other'),
            no_kill_seen=share(E, lambda e: e['kill'] is None),
            left_level=share(E, lambda e: e['level_changes'] > 0),
            hero_died_within_30=share(E, lambda e: e['died']),
            hp_start=med([e['hp0'] for a, e in E]), hp_end=med([e['hp1'] for a, e in E]), hp_min=med([e['hpmin'] for a, e in E]),
            min_below_half=share(E, lambda e: e['hpmin'] is not None and e['hpmin'] < .5, den=lambda e: e['hpmin'] is not None),
            min_below_third=share(E, lambda e: e['hpmin'] is not None and e['hpmin'] < 1 / 3, den=lambda e: e['hpmin'] is not None),
            start_below_half=share(E, lambda e: e['hp0'] is not None and e['hp0'] < .5, den=lambda e: e['hp0'] is not None),
            pet_strikes=share(E, lambda e: e['pet_strikes'] > 0),
            hero_blows_per_encounter=mean_ratio(E, lambda e: e['hero_hits'] + e['hero_miss'], lambda e: 1),
            hits_per_hero_kill=mean_ratio([(a, e) for a, e in E if e['kill'] == 'hero' and e['kill_by'] == 'melee'], lambda e: e['hero_hits'] + 1, lambda e: 1),
            death_xlog=share([(g['name'], g) for g in G[c]], lambda g: bool(re.search(r'were(?:jackal|rat|wolf)', g['death'] or ''))),
            death_summoned=share([(g['name'], g) for g in G[c]], lambda g: bool(re.search(r'killed by an? (?:jackal|sewer rat|giant rat|rabid rat|wolf|warg|winter wolf|coyote|fox)\b', g['death'] or ''))))
    R['outcome'] = T2
    header('2. How early encounters end and what they cost')
    for key, lab in (('hero_kill', 'hero killed it'), ('hero_kill_melee', '  by melee'), ('hero_kill_ranged', '  by missile, wand or spell'), ('pet_or_other_kill', 'killed by a pet or another monster'),
                     ('no_kill_seen', 'no kill seen'), ('left_level', 'level changed within the encounter'), ('hero_died_within_30', 'hero died within 30 turns of the last line, killed by a werecreature or its pack'),
                     ('pet_strikes', 'a pet or ally attacks it'), ('min_below_half', 'HP fell below 1/2'), ('min_below_third', 'HP fell below 1/3'), ('start_below_half', 'HP below 1/2 at the first line')):
        row(lab, [fmt(T2[c][key]) for c in COH], verdict(T2['strong'][key], T2['ordinary'][key]))
    row('HP fraction at the first line (median)', [fm(T2[c]['hp_start']) for c in COH])
    row('HP fraction at the last line (median)', [fm(T2[c]['hp_end']) for c in COH])
    row('lowest HP fraction in the encounter (median)', [fm(T2[c]['hp_min']) for c in COH])
    row('hero melee hits per melee kill (mean)', ['%s [%s, %s]; %s kills' % (T2[c]['hits_per_hero_kill']['val'], T2[c]['hits_per_hero_kill']['lo'], T2[c]['hits_per_hero_kill']['hi'], T2[c]['hits_per_hero_kill']['den']) for c in COH])
    row('games ending killed by a werecreature (all depths)', [fmt(T2[c]['death_xlog']) for c in COH], verdict(T2['strong']['death_xlog'], T2['ordinary']['death_xlog']))
    row('games ending killed by a jackal, rat, wolf, warg, coyote or fox of any origin (all depths)', [fmt(T2[c]['death_summoned']) for c in COH], verdict(T2['strong']['death_summoned'], T2['ordinary']['death_summoned']))

    # --------------------------------------------------------------- 3 form
    T3 = {}
    for c in COH:
        E = ENC[c]
        hk = [(a, e) for a, e in E if e['kill'] == 'hero' and e['kill_form']]
        T3[c] = dict(kill_in_human=share(hk, lambda e: e['kill_form'] == 'human'), kill_in_animal=share(hk, lambda e: e['kill_form'] == 'animal'),
                     kills_form_known=len(hk), kills_form_unknown=sum(1 for a, e in E if e['kill'] == 'hero' and not e['kill_form']),
                     seen_in_both_forms=share(E, lambda e: e['first_form'] is not None and any(d['form'] != e['first_form'] for d in e['decs'])),
                     animal_decisions=share(DEC[c], lambda d: d['form'] == 'animal'))
    R['form'] = T3
    header('3. Form when the hero kills it', 'The form is read from the nearest engaged letter before the kill (an @ is the human form), else from the last bite or weapon line.')
    row('kills with the form known', [str(T3[c]['kills_form_known']) for c in COH])
    row('killed in the @ form', [fmt(T3[c]['kill_in_human']) for c in COH], verdict(T3['strong']['kill_in_human'], T3['ordinary']['kill_in_human']))
    row('killed in the animal form', [fmt(T3[c]['kill_in_animal']) for c in COH], verdict(T3['strong']['kill_in_animal'], T3['ordinary']['kill_in_animal']))
    row('decision screens with the animal form next to the hero', [fmt(T3[c]['animal_decisions']) for c in COH], verdict(T3['strong']['animal_decisions'], T3['ordinary']['animal_decisions']))

    # --------------------------------------------------------------- 4 decisions
    ACTS = [('melee', ('melee',)), ('step away (all engaged letters 2+ squares off)', ('step_away',)), ('move, still next to it', ('sidestep',)), ('stairs or fall', ('stairs_up', 'stairs_down', 'fell')),
            ('Elbereth', ('elbereth',)), ('pray', ('pray',)), ('zap a wand or cast a spell', ('zap_cast',)), ('quaff, read or apply', ('quaff_read_apply',)), ('throw or fire', ('ranged',)), ('stethoscope (free action)', ('stethoscope',)), ('close a door', ('close_door',)), ('other (wait, search, unread)', ('other',))]
    T4 = {}
    for c in COH:
        T4[c] = {}
        for fname, fp in (('all', lambda d: True), ('human', lambda d: d['form'] == 'human'), ('animal', lambda d: d['form'] == 'animal'),
                          ('hp_low', lambda d: d['hp'] is not None and d['mhp'] and d['hp'] * 3 <= d['mhp']),
                          ('hp_mid_high', lambda d: d['hp'] is not None and d['mhp'] and d['hp'] * 3 > d['mhp'])):
            sub = [(a, d) for a, d in DEC[c] if fp(d)]
            T4[c][fname] = dict(n=len(sub), **{lab: share(sub, lambda d, ks=ks: d['act'] in ks) for lab, ks in ACTS})
    R['decisions'] = T4
    for fname, title in (('all', 'all decision screens'), ('human', 'the @ form next to the hero'), ('animal', 'only the animal form (no @) next to the hero'),
                         ('hp_low', 'HP at or below 1/3'), ('hp_mid_high', 'HP above 1/3')):
        header('4%s. Decision screens: %s' % ('abcde'[['all', 'human', 'animal', 'hp_low', 'hp_mid_high'].index(fname)], title),
               'Screens where the game waits for a key with an engaged letter next to the hero; the action is what the next screen shows.')
        row('screens', [str(T4[c][fname]['n']) for c in COH])
        for lab, ks in ACTS:
            row(lab, [fmt(T4[c][fname][lab]) for c in COH], verdict(T4['strong'][fname][lab], T4['ordinary'][fname][lab]))

    # --------------------------------------------------------------- 5 disengage, Elbereth, doors
    T5 = {}
    for c in COH:
        EA = [(a, e) for a, e in ENC[c] if e['decs']]
        el = [(t, f) for a, e in ENC[c] for t, f in e['elbereth']]
        T5[c] = dict(adjacent_encounters=len(EA),
                     any_step_away=share(EA, lambda e: any(d['act'] == 'step_away' for d in e['decs'])),
                     any_stairs=share(EA, lambda e: any(d['act'] in ('stairs_up', 'stairs_down', 'fell') for d in e['decs'])),
                     any_item=share(EA, lambda e: any(d['act'] == 'quaff_read_apply' for d in e['decs'])),
                     any_zapcast=share(EA, lambda e: any(d['act'] == 'zap_cast' for d in e['decs'])),
                     any_pray=share(EA, lambda e: any(d['act'] == 'pray' for d in e['decs'])),
                     any_elbereth_prompt=share(ENC[c], lambda e: len(e['elbereth']) > 0),
                     elbereth_while_human=sum(1 for t, f in el if f == 'human'), elbereth_while_animal=sum(1 for t, f in el if f == 'animal'), elbereth_form_unknown=sum(1 for t, f in el if f is None),
                     step_to_corridor=share([(a, d) for a, d in DEC[c] if d['act'] == 'step_away'], lambda d: d['step_to'] == 'corridor'),
                     step_to_door=share([(a, d) for a, d in DEC[c] if d['act'] == 'step_away'], lambda d: d['step_to'] == 'door'),
                     door_close=share(ENC[c], lambda e: e['door_closes'] > 0),
                     first_act_melee=share(EA, lambda e: e['decs'][0]['act'] == 'melee'),
                     first_act_step_away=share(EA, lambda e: e['decs'][0]['act'] == 'step_away'),
                     first_hp_median=med([e['decs'][0]['hp'] / e['decs'][0]['mhp'] for a, e in EA if e['decs'][0]['hp'] is not None and e['decs'][0]['mhp']]),
                     turns_adjacent_per_encounter=mean_ratio(EA, lambda e: len(e['decs']), lambda e: 1),
                     stethoscope=share(ENC[c], lambda e: e['status_lines'] > 0),
                     flee_lines=share(ENC[c], lambda e: e['flee'] > 0))
    R['disengage'] = T5
    header('5. Fight or flee, per encounter with the werecreature next to the hero')
    row('encounters with a decision screen next to the hero', [str(T5[c]['adjacent_encounters']) for c in COH])
    for key, lab in (('first_act_melee', 'first screen next to it: attacks'), ('first_act_step_away', 'first screen next to it: steps away'), ('any_step_away', 'steps away at least once'),
                     ('any_stairs', 'takes stairs (or falls) at least once'), ('any_item', 'quaffs, reads or applies something at least once'), ('any_zapcast', 'zaps a wand or casts a spell at least once'), ('any_pray', 'prays at least once'),
                     ('any_elbereth_prompt', 'engraves Elbereth (whole encounter)'), ('stethoscope', 'checks it with a stethoscope or probing ("Status of" line)'), ('door_close', 'closes a door ("The door closes.")'), ('flee_lines', '"turns to flee" line')):
        row(lab, [fmt(T5[c][key]) for c in COH], verdict(T5['strong'][key], T5['ordinary'][key]))
    row('Elbereth engravings: while the @ form was next to the hero / animal form / form unknown', ['%d / %d / %d' % (T5[c]['elbereth_while_human'], T5[c]['elbereth_while_animal'], T5[c]['elbereth_form_unknown']) for c in COH])
    row('steps away that land on a corridor square (of steps away)', [fmt(T5[c]['step_to_corridor']) for c in COH], verdict(T5['strong']['step_to_corridor'], T5['ordinary']['step_to_corridor']))
    row('steps away that land on a doorway (of steps away)', [fmt(T5[c]['step_to_door']) for c in COH], verdict(T5['strong']['step_to_door'], T5['ordinary']['step_to_door']))
    row('HP fraction at the first screen next to it (median)', [fm(T5[c]['first_hp_median']) for c in COH])
    row('decision screens next to it per encounter (mean)', ['%s [%s, %s]' % (T5[c]['turns_adjacent_per_encounter']['val'], T5[c]['turns_adjacent_per_encounter']['lo'], T5[c]['turns_adjacent_per_encounter']['hi']) for c in COH])

    # --------------------------------------------------------------- 6 summons
    T6 = {}
    for c in COH:
        E = ENC[c]
        S = [(a, e) for a, e in E if e['summon']]
        T6[c] = dict(encounters_with_summon=share(E, lambda e: e['summons'] + e['hemmed'] > 0),
                     summon_lines=sum(e['summons'] for a, e in E), hemmed_lines=sum(e['hemmed'] for a, e in E), attack_lines=sum(e['atks'] for a, e in E),
                     summons_per_100_attack_lines=mean_ratio(E, lambda e: 100 * (e['summons'] + e['hemmed']), lambda e: e['atks']),
                     after_n=len(S),
                     after_melee=share(S, lambda e: e['summon']['first_act'] == 'melee', den=lambda e: e['summon']['first_act'] is not None),
                     after_step_away=share(S, lambda e: e['summon']['first_act'] in ('step_away', 'stairs_up', 'stairs_down'), den=lambda e: e['summon']['first_act'] is not None),
                     after_left_level=share(S, lambda e: e['summon']['left_level']),
                     after_pack_kills=mean_ratio(S, lambda e: e['summon']['pack_kills'], lambda e: 1),
                     after_hero_killed_were=share(S, lambda e: e['summon']['hero_kill_were_after']),
                     after_hp_at=med([e['summon']['hp_at'] for a, e in S]), after_hp_min=med([e['summon']['hp_min'] for a, e in S]),
                     after_died_60=share(S, lambda e: e['summon']['died']),
                     no_summon_died=share([(a, e) for a, e in E if e['summons'] + e['hemmed'] == 0], lambda e: e['died']),
                     min_below_third_summon=share([(a, e) for a, e in S if e['hpmin'] is not None], lambda e: e['hpmin'] < 1 / 3),
                     min_below_third_nosummon=share([(a, e) for a, e in E if not e['summon'] and e['hpmin'] is not None], lambda e: e['hpmin'] < 1 / 3))
    R['summons'] = T6
    header('6. Summoned help', 'C: each attack turn next to the hero, 1 in 10 (see c_facts). Lines counted: "summons help!" and "You feel hemmed in."')
    row('encounters with a summoning line', [fmt(T6[c]['encounters_with_summon']) for c in COH], verdict(T6['strong']['encounters_with_summon'], T6['ordinary']['encounters_with_summon']))
    row('summoning lines per 100 werecreature attack lines', ['%s [%s, %s]; %d lines of %d' % (T6[c]['summons_per_100_attack_lines']['val'], T6[c]['summons_per_100_attack_lines']['lo'], T6[c]['summons_per_100_attack_lines']['hi'], T6[c]['summons_per_100_attack_lines']['num'] // 100, T6[c]['attack_lines']) for c in COH])
    row('after the first summons (5 turns): attacks', [fmt(T6[c]['after_melee']) for c in COH], verdict(T6['strong']['after_melee'], T6['ordinary']['after_melee']))
    row('after the first summons: steps away or takes stairs', [fmt(T6[c]['after_step_away']) for c in COH], verdict(T6['strong']['after_step_away'], T6['ordinary']['after_step_away']))
    row('after the first summons: level changes within 30 turns', [fmt(T6[c]['after_left_level']) for c in COH], verdict(T6['strong']['after_left_level'], T6['ordinary']['after_left_level']))
    row('after the first summons: pack kills by the hero within 40 turns (mean per summons)', ['%s [%s, %s]; n %d' % (T6[c]['after_pack_kills']['val'], T6[c]['after_pack_kills']['lo'], T6[c]['after_pack_kills']['hi'], T6[c]['after_n']) for c in COH])
    row('after the first summons: hero kills the werecreature later', [fmt(T6[c]['after_hero_killed_were']) for c in COH], verdict(T6['strong']['after_hero_killed_were'], T6['ordinary']['after_hero_killed_were']))
    row('HP fraction at the next line after the first summons (median)', [fm(T6[c]['after_hp_at']) for c in COH])
    row('lowest HP fraction in 40 turns after the first summons (median)', [fm(T6[c]['after_hp_min']) for c in COH])
    row('hero died within 60 turns of the first summons', [fmt(T6[c]['after_died_60']) for c in COH], verdict(T6['strong']['after_died_60'], T6['ordinary']['after_died_60']))
    row('HP fell below 1/3: encounters with a summons', [fmt(T6[c]['min_below_third_summon']) for c in COH], verdict(T6['strong']['min_below_third_summon'], T6['ordinary']['min_below_third_summon']))
    row('HP fell below 1/3: encounters without one', [fmt(T6[c]['min_below_third_nosummon']) for c in COH], verdict(T6['strong']['min_below_third_nosummon'], T6['ordinary']['min_below_third_nosummon']))

    # --------------------------------------------------------------- 7 lycanthropy
    T7 = {}
    for c in COH:
        E = ENC[c]
        infections = [(g['name'], dict(f, game=g)) for g in G[c] for f in g['fever']]
        cured = []
        for a, f in infections:
            g = f['game']
            nxt = [p for p in g['purified'] if p['t'] > f['t']]
            tail = (g['last_t'] or 0) - f['t']
            cured.append((a, dict(f, cure=nxt[0] if nxt else None, tail=tail, selfwere=sum(1 for t in g['selfwere'] if t > f['t'] and (not nxt or t < nxt[0]['t'])))))
        T7[c] = dict(
            bites_per_encounter=mean_ratio(E, lambda e: e['bites'], lambda e: 1),
            encounters_with_bite=share(E, lambda e: e['bites'] > 0),
            encounters_with_fever=share(E, lambda e: e['feverish'] > 0),
            fever_per_clean_bite=bootk([(g['name'], len(g['fever']), g['bites_clean']) for g in G[c]], 100),
            bites_clean=sum(g['bites_clean'] for g in G[c]), fevers=sum(len(g['fever']) for g in G[c]),
            games_with_fever=share([(g['name'], g) for g in G[c]], lambda g: len(g['fever']) > 0),
            fever_by_species=collections.Counter(f['sp'] for a, f in infections),
            fever_dlvl=med([f['d'] for a, f in infections]), fever_xl=med([f['xl'] for a, f in infections]),
            cures=collections.Counter(p['how'] for g in G[c] for p in g['purified']),
            infections=len(cured),
            cured_ever=share(cured, lambda f: f['cure'] is not None),
            cured_within_1000_of_long=share(cured, lambda f: f['cure'] is not None and f['cure']['t'] - f['t'] <= 1000, den=lambda f: f['cure'] is not None or f['tail'] >= 1000),
            time_to_cure=med([f['cure']['t'] - f['t'] for a, f in cured if f['cure']]),
            cure_how=collections.Counter(f['cure']['how'] for a, f in cured if f['cure']),
            turned_beast=share(cured, lambda f: f['selfwere'] > 0),
            infections_by_stage=dict(early=sum(1 for a, f in infections if EARLY(f))))
    R['lycanthropy'] = T7
    header('7. Lycanthropy ("You feel feverish.")', 'Rate per clean bite = fever lines per "The X bites!" line while the hero was not already infected in the recording (all depths; C: 1 in 4 before magic cancellation).')
    row('bites per early encounter (mean)', ['%s [%s, %s]' % (T7[c]['bites_per_encounter']['val'], T7[c]['bites_per_encounter']['lo'], T7[c]['bites_per_encounter']['hi']) for c in COH])
    row('early encounters with at least one bite', [fmt(T7[c]['encounters_with_bite']) for c in COH], verdict(T7['strong']['encounters_with_bite'], T7['ordinary']['encounters_with_bite']))
    row('early encounters ending in "You feel feverish."', [fmt(T7[c]['encounters_with_fever']) for c in COH], verdict(T7['strong']['encounters_with_fever'], T7['ordinary']['encounters_with_fever']))
    row('fever lines per 100 clean bites [point, lo, hi]; bites', ['%s; %d bites, %d fevers' % (T7[c]['fever_per_clean_bite'], T7[c]['bites_clean'], T7[c]['fevers']) for c in COH])
    row('games with any fever line (all depths)', [fmt(T7[c]['games_with_fever']) for c in COH], verdict(T7['strong']['games_with_fever'], T7['ordinary']['games_with_fever']))
    row('infections by species', [str(dict(T7[c]['fever_by_species'])) for c in COH])
    row('infections: median Dlvl / XL', ['%s / %s' % (T7[c]['fever_dlvl']['median'] if T7[c]['fever_dlvl'] else None, T7[c]['fever_xl']['median'] if T7[c]['fever_xl'] else None) for c in COH])
    row('infections with a cure line later in the recording', [fmt(T7[c]['cured_ever']) for c in COH], verdict(T7['strong']['cured_ever'], T7['ordinary']['cured_ever']))
    row('cured within 1,000 turns (infections cured, or with 1,000+ recorded turns after)', [fmt(T7[c]['cured_within_1000_of_long']) for c in COH], verdict(T7['strong']['cured_within_1000_of_long'], T7['ordinary']['cured_within_1000_of_long']))
    row('turns from fever to cure (median)', [fm(T7[c]['time_to_cure']) for c in COH])
    row('cure method (cured infections)', [str(dict(T7[c]['cure_how'])) for c in COH])
    row('"You turn into a were..." before the cure', [fmt(T7[c]['turned_beast']) for c in COH], verdict(T7['strong']['turned_beast'], T7['ordinary']['turned_beast']))

    # --------------------------------------------------------------- 8 position
    T8 = {}
    for c in COH:
        base = [sum(g['base'][i] for g in G[c]) for i in range(4)]
        accts = collections.defaultdict(lambda: [0, 0, 0, 0])
        for g in G[c]:
            for i in range(4): accts[g['name']][i] += g['base'][i]
        bu = [(a, v[1], v[0]) for a, v in accts.items()]
        T8[c] = dict(
            decisions_confined=share(DEC[c], lambda d: d['open'] <= 2),
            decisions_mid=share(DEC[c], lambda d: 3 <= d['open'] <= 5),
            decisions_open=share(DEC[c], lambda d: d['open'] >= 6),
            baseline_confined=dict(zip(('pct', 'lo', 'hi'), boot(bu))) | dict(n=base[1], N=base[0]),
            baseline_open=dict(zip(('pct', 'lo', 'hi'), boot([(a, v[3], v[0]) for a, v in accts.items()]))) | dict(n=base[3], N=base[0]),
            first_confined=share([(a, e) for a, e in ENC[c] if e['decs']], lambda e: e['decs'][0]['open'] <= 2),
            first_open=share([(a, e) for a, e in ENC[c] if e['decs']], lambda e: e['decs'][0]['open'] >= 6),
            kill_in_confined=share([(a, e) for a, e in ENC[c] if e['kill'] == 'hero' and e['decs']], lambda e: min(d['open'] for d in e['decs']) <= 2))
    R['position'] = T8
    header('8. Where the hero stands', 'Open squares = how many of the 8 neighbours are floor, corridor, doorway, stairs or occupied. Confined = 2 or fewer. Baseline = every screen in the early game with any non-pet letter next to the hero (all fights).')
    row('decision screens, confined (0 to 2 open)', [fmt(T8[c]['decisions_confined']) for c in COH], verdict(T8['strong']['decisions_confined'], T8['ordinary']['decisions_confined']))
    row('decision screens, 3 to 5 open', [fmt(T8[c]['decisions_mid']) for c in COH], verdict(T8['strong']['decisions_mid'], T8['ordinary']['decisions_mid']))
    row('decision screens, 6 to 8 open', [fmt(T8[c]['decisions_open']) for c in COH], verdict(T8['strong']['decisions_open'], T8['ordinary']['decisions_open']))
    row('baseline: all fights, confined', [fmt(T8[c]['baseline_confined']) for c in COH], verdict(T8['strong']['baseline_confined'], T8['ordinary']['baseline_confined']))
    row('baseline: all fights, 6 to 8 open', [fmt(T8[c]['baseline_open']) for c in COH], verdict(T8['strong']['baseline_open'], T8['ordinary']['baseline_open']))
    row('first screen next to it is confined', [fmt(T8[c]['first_confined']) for c in COH], verdict(T8['strong']['first_confined'], T8['ordinary']['first_confined']))
    row('first screen next to it is in the open (6 to 8)', [fmt(T8[c]['first_open']) for c in COH], verdict(T8['strong']['first_open'], T8['ordinary']['first_open']))
    row('hero kills it after standing confined at some screen', [fmt(T8[c]['kill_in_confined']) for c in COH], verdict(T8['strong']['kill_in_confined'], T8['ordinary']['kill_in_confined']))

    # --------------------------------------------------------------- 9 silver and ranged
    RANGEDK = ('throw', 'fire', 'zap', 'cast')
    T9 = {}
    for c in COH:
        E = ENC[c]
        T9[c] = dict(any_ranged=share(E, lambda e: any(k in RANGEDK for k in e['actions'])),
                     ranged_before_adjacent=share(E, lambda e: e['ranged_before']),
                     throw_or_fire=share(E, lambda e: any(k in ('throw', 'fire') for k in e['actions'])),
                     zap=share(E, lambda e: 'zap' in e['actions']), cast=share(E, lambda e: 'cast' in e['actions']),
                     silver_sears=share([(a, e) for a, e in E if e['hero_hits'] + e['hero_miss'] > 0 or e['kill_by'] == 'melee'], lambda e: e['sears'] > 0),
                     quaff=share(E, lambda e: 'quaff' in e['actions']), read=share(E, lambda e: 'read' in e['actions']),
                     apply=share(E, lambda e: 'apply' in e['actions']), wield=share(E, lambda e: 'wield' in e['actions'] or 'xswap' in e['actions']),
                     pray=share(E, lambda e: 'pray' in e['actions']))
    R['silver_ranged'] = T9
    header('9. Missiles, wands, spells, silver and items')
    for key, lab in (('any_ranged', 'any throw, fire, zap or spell prompt in the encounter'), ('ranged_before_adjacent', 'a missile, wand or spell before it is next to the hero'), ('throw_or_fire', 'throw or fire'),
                     ('zap', 'zap a wand'), ('cast', 'cast a spell'), ('silver_sears', 'a silver weapon sears it (of encounters with a melee attack)'), ('quaff', 'quaff'), ('read', 'read'), ('apply', 'apply'),
                     ('wield', 'wield or swap weapons'), ('pray', 'pray')):
        row(lab, [fmt(T9[c][key]) for c in COH], verdict(T9['strong'][key], T9['ordinary'][key]))

    # --------------------------------------------------------------- 10 cost by approach
    T10 = {}
    for c in COH + ('both',):
        E = ENC['strong'] + ENC['ordinary'] if c == 'both' else ENC[c]
        EA = [(a, e) for a, e in E if e['decs']]
        T10[c] = {}
        groups = {
            'all early encounters': E,
            'first screen next to it: confined': [(a, e) for a, e in EA if e['decs'][0]['open'] <= 2],
            'first screen next to it: open (3+)': [(a, e) for a, e in EA if e['decs'][0]['open'] >= 3],
            'first screen: attacks': [(a, e) for a, e in EA if e['decs'][0]['act'] == 'melee'],
            'first screen: steps away': [(a, e) for a, e in EA if e['decs'][0]['act'] == 'step_away'],
            'missile, wand or spell before it is adjacent': [(a, e) for a, e in E if e['ranged_before']],
            'no missile before adjacent': [(a, e) for a, e in E if not e['ranged_before']],
            'a pet or ally attacks it': [(a, e) for a, e in E if e['pet_strikes'] > 0],
            'no pet or ally attack seen': [(a, e) for a, e in E if e['pet_strikes'] == 0],
            'first form: human': [(a, e) for a, e in E if e['first_form'] == 'human'],
            'first form: animal': [(a, e) for a, e in E if e['first_form'] == 'animal'],
        }
        for lab, items in groups.items():
            T10[c][lab] = dict(n=len(items),
                               bites_per_encounter=mean_ratio(items, lambda e: e['bites'], lambda e: 1),
                               fever=share(items, lambda e: e['feverish'] > 0),
                               below_third=share([(a, e) for a, e in items if e['hpmin'] is not None], lambda e: e['hpmin'] < 1 / 3),
                               hero_kill=share(items, lambda e: e['kill'] == 'hero'),
                               died=share(items, lambda e: e['died']),
                               hp_lost=med([(e['hp0'] - e['hpmin']) for a, e in items if e['hp0'] is not None and e['hpmin'] is not None]),
                               summons=share(items, lambda e: e['summons'] + e['hemmed'] > 0))
    R['cost_by_approach'] = T10
    MD.append('\n### 10. What the approaches cost (early encounters, strong and ordinary pooled; cells by cohort in the json)\n')
    MD.append('Not a causal comparison: the choice of approach depends on the situation. Bites = "The X bites!" lines (each can infect); HP lost = HP fraction at the first line minus the lowest.\n')
    MD.append('| approach | n | bites per encounter | feverish | HP below 1/3 | hero kills it | hero died | HP lost (median) | summons |\n|---|---|---|---|---|---|---|---|---|')
    for lab, v in T10['both'].items():
        b = v['bites_per_encounter']
        MD.append('| %s | %d | %s [%s, %s] | %s | %s | %s | %s | %s | %s |' % (lab, v['n'], b['val'], b['lo'], b['hi'], fmt(v['fever']), fmt(v['below_third']), fmt(v['hero_kill']), fmt(v['died']), v['hp_lost']['median'] if v['hp_lost'] else None, fmt(v['summons'])))
    # strong only rows for the key splits
    MD.append('\nStrong only:\n')
    MD.append('| approach | n | bites per encounter | feverish | HP below 1/3 | hero kills it | hero died |\n|---|---|---|---|---|---|---|')
    for lab, v in T10['strong'].items():
        b = v['bites_per_encounter']
        MD.append('| %s | %d | %s [%s, %s] | %s | %s | %s | %s |' % (lab, v['n'], b['val'], b['lo'], b['hi'], fmt(v['fever']), fmt(v['below_third']), fmt(v['hero_kill']), fmt(v['died'])))

    json.dump(dict(results=R, c_facts=D.get('c_facts'), excluded=D.get('excluded')), open(outj, 'w'), indent=1, default=str)
    open(outm + '.tables', 'w').write('\n'.join(MD) + '\n')
    print('\n'.join(MD))
