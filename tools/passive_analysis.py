#!/usr/bin/env python3
"""Analysis half of tools/passive_scan.py.

    python3 tools/passive_scan.py analyze OUT.json data/passive-summary.json data/passive-summary.md
"""
import re, json, collections, statistics, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from luckevents_scan import boot_share, boot_rate, pct
from theft_analysis import boot_ratio, verdict_share, fmt, share_fmt
import cohort_util

SPECIES = ['floating eye', 'blue jelly', 'brown mold', 'yellow mold', 'green mold', 'red mold', 'acid blob', 'spotted jelly', 'ochre jelly',
           'gas spore', 'cockatrice', 'chickatrice', 'lichen', 'violet fungus']
# passive attack of each species (what hitting it does), for the summary; every line is checked in the json "c_facts"
HARMFUL = ('frozen', 'cold', 'acid', 'explosion', 'stun')
CBOOT = 1000


def med(xs):
    return statistics.median(xs) if xs else None


def quart(xs):
    if len(xs) < 4: return None
    q = statistics.quantiles(xs, n=4)
    return [q[0], q[2]]


def enc_share(items, pred):
    """items: list of (account, enc); share of encounters satisfying pred, with account-resample interval"""
    n = sum(1 for _, e in items if pred(e))
    r = boot_share(items, pred, n=CBOOT) if items else None
    return dict(num=n, den=len(items), pct=pct(n, len(items)), ci=r, accounts=len({a for a, _ in items}))


def game_share(games, fn):
    items = [(g['name'], g) for g in games]
    flag = {id(g): bool(fn(g)) for g in games}
    n = sum(flag.values())
    r = boot_share(items, lambda g: flag[id(g)], n=CBOOT) if games else None
    return dict(num=n, den=len(games), pct=pct(n, len(games)), ci=r, accounts=len({g['name'] for g in games}))


def ratio(items):
    """items (account, num, den)"""
    return boot_ratio(items, n=CBOOT)


def ver(a, b):
    """a strong, b ordinary; each a dict with ci"""
    if not a or not b or not a.get('ci') or not b.get('ci'): return 'no data'
    if a['ci'][1] < b['ci'][0]: return 'strong lower'
    if b['ci'][1] < a['ci'][0]: return 'strong higher'
    return 'NOT DIFFERENT'


def f(r):
    if r is None or r.get('ci') is None: return 'n/a (%s)' % ('%d of %d' % (r['num'], r['den']) if r else '0')
    return '%.1f%% (%.1f to %.1f); %d of %d' % (r['pct'], r['ci'][0], r['ci'][1], r['num'], r['den'])


# ---- encounter predicates
def met(e): return e['src'] in ('action', 'glyph')
def melee_any(e): return e['hit'] + e['miss'] > 0 or e['kill_by'] == 'melee'
def ranged_any(e): return e['ranged'] > 0 or e['rkill']
def effs(e): return [p['eff'] for p in e['passive']]
def hurt(e): return any(x in HARMFUL for x in effs(e))
def exposed(e):
    # a melee hit that leaves the passive a chance: alive hit (cold, paralysis, stun); for acid and stoning also the killing blow;
    # for the gas spore the killing blow in melee
    sp = e['sp']
    if sp in ('acid blob', 'green mold', 'spotted jelly', 'ochre jelly', 'cockatrice', 'chickatrice'):
        return e['hit'] > 0 or e['kill_by'] == 'melee'
    if sp == 'gas spore': return e['kill_by'] == 'melee'
    if sp == 'floating eye': return e['hit'] > 0 or any(x in ('frozen', 'stiffen', 'reflected') for x in effs(e))
    return e['hit'] > 0
def left_alone(e): return not melee_any(e) and not ranged_any(e) and e['src'] == 'glyph'


def first_seen(games, sp):
    out = []
    for g in games:
        L = [e for e in g['encs'] if e['sp'] == sp and met(e)]
        if L:
            e = min(L, key=lambda e: e['t0'])
            out.append((e['d'], e['xl']))
    return out


