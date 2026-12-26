#!/usr/bin/env python3
"""Write data/rolegroups-summary.md and data/rolegroups-sensitivity.json from the rolegroups-*.json files. usage: rolegroups_report.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('RG_VARIANT', 'base')
from rolegroups_lib import VARIANTS, MINACC
D = os.environ['RG_OUT']   # v2 outputs; the static files are copied there from data/
ld = lambda n: json.load(open(os.path.join(D, n)))
S = {v: ld(f'rolegroups-static-{v}.json') for v in VARIANTS}
R = {v: ld(f'rolegroups-rec-{v}.json') for v in VARIANTS}
E = {v: ld(f'rolegroups-elb-{v}.json') for v in VARIANTS}
B, RB, EB = S['base'], R['base'], E['base']
G = list(B['groups'])
pct = lambda x, nd=0: 'thin' if x is None else f'{100 * x:.{nd}f}%'
def iv(ci, f=lambda x: f'{x:.1f}'): return '' if ci is None else f' ({f(ci[0])}-{f(ci[1])})'
def cell(c, nd=0):  # share cell with interval
    if c is None or c['p'] is None: return '-'
    return f"{100 * c['p']:.{nd}f}%" + ('' if c['ci'] is None else f" ({100 * c['ci'][0]:.0f}-{100 * c['ci'][1]:.0f})") + ('' if c['acc'] >= MINACC else ' thin')
L = []
w = L.append
w('# Role groups: ascenders against the rest, by coarse role\n')
w('Built from the same material as the other tables: the xlog cohort (turns of 1,000 or more, accounts with at most 100 such games: 17,558 games, 335 ascensions), 676 dumplogs inside that cohort (318 ascensions, 358 near-ascenders; the other dumplogs belong to heavy accounts the cohort drops), and the ttyrec scans (1,892 pieces: 637 ascender, 555 near-ascender, 700 ordinary). Ordinary means games of 5,000 or more turns that ended above Dlvl 20 without Gehennom. Intervals are 90% and resample accounts, not games. A cell with fewer than 10 accounts is marked thin and carries no interval. Recordings are mostly pieces of games, so every rate from them is per observed turn and a lower bound on use.\n')
w('## 1. The groups\n')
w('| Group | Roles | Why together |\n|---|---|---|')
why = {'Fighters': 'start with a real weapon, good HP and a strong melee skill track; the Monk is placed here because martial arts is its whole fighting kit and its spell is minor',
       'Casters': 'Wizard and Priest start with spells and carry the early game with them or with a pet; weak melee until the mid game',
       'Skirmishers': 'Rogue and Ranger fight at range or with missiles and daggers, light armor, few HP',
       'Weak starts': 'Tourist, Archeologist and Healer start with low HP and almost no damage; they live on gear, gold, tools and the pet'}
for g in G: w(f"| {g} | {', '.join(B['groups'][g])} | {why[g]} |")
w('\nGroups are fixed before looking at outcomes. Borderline roles are tested in section 9.\n')
w('## 2. Counts and ascension rates (xlog, 17,558 games)\n')
w('| Group | Games | Accounts (ascender / near / ordinary) | Ascensions | Near-ascenders | Ascensions per 100 games (90%) | Ascended or near-ascended per 100 games | Ascensions per 100 ascended-or-near games |\n|---|---|---|---|---|---|---|---|')
for g in G:
    c = B['counts'][g]
    w(f"| {g} | {c['games']:,} | {c['asc']['accounts']} / {c['near']['accounts']} / {c['oth']['accounts']} | {c['asc']['games']} | {c['near']['games']} | {100 * c['asc_rate']:.2f}{iv(c['asc_rate_ci'], lambda x: f'{100 * x:.2f}')} | {100 * c['deep_rate']:.1f}{iv(c['deep_rate_ci'], lambda x: f'{100 * x:.1f}')} | {c['asc_per_100_deep']:.0f} |")
w('\nPer role (games, ascensions, near):\n')
w('| Role | Games | Asc | Near |\n|---|---|---|---|')
for r, v in sorted(B['per_role'].items(), key=lambda kv: -kv[1].get('asc', 0)):
    w(f"| {r} | {sum(v.values()):,} | {v.get('asc', 0)} | {v.get('near', 0)} |")
w('\nAlignment and race of ascenders (games), against ordinary games:\n')
w('| Group | Ascender alignment | Ordinary alignment | Ascender race | Ordinary race |\n|---|---|---|---|---|')
def mix(lst, top=3):
    t = sum(n for _, n in lst); return ', '.join(f'{k} {100 * n / t:.0f}%' for k, n in lst[:top]) if t else '-'
for g in G:
    c = B['counts'][g]
    w(f"| {g} | {mix(c['asc']['align'])} | {mix(c['oth']['align'])} | {mix(c['asc']['race'])} | {mix(c['oth']['race'])} |")
w('\nRecording coverage (ascender accounts with scanned pieces; whole-game rates need 2,000 observed turns each):\n')
w('| Group | Ascender accounts | Near | Ordinary | Ascender games recorded |\n|---|---|---|---|---|')
for g in G:
    wg = RB['whole_game'][g]; fg = RB['firsts'][g]['asc']
    w(f"| {g} | {wg['asc']['accounts']} | {wg['near']['accounts']} | {wg['oth']['accounts']} | {fg['games']} (well covered: {fg['well_covered']}) |")
w('\n## 3. Commands, whole game (per-account median rate per 1,000 observed turns)\n')
w('Median over accounts with at least 2,000 observed turns. The ratio is the ascender median over the ordinary median; the interval resamples accounts in both groups and is shown only with 10 accounts each. "-" means the ordinary median is 0 (no ratio). Share is the share of those accounts that ever use the command.\n')
names = {'travel': 'Travel _', 'farlook': 'Farlook ;', 'swap': 'Swap x', 'twoweap_on': 'Two-weapon begun', 'pickup_menu': 'Pickup menu', 'callmon': '#name / #call'}
w('| Command | Group | Accounts (asc / ord) | Ascender median | Ordinary median | Ratio (90%) | Share using, asc / ord |\n|---|---|---|---|---|---|---|')
for c, nm in names.items():
    for g in G + ['All']:
        x = RB['ratio_asc_vs_ordinary'][g][c]
        ratio = '-' if x['med_ratio'] is None else f"{x['med_ratio']:.1f}" + (iv(x['med_ratio_ci']) if x['med_ratio_ci'] else (' thin' if min(x['n_med']) < MINACC else ''))
        thin = ' thin' if min(x['n_med']) < MINACC else ''
        w(f"| {nm if g == G[0] else ''} | {g} | {x['n_med'][0]} / {x['n_med'][1]}{thin} | {x['med_asc']:.2f} | {x['med_oth']:.2f} | {ratio} | {pct(x['share_asc'])} / {pct(x['share_oth'])} |")
w('\nFarlook targets (pooled rate per 1,000 observed turns, ascenders / ordinary; a few heavy accounts dominate these pooled figures, so read only the ordering):\n')
w('| Group | Floor objects | Priests | Peacefuls | Altars | Traps |\n|---|---|---|---|---|---|')
for g in G:
    a = RB['whole_game'][g]['asc']['farlook']; o = RB['whole_game'][g]['oth']['farlook']
    row = [f"{a[t]['rate']:.2f} / {o[t]['rate']:.2f}" if t in a and t in o else '-' for t in ('floor_obj', 'priest', 'peaceful', 'altar', 'trap')]
    w(f"| {g} | " + ' | '.join(row) + ' |')
w('\n## 4. The first 15,000 turns, ascenders against ordinary\n')
ea = RB['early']['All']
w('Only 16 ascender accounts have 1,000 observed turns in the first 5,000 turns (11 in turns 5,000 to 15,000), and no single group reaches 10: every per-group early cell is thin and is not shown. The whole-cohort contrast follows. Rates are pooled per 1,000 observed turns (a few heavy accounts dominate the pooled travel figure).\n')
w('| Behaviour | 0-5k asc / ord | 5-15k asc / ord | Share of accounts using in 0-15k, asc / ord |\n|---|---|---|---|')
for c, nm in (('bought', 'Shop purchases'), ('sold', 'Shop sales'), ('engrave_dust', 'Engrave prompts (Elbereth proxy)'), ('hw_dip', 'Holy water dips'), ('marker_write', 'Marker writes'), ('offer', 'Sacrifices'),
              ('hungry_msg', 'Hungry status message'), ('weak_msg', 'Weak status message'), ('faint_msg', 'Fainting message'), ('pray_begin', 'Prayers')):
    f = lambda w_, k: ea[w_][k]['rows'][c]['rate']
    sh = lambda k: ea['0-15k'][k]['rows'][c]['share']
    w(f"| {nm} | {f('0-5k', 'asc'):.2f} / {f('0-5k', 'oth'):.2f} | {f('5-15k', 'asc'):.2f} / {f('5-15k', 'oth'):.2f} | {pct(sh('asc'))} / {pct(sh('oth'))} |")
w(f"\nAccounts: 0-5k {ea['0-5k']['asc']['accounts']} / {ea['0-5k']['oth']['accounts']}; 5-15k {ea['5-15k']['asc']['accounts']} / {ea['5-15k']['oth']['accounts']}.\n")
w('Prayer at low HP (below one seventh of max or under 6) and when Weak, share of prayers in the first 15,000 turns:\n')
w('| Group | Ascender prayers (accounts) | Low HP | Weak | Ordinary prayers (accounts) | Low HP | Weak |\n|---|---|---|---|---|---|---|')
for g in G + ['All']:
    a = RB['prayer'][g]['asc']; o = RB['prayer'][g]['oth']
    t = lambda x, k: 'thin' if x['thin'] else pct(x[k])
    w(f"| {g} | {a['prayers']} ({a['acc']}) | {t(a, 'low_hp_share')} | {t(a, 'weak_share')} | {o['prayers']} ({o['acc']}) | {t(o, 'low_hp_share')} | {t(o, 'weak_share')} |")
w('\nPace (median at turn; from pieces observed there; thin = fewer than 10 accounts):\n')
w('| Group | Class | Turn 2,000 XL / HP / AC | 5,000 | 10,000 | 15,000 |\n|---|---|---|---|---|---|')
for g in G + ['All']:
    for k in ('asc', 'oth'):
        row = []
        for c in ('2000', '5000', '10000', '15000'):
            p = RB['pace'][g][k][c]
            row.append('-' if p is None else f"{p['XL']} / {p['maxHP']} / {p['AC']}" + (f" thin (n={p['acc']})" if p['thin'] else f" (n={p['acc']})"))
        w(f"| {g} | {'asc' if k == 'asc' else 'ordinary'} | " + ' | '.join(row) + ' |')
w('\n## 5. Altars, holy water, marker, polypile, pet theft (ascenders and near-ascenders, recorded games)\n')
w('Shares are of "well-covered" games (at least half the game recorded), account-resampled. Altar share is the share of those games with a recorded offering.\n')
w('| Group | Class | Well-covered games (accounts) | Altar offering | First offering, median turn (all pieces) | Holy water made | Marker scroll written | Polypile, hard evidence | Pet shop thefts (games with one) |\n|---|---|---|---|---|---|---|---|---|')
def sc(x): return '-' if x['share'] is None else pct(x['share']) + ('' if x['ci'] is None else f" ({100 * x['ci'][0]:.0f}-{100 * x['ci'][1]:.0f})")
for g in G + ['All']:
    for k in ('asc', 'near'):
        f = RB['firsts'][g][k]; a = RB['altar'][g][k]; p = RB['pet_thefts'][g][k]
        thin = '' if f['acc'] >= MINACC else ' thin'
        alt = '-' if a['share_cov_with_offering'] is None else pct(a['share_cov_with_offering']) + (iv(a['ci'], lambda x: f'{100 * x:.0f}') if a['ci'] else '')
        w(f"| {g} | {'asc' if k == 'asc' else 'near'} | {f['well_covered']} ({f['acc']}){thin} | {alt} | {a['first_offer_turn_med'] or '-'} | {sc(f['holy_water'])} | {sc(f['marker_scroll'])} | {sc(f['polypile_hard'])} | {p['thefts']} ({p['games_with_theft']} of {p['recorded_games']} recorded) |")
w('\nElbereth: engravings per 1,000 observed turns (per-account median; pooled rate in brackets), whole game, provisional (event list from the Elbereth re-detection as it stood):\n')
w('| Group | Ascender | Near | Ordinary |\n|---|---|---|---|')
for g in G + ['All']:
    row = []
    for k in ('asc', 'near', 'oth'):
        x = EB[g][k]
        row.append(f"{x['median']:.2f} [{x['pooled']:.2f}], {pct(x['share_using'])} use, n={x['accounts']}" + ('' if x['accounts'] >= MINACC else ' thin'))
    w(f"| {g} | " + ' | '.join(row) + ' |')
w('\n## 6. End-state kit (dumplogs; share of games, 90% interval over accounts)\n')
FE = [('speed_boots', 'Speed boots worn'), ('mr_attr', 'Magic resistance'), ('reflection', 'Reflection'), ('dsm', 'Dragon scale mail worn'), ('free_action', 'Free action'),
      ('see_invis', 'See invisible'), ('very_fast', 'Very fast'), ('two_weapon', 'Two-weapon active'), ('boh', 'Bag of holding'), ('wand_poly', 'Wand of polymorph carried'), ('marker', 'Magic marker carried'),
      ('holy_water', 'Holy water carried'), ('luckstone', 'Luckstone carried')]
for cls, title in (('asc', 'Ascenders'), ('near', 'Near-ascenders')):
    w(f'{title}:\n')
    w('| Feature | ' + ' | '.join(f"{g} (n={B['kit'][g][cls]['n']})" for g in G) + ' | All |\n|---|' + '---|' * (len(G) + 1))
    for f, nm in FE:
        w(f'| {nm} | ' + ' | '.join(cell(B['kit'][g][cls]['feat'][f]) for g in G + ['All']) + ' |')
    for key, nm in (('ac', 'AC (q1 / median / q3)'), ('xl', 'XL'), ('maxhp', 'Max HP')):
        w(f'| {nm} | ' + ' | '.join('/'.join(str(v) for v in B['kit'][g][cls][key]) for g in G + ['All']) + ' |')
    w('')
w('Wielded weapon at the end (most common, then mean enchantment where shown):\n')
w('| Group | Ascenders | Near-ascenders |\n|---|---|---|')
for g in G:
    f = lambda c: ', '.join(f'{n} {k}' for k, n in B['kit'][g][c]['weapons'][:4]) + (f"; mean +{B['kit'][g][c]['wield_enchant_mean']:.1f} (n={B['kit'][g][c]['wield_enchant_n']})" if B['kit'][g][c]['wield_enchant_mean'] is not None else '')
    w(f"| {g} | {f('asc')} | {f('near')} |")
w('\n## 7. Milestone turns (dumplog "Major events"; median, interquartile range, accounts; interval on the median where 10+ accounts)\n')
MN = [('mines', 'Mines'), ('minetown', 'Minetown'), ('soko', 'Sokoban in'), ('sokoprize', 'Sokoban prize'), ('luckstone', 'Mines luckstone'), ('quest', 'Quest'), ('medusa', 'Medusa killed'),
      ('gehennom', 'Gehennom'), ('invocation', 'Invocation'), ('end', 'Game ends (ascension turn for ascenders)')]
for cls, title in (('asc', 'Ascenders'), ('near', 'Near-ascenders')):
    w(f'{title}:\n')
    w('| Milestone | ' + ' | '.join(G) + ' | All |\n|---|' + '---|' * (len(G) + 1))
    for m, nm in MN:
        row = []
        for g in G + ['All']:
            x = B['milestones'][g][cls].get(m)
            row.append('-' if not x else f"{x['med']:,.0f} ({x['q1']:,.0f}-{x['q3']:,.0f}), {x['acc']}" + ('' if x['ci'] is None else f" [{x['ci'][0]:,.0f}-{x['ci'][1]:,.0f}]") + ('' if x['acc'] >= MINACC else ' thin'))
        w(f'| {nm} | ' + ' | '.join(row) + ' |')
    w('')
w('## 8. First wish and wish count (dumplogs)\n')
w('| Group | Class | Games / with a wish | Mean wishes | First wish turn | First wish: top | Second wish: top |\n|---|---|---|---|---|---|---|')
for g in G + ['All']:
    for k in ('asc', 'near'):
        x = B['first_wish'][g][k]
        t = lambda lst: ', '.join(f'{c} {n}' for c, n in lst[:3])
        w(f"| {g} | {k} | {x['games']} / {x['with_wish']} | {x['mean_wishes']:.1f} | {('-' if not x['first_turn_med'] else format(int(x['first_turn_med']), ','))} | {t(x['first'])} | {t(x['second'])} |")
# ---------------- sensitivity
w('\n## 9. Sensitivity to borderline roles\n')
w('Each variant moves one role; the table gives the group values that change. Monk is the main question: base places it with Fighters.\n')
METRICS = [('Ascensions per 100 games', lambda s, r, g: 100 * s['counts'][g]['asc_rate'], '{:.2f}'),
           ('Ascensions per 100 deep games', lambda s, r, g: s['counts'][g]['asc_per_100_deep'], '{:.0f}'),
           ('Speed boots, asc %', lambda s, r, g: 100 * s['kit'][g]['asc']['feat']['speed_boots']['p'], '{:.0f}'),
           ('Dragon scale mail, asc %', lambda s, r, g: 100 * s['kit'][g]['asc']['feat']['dsm']['p'], '{:.0f}'),
           ('Two-weapon active, asc %', lambda s, r, g: 100 * s['kit'][g]['asc']['feat']['two_weapon']['p'], '{:.0f}'),
           ('Marker carried, asc %', lambda s, r, g: 100 * s['kit'][g]['asc']['feat']['marker']['p'], '{:.0f}'),
           ('Ascension turn, median', lambda s, r, g: s['milestones'][g]['asc']['end']['med'], '{:,.0f}'),
           ('Travel median ratio asc/ord', lambda s, r, g: r['ratio_asc_vs_ordinary'][g]['travel']['med_ratio'], '{:.1f}'),
           ('Farlook median ratio asc/ord', lambda s, r, g: r['ratio_asc_vs_ordinary'][g]['farlook']['med_ratio'], '{:.1f}'),
           ('Swap median ratio asc/ord', lambda s, r, g: r['ratio_asc_vs_ordinary'][g]['swap']['med_ratio'], '{:.1f}')]
sens = {}
for v in VARIANTS:
    sens[v] = {}
    for g in S[v]['groups']:
        sens[v][g] = {}
        for nm, fn, f in METRICS:
            try: val = fn(S[v], R[v], g)
            except Exception: val = None
            sens[v][g][nm] = val
json.dump({'groups': {v: S[v]['groups'] for v in VARIANTS}, 'metrics': sens}, open(os.path.join(D, 'rolegroups-sensitivity.json'), 'w'), indent=1)
for v in list(VARIANTS)[1:]:
    w(f"\n**{v}** ({'; '.join(f'{g}: {chr(44).join(r)}' for g, r in S[v]['groups'].items())})\n")
    w('| Group | ' + ' | '.join(nm for nm, _, _ in METRICS) + ' |\n|---|' + '---|' * len(METRICS))
    for g in S[v]['groups']:
        w(f'| {g} | ' + ' | '.join('-' if sens[v][g][nm] is None else f.format(sens[v][g][nm]) for nm, _, f in METRICS) + ' |')
w('\nBase for comparison:\n')
w('| Group | ' + ' | '.join(nm for nm, _, _ in METRICS) + ' |\n|---|' + '---|' * len(METRICS))
for g in G: w(f'| {g} | ' + ' | '.join('-' if sens['base'][g][nm] is None else f.format(sens['base'][g][nm]) for nm, _, f in METRICS) + ' |')

w('\n### What the variants change\n')
w('- **Monk.** Moving the Monk out of Fighters leaves the Fighters ascension rate (2.09 to 2.07 per 100 games), speed boots (76% to 75%), marker (80% to 79%) and ascension turn (54,769 to 54,880) alone. It changes two kit figures, because Monks do not wear body armor: dragon scale mail worn is 92% with the Monk in Fighters and 98% without; two-weapon is 46% against 52%. With the Monk in Casters, the Casters ascension rate moves 1.35 to 1.46 and dragon scale mail 97% to 88%. The Monk alone (17 ascenders, 14 accounts) is the one group of its own that clears 10 accounts: 44% dragon scale mail, 0% two-weapon, ascension turn 51,943 (the earliest of any group), 23 ascensions per 100 ascended-or-near games (the lowest). Conclusion: the Fighters kit numbers are robust except for dragon scale mail; the Monk is better read as its own case.')
w('- **Command ratios swing.** The per-group travel, farlook and swap ratios move a lot between variants (travel in Fighters 12.0 / 21.0 / 10.6 / 7.9; farlook in Weak starts 25.4 / 11.8 / 99.7) because the ordinary median is near zero and the ascender cells hold 9 to 17 accounts. Treat per-group command ratios as direction only. What does not move: ascenders are well above ordinary players on travel and farlook in every group and every variant where both medians are nonzero, and on the pickup menu (1.9 to 2.9 times) everywhere.')
w('- **Priest, Healer.** Priest with Fighters lowers the Casters ascension rate to 1.11 (Wizard alone) and lifts Fighters to 2.15; Wizards alone ascend latest (59,866). Healer with Casters changes nothing that reads differently (Casters 1.42; Weak starts 2.26).')
w('- **Archeologist, Ranger.** Archeologist with Skirmishers flips the order of the two small groups on ascension rate (Skirmishers 2.47 and Weak starts 2.23 in base; 1.90 and 3.10 with the Archeologist moved), so that comparison is not stable. Ranger with Fighters leaves Fighters alone (2.13) and leaves the Rogue as Skirmishers (two-weapon 76%).')
w('- **Stable across all seven groupings:** Casters have the lowest ascension rate per 100 games (1.11 to 1.46, against 1.9 to 3.1 for the others), and all four groups show the same end-state kit gap between ascenders and near-ascenders.\n')
w('## 10. Lessons: shared and role-specific\n')
w('**Shared by all four groups** (ascenders against near-ascenders in the same group, dumplogs; every group shows the gap):\n')
w('- Dragon scale mail worn at the end: 92 to 100% of ascenders, 53 to 80% of near-ascenders.')
w('- Magic resistance: 97 to 100% against 67 to 88%. Very fast: 97 to 100% against 56 to 65%. Free action: 72 to 83% against 28 to 50%. Speed boots: 66 to 77% against 42 to 58%.')
w('- Carried at the end: bag of holding 99 to 100% against 72 to 84%; holy water 97 to 100% against 64 to 77%; magic marker 78 to 91% against 44 to 73%.')
w('- Ascenders finish with AC about -37 (median in every group, -37 to -39) against -16 to -24 for near-ascenders, and XL 23 to 30 against 15 to 17.')
w('- First wish: dragon scale mail is the most common first wish in every group (32 to 52% of ascenders with a wish).')
w('- Commands: travel, farlook (especially on priests and floor objects) and the pickup menu are used more by ascenders in every group; see section 3 for the limits.')
w('- Timeline: Mines at turn 1,100 to 1,400 and Minetown at 2,800 to 4,300 in every group; the ascension turn medians (54,769 to 59,030) have overlapping intervals, so the groups do not ascend at clearly different speeds.\n')
w('**Specific to a group:**\n')
w('- **Fighters have the most near-ascenders per ascender, and their near-ascenders run ahead of their ascenders.** 359 near-ascenders for 149 ascensions (2.4 to 1; Casters 1.6, Skirmishers 1.3, Weak starts 1.0). Near-ascender Fighters reach the Quest at turn 18,698 against 23,350 for ascender Fighters, kill Medusa at 27,185 against 30,079 and enter Gehennom at 33,829 against 36,532 (intervals touch at the Quest and separate at Medusa and Gehennom). The other groups show no such gap: Casters 23,125 against 24,644 at the Quest, Skirmishers 21,029 against 21,434, and Weak-start near-ascenders are slower than ascenders (28,062 against 26,022). Going too fast is a fighter problem.')
w('- **Weak starts convert depth into ascensions best.** 50 ascensions per 100 ascended-or-near games, against 29 for Fighters, 38 for Casters, 43 for Skirmishers; they reach that depth least often (4.5 per 100 games against 7.1 for Fighters).')
w('- **Two-weapon is a Fighter, Skirmisher and Weak-start habit.** Share of accounts that ever begin it: 65%, 67% and 69% of ascender accounts against 7%, 16% and 11% of ordinary. Active at the end in 46%, 46% and 63% of ascender games (25%, 24%, 28% of near-ascender games). Wizards and Priests cannot do it.')
w('- **Casters carry more wishes and more of the kit.** Mean wishes 7.6 against 5.3 (Fighters), 4.5 (Skirmishers), 5.0 (Weak starts); luckstone carried 99% against 85% for Fighters. Casters end with Magicbane in 33 of 63 games with a counted weapon, then Demonbane 9 and Stormbringer 5.')
w('- **Weapons.** Ascender Fighters end with Excalibur 31, Mjollnir 18, silver saber 15, Grayswandir 14 (n=124); near-ascender Fighters with Mjollnir 43, Excalibur 42, Cleaver 21 (n=169). Weak starts end with Grayswandir 19, silver saber 10, the Staff of Aesculapius 9 (Healers), Fire Brand 6. In every group the wielded weapon is +5.8 to +6.4 for ascenders and +3.9 to +4.9 for near-ascenders.')
w('- **Monks do not look like Fighters** (44% dragon scale mail, no body armor, fastest ascension turn, worst conversion of depth into ascensions: 17 ascensions against 58 near-ascenders).')
w('- **Skirmishers** have too few ascender recordings (16 accounts) for command contrasts; their kit is the same as the others except speed boots (66%).')
w('\n## 11. Limits\n')
w('- Per-group early-game and pace cells are thin: the ascender recordings mostly start late. Only the whole-cohort early contrast is readable.')
w('- Command rates are per observed turn from partial recordings and are dominated by a few heavy accounts when pooled; the per-account median ratios are the safer figure. Ordinary medians of 0 make the ratio undefined.')
w('- Dumplog kit is the final state; a group that dies deep carries what it had then. Near-ascenders and ascenders differ in how long they played.')
w('- Elbereth by group uses the event list from the Elbereth re-detection as it stood when this was built (provisional). Per-account medians are 0 in most cells: most accounts never engrave it in their recorded turns.')
w('- The 318 and 358 dumplogs are the ones from accounts inside the cohort rule (at most 100 games of 1,000+ turns); the other 65 ascensions and 213 near-ascender dumplogs belong to heavy accounts and are not used here.')

open(os.path.join(D, 'rolegroups-summary.md'), 'w').write('\n'.join(L) + '\n')
print('written', len(L))
