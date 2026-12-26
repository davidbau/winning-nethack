#!/usr/bin/env python3
"""Group 1 comparison: old numbers (data/*.json, 80x24 byte-regex era) against the rawN reruns.
usage: v2_group1_compare.py OUTDIR_PREFIX_DIR   (reads /tmp/v2out_{dd,tty,raw}/ and data/)
Variants: dd = tty + curses pieces, curses re-emissions dropped (the primary 'new'); tty = tty pieces only (control);
raw = tty + curses pieces, no dedupe (first v2 run, kept to show the size of the re-emission problem).
Writes data/v2/group1-metrics.json (every row with all variants) and prints a markdown table."""
import json, os, sys, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VARS = ('dd', 'tty', 'raw')


def J(p):
    return json.load(open(p)) if os.path.exists(p) else None


def old():
    d = lambda n: J(os.path.join(ROOT, 'data', n))
    prog = d('events-progression.json')
    return dict(firsts=d('firsts-summary.json'), firstscov=J(os.path.join(ROOT, 'data/v2/firsts-summary-oldraw-check.json')),
                pace=J('/tmp/pace_oldraw.json'), matched_prog=prog['matched'], matched=d('events-matched.json')['tricks'],
                report=d('events-report.json'), story=d('events-story-data.json'), summary=d('events-summary.json'),
                altar=d('altar-summary.json'), altar2=d('altar2-analysis.json')['summary'], pipes=d('pipelines-summary.json'),
                late1=d('late1-summary.json'), late2=d('late2-summary.json'), gold=d('gold-summary.json'), gaudit=d('gold-audit.json'),
                farms=d('extras-farms.json'), farms2=d('extras-farms2.json'))


def new(v):
    b = '/tmp/v2out_' + v + '/'
    j = lambda n: J(b + n)
    m = j('events-matched.json')
    return dict(firsts=J(os.path.join(ROOT, 'data/v2/firsts-summary-%s.json' % v)), firstscov=J(os.path.join(ROOT, 'data/v2/firsts-summary-%s.json' % v)),
                pace=j('pace.json'), matched_prog={}, matched=m['tricks'] if m else {}, report=j('events-report.json'),
                story=j('events-story-data.json'), summary=j('events-summary.json'), altar=j('altar/analysis.json'),
                altar2=(j('altar2/analysis.json') or {}).get('summary'), pipes=j('pipelines/summary.json'), late1=j('late1/late1-summary.json'),
                late2=j('late2/summary.json'), gold=j('gold/summary.json'), gaudit=j('gold/audit/gold-audit.json'),
                farms=j('extras/farms.json'), farms2=j('extras/farms2.json'), matched_games=m['games'] if m else None)


def P(d, *path):
    for k in path:
        try:
            d = d[k]
        except (KeyError, IndexError, TypeError):
            return None
    return d


def flatten(d, pre=''):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            out.update(flatten(v, pre + '/' + str(k)))
    elif isinstance(d, list):
        if len(d) <= 12 and all(isinstance(x, (int, float)) for x in d):
            for i, x in enumerate(d):
                out[pre + '[%d]' % i] = x
    elif isinstance(d, (int, float)) and not isinstance(d, bool):
        out[pre] = d
    return out


def rel(a, b):
    if a is None or b is None:
        return None
    if a == 0:
        return None if b == 0 else float('inf')
    return (b - a) / abs(a)


def fmt(x):
    if x is None:
        return 'n/a'
    if isinstance(x, float):
        return ('%.3g' % x) if abs(x) < 10 else ('%.0f' % x)
    return str(x)


def matched_row(D, trick):
    r = (D['matched_prog'] or {}).get(trick) or (D['matched'] or {}).get(trick)
    if not r:
        return None
    ea = r.get('events_ascended', P(r, 'events', 'ascended')); en = r.get('events_near', P(r, 'events', 'near'))
    return dict(ratio=r.get('mh_ratio'), ci=r.get('ci95'), ea=ea, en=en, fs=r.get('first_from_start'))