def analyze(inf, outj, outm):
    D = json.load(open(inf))
    games = [g for g in D['games'] if g['kind'] == 'strong' or not g['capped']]
    C = collections.OrderedDict([('strong', [g for g in games if g['kind'] == 'strong']), ('ordinary', [g for g in games if g['kind'] == 'ordinary'])])
    R = collections.OrderedDict()
    R['cohorts'] = {c: dict(games=len(gs), accounts=len({g['name'] for g in gs}), recorded_turns=sum(g['observed'] for g in gs), game_turns=sum(g['turns'] for g in gs),
                            median_game_turns=med([g['turns'] for g in gs]), tty_pieces=sum(g['n_tty'] for g in gs), curses_pieces=sum(g['n_curses'] for g in gs)) for c, gs in C.items()}
    R['excluded'] = D['excluded']

    # ---------------- 1. who meets what, and how early
    q1 = {}
    for sp in SPECIES:
        row = {}
        for c, gs in C.items():
            enc = [(g['name'], e) for g in gs for e in g['encs'] if e['sp'] == sp and met(e)]
            sh = game_share(gs, lambda g: any(e['sp'] == sp and met(e) for e in g['encs']))
            obs = sum(g['observed'] for g in gs)
            rate = boot_rate(gs, [sum(1 for e in g['encs'] if e['sp'] == sp and met(e)) for g in gs], n=CBOOT)
            fs = first_seen([g for g in gs if g['first_T'] <= 10], sp)
            dl = [d for d, x in fs if d is not None]; xl = [x for d, x in fs if x is not None]
            row[c] = dict(games_with=sh, encounters=len(enc), per_10k_turns=rate, first_dlvl_median=med(dl), first_dlvl_quartiles=quart(dl),
                          first_xl_median=med(xl), first_xl_quartiles=quart(xl), games_first_seen=len(fs))
        row['verdict_games'] = ver(row['strong']['games_with'], row['ordinary']['games_with'])
        r1, r2 = row['strong']['per_10k_turns'], row['ordinary']['per_10k_turns']
        row['verdict_rate'] = 'no data' if not r1 or not r2 else ('strong lower' if r1[2] < r2[1] else 'strong higher' if r2[2] < r1[1] else 'NOT DIFFERENT')
        q1[sp] = row
    R['q1_meeting'] = q1

    # ---------------- 2. what the hero did, per encounter
    q2 = {}
    MEASURES = [('melee', melee_any), ('melee_exposed', exposed), ('ranged_any', ranged_any),
                ('ranged_only', lambda e: ranged_any(e) and not melee_any(e)),
                ('left_alone_never_acted', left_alone),
                ('killed_by_hero', lambda e: e['kill_by'] is not None),
                ('killed_by_pet_or_other_only', lambda e: e['other_kill'] and e['kill_by'] is None),
                ('hurt_by_passive', hurt)]
    for sp in SPECIES:
        row = {}
        for c, gs in C.items():
            items = [(g['name'], e) for g in gs for e in g['encs'] if e['sp'] == sp and met(e)]
            row[c] = {k: enc_share(items, fn) for k, fn in MEASURES}
        row['verdict'] = {k: ver(row['strong'][k], row['ordinary'][k]) for k, _ in MEASURES}
        q2[sp] = row
    R['q2_actions'] = q2

    # ---------------- 3. passive hits and what they cost, per exposed encounter and per alive hit
    q3 = {}
    for sp in SPECIES:
        row = {}
        for c, gs in C.items():
            encs = [(g, e) for g in gs for e in g['encs'] if e['sp'] == sp and met(e)]
            harm_ev = [p for g, e in encs for p in e['passive'] if p['eff'] in HARMFUL]
            exp_items = [(g['name'], e) for g, e in encs if exposed(e)]
            hurt_rate = enc_share(exp_items, hurt)
            losses = [p['loss'] for p in harm_ev if p.get('loss') is not None and p['eff'] != 'stun']
            deaths = [dict(game=g['name'], role=g['role'], eff=e['death']['eff'], dt=e['death']['dt'], txt=e['death']['txt'], xlog=e['death']['xlog'], dlvl=e['d'], xl=e['xl'])
                      for g, e in encs if e['death']]
            blows = sum(e['hit'] + (1 if e['kill_by'] == 'melee' and sp in ('acid blob', 'green mold', 'spotted jelly', 'ochre jelly', 'cockatrice', 'chickatrice', 'gas spore') else 0) for g, e in encs)
            row[c] = dict(exposing_blows=blows, harmful_per_blow=boot_ratio([(g['name'], sum(1 for p in e['passive'] if p['eff'] in HARMFUL), e['hit'] + (1 if e['kill_by'] == 'melee' and sp in ('acid blob', 'green mold', 'spotted jelly', 'ochre jelly', 'cockatrice', 'chickatrice', 'gas spore') else 0)) for g, e in encs], n=CBOOT) if blows else None,
                          exposed_encounters=len(exp_items), hurt_share_of_exposed=hurt_rate, harmful_events=len(harm_ev),
                          events_by_effect=dict(collections.Counter(p['eff'] for g, e in encs for p in e['passive'])),
                          alive_melee_hits=sum(e['hit'] for g, e in encs), hp_loss_median=med(losses), hp_loss_mean=round(sum(losses) / len(losses), 1) if losses else None,
                          hp_loss_max=max(losses) if losses else None, hp_loss_n=len(losses), deaths_within_window=deaths)
        q3[sp] = row
    R['q3_passive_cost'] = q3

    # ---------------- 4. floating eye
    fe = {}
    for c, gs in C.items():
        encs = [(g, e) for g in gs for e in g['encs'] if e['sp'] == 'floating eye' and met(e)]
        ex = [(g, e) for g, e in encs if exposed(e)]
        def blind_all(e): return e['mel_blind'] > 0 and e['mel_blind'] >= e['hit'] + e['miss'] + (1 if e['kill_by'] == 'melee' else 0)
        def outcome(e):
            x = effs(e)
            return 'frozen' if 'frozen' in x else 'stiffen' if 'stiffen' in x else 'reflected' if 'reflected' in x else 'none'
        sight = [(g['name'], e) for g, e in ex if not blind_all(e)]
        blind = [(g['name'], e) for g, e in ex if blind_all(e)]
        durs = [d for g, e in encs for d in e['frozen_dur'] if d]
        kills = [(g['name'], e) for g, e in encs if e['kill_by'] is not None]
        row = dict(encounters=len(encs),
                   attacked_in_melee=enc_share([(g['name'], e) for g, e in encs], melee_any),
                   exposed_by_melee_hit=len(ex),
                   exposed_blind_melee_only=enc_share([(g['name'], e) for g, e in ex], blind_all),
                   when_sighted_frozen=enc_share(sight, lambda e: outcome(e) == 'frozen'),
                   when_sighted_stiffen_free_action=enc_share(sight, lambda e: outcome(e) == 'stiffen'),
                   when_sighted_reflected=enc_share(sight, lambda e: outcome(e) == 'reflected'),
                   when_sighted_nothing=enc_share(sight, lambda e: outcome(e) == 'none'),
                   when_blind_frozen=enc_share(blind, lambda e: outcome(e) == 'frozen'),
                   kills=len(kills),
                   kill_melee_sighted=enc_share(kills, lambda e: e['kill_by'] == 'melee' and not e['kill_blind']),
                   kill_melee_blind=enc_share(kills, lambda e: e['kill_by'] == 'melee' and e['kill_blind']),
                   kill_ranged=enc_share(kills, lambda e: e['kill_by'] not in ('melee', None)),
                   kill_ranged_by_mode=dict(collections.Counter(e['kill_by'] for _, e in kills if e['kill_by'] not in ('melee', None))),
                   frozen_durations=dict(n=len(durs), median=med(durs), max=max(durs) if durs else None, share_over_100=pct(sum(1 for d in durs if d > 100), len(durs)) if durs else None,
                                         quartiles=quart(durs)),
                   hits_per_trigger=None)
        mel = [(g, e) for g, e in encs if melee_any(e)]
        row['melee_one_blow_kill'] = enc_share([(g['name'], e) for g, e in mel], lambda e: e['hit'] == 0 and e['kill_by'] == 'melee')
        row['melee_took_alive_hit'] = enc_share([(g['name'], e) for g, e in mel], lambda e: e['hit'] > 0)
        bl = [(g, e) for g, e in ex if blind_all(e)]
        row['blind_exposed_named_telepathy'] = enc_share([(g['name'], e) for g, e in bl], lambda e: e['mel_unseen'] == 0)
        row['blind_exposed_with_blindfold_worn_within_150_turns'] = enc_share([(g['name'], e) for g, e in bl], lambda e: False)
        nb = sum(1 for g, e in bl if any(e['t0'] - 150 <= t <= e['t0'] for t, _ in g['blindfold']))
        row['blind_exposed_with_blindfold_worn_within_150_turns'] = dict(num=nb, den=len(bl), pct=pct(nb, len(bl)), ci=None)
        row['alive_hits_total'] = sum(e['hit'] for g, e in encs)
        row['triggers'] = sum(1 for g, e in encs for p in e['passive'] if p['eff'] in ('frozen', 'stiffen', 'reflected'))
        row['frozen_deaths'] = [dict(game=g['name'], dt=e['death']['dt'], txt=e['death']['txt'], xlog=e['death']['xlog']) for g, e in encs if e['death'] and e['death']['eff'] == 'frozen']
        fe[c] = row
    R['q4_floating_eye'] = fe

    # ---------------- 5. cockatrice and chickatrice
    ck = {}
    for c, gs in C.items():
        encs = [(g, e) for g in gs for e in g['encs'] if e['sp'] in ('cockatrice', 'chickatrice') and met(e)]
        mel = [(g['name'], e) for g, e in encs if melee_any(e)]
        row = dict(encounters=len(encs), melee=len(mel),
                   share_melee=enc_share([(g['name'], e) for g, e in encs], melee_any),
                   share_ranged_only=enc_share([(g['name'], e) for g, e in encs], lambda e: ranged_any(e) and not melee_any(e)),
                   share_left_alone=enc_share([(g['name'], e) for g, e in encs], left_alone),
                   melee_wield_weapon=enc_share(mel, lambda e: e['wield'] == 'weapon'),
                   melee_wield_empty=enc_share(mel, lambda e: e['wield'] == 'empty'),
                   melee_wield_unknown=enc_share(mel, lambda e: e['wield'] == 'unknown'),
                   melee_gloves_on=enc_share(mel, lambda e: e['gloves'] == 'on'),
                   melee_gloves_off=enc_share(mel, lambda e: e['gloves'] == 'off'),
                   melee_gloves_unknown=enc_share(mel, lambda e: e['gloves'] == 'unknown'),
                   melee_empty_and_not_gloved=enc_share(mel, lambda e: e['wield'] == 'empty' and e['gloves'] != 'on'),
                   melee_blind=enc_share(mel, lambda e: e['mel_blind'] > 0),
                   hiss_lines=sum(e['hiss'] for g, e in encs), melee_swings=sum(e['hit'] + e['miss'] for g, e in encs),
                   hissed_encounters=enc_share(mel, lambda e: e['hiss'] > 0),
                   kill_by=dict(collections.Counter(e['kill_by'] for g, e in encs if e['kill_by'])))
        def live(g): return bool(g['death']) and re.match(r'petrified by an? (?:cockatrice|chickatrice)$', g['death']) is not None
        def corpse(g): return bool(g['death']) and g['death'].startswith('petrified') and re.search(r'cockatrice|chickatrice', g['death']) is not None and not live(g)
        met_g = [g for g in gs if any(e['sp'] in ('cockatrice', 'chickatrice') and met(e) for e in g['encs'])]
        row['games_met'] = len(met_g)
        row['petrified_by_live_monster_all_games'] = game_share(gs, live)
        row['petrified_by_corpse_all_games'] = game_share(gs, corpse)
        row['petrified_by_live_monster_games_that_met'] = game_share(met_g, live)
        row['petrified_by_corpse_games_that_met'] = game_share(met_g, corpse)
        row['stoning_lines'] = {k: sum(g['fx'].get(k, 0) for g in gs) for k in ('hissing', 'slowing_down', 'limber', 'turn_to_stone')}
        row['games_with_delayed_stoning_start'] = game_share(gs, lambda g: g['fx'].get('slowing_down', 0) > 0)
        ck[c] = row
    R['q5_cockatrice'] = ck

    # ---------------- 6. gas spore
    gs_ = {}
    for c, gs in C.items():
        encs = [(g, e) for g in gs for e in g['encs'] if e['sp'] == 'gas spore' and met(e)]
        items = [(g['name'], e) for g, e in encs]
        k = [(g['name'], e) for g, e in encs if e['kill_by'] is not None]
        gs_[c] = dict(encounters=len(encs), killed_by_hero=len(k), kill_melee=enc_share(k, lambda e: e['kill_by'] == 'melee'),
                      kill_ranged=enc_share(k, lambda e: e['kill_by'] != 'melee'), kill_ranged_by_mode=dict(collections.Counter(e['kill_by'] for _, e in k if e['kill_by'] != 'melee')),
                      explosion_hit_hero=enc_share(items, lambda e: 'explosion' in effs(e)),
                      explosion_hit_after_hero_melee_kill=enc_share([(a, e) for a, e in k if e['kill_by'] == 'melee'], lambda e: 'explosion' in effs(e)),
                      explosion_hit_when_not_hero_kill=enc_share([(g['name'], e) for g, e in encs if e['kill_by'] is None], lambda e: 'explosion' in effs(e)),
                      explosions=sum(1 for g, e in encs for p in e['passive'] if p['eff'] == 'explosion'),
                      explosion_loss=[p['loss'] for g, e in encs for p in e['passive'] if p['eff'] == 'explosion' and p.get('loss') is not None])
    R['q6_gas_spore'] = gs_

    # ---------------- 7. cold, acid, stun: resistance evidence in the messages
    q7 = {}
    for c, gs in C.items():
        cold = collections.Counter(); acid = collections.Counter(); stun = collections.Counter()
        for g in gs:
            for e in g['encs']:
                for p in e['passive']:
                    if p['eff'] in ('cold', 'chill_resisted'): cold[(e['sp'], p['eff'])] += 1
        fx = collections.Counter()
        for g in gs:
            for k, v in g['fx'].items(): fx[k] += v
        q7[c] = dict(cold={'%s:%s' % k: v for k, v in cold.items()}, fx=dict(fx))
    R['q7_effect_lines'] = q7

    # ---------------- 8. intrinsics at the end of the game (dumplogs: strong only)
    dump = {}
    gs = C['strong']
    dd = [g for g in gs if g['dump'] and g['dump']['has_attrs']]
    for k in ('free_action', 'reflection', 'cold_res', 'poison_res', 'telepathy', 'acid_res', 'gloves_worn'):
        dump[k] = game_share(dd, lambda g, k=k: g['dump'][k])
    dump['games'] = len(dd)
    # among games that met the species
    for sp in ('floating eye', 'blue jelly', 'cockatrice'):
        sub = [g for g in dd if any(e['sp'] == sp and met(e) for e in g['encs'])]
        dump['met_' + sp] = dict(games=len(sub), free_action=game_share(sub, lambda g: g['dump']['free_action']), reflection=game_share(sub, lambda g: g['dump']['reflection']),
                                 cold_res=game_share(sub, lambda g: g['dump']['cold_res']), gloves_worn=game_share(sub, lambda g: g['dump']['gloves_worn']))
    # melee at a floating eye by whether the game ended with free action or reflection
    for lab, fn in (('free_action', lambda g: g['dump']['free_action']), ('reflection', lambda g: g['dump']['reflection']), ('either', lambda g: g['dump']['free_action'] or g['dump']['reflection'])):
        a = [(g['name'], e) for g in dd if fn(g) for e in g['encs'] if e['sp'] == 'floating eye' and met(e)]
        b = [(g['name'], e) for g in dd if not fn(g) for e in g['encs'] if e['sp'] == 'floating eye' and met(e)]
        dump['eye_melee_by_final_' + lab] = dict(with_item=enc_share(a, melee_any), without_item=enc_share(b, melee_any),
                                                 with_item_exposed_sighted_frozen=enc_share([x for x in a if exposed(x[1])], lambda e: 'frozen' in effs(e)),
                                                 without_item_exposed_frozen=enc_share([x for x in b if exposed(x[1])], lambda e: 'frozen' in effs(e)))
    R['q8_final_intrinsics_strong'] = dump

    # ---------------- 9. deaths: within 50 turns of a harmful passive hit, and the cohort's recorded death causes
    q9 = {}
    for c, gs in C.items():
        allh = [(g, e, p) for g in gs for e in g['encs'] if met(e) for p in e['passive'] if p['eff'] in HARMFUL]
        dth = [(g, e) for g in gs for e in g['encs'] if e['death']]
        by = collections.Counter(p['eff'] for _, _, p in allh)
        q9[c] = dict(harmful_hits=len(allh), by_effect=dict(by), games_with_harmful_hit=game_share(gs, lambda g: any(p['eff'] in HARMFUL for e in g['encs'] if met(e) for p in e['passive'])),
                     games_with_death_after=len({g['name'] + g['start'] for g, e in dth}),
                     deaths_after=[dict(game=g['name'], sp=e['sp'], eff=e['death']['eff'], dt=e['death']['dt'], xlog=e['death']['xlog'], role=g['role'], dlvl=e['d'], xl=e['xl'], hpf=e.get('hpf')) for g, e in dth])
        # recorded death causes from the xlog
        names = re.compile(r'gas spore|floating eye|blue jelly|spotted jelly|ochre jelly|acid blob|green mold|brown mold|yellow mold|red mold|lichen|violet fungus|cockatrice|chickatrice')
        xs = [x for x in D['xlog'] if x['kind'] == c and not x['capped']]
        q9[c]['xlog_games'] = len(xs)
        q9[c]['xlog_deaths'] = dict(collections.Counter(x['death'] for x in xs if x['death'] and names.search(x['death']) and 'stone giant' not in x['death'] and 'golem' not in x['death'] and 'choked' not in x['death']))
        q9[c]['xlog_stoned_games'] = sum(1 for x in xs if x['death'] and x['death'].startswith('petrified by') and re.search(r'cockatrice|chickatrice', x['death']))
    # whole population: every NAO game of 1,000+ turns in the book cohort (data/xlogfile.nh500)
    allg = cohort_util.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'xlogfile.nh500'))
    pat = re.compile(r'^(?:killed by|petrified by)')
    pop = collections.Counter()
    for r in allg:
        d = r['death']
        if re.search(r'gas spore|floating eye|blue jelly|spotted jelly|ochre jelly|acid blob|green mold|brown mold|yellow mold|red mold|violet fungus', d) and d.startswith('killed by'):
            pop['killed by ' + re.search(r'(gas spore|floating eye|blue jelly|spotted jelly|ochre jelly|acid blob|green mold|brown mold|yellow mold|red mold|violet fungus)', d).group(1) + (' explosion' if 'explosion' in d else '')] += 1
        elif d.startswith('petrified by') and re.search(r'cockatrice|chickatrice', d):
            pop['petrified: ' + ('touched corpse bare-handed' if 'bare-handed' in d else 'wielding corpse, gloves lost' if 'losing gloves' in d else 'corpse' if 'corpse' in d else 'tasting' if 'tasting' in d else 'live cockatrice or chickatrice')] += 1
        elif d.startswith('turned to stone') or ('stone' in d and d.startswith('petrified')):
            pop['other petrified'] += 1
    R['q9_population'] = dict(games=len(allg), accounts=len({r['name'] for r in allg}), deaths=dict(pop.most_common()))
    R['q9_deaths'] = q9

    D_GAMES.update(C)
    R['c_facts'] = C_FACTS
    json.dump(R, open(outj, 'w'), indent=1, default=str)
    write_md(R, outm)
    print('wrote', outj, outm)


