#!/usr/bin/env python3
"""Markdown tables from combat_analyze output (data/combat-analysis.json), optionally with a ybc column from
scripts/ybc-tactics-benchmark.py (teleport repo).

usage: combat_report.py data/combat-analysis.json [YBC_BENCH.json] > data/combat-summary.md
"""
import json, sys

GROUPS = [('ascended', 'Ascenders'), ('near', 'Near-ascenders'), ('ordinary', 'Ordinary'), ('ybc', 'ybc')]
STAGES = ['Dlvl 1-4', 'Dlvl 5-9', 'Dlvl 10-14', 'Dlvl 15-24', 'Dlvl 25+']

ROWS = [
    ('Size', [('episodes', 'episodes'), ('pieces', 'recordings (games)'), ('accounts', 'accounts'),
              ('turns', 'observed turns'), ('episodes_per_1000_turns', 'episodes per 1,000 turns'),
              ('combat_actions_per_1000_turns', 'combat actions per 1,000 turns')]),
    ('Disengaging (first step away, stairs, escape item, Elbereth or prayer with the monster adjacent)', [
        ('disengage_hp_median', 'HP fraction at disengage, median'),
        ('disengage_hp_q1', 'HP fraction at disengage, lower quartile'),
        ('share_disengage_at_or_below_third', 'share of disengages at or below 1/3 HP'),
        ('share_adjacent_ep_never_disengaged', 'share of adjacent episodes never disengaged'),
        ('disengage_by_step_away', 'disengage by stepping away'), ('disengage_by_stairs', 'by stairs'),
        ('disengage_by_elbereth', 'by Elbereth'), ('disengage_by_pray', 'by prayer'),
        ('disengage_by_quaff', 'by potion'), ('disengage_by_read', 'by scroll'), ('disengage_by_zap', 'by wand')]),
    ('At 1/3 HP or below with the monster adjacent: share of decisions', [
        ('dec_low_n', 'decisions'), ('dec_low_melee', 'melee'), ('dec_low_ranged', 'thrown or fired'),
        ('dec_low_step_away', 'step away'), ('dec_low_sidestep', 'move, still adjacent'), ('dec_low_stairs', 'stairs'),
        ('dec_low_elbereth', 'Elbereth'), ('dec_low_pray', 'pray'), ('dec_low_item', 'potion, scroll, wand, spell, tool'),
        ('dec_low_other', 'other (wait, search, eat, unread)')]),
    ('Same, above 2/3 HP (for contrast)', [('dec_high_melee', 'melee'), ('dec_high_step_away', 'step away'),
                                          ('dec_high_elbereth', 'Elbereth')]),
    ('Episodes that reach 1/3 HP with the monster adjacent', [
        ('low_ep', 'episodes'), ('low_first_melee', 'first action melee (fights on)'),
        ('low_first_step_away', 'first action step away'), ('low_first_elbereth', 'first action Elbereth'),
        ('low_first_pray', 'first action pray'), ('low_first_item', 'first action item'),
        ('low_first_stairs', 'first action stairs'), ('low_outcome_killed', 'outcome: monster killed'),
        ('low_outcome_escaped', 'outcome: separated (gap or level change)'), ('low_outcome_died', 'outcome: hero died')]),
    ('Melee', [('hits_per_hero_kill', 'hero hits per hero kill'), ('misses_per_hero_kill', 'misses per hero kill'),
               ('to_hit', 'hit rate'), ('blows_per_melee_kill_median', 'hits per melee kill, median')]),
    ('Ranged and magic', [('kill_share_melee', 'kills by melee'), ('kill_share_missile', 'kills by thrown or fired'),
                          ('kill_share_zap', 'kills by wand'), ('kill_share_spell', 'kills by spell'),
                          ('ranged_actions_per_100_ep', 'ranged actions per 100 episodes')]
     + [('per100ep_' + k, k + ' per 100 episodes') for k in ('zap', 'cast', 'read', 'quaff', 'elbereth', 'pray', 'apply', 'wield', 'xswap')]),
    ('Moving away', [('share_adjacent_ep_stepped_away', 'adjacent episodes with a step away'),
                     ('step_aways_per_100_adjacent_turns', 'step aways per 100 adjacent decisions'),
                     ('step_away_to_corridor_share', 'step aways into a corridor'),
                     ('step_away_to_door_share', 'step aways into a doorway')]),
    ('Stairs', [('share_ep_ended_by_stairs', 'episodes ended by stairs'),
                ('share_stairs_came_back_100t', 'of those, back within 100 turns')]),
    ('Pet and risk', [('pet_kill_share', 'visible kills made by others (pet), lower bound'),
                      ('pet_strikes_per_hero_melee_attack', 'pet strikes per hero melee attack'),
                      ('share_ep_hp_below_half', 'episodes below 1/2 HP'), ('share_ep_hp_below_third', 'episodes below 1/3 HP'),
                      ('hero_deaths_per_1000_ep', 'hero deaths per 1,000 episodes'),
                      ('mon_attacks_per_episode', 'monster attacks on the hero per episode'),
                      ('pray_hp_median', 'HP fraction at prayer, median'),
                      ('pray_hp_combat_median', 'HP fraction at prayer in combat, median')]),
]


def fmt(v):
    if v is None: return '-'
    if isinstance(v, float):
        return ('%.2f' % v) if v < 10 else ('%.1f' % v)
    return '{:,}'.format(v) if isinstance(v, int) else str(v)


def table(cells, title):
    out = ['### ' + title, '', '| | ' + ' | '.join(n for g, n in GROUPS if g in cells) + ' |',
           '|---|' + '---|' * sum(1 for g, _ in GROUPS if g in cells)]
    for sec, rows in ROWS:
        out.append('| **' + sec + '** |' + ' |' * sum(1 for g, _ in GROUPS if g in cells))
        for k, name in rows:
            out.append('| ' + name + ' | ' + ' | '.join(fmt(cells[g].get(k)) for g, _ in GROUPS if g in cells) + ' |')
    return '\n'.join(out) + '\n'


def main():
    nao = json.load(open(sys.argv[1]))
    ybc = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    def cells_for(tab, suffix=None):
        c = {}
        for src in (nao, ybc):
            if src is None: continue
            for g, _ in GROUPS:
                key = g if suffix is None else g + ' | ' + suffix
                if key in src.get(tab, {}): c[g] = src[tab][key]
        return c
    print('## Combat tactics from recordings\n')
    print(table(cells_for('all'), 'All stages'))
    for st in STAGES:
        c = cells_for('stage', st)
        if c: print(table(c, st))


if __name__ == '__main__':
    main()