def build_rows():
    rows = []
    O = old(); N = {v: new(v) for v in VARS}

    def add(key, chapters, label, getter, kind='num', ratio=False):
        """getter(D) -> (value, n_asc, n_near) or None"""
        def g(D):
            try:
                return getter(D)
            except Exception:
                return None
        rows.append(dict(key=key, chapters=chapters, label=label, kind=kind, ratio=ratio, old=g(O), new={v: g(N[v]) for v in VARS}))

    # ---------------- first-time medians (firsts) -------------------------------------------------------------
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        for name, lab in (('hw_made', 'first holy water made'), ('marker', 'first marker scroll written'), ('polypile', 'first polypile (union)'), ('polyhard', 'first polypile (hard evidence)')):
            for sub, sl in (('fromstart', 'from-start pieces'), ('all', 'all pieces')):
                add('firsts|%s|%s|%s' % (kn, name, sub), '00,08,10,14', '%s, %s, %s: median turn' % (lab, kn, sl),
                    lambda D, k=kind, n=name, s=sub: (D['firsts'][k + '|' + n][s]['t'][2], D['firsts'][k + '|' + n][s]['n'], None))
        for name in ('hw_made', 'marker', 'polypile', 'polyhard'):
            add('firstscov|%s|%s' % (kn, name), '00,08,10,14', 'games with the event among games recorded for at least half their turns, %s %s (events)' % (kn, name),
                lambda D, k=kind, n=name: (D['firstscov']['_cover50'][k + '|' + n][0], D['firstscov']['_cover50'][k + '|' + n][1], None))
    # ---------------- pace -------------------------------------------------------------------------------------
    for c in ('2000', '5000', '10000', '15000'):
        for kind, kn in (('ascended', 'asc'), ('near', 'near')):
            for m_, ml in (('xl', 'XL'), ('mhp', 'max HP'), ('ac', 'AC')):
                add('pace|%s|%s|%s' % (kn, c, m_), '02', 'pace %s at turn %s: median %s (from-start pieces)' % (kn, c, ml),
                    lambda D, k=kind, c=c, m_=m_: (D['pace'][k][c][m_], D['pace'][k][c]['n'], None))
    # ---------------- first times from the event tables -------------------------------------------------------
    for tr, lab in (('shop_bought', 'first shop purchase'), ('shop_sold', 'first shop sale'), ('elbereth', 'first Elbereth'), ('prayer', 'first prayer'),
                    ('priest_protection', 'first protection purchase'), ('altar_converted', 'first altar conversion'), ('wish_prompt', 'first wish prompt'),
                    ('genocide_prompt', 'first genocide prompt'), ('write_prompt', 'first marker write prompt'), ('holy_water_made', 'first holy water (event table)')):
        for kind, kn in (('ascended', 'asc'), ('near', 'near')):
            add('first_from_start|%s|%s' % (tr, kn), '00,02,06,07,16', '%s, %s, games recorded from the start: median turn' % (lab, kn),
                lambda D, tr=tr, k=kind: (matched_row(D, tr)['fs'][k]['turn'], matched_row(D, tr)['fs'][k]['n'], None))
    # ---------------- depth-matched ratios ---------------------------------------------------------------------
    for tr, lab, ch in (('write_prompt', 'marker writing, asc/near rate ratio', '10,16'), ('marker_dry', 'marker run dry ratio', '10'), ('genocide_prompt', 'genocide ratio', '16'),
                        ('wish_prompt', 'wishing ratio', '16'), ('holy_water_made', 'holy water made ratio', '08'), ('dip_uncurse', 'uncursing dip ratio', '08'),
                        ('prayer', 'prayer ratio', '02,19'), ('elbereth', 'Elbereth ratio', '02,14'), ('life_saving_used', 'life saving used ratio', '19'),
                        ('magic_mapping', 'magic mapping ratio', '19'), ('cure_stun', 'stun cure ratio', '12'), ('cure_confusion', 'confusion cure ratio', '12'),
                        ('priest_protection', 'priest protection ratio', '07'), ('shop_bought', 'shop purchase ratio', '03,07'), ('shop_sold', 'shop sale ratio', '03,07'),
                        ('ench_armor_read', 'enchant armor read ratio', '11'), ('troll_revive', 'troll revival ratio', '14'), ('wand_wrest', 'wrest ratio', '18'),
                        ('unicorn_gift', 'unicorn gift ratio', '14'), ('altar_converted', 'altar conversion ratio', '06'), ('scroll_earth', 'scroll of earth ratio', '09'),
                        ('stoning_start', 'stoning start ratio', '19'), ('intrinsic_sleep_res', 'sleep resistance ratio', '12'), ('pet_death', 'pet death ratio', '02'),
                        ('gray_stone_pickup', 'gray stone pickup ratio', '02'), ('bag_of_tricks_bite', 'bag of tricks ratio', '14'), ('medusa_level', 'Medusa-level ratio', '17')):
        add('matched|%s' % tr, ch, lab, lambda D, tr=tr: (matched_row(D, tr)['ratio'], matched_row(D, tr)['ea'], matched_row(D, tr)['en']), ratio=True)
        add('matched_ci|%s' % tr, ch, lab + ' (interval low)', lambda D, tr=tr: (matched_row(D, tr)['ci'][0], matched_row(D, tr)['ea'], matched_row(D, tr)['en']))
        add('matched_ci_hi|%s' % tr, ch, lab + ' (interval high)', lambda D, tr=tr: (matched_row(D, tr)['ci'][1], matched_row(D, tr)['ea'], matched_row(D, tr)['en']))
    # ---------------- events report ----------------------------------------------------------------------------
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        for f in ('converted', 'failed', 'games', 'median_xl', 'median_turn', 'median_dlvl'):
            add('report|altar_conversion|%s|%s' % (kn, f), '00,06', 'altar conversion (event table) %s %s' % (kn, f), lambda D, k=kind, f=f: (D['report']['altar_conversion'][k][f], None, None))
        for f in ('games', 'visits', 'caught'):
            add('report|vault|%s|%s' % (kn, f), '05', 'strict vault visits %s %s' % (kn, f), lambda D, k=kind, f=f: (D['report']['vault'][k][f], None, None))
        for f in ('games', 'levitating or flying', 'dug down', 'no sign (water walking, other)'):
            add('report|medusa|%s|%s' % (kn, f), '17', 'Medusa crossing %s %s' % (kn, f), lambda D, k=kind, f=f: (D['report']['medusa_crossing'][k][f], None, None))
        for f in ('revived_events', 'eaten_events', 'games_revive', 'games_eat'):
            add('report|troll|%s|%s' % (kn, f), '14', 'troll %s %s' % (kn, f), lambda D, k=kind, f=f: (D['report']['troll'][k][f], None, None))
        add('story|vault_games|%s' % kn, '05', 'vault gold games %s' % kn, lambda D, k=kind: (D['story']['vault'][k]['games'], None, None))
        add('story|prayer_lt_third|%s' % kn, '02,09', 'prayer share below a third of HP %s' % kn, lambda D, k=kind: (D['story']['prayer'][k]['hp_lt_third'] / D['story']['prayer'][k]['hp_n'], D['story']['prayer'][k]['hp_n'], None))
        add('story|write_n|%s' % kn, '10', 'write prompts %s' % kn, lambda D, k=kind: (D['story']['write'][k]['n'], None, None))
        add('story|wish_n|%s' % kn, '16', 'wish prompts %s' % kn, lambda D, k=kind: (D['story']['wish'][k]['n'], None, None))
        add('story|genocide_n|%s' % kn, '16', 'genocide prompts %s' % kn, lambda D, k=kind: (D['story']['genocide'][k]['n'], None, None))
        add('story|shop_sold|%s' % kn, '03', 'shop sold lines %s' % kn, lambda D, k=kind: (D['story']['shop'][k]['sold_n'], None, None))
        add('story|shop_bought|%s' % kn, '03', 'shop bought lines %s' % kn, lambda D, k=kind: (D['story']['shop'][k]['bought_n'], None, None))
        for t in ('enchant armor', 'charging', 'genocide', 'identify', 'gold detection', 'magic mapping'):
            add('story|write_type|%s|%s' % (kn, t), '10', 'marker writes of %s, share %s' % (t, kn),
                lambda D, k=kind, t=t: (D['story']['write'][k]['by_type'].get(t, 0) / D['story']['write'][k]['n'], D['story']['write'][k]['n'], None))
    # ---------------- altars -----------------------------------------------------------------------------------
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        for f in ('games', 'games_with_offer', 'offers', 'per_game_median'):
            add('altar|overall|%s|%s' % (kn, f), '06', 'altar offering log %s %s' % (kn, f), lambda D, k=kind, f=f: (D['altar']['overall'][k][f], None, None))
        for f in ('km_median_turn', 'start_covered_games', 'observed', 'xl_median', 'dlvl_median_obs'):
            add('altar|first|%s|%s' % (kn, f), '00,06', 'first offering %s %s' % (kn, f), lambda D, k=kind, f=f: (D['altar']['first'][k][f], None, None))
        for f in ('streaks', 'len_median', 'share_ge4', 'share_ge10', 'kill_within_5'):
            add('altar|streaks|%s|%s' % (kn, f), '06', 'offering streaks %s %s' % (kn, f), lambda D, k=kind, f=f: (D['altar']['streaks'][k][f], None, None))
        for f in ('dumplog_games', 'games_with_gift', 'share', 'gifts_per_game_mean', 'first_gift_turn_median'):
            add('altar|gifts|%s|%s' % (kn, f), '00,06', 'sacrifice gifts %s %s' % (kn, f), lambda D, k=kind, f=f: (D['altar']['gifts'][k][f], None, None))
        add('altar2|B_games_offering|%s' % kn, '06', 'games with an offering %s' % kn, lambda D, k=kind: (D['altar2']['B_games_' + {'ascended': 'ascended', 'near': 'near'}[k]]['games_with_offering'], None, None))
        add('altar2|B_games_ge4|%s' % kn, '06', 'games with an altar of 4+ offerings %s' % kn, lambda D, k=kind: (D['altar2']['B_games_' + k]['games_ge4_one_altar'], None, None))
        add('altar2|B_games_ge10|%s' % kn, '06', 'games with an altar of 10+ offerings %s' % kn, lambda D, k=kind: (D['altar2']['B_games_' + k]['games_ge10'], None, None))
        add('altar2|B_altars_ge4|%s' % kn, '06', 'altars with 4+ offerings %s' % kn, lambda D, k=kind: (D['altar2']['B_altars_ge4_' + k]['altars'], None, None))
        for cl in ('Main altar', 'Minetown temple', 'Main temple', 'unresolved'):
            add('altar2|B_cls|%s|%s' % (kn, cl), '06', 'heavy altars (4+) %s: %s' % (kn, cl), lambda D, k=kind, cl=cl: (D['altar2']['B_altars_ge4_' + k]['cls'].get(cl, 0), None, None))
        for place in ('Main', 'Mines'):
            add('altar2|B_den|%s|%s' % (kn, place), '06', 'games that saw a %s altar and camped there (of seen) %s' % (place, kn),
                lambda D, k=kind, p=place: (D['altar2']['B_denominator_%s_%s' % (k, p)]['games_ge4_there'], D['altar2']['B_denominator_%s_%s' % (k, p)]['games_seen_altar_or_temple'], None))
        for f in ('attempts', 'games', 'success', 'failure', 'games_with_success', 'median_xl', 'median_turn', 'median_dlvl'):
            add('altar2|C|%s|%s' % (kn, f), '06', 'altar conversion tries %s %s' % (kn, f), lambda D, k=kind, f=f: (D['altar2']['C_attempts_' + k][f], None, None))
        add('altar2|C_obs|%s' % kn, '06', 'conversion success on clear tries %s' % kn, lambda D, k=kind: (D['altar2']['C_success_vs_expected_' + k]['observed'], D['altar2']['C_success_vs_expected_' + k]['n'], None))
        add('altar2|C_exp|%s' % kn, '06', 'conversion success expected from XL %s' % kn, lambda D, k=kind: (D['altar2']['C_success_vs_expected_' + k]['expected_by_xl'], D['altar2']['C_success_vs_expected_' + k]['n'], None))
        for f in ('games_all_pieces', 'games_cross_aligned_altar_seen', 'games_attempt', 'games_success', 'share_attempt', 'share_success'):
            add('altar2|Cden|%s|%s' % (kn, f), '06', 'conversion denominators %s %s' % (kn, f), lambda D, k=kind, f=f: (D['altar2']['C_denominators'][k][f], None, None))
    # ---------------- pipelines --------------------------------------------------------------------------------
    for pk in ('dilute_potions', 'blank_scrolls', 'holy_water_batches', 'protection_buys', 'altar_sacrifice', 'wraith_xp', 'troll_farm', 'marker_writing', 'charging_loop', 'elbereth_camp', 'unicorn_gems', 'pudding_farm'):
        for kind, kn in (('ascended', 'asc'), ('near', 'near')):
            add('pipes|%s|%s' % (pk, kn), '14', 'pipeline %s: games with an episode, %s' % (pk, kn), lambda D, pk=pk, k=kind: (D['pipes']['pipelines'][pk][k]['games_with_episode'], D['pipes']['pipelines'][pk][k]['games'], None))
        add('pipes|%s|ratio' % pk, '14', 'pipeline %s: asc/near ratio' % pk, lambda D, pk=pk: (D['pipes']['pipelines'][pk]['mh_ratio_asc_over_near'], None, None), ratio=True)
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        add('pipes|camps|%s' % kn, '14', 'camps (2,500+ turns on one level) %s' % kn, lambda D, k=kind: (D['pipes']['camps_total'][k], None, None))
        add('pipes|games1000|%s' % kn, '14', 'games with 1,000+ observed turns %s' % kn, lambda D, k=kind: (D['pipes']['games_with_1000_observed'][k], None, None))
        add('pipes|obs|%s' % kn, '14', 'observed turns %s' % kn, lambda D, k=kind: (D['pipes']['observed_turns'][k], None, None))

    # ---------------- late game (late1, late2) -----------------------------------------------------------------
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        for st, ch in (('quest_arrival', '15'), ('medusa_arrival', '17'), ('castle_arrival', '18')):
            for f in ('xl', 'ac', 'maxhp'):
                add('late1|%s|%s|%s' % (st, kn, f), ch, '%s %s median %s (n = recordings with an arrival)' % (st.replace('_', ' '), kn, f),
                    lambda D, st=st, k=kind, f=f: (D['late1'][st][k][f]['est'], D['late1'][st][k]['n'], None))
            add('late1|%s|%s|n' % (st, kn), ch, '%s %s arrivals seen' % (st.replace('_', ' '), kn), lambda D, st=st, k=kind: (D['late1'][st][k]['n'], None, None))
        for f in ('quest_observed', 'quest_entry_arrival_seen', 'medusa_level_observed>=30msgs', 'castle_level_observed', 'castle_level_observed>=300turns'):
            add('late1|coverage|%s|%s' % (kn, f), '15,17,18', 'late1 coverage %s %s' % (kn, f), lambda D, k=kind, f=f: (D['late1']['coverage'][k][f], None, None))
        add('late1|medusa_games|%s' % kn, '17', 'Medusa level: games with 30+ messages %s' % kn, lambda D, k=kind: (D['late1']['medusa_level'][k]['games'], None, None))
        add('late1|medusa_turns|%s' % kn, '17', 'Medusa level: median observed turns %s' % kn, lambda D, k=kind: (D['late1']['medusa_level'][k]['observed_turns']['med'], D['late1']['medusa_level'][k]['games'], None))
        add('late1|medusa_minhp|%s' % kn, '17', 'Medusa level: median lowest HP share %s' % kn, lambda D, k=kind: (D['late1']['medusa_level'][k]['min_hp_frac']['med'], D['late1']['medusa_level'][k]['games'], None))
        add('late1|medusa_below3|%s' % kn, '17', 'Medusa level: games below a third of HP %s' % kn, lambda D, k=kind: (D['late1']['medusa_level'][k]['below_third'], D['late1']['medusa_level'][k]['games'], None))
        for m_ in ('levitation', 'flying', 'levitation+flying', 'dig down', 'no crossing evidence seen'):
            add('late1|medusa_method|%s|%s' % (kn, m_), '17', 'Medusa crossing: %s, %s (games)' % (m_, kn), lambda D, k=kind, m_=m_: (D['late1']['medusa_method'][k].get(m_, 0), sum(D['late1']['medusa_method'][k].values()), None))
        add('late1|castle_turns|%s' % kn, '18', 'Castle level: median observed turns %s' % kn, lambda D, k=kind: (D['late1']['castle_games'][k]['observed_turns']['med'], D['late1']['castle_games'][k]['games'], None))
        for f in ('bridge_down_seen', 'tune_hints', 'instrument_played', 'bridge_destroyed', 'wish_prompt_at_castle'):
            add('late1|castle|%s|%s' % (kn, f), '18', 'Castle: games with %s, %s' % (f, kn), lambda D, k=kind, f=f: (D['late1']['castle_games'][k][f]['k'], D['late1']['castle_games'][k]['games'], None))
        add('late1|castle_soldiers|%s' % kn, '18', 'Castle soldier kills %s' % kn, lambda D, k=kind: (dict(D['late1']['castle_kills'][k])['soldier'], None, None))
        add('late1|castle_trapdoor|%s' % kn, '18', 'Castle exits by trap door or hole (of exits seen) %s' % kn,
            lambda D, k=kind: (D['late1']['castle_descent'][k]['trap door or hole'], sum(D['late1']['castle_descent'][k].values()), None))
        for lv in ('5', '6'):
            add('late1|quest_level%s_below3|%s' % (lv, kn), '15', 'Quest level %s: games below a third of HP, %s' % (lv, kn),
                lambda D, k=kind, lv=lv: (D['late1']['quest_levels'][k][lv]['games_below_third'], D['late1']['quest_levels'][k][lv]['games'], None))
        for st in ('entered_gehennom', 'invocation', 'astral'):
            for f in ('hp', 'ac', 'xl'):
                add('late2|entry|%s|%s|%s' % (st, kn, f), '19,20', 'late2 arrival %s %s median %s' % (st, kn, f),
                    lambda D, st=st, k=kind, f=f: (D['late2']['stage_entry'][st][k][f][1], D['late2']['stage_entry'][st][k]['n'], None))
    for tr in ('engrave_prompt', 'elbereth_read', 'magic_mapping', 'trapdoor', 'dig_hole', 'levelport_trap', 'conflict_on', 'wiz_revive_taunt', 'wiz_curse_glow', 'wiz_nervous', 'fire_trap',
               'protection_reward', 'boulder_lava', 'lava_freezes', 'death_touch', 'pestilence_touch', 'elemental_killed', 'portal_activated', 'moloch_donation'):
        add('late2|matched|%s' % tr, '19,20', 'late2 depth-matched ratio %s (asc/near)' % tr, lambda D, tr=tr: (D['late2']['matched_ratio'][tr][0], None, None), ratio=True)
    add('late2|rate|geh|ratio', '19', 'late2 Gehennom rate ratio of geh_hot', lambda D: (D['late2']['rates']['geh_hot']['ratio'][0], None, None), ratio=True)
    # ---------------- gold ------------------------------------------------------------------------------------
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        for f in ('purchases_confirmed', 'purchases_confirmed_or_probable', 'games_with_purchase', 'median_offer', 'median_xl', 'median_turn', 'median_dlvl', 'share_gold_before_covers_offer', 'purchases_per_game_median', 'median_turns_between_purchases'):
            add('gold|protection|%s|%s' % (kn, f), '00,07', 'priest protection purchases %s %s' % (kn, f), lambda D, k=kind, f=f: (D['gold']['protection'][k][f], None, None))
        add('gold|protection|%s|container' % kn, '07', 'gold taken out of a container just before a purchase, share %s' % kn, lambda D, k=kind: (D['gold']['protection'][k]['carried_sources_since_prev_big']['take-out of container'], None, None))
        for sub in ('all', 'from_game_start'):
            add('gaudit|protection|%s|%s|purchases' % (kn, sub), '07', 'protection traceback %s %s: purchases' % (kn, sub), lambda D, k=kind, s=sub: (D['gaudit']['protection'][k][s]['purchases'], D['gaudit']['protection'][k][s]['games'], None))
            for src in ('monster_drop', 'vault', 'ludios', 'floor_pile_1000plus', 'sale', 'credit', 'unexplained_plain', 'unexplained_menu'):
                add('gaudit|protection|%s|%s|%s' % (kn, sub, src), '07', 'protection traceback %s %s: share from %s' % (kn, sub, src),
                    lambda D, k=kind, s=sub, src=src: (D['gaudit']['protection'][k][s]['share'][src][0], D['gaudit']['protection'][k][s]['purchases'], None))
        for f in ('visits', 'games_with_visit', 'strict_2x2_visits', 'visits_with_opening_message', 'visits_with_guard_message'):
            add('gaudit|vault|%s|%s' % (kn, f), '05', 'gold audit vault %s %s' % (kn, f), lambda D, k=kind, f=f: (D['gaudit']['vault'][k][f], None, None))
    # ---------------- farms -----------------------------------------------------------------------------------
    for kind, kn in (('ascended', 'asc'), ('near', 'near')):
        add('farms|nurse_eps|%s' % kn, '14', 'nurse dancing episodes %s' % kn, lambda D, k=kind: (sum(1 for e in D['farms']['episodes']['nurse dancing'] if e[0] == k), None, None))
        add('farms|nurse_accts|%s' % kn, '14', 'nurse dancing accounts %s' % kn, lambda D, k=kind: (len({e[1] for e in D['farms']['episodes']['nurse dancing'] if e[0] == k}), None, None))
        add('farms|were_summon_games|%s' % kn, '14', 'werebeast summon games %s' % kn, lambda D, k=kind: (D['farms']['gamesdet'][k]['were_summon'], D['farms']['groups'][k], None))
        add('farms|unicorn_games|%s' % kn, '14', 'unicorn gift games %s' % kn, lambda D, k=kind: (D['farms']['gamesdet'][k]['unicorn_gift'], D['farms']['groups'][k], None))
    return rows, O, N


def main():
    rows, O, N = build_rows()
    out = []
    for r in rows:
        o = r['old']; ov = o[0] if o else None
        e = dict(key=r['key'], chapters=r['chapters'], label=r['label'], ratio=r['ratio'], old=ov, old_n=(o[1:] if o else None))
        for v in VARS:
            x = r['new'][v]
            e[v] = x[0] if x else None; e[v + '_n'] = x[1:] if x else None
            e[v + '_rel'] = rel(ov, e[v])
        out.append(e)
    json.dump(out, open(os.path.join(ROOT, 'data/v2/group1-metrics.json'), 'w'), indent=1, default=str)
    # flatten diffs of the big summaries
    for name in ('late1', 'late2', 'gold', 'gaudit', 'farms', 'farms2'):
        fo = flatten(O[name]); res = {}
        for v in ('dd', 'tty'):
            fn = flatten(N[v][name] or {})
            res[v] = {p: [fo.get(p), fn.get(p)] for p in sorted(set(fo) | set(fn))}
        json.dump(res, open(os.path.join(ROOT, 'data/v2/group1-flatdiff-%s.json' % name), 'w'))
    print(len(out), 'rows')


if __name__ == '__main__':
    main()