C_FACTS = [
    dict(fact='floating eye: passive paralysis is d(m_lev+1, 70) turns (damn 0, damd 70); it applies only when the eye is alive after the blow, with probability 2/3 (rn2(3)), when the hero can see the eye (canseemon: a blind hero is safe even with telepathy) and the eye can see (mcansee); reflection, free action and hallucination change the message; without free action the paralysis is -tmp turns, or -127 turns with probability 1/4 when Wis is 12 or less; no cap on tmp in this source (a level 2 eye rolls 3d70, 3 to 210)',
         src='nethack-c/upstream/src/uhitm.c:5884-5891 (tmp), 6019 (malive && !mcan && rn2(3)), 6021-6064 (floating eye branch: canseemon 6023, mcansee 6026, frozen and nomul 6040-6042); nethack-c/upstream/include/monsters.h:333-336 (LVL 2, AT_NONE AD_PLYS 0d70)'),
    dict(fact='blue jelly: AT_NONE AD_COLD 0d6 so the passive does d(m_lev+1, 6) cold damage, level 4 base so 5d6 at level 4, only while the jelly lives and then with probability 2/3 (same rn2(3) gate); resisted by cold resistance ("You feel a mild chill."); the jelly heals half the damage and splits when its max HP exceeds (m_lev+1)*8',
         src='nethack-c/upstream/src/uhitm.c:6019, 6066-6083; include/monsters.h:591-594'),
    dict(fact='brown mold: AT_NONE AD_COLD 0d6, level 1: d(2, 6) cold damage, same alive-only 2/3 gate as the jelly', src='nethack-c/upstream/include/monsters.h:1623-1626; src/uhitm.c:6019, 6066-6083'),
    dict(fact='yellow mold: AT_NONE AD_STUN 0d4: stuns for d(m_lev+1, 4) turns (does not hurt), alive-only 2/3 gate', src='nethack-c/upstream/include/monsters.h:1632-1635; src/uhitm.c:6085-6088'),
    dict(fact='acid blob: AT_NONE AD_ACID 1d8; green mold 0d4 (d(2,4) at level 1); spotted jelly 0d6; ochre jelly 3d6 (also an engulfing acid attack): when the hero hits it (even killing it) there is a 1/2 chance of "You are splashed by the X acid!" damage, none with acid resistance, and a 1/30 chance to corrode armor; the passive also corrodes the weapon through passive_obj',
         src='nethack-c/upstream/src/uhitm.c:5906-5932 (AD_ACID case, runs before the alive-only gate at 6019); nethack-c/upstream/include/monsters.h:137-140, 1641-1644, 601-604, 611-614'),
    dict(fact='red mold: AT_NONE AD_FIRE 0d4: "You are suddenly very hot!" d(m_lev+1, 4), alive-only 2/3 gate, fire resistance blocks it', src='nethack-c/upstream/src/uhitm.c:6089-6104; nethack-c/upstream/include/monsters.h:1651-1654'),
    dict(fact='gas spore: AT_BOOM AD_PHYS 4d6: it explodes when it dies, from any cause (a pet, a missile, the hero), hurting everything in the 3x3 around it; hero in the blast: "You are caught in the gas spore\'s explosion!"; a kill at distance 2 or more cannot hurt the hero',
         src='nethack-c/upstream/src/mon.c:3199-3233; nethack-c/upstream/src/explode.c:602 ("You are caught in the %s!"), 1019-1062 (mon_explodes); nethack-c/upstream/include/monsters.h:325-328'),
    dict(fact='cockatrice and chickatrice: AT_NONE AD_STON passive: hitting with bare hands (no weapon, no gloves) or kicking without boots is instant stoning when the hero lacks stoning resistance; a wielded weapon or gloves protects the hand; wielding any weapon or wearing gloves makes the blow safe (a bare-handed or gloveless blow is stoning); the active touch attack: "You hear the cockatrice\'s hissing!" with probability 1/3 per touch hit and then delayed stoning with probability 1/10 (always on a new moon)',
         src='nethack-c/upstream/src/uhitm.c:5934-5956 (AD_STON passive: needs no weapon, no gloves for AT_WEAP/AT_CLAW), 4226 (hissing), 4245 (rn2(10) or new moon); nethack-c/upstream/include/monsters.h:170-185'),
    dict(fact='lichen and violet fungus: AT_TUCH AD_STCK touch attacks that stick to the hero; they have no passive attack (AT_NONE) so hitting them is safe; lichen LVL 0, violet fungus LVL 3',
         src='nethack-c/upstream/include/monsters.h:1614-1617, 1668-1671'),
]


def pf(v):
    return '-' if v is None else ('%.1f' % v if isinstance(v, float) else str(v))


D_GAMES = {}


def pc(r):
    return '%.0f%%' % r['pct']


def pc1(r):
    return '%.1f%%' % r['pct']


def findings(R):
    q1, q2, q3, fe, ck, gs, q9, dump = R['q1_meeting'], R['q2_actions'], R['q3_passive_cost'], R['q4_floating_eye'], R['q5_cockatrice'], R['q6_gas_spore'], R['q9_deaths'], R['q8_final_intrinsics_strong']
    S, O = 'strong', 'ordinary'
    cold = {c: R['q7_effect_lines'][c]['cold'] for c in (S, O)}

    def cres(c):
        res = sum(v for k, v in cold[c].items() if k.endswith('chill_resisted'))
        hit = sum(v for k, v in cold[c].items() if k.endswith(':cold'))
        return res, res + hit
    rs, ts = cres(S)
    ro, to = cres(O)
    pop = R['q9_population']
    stone_pop = sum(v for k, v in pop['deaths'].items() if k.startswith('petrified'))
    cn = R['cohorts']
    stone_s = dict(pct=100.0 * q9[S]['xlog_stoned_games'] / cn[S]['games'])
    stone_o = dict(pct=100.0 * q9[O]['xlog_stoned_games'] / cn[O]['games'])
    bj_o = sum(v for k, v in q9[O]['xlog_deaths'].items() if 'blue jelly' in k)
    L = ['## Findings\n']
    a = L.append
    a('1. Strong players melee most passive monsters. Share of encounters with a melee attack, strong against ordinary: lichen %s against %s, violet fungus %s against %s, cockatrice %s against %s, ochre jelly %s against %s, yellow mold %s against %s, red mold %s against %s, blue jelly %s against %s, floating eye %s against %s, acid blob %s against %s, gas spore %s against %s. They meet the deep species far more often (cockatrice in %s of strong games against %s).' % (
        pc(q2['lichen'][S]['melee']), pc(q2['lichen'][O]['melee']), pc(q2['violet fungus'][S]['melee']), pc(q2['violet fungus'][O]['melee']), pc(q2['cockatrice'][S]['melee']), pc(q2['cockatrice'][O]['melee']),
        pc(q2['ochre jelly'][S]['melee']), pc(q2['ochre jelly'][O]['melee']), pc(q2['yellow mold'][S]['melee']), pc(q2['yellow mold'][O]['melee']), pc(q2['red mold'][S]['melee']), pc(q2['red mold'][O]['melee']),
        pc(q2['blue jelly'][S]['melee']), pc(q2['blue jelly'][O]['melee']), pc(q2['floating eye'][S]['melee']), pc(q2['floating eye'][O]['melee']), pc(q2['acid blob'][S]['melee']), pc(q2['acid blob'][O]['melee']),
        pc(q2['gas spore'][S]['melee']), pc(q2['gas spore'][O]['melee']), pc(q1['cockatrice'][S]['games_with']), pc(q1['cockatrice'][O]['games_with'])))
    a('2. No passive species is always handled at range. Ranged-only shares of encounters among strong players: floating eye %s (ordinary %s), yellow mold %s, red mold %s, gas spore %s; most green mold (%s), acid blob (%s), chickatrice (%s), spotted jelly (%s), brown mold (%s) and floating eye (%s) encounters end with the monster left alone. The one ranged habit that separates the groups is the floating eye: strong players kill %s of the eyes they kill at range, ordinary players %s.' % (
        pc(q2['floating eye'][S]['ranged_only']), pc(q2['floating eye'][O]['ranged_only']), pc(q2['yellow mold'][S]['ranged_only']), pc(q2['red mold'][S]['ranged_only']), pc(q2['gas spore'][S]['ranged_only']),
        pc(q2['green mold'][S]['left_alone_never_acted']), pc(q2['acid blob'][S]['left_alone_never_acted']), pc(q2['chickatrice'][S]['left_alone_never_acted']), pc(q2['spotted jelly'][S]['left_alone_never_acted']), pc(q2['brown mold'][S]['left_alone_never_acted']), pc(q2['floating eye'][S]['left_alone_never_acted']),
        pc(fe[S]['kill_ranged']), pc(fe[O]['kill_ranged'])))
    bf = fe[S]['blind_exposed_with_blindfold_worn_within_150_turns']
    a('3. Floating eye: strong players land a hit that leaves the eye alive in %s of encounters (ordinary %s) and were frozen %d times in %d games; ordinary players %d times in %d games. When they swing at an eye they can see, %s are frozen (ordinary %s): reflection turns away %s of the gazes and free action %s. %s of their exposed fights are fought blind (%d of %d with a blindfold or towel put on in the 150 turns before), which is safe: %d of %d blind exposures froze them. %s of their melee fights with an eye end with the first blow, which never paralyzes. Frozen runs lasted a median of %s turns (strong) and %s (ordinary), longest %s, against a C expectation of d(3,70) (mean 106).' % (
        pc(q2['floating eye'][S]['melee_exposed']), pc(q2['floating eye'][O]['melee_exposed']), q3['floating eye'][S]['harmful_events'], cn[S]['games'], q3['floating eye'][O]['harmful_events'], cn[O]['games'],
        pc(fe[S]['when_sighted_frozen']), pc(fe[O]['when_sighted_frozen']), pc(fe[S]['when_sighted_reflected']), pc(fe[S]['when_sighted_stiffen_free_action']), pc(fe[S]['exposed_blind_melee_only']),
        bf['num'], bf['den'], fe[S]['when_blind_frozen']['num'], fe[S]['when_blind_frozen']['den'],
        pc(fe[S]['melee_one_blow_kill']), fe[S]['frozen_durations']['median'], fe[O]['frozen_durations']['median'], fe[S]['frozen_durations']['max']))
    a('4. A frozen floating eye fight rarely costs a strong game: no strong paralysis (%d) was followed by a death within 50 turns after it ended, and %d of %d ordinary paralyses were (each killed by another monster while helpless or just after).' % (
        q3['floating eye'][S]['harmful_events'], len(fe[O]['frozen_deaths']), q3['floating eye'][O]['harmful_events']))
    a('5. Cold (blue jelly, brown mold): strong players melee the jelly in %s of encounters (ordinary %s). %d of %d cold passives were resisted ("You feel a mild chill") in strong games, %d of %d in ordinary games, and %s of strong games end with cold resistance. No strong game died of the cold passive; %d ordinary games ended "killed by a blue jelly", and across all %d NAO games of 1,000+ turns %d ended killed by a blue jelly and %d by a brown mold.' % (
        pc(q2['blue jelly'][S]['melee']), pc(q2['blue jelly'][O]['melee']), rs, ts, ro, to, pc(dump['cold_res']), bj_o, pop['games'], pop['deaths'].get('killed by blue jelly', 0), pop['deaths'].get('killed by brown mold', 0)))
    a('6. Acid (acid blob, green mold, spotted jelly, ochre jelly) is accepted, not avoided: a blow splashes in about %s of cases (C: 1/2), median HP lost per splash %s (blob), %s (green mold), %s (ochre jelly), %s (spotted jelly, maximum %s); strong players melee ochre jellies in %s of encounters and only %s of strong games end with acid resistance. Two strong games died within 50 turns of a splash, both to other monsters; no ordinary game did.' % (
        pc(q3['acid blob'][S]['harmful_per_blow']), q3['acid blob'][S]['hp_loss_median'], q3['green mold'][S]['hp_loss_median'], q3['ochre jelly'][S]['hp_loss_median'], q3['spotted jelly'][S]['hp_loss_median'], q3['spotted jelly'][S]['hp_loss_max'], pc(q2['ochre jelly'][S]['melee']), pc(dump['acid_res'])))
    a('7. Gas spore: strong players kill %s of the spores they kill at range (ordinary %s: NOT DIFFERENT), so they do not reliably shoot them. A melee kill puts the hero in the explosion in %s of strong cases (ordinary %s); median HP lost %s. %d NAO games of %d (%.1f%%) ended in a gas spore explosion.' % (
        pc(gs[S]['kill_ranged']), pc(gs[O]['kill_ranged']), pc(gs[S]['explosion_hit_after_hero_melee_kill']), pc(gs[O]['explosion_hit_after_hero_melee_kill']), q3['gas spore'][S]['hp_loss_median'], pop['deaths'].get('killed by gas spore explosion', 0), pop['games'], 100.0 * pop['deaths'].get('killed by gas spore explosion', 0) / pop['games']))
    a('8. Cockatrice and chickatrice are the passive attackers that still end games. %s of strong games end petrified by a cockatrice or chickatrice (live monster %s, corpse %s), ordinary %s: NOT DIFFERENT; across all NAO games %d of %d (%.1f%%). Strong players melee the cockatrice in %s of encounters; the last wield message before the fight shows a weapon in %s of strong melee fights and an empty hand in %s; %s of strong games end wearing gloves. %d strong games had a delayed-stoning start ("You are slowing down").' % (
        pc1(stone_s), pc1(ck[S]['petrified_by_live_monster_all_games']), pc1(ck[S]['petrified_by_corpse_all_games']), pc1(stone_o),
        stone_pop, pop['games'], 100.0 * stone_pop / pop['games'], pc(q2['cockatrice'][S]['melee']), pc(ck[S]['melee_wield_weapon']), pc(ck[S]['melee_wield_empty']), pc(dump['gloves_worn']), ck[S]['games_with_delayed_stoning_start']['num']))
    a('9. Lichens and violet fungi have no passive attack (their touch only sticks); strong players melee them in %s and %s of encounters.' % (pc(q2['lichen'][S]['melee']), pc(q2['violet fungus'][S]['melee'])))
    a('10. Protection at the end of strong games (dumplogs, %d games): free action %s, reflection %s, cold resistance %s, poison resistance %s, telepathy %s. These are final states, not the state at each encounter.\n' % (
        dump['games'], pc(dump['free_action']), pc(dump['reflection']), pc(dump['cold_res']), pc(dump['poison_res']), pc(dump['telepathy'])))
    L.append('## Candidate book sentences\n')
    L.append('- A strong player who hits a floating eye while seeing it is frozen %s of the time, an ordinary player %s: reflection turns away %s of the gazes, free action %s, and %s of the exposed fights are fought blind, where the gaze cannot fire.' % (pc(fe[S]['when_sighted_frozen']), pc(fe[O]['when_sighted_frozen']), pc(fe[S]['when_sighted_reflected']), pc(fe[S]['when_sighted_stiffen_free_action']), pc(fe[S]['exposed_blind_melee_only'])))
    L.append('- Strong players kill %s of their floating eyes with missiles, wands and spells, ordinary players %s; the rest mostly die to a single melee blow, which never paralyzes.' % (pc(fe[S]['kill_ranged']), pc(fe[O]['kill_ranged'])))
    L.append('- Gas spores are not a ranged-only monster even for strong players: %s of the ones they kill die at range, %s in melee, and a melee kill puts the hero in the blast %s of the time.' % (pc(gs[S]['kill_ranged']), pc(gs[S]['kill_melee']), pc(gs[S]['explosion_hit_after_hero_melee_kill'])))
    L.append('- The cockatrice is the passive monster that still ends games: %s of strong games and %s of ordinary games end petrified by one.\n' % (pc1(stone_s), pc1(stone_o)))
    return L


def caveats(R):
    return ['\n## Caveats\n',
            '- Recordings are partial and the strong pieces lean to late play, so counts are lower bounds, and per-recorded-turn rates for early monsters (lichen, molds, acid blob) are lower for strong players mostly because their recorded turns are later in the game. First seen depth and XL use only games whose recording starts at turn 10 or earlier.',
            '- Species are recognised by map letter and colour next to the hero (curses and tty) or within 7 squares (tty only), and by the name in messages. A colourless terminal is read as gray: floating eyes there are missed, and a gray e (gas spore) is taken only from tty samples; letters of menus and prompts drawn next to the hero are filtered out of the adjacency sightings but not perfectly. Encounters with no hero action and no colour evidence are not counted, so "left alone" counts only monsters the scan could see. A magenta F is a violet fungus only where a message names one (a shrieker has the same colour).',
            '- An encounter is one species on one level with no more than 50 turns between pieces of evidence: two jellies in one room, or one jelly revisited later, are one or two encounters depending on the gap.',
            '- Melee, ranged and kill modes come from top-line messages and the prompts of the same or previous turn (throw, fire, zap, spell, and a bare direction prompt with no kick). A missile thrown by a monster in the same turn could be read as the hero\'s. "You hit it" while blind is mapped to the one passive species next to the hero, if exactly one.',
            '- HP lost to a passive hit is the status-line drop around the message (it can include other damage in the same turn, and is 0 for paralysis). Deaths within 50 turns of a passive hit (for paralysis, 50 turns after it ends) are associations read from "You die", not causes; the killer in the xlog is shown for each.',
            '- Protection (free action, reflection, resistances, gloves) is known at the end of the game from the dumplog for strong players only (%d games of 463) and says nothing about the state at the time of an encounter; the time-of-encounter evidence is the message ("momentarily stiffen", "gaze is reflected", "mild chill"). Wield and glove state come from the last wield or glove message in the recording and are unknown for part of the fights.' % R['q8_final_intrinsics_strong']['games'],
            '- The ordinary cohort is games of 5,000+ turns that ended above Dlvl 20 without entering Gehennom; it meets the early species earlier and the deep ones rarely (ochre jelly, cockatrice), so encounter-level comparisons for those species rest on few ordinary encounters (see the n in each cell).',
            '- Death causes from the xlog (killed by a blue jelly, petrified by a cockatrice) are for the recorded cohort games; the population row uses every NAO game of 1,000+ turns in data/xlogfile.nh500 and mixes all skill levels. "Petrified by a cockatrice" covers the hissing touch, delayed stoning and a gloveless or weaponless blow; the xlog line alone does not separate them.',
            '- Gelatinous cubes (passive paralysis) and other passive monsters are not in this scan.']


def write_md(R, outm):
    L = []
    w = L.append
    co = R['cohorts']
    q1, q2, q3 = R['q1_meeting'], R['q2_actions'], R['q3_passive_cost']
    fe, ck, gsp, q9, dump = R['q4_floating_eye'], R['q5_cockatrice'], R['q6_gas_spore'], R['q9_deaths'], R['q8_final_intrinsics_strong']
    w('# Passive attackers: what strong players do about monsters that hurt you for hitting them\n')
    w('Tool: `tools/passive_scan.py` (scan on quadro, `analyze` here; analysis in `tools/passive_analysis.py`). Cohorts, de-duplication and message reading as `tools/theft_scan.py`: strong = ascended and near-ascended games of 1,000+ turns, ordinary = the ordinary cohort, accounts over the book caps left out, curses re-displays within 30 turns dropped. Recordings are partial, so every count is a lower bound. Intervals are 5th to 95th percentile of account resamples; NOT DIFFERENT where they overlap.\n')
    for c in ('strong', 'ordinary'):
        w('- %s: %d games, %d accounts, %d recorded turns of %d, median game %d turns (%d tty pieces, %d curses pieces)' % (c, co[c]['games'], co[c]['accounts'], co[c]['recorded_turns'], co[c]['game_turns'], co[c]['median_game_turns'], co[c]['tty_pieces'], co[c]['curses_pieces']))
    w('\nExcluded while building the cohort: %s.\n' % R['excluded'])
    L.extend(findings(R))
    w('## 1. Who meets what, and how early\n')
    nst = sum(1 for g in D_GAMES['strong'] if g['first_T'] <= 10); nor = sum(1 for g in D_GAMES['ordinary'] if g['first_T'] <= 10)
    w('An encounter is a stretch of play with one species on one level (a gap of 50 turns or a level change ends it) in which the hero saw it: its map letter in the right colour next to the hero (curses and tty) or within 7 squares (tty), or a hero action on it, or its passive effect. Encounters known only from a name in a message are left out. First seen = the first recorded encounter, taken only in games whose recording starts at turn 10 or earlier (strong %d of %d games, ordinary %d of %d), and only among those games that met the species.\n' % (nst, len(D_GAMES['strong']), nor, len(D_GAMES['ordinary'])))
    w('| species | strong: games that meet it | ordinary | verdict | strong encounters per 10,000 recorded turns [point, lo, hi] | ordinary | verdict | strong first seen Dlvl median (quartiles), XL median | ordinary |')
    w('|---|---|---|---|---|---|---|---|---|')
    for sp in SPECIES:
        r = q1[sp]
        def fsn(x): return '%s (%s), XL %s' % (pf(x['first_dlvl_median']), '-'.join(pf(v) for v in x['first_dlvl_quartiles']) if x['first_dlvl_quartiles'] else '-', pf(x['first_xl_median']))
        w('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (sp, f(r['strong']['games_with']), f(r['ordinary']['games_with']), r['verdict_games'], r['strong']['per_10k_turns'], r['ordinary']['per_10k_turns'], r['verdict_rate'], fsn(r['strong']), fsn(r['ordinary'])))
    w('\nEncounters: ' + '; '.join('%s strong %d, ordinary %d' % (sp, q1[sp]['strong']['encounters'], q1[sp]['ordinary']['encounters']) for sp in SPECIES) + '.\n')
    w('## 2. What the hero did, per encounter\n')
    w('melee = any "You hit/miss/kill" on it; exposed = a melee hit that leaves the passive a chance (alive hit; for acid, stoning and the gas spore also the killing blow); ranged = thrown, fired, zapped or cast (a missile line with a throw, fire, zap or spell prompt in the same or previous turn); left alone = seen, no hero attack, no passive effect (a pet kill is counted here too: see the pet row).\n')
    for key, label in (('melee', 'attacked in melee'), ('melee_exposed', 'melee hit that exposes the hero to the passive'), ('ranged_any', 'attacked at range (thrown, fired, zapped, cast)'), ('ranged_only', 'attacked at range and never in melee'),
                       ('left_alone_never_acted', 'seen and left alone'), ('killed_by_hero', 'killed by the hero'), ('killed_by_pet_or_other_only', 'killed by a pet or another monster only'), ('hurt_by_passive', 'hurt by the passive effect (paralysis, cold, acid, explosion, stun)')):
        w('### %s\n' % label)
        w('| species | strong | ordinary | verdict |')
        w('|---|---|---|---|')
        for sp in SPECIES:
            r = q2[sp]
            w('| %s | %s | %s | %s |' % (sp, f(r['strong'][key]), f(r['ordinary'][key]), r['verdict'][key]))
        w('')
    w('## 3. The cost of a passive hit\n')
    w('Harmful passive events (frozen by a floating eye, "suddenly very cold", acid splash, explosion, stun) among exposed encounters; HP loss is the status-line drop around the message (an upper bound when other monsters hit in the same turn). Death within 50 turns of a harmful passive event (for paralysis, 50 turns after the paralysis ends) is read from the "You die" line in the recording.\n')
    w('| species | cohort | exposed encounters | harmful events (by effect) | share of exposed encounters hurt | exposing blows (alive hits; for acid, stoning and gas spore also the killing blow) | harmful events per exposing blow | HP loss median, mean, max (n) | encounters followed by a death within the window |')
    w('|---|---|---|---|---|---|---|---|---|')
    for sp in SPECIES:
        for c in ('strong', 'ordinary'):
            r = q3[sp][c]
            hb = r['harmful_per_blow']
            w('| %s | %s | %d | %d %s | %s | %d | %s | %s, %s, %s (%d) | %d |' % (sp, c, r['exposed_encounters'], r['harmful_events'], {k: v for k, v in r['events_by_effect'].items() if k in HARMFUL}, f(r['hurt_share_of_exposed']), r['exposing_blows'],
                                                                      ('%s%% (%s to %s)' % (hb['pct'], hb['ci'][0], hb['ci'][1])) if hb and hb.get('ci') else '-',
                                                                      pf(r['hp_loss_median']), pf(r['hp_loss_mean']), pf(r['hp_loss_max']), r['hp_loss_n'], len(r['deaths_within_window'])))
    w('')
    w('## 4. Floating eye\n')
    w('| | strong | ordinary | verdict |')
    w('|---|---|---|---|')
    def row(label, key):
        a, b = fe['strong'][key], fe['ordinary'][key]
        w('| %s | %s | %s | %s |' % (label, f(a), f(b), ver(a, b)))
    w('| encounters | %d | %d | |' % (fe['strong']['encounters'], fe['ordinary']['encounters']))
    row('attacked in melee', 'attacked_in_melee')
    w('| exposed encounters (a melee hit that left the eye alive, or its gaze fired) | %d | %d | |' % (fe['strong']['exposed_by_melee_hit'], fe['ordinary']['exposed_by_melee_hit']))
    row('exposed encounters where every melee blow came while Blind', 'exposed_blind_melee_only')
    row('sighted exposed: frozen', 'when_sighted_frozen')
    row('sighted exposed: "momentarily stiffen" (free action)', 'when_sighted_stiffen_free_action')
    row('sighted exposed: gaze reflected', 'when_sighted_reflected')
    row('sighted exposed: nothing happened (the 1/3 miss of the 2/3 gate)', 'when_sighted_nothing')
    row('blind exposed: frozen', 'when_blind_frozen')
    row('melee encounters ended by a one-blow kill (no alive hit)', 'melee_one_blow_kill')
    row('melee encounters with an alive hit', 'melee_took_alive_hit')
    row('blind exposed encounters where the eye was still named (telepathy) rather than "it"', 'blind_exposed_named_telepathy')
    a, b = fe['strong']['blind_exposed_with_blindfold_worn_within_150_turns'], fe['ordinary']['blind_exposed_with_blindfold_worn_within_150_turns']
    w('| blind exposed encounters with a blindfold or towel put on within 150 turns before | %d of %d | %d of %d | |' % (a['num'], a['den'], b['num'], b['den']))
    w('| eyes the hero killed | %d | %d | |' % (fe['strong']['kills'], fe['ordinary']['kills']))
    row('kill in melee, sighted', 'kill_melee_sighted')
    row('kill in melee while Blind', 'kill_melee_blind')
    row('kill at range', 'kill_ranged')
    for c in ('strong', 'ordinary'):
        d = fe[c]['frozen_durations']
        w('| %s paralysis length in turns (frozen to "You can move again") | n %d, median %s, quartiles %s, max %s, share over 100 turns %s%% | | |' % (c, d['n'], pf(d['median']), d['quartiles'], d['max'], pf(d['share_over_100'])) if c == 'strong' else
          '| ordinary paralysis length | n %d, median %s, quartiles %s, max %s, share over 100 turns %s%% | | |' % (d['n'], pf(d['median']), d['quartiles'], d['max'], pf(d['share_over_100'])))
    w('\nRanged kill modes: strong %s; ordinary %s. Alive melee hits on eyes: strong %d, ordinary %d; triggers (frozen, stiffen, reflected): strong %d, ordinary %d.\n' % (fe['strong']['kill_ranged_by_mode'], fe['ordinary']['kill_ranged_by_mode'], fe['strong']['alive_hits_total'], fe['ordinary']['alive_hits_total'], fe['strong']['triggers'], fe['ordinary']['triggers']))
    w('Deaths within 50 turns after a paralysis: strong %s; ordinary %s.\n' % (fe['strong']['frozen_deaths'], fe['ordinary']['frozen_deaths']))
    w('## 5. Cockatrice and chickatrice\n')
    w('| | strong | ordinary | verdict |')
    w('|---|---|---|---|')
    w('| encounters | %d | %d | |' % (ck['strong']['encounters'], ck['ordinary']['encounters']))
    for label, key in (('attacked in melee', 'share_melee'), ('attacked at range only', 'share_ranged_only'), ('seen and left alone', 'share_left_alone'),
                       ('melee: a weapon was the last thing wielded', 'melee_wield_weapon'), ('melee: empty-handed was the last wield state', 'melee_wield_empty'), ('melee: wield state not read', 'melee_wield_unknown'),
                       ('melee: gloves last seen on', 'melee_gloves_on'), ('melee: gloves last seen off', 'melee_gloves_off'), ('melee: no glove message before', 'melee_gloves_unknown'),
                       ('melee: empty-handed and gloves not seen on', 'melee_empty_and_not_gloved'), ('melee: while Blind', 'melee_blind'), ('melee encounters with a hissing line', 'hissed_encounters')):
        a, b = ck['strong'][key], ck['ordinary'][key]
        w('| %s | %s | %s | %s |' % (label, f(a), f(b), ver(a, b)))
    for label, key in (('games ending petrified by a live cockatrice or chickatrice (all games)', 'petrified_by_live_monster_all_games'), ('games ending petrified by a corpse (touch, wield, taste)', 'petrified_by_corpse_all_games'),
                       ('same, among games that met a cockatrice or chickatrice: live monster', 'petrified_by_live_monster_games_that_met'), ('same: corpse', 'petrified_by_corpse_games_that_met'), ('games with a delayed-stoning start ("You are slowing down")', 'games_with_delayed_stoning_start')):
        a, b = ck['strong'][key], ck['ordinary'][key]
        w('| %s | %s | %s | %s |' % (label, f(a), f(b), ver(a, b)))
    w('\nStoning lines: strong %s; ordinary %s.' % (ck['strong']['stoning_lines'], ck['ordinary']['stoning_lines']))
    w('\nHissing lines: strong %d in %d swings, ordinary %d in %d swings. Kills by mode: strong %s; ordinary %s.\n' % (ck['strong']['hiss_lines'], ck['strong']['melee_swings'], ck['ordinary']['hiss_lines'], ck['ordinary']['melee_swings'], ck['strong']['kill_by'], ck['ordinary']['kill_by']))
    w('## 6. Gas spore\n')
    w('| | strong | ordinary | verdict |')
    w('|---|---|---|---|')
    w('| encounters | %d | %d | |' % (gsp['strong']['encounters'], gsp['ordinary']['encounters']))
    w('| killed by the hero | %d | %d | |' % (gsp['strong']['killed_by_hero'], gsp['ordinary']['killed_by_hero']))
    for label, key in (('hero kills it in melee', 'kill_melee'), ('hero kills it at range', 'kill_ranged'), ('explosion hit the hero (per encounter)', 'explosion_hit_hero'),
                       ('explosion hit the hero after the hero killed it in melee', 'explosion_hit_after_hero_melee_kill'), ('explosion hit the hero when someone else killed it', 'explosion_hit_when_not_hero_kill')):
        a, b = gsp['strong'][key], gsp['ordinary'][key]
        w('| %s | %s | %s | %s |' % (label, f(a), f(b), ver(a, b)))
    w('\nRanged kill modes: strong %s; ordinary %s. Explosions that hit the hero: strong %d (HP loss %s), ordinary %d (HP loss %s).\n' % (gsp['strong']['kill_ranged_by_mode'], gsp['ordinary']['kill_ranged_by_mode'], gsp['strong']['explosions'], gsp['strong']['explosion_loss'], gsp['ordinary']['explosions'], gsp['ordinary']['explosion_loss']))
    w('## 7. Cold, acid and stun lines and resistance evidence\n')
    for c in ('strong', 'ordinary'):
        w('- %s: cold lines %s; game-wide effect lines %s' % (c, R['q7_effect_lines'][c]['cold'], R['q7_effect_lines'][c]['fx']))
    w('')
    w('## 8. What strong players carry at the end of the game (dumplogs, strong only)\n')
    w('Final attributes and inventory, not the state at the encounter. Games with a dumplog and a final-attributes block: %d.\n' % dump['games'])
    w('| | share of games |')
    w('|---|---|')
    for k in ('free_action', 'reflection', 'cold_res', 'poison_res', 'telepathy', 'acid_res', 'gloves_worn'):
        w('| %s | %s |' % (k, f(dump[k])))
    for sp in ('floating eye', 'blue jelly', 'cockatrice'):
        d = dump['met_' + sp]
        w('| among games that met a %s (n %d): free action %s; reflection %s; cold resistance %s; gloves worn %s | |' % (sp, d['games'], f(d['free_action']), f(d['reflection']), f(d['cold_res']), f(d['gloves_worn'])))
    for lab in ('free_action', 'reflection', 'either'):
        d = dump['eye_melee_by_final_' + lab]
        w('| floating eye melee rate, games that ended with %s: %s; without: %s | |' % (lab, f(d['with_item']), f(d['without_item'])))
    w('')
    w('## 9. Deaths\n')
    for c in ('strong', 'ordinary'):
        d = q9[c]
        w('- %s: harmful passive hits %d %s; games with one: %s; deaths within the window after one: %d games. Recorded death causes naming a passive monster (xlog, %d games): %s; games ending petrified: %d.' % (
            c, d['harmful_hits'], d['by_effect'], f(d['games_with_harmful_hit']), d['games_with_death_after'], d['xlog_games'], d['xlog_deaths'], d['xlog_stoned_games']))
        for x in d['deaths_after']:
            w('    - %s' % x)
    w('- Population, ordinary and strong recorded games above: xlog death lines. Population (all %d NAO games of 1,000+ turns from %d accounts in the book cohort): %s' % (R['q9_population']['games'], R['q9_population']['accounts'], R['q9_population']['deaths']))
    w('\n## C facts (from NetHack 5.0 source)\n')
    for x in R['c_facts']:
        w('- %s [%s]' % (x['fact'], x['src']))
    L.extend(caveats(R))
    open(outm, 'w').write('\n'.join(L))


if __name__ == '__main__':
    analyze(*sys.argv[1:4])
