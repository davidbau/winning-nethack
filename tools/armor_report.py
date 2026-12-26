#!/usr/bin/env python3
"""Combine armor_* outputs into data/armor-summary.{json,md} and data/armor-ledger.json.
usage: armor_report.py LED.json SUMMARY.json ENCHSUM.json ARMOR-END.json OUTDIR"""
import json, sys, os, statistics, collections
led, summ, ench, end, outd = sys.argv[1:6]
L = json.load(open(led)); S = json.load(open(summ)); E = json.load(open(ench)); G = json.load(open(end))
# per-game kept ledger, trimmed
keep = []
for g in L:
    if not g.get('n_snap'): continue
    sl = {s: [{k: st[k] for k in ('name', 't_on', 'd', 'xl', 'tenure', 'replaced', 'ench0', 'ench1') if k in st} for st in sts if st['kept']] for s, sts in g['slots'].items()}
    tr = {s: [{k: st[k] for k in ('name', 't_on', 'd', 'xl', 'back_to') if k in st} for st in sts if st['tryon']] for s, sts in g['slots'].items()}
    wp = [{'name': w['nm'], 't': w['t_first'], 'd': w['d'], 'xl': w['xl'], 'e0': w['e0'], 'e1': w['e1']} for w in g['weapons'] if w['last'] - w['t_first'] >= 300]
    keep.append({'name': g['name'], 'start': g['start'], 'cls': g['cls'], 'role': g['role'], 'turns': g['turns'], 'first_T': g['first_T'], 'last_T': g['last_T'], 'n_snap': g['n_snap'],
                 'kept': sl, 'tryons': tr, 'weapons': wp})
json.dump(keep, open(os.path.join(outd, 'armor-ledger.json'), 'w'), separators=(',', ':'))
# end state summary
slots = ['body', 'cloak', 'shirt', 'helm', 'gloves', 'boots', 'shield']
endsum = {}
for c in ('asc', 'near'):
    grp = [g for g in G if g['cls'] == c]; d = {'games': len(grp)}
    for s in slots:
        es = [i['e'] for g in grp for i in g['worn'].get(s, []) if i['e'] is not None]
        d[s] = {'worn_pct': round(100 * sum(1 for g in grp if s in g['worn']) / len(grp)), 'n': len(es), 'mean': round(statistics.mean(es), 2) if es else None,
                'pct_le2': round(100 * sum(1 for e in es if e <= 2) / max(1, len(es))), 'pct_3': round(100 * sum(1 for e in es if e == 3) / max(1, len(es))),
                'pct_4': round(100 * sum(1 for e in es if e == 4) / max(1, len(es))), 'pct_ge5': round(100 * sum(1 for e in es if e >= 5) / max(1, len(es)))}
    allp = [i for g in grp for s in slots for i in g['worn'].get(s, []) if i['e'] is not None]
    d['pieces_mean'] = round(statistics.mean(i['e'] for i in allp), 2); d['pieces_ge4_pct'] = round(100 * sum(1 for i in allp if i['e'] >= 4) / len(allp))
    d['proofed_pct'] = round(100 * sum(i['p'] for i in allp) / len(allp)); d['greased_pct'] = round(100 * sum(i['g'] for i in allp) / len(allp))
    tot = []
    for g in grp:
        es = [i['e'] for s in slots for i in g['worn'].get(s, []) if i['e'] is not None]
        if len(es) >= 4: tot.append(sum(es))
    d['total_median'] = statistics.median(tot)
    ws = [g['wep']['e'] for g in grp if g['wep'] and g['wep']['e'] is not None and 'corpse' not in g['wep']['raw']]
    d['weapon_n'] = len(ws); d['weapon_mean'] = round(statistics.mean(ws), 2)
    d['weapon_pct'] = {'le2': round(100 * sum(1 for e in ws if e <= 2) / len(ws)), '3-4': round(100 * sum(1 for e in ws if e in (3, 4)) / len(ws)), '5-6': round(100 * sum(1 for e in ws if e in (5, 6)) / len(ws)), 'ge7': round(100 * sum(1 for e in ws if e >= 7) / len(ws))}
    endsum[c] = d
deep = [g for g in G if g['cls'] == 'near' and g['maxlvl'] >= 40]
allp = [i for g in deep for s in slots for i in g['worn'].get(s, []) if i['e'] is not None]
endsum['near_maxlvl_ge40'] = {'games': len(deep), 'pieces_mean': round(statistics.mean(i['e'] for i in allp), 2), 'pieces_ge4_pct': round(100 * sum(1 for i in allp if i['e'] >= 4) / len(allp))}
json.dump({'ledger_summary': S, 'enchant': E, 'end_state_dumplogs': endsum}, open(os.path.join(outd, 'armor-summary.json'), 'w'), indent=1, default=list)

# markdown
M = []
M.append('# Armor ledger and enchantment strategy\n')
M.append('Built from screen snapshots of ascender and near-ascender ttyrecs (`tools/armor_screens.py`, `armor_ledger.py`, `armor_analyze.py`, `armor_enchant_analyze.py`) and dumplogs (`armor_end.py`). Item names and enchantments are read from inventory lists on screen, so wear and take-off times resolve to a few turns. Messages checked against do_wear.c, read.c, wield.c.\n')
c = S['coverage']
M.append('## Coverage\n')
M.append('| | ascenders | near-ascenders |\n|---|---|---|')
for k, lab in (('games', 'games with a recording'), ('with_snapshots', 'with inventory snapshots'), ('start_le_300', 'recording starts by turn 300'), ('start_le_3000', 'recording starts by turn 3000'), ('ends_in_last_10pct', 'recording reaches the last 10% of the game'), ('median_snapshots', 'median snapshots per game'), ('median_span', 'median turns covered')):
    M.append(f"| {lab} | {c['asc'][k]} | {c['near'][k]} |")
M.append('\nTimes below come from games whose recording starts by turn 3000 unless marked otherwise; later-starting recordings give "first seen" times that run late.\n')
M.append('## Kept and tried\n')
M.append('A piece is kept if it stays worn 300 turns or more (temporary removals do not end the stint). A try-on is a piece gone again within 300 turns. Stints seen once with no end in view are unknown.\n')
M.append('| slot | kept (asc / near) | try-ons (asc / near) | unknown (asc / near) |\n|---|---|---|---|')
for s, v in S['keep_vs_tryon'].items():
    M.append(f"| {s} | {v['asc']['kept']} / {v['near']['kept']} | {v['asc']['tryon']} / {v['near']['tryon']} | {v['asc']['unknown']} / {v['near']['unknown']} |")
M.append(f"\nOf {S['tryon_share'][1]} put-ons, {S['tryon_share'][0]} were try-ons ({round(100*S['tryon_share'][0]/S['tryon_share'][1])}%). Reasons: " + '; '.join(f'{a} {b}' for a, b in S['tryon_reasons']) + '.\n')
M.append('Most-tried pieces that were not kept: ' + ', '.join(f"{n[1]} ({k})" for n, k in S['tryon_names'][:10]) + '.\n')
M.append('## Special armor timing\n')
M.append('Median turn a piece was first kept (games whose recording starts by turn 3000; n in brackets), with Dlvl and XL for all first-kept sightings.\n')
M.append('| slot | piece | asc games (% of asc) | asc first kept T | asc Dlvl / XL | near games (%) | near first kept T | near Dlvl / XL |\n|---|---|---|---|---|---|---|---|')
for r in S['special_items']:
    f = lambda t, n: (f'{t} [{n}]' if t is not None else '-')
    M.append(f"| {r['slot']} | {r['item']} | {r['asc_games']} ({r['asc_pct']}%) | {f(r['asc_early_T_median'], r['asc_early_n'])} | {r['asc_D_median']} / {r['asc_XL_median']} | {r['near_games']} ({r['near_pct']}%) | {f(r['near_early_T_median'], r['near_early_n'])} | {r['near_D_median']} / {r['near_XL_median']} |")
M.append('\n## Exchanges (kept piece replaced by kept piece)\n')
for s, v in S['exchanges'].items():
    M.append(f'**{s}**: ' + '; '.join(f'{a} to {b} ({n}, {na} asc)' for a, b, n, na in v[:8]) + '\n')
M.append('Direction of the commonest pairs (forward count / reverse count):\n')
for s, a, b, n, m in S['directions'][:16]: M.append(f'- {s}: {a} to {b} {n} / {m}')
M.append('\n## What is worn by stage (ascenders)\n')
for s in ('body', 'cloak', 'boots', 'gloves', 'helm', 'shield'):
    M.append(f'**{s}**: ' + ' | '.join(f"T {k}: " + ', '.join(f'{nm} {n}' for nm, n in v[1][:3]) + f' (of {v[0]})' for k, v in S['stage'][s]['asc'].items()) + '\n')
M.append('## Weapons\n')
M.append('Exchanges of kept weapons: ' + '; '.join(f'{a} to {b} ({n}, {na} asc)' for a, b, n, na in S['weapon_exchanges'][:12]) + '.\n')
M.append('Weapons kept by ascenders: ' + ', '.join(f'{a} {n}' for a, n in S['weapon_kept_games']['asc'][:12]) + '.\n')
M.append('## Enchantment strategy\n')
e = endsum
M.append('End of game (dumplogs), worn pieces by slot, share of pieces at each level:\n')
M.append('| slot | asc worn | asc mean | asc <=+2 / +3 / +4 / >=+5 | near worn | near mean | near <=+2 / +3 / +4 / >=+5 |\n|---|---|---|---|---|---|---|')
for s in slots:
    a, n = e['asc'][s], e['near'][s]
    M.append(f"| {s} | {a['worn_pct']}% | {a['mean']} | {a['pct_le2']} / {a['pct_3']} / {a['pct_4']} / {a['pct_ge5']} | {n['worn_pct']}% | {n['mean']} | {n['pct_le2']} / {n['pct_3']} / {n['pct_4']} / {n['pct_ge5']} |")
M.append(f"\nAll worn pieces: asc mean +{e['asc']['pieces_mean']}, {e['asc']['pieces_ge4_pct']}% at +4 or more, median total {e['asc']['total_median']}; near mean +{e['near']['pieces_mean']}, {e['near']['pieces_ge4_pct']}% at +4 or more, median total {e['near']['total_median']}. Near-ascenders who reached Dlvl 40+ ({e['near_maxlvl_ge40']['games']} games): mean +{e['near_maxlvl_ge40']['pieces_mean']}, {e['near_maxlvl_ge40']['pieces_ge4_pct']}% at +4 or more. Rust/fire/corrode/rot-proof: {e['asc']['proofed_pct']}% of asc pieces, {e['near']['proofed_pct']}% near; greased {e['asc']['greased_pct']}% / {e['near']['greased_pct']}%.\n")
M.append(f"Wielded weapon at the end: asc mean +{e['asc']['weapon_mean']} (n {e['asc']['weapon_n']}), shares <=+2 / +3-4 / +5-6 / >=+7 = {e['asc']['weapon_pct']}; near mean +{e['near']['weapon_mean']}, {e['near']['weapon_pct']}.\n")
for c_ in ('asc', 'near'):
    x = E[c_]
    M.append(f"**{c_} reads seen** ({x['games']} games with snapshots): enchant armor {x['arm_reads_total']} in {x['games_with_any_enchant_armor_read']} games, enchant weapon {x['wep_reads_total']}, confused (erodeproofing) {x['confused_reads_total']} in {x['games_with_confused_read']} games, cursed-style (black) {x['cursed_black_total']}. Targets {x['targets']}. Pieces worn at read {x['pieces_worn_at_read']}; take-off in the 200 turns before {x['stripped_within_200_turns']}; identified enchant-armor stack BUC {x['scroll_stack_buc']}; dipped in holy water in the 600 turns before {x['dipped_scroll_before_read_600']}. Median turn / Dlvl / XL of armor reads {x['arm_read_T_median']} / {x['arm_read_D_median']} / {x['arm_read_XL_median']}, weapon reads {x['wep_read_T_median']} / {x['wep_read_D_median']} / {x['wep_read_XL_median']}.\n")
    M.append(f"Armor read sequences (start level to end level, reads): start {x['armor_burst_start_hist']} end {x['armor_burst_end_hist']} reads per sequence {x['armor_burst_reads_hist']}. Weapon: start {x['weapon_burst_start_hist']} end {x['weapon_burst_end_hist']}.\n")
    M.append(f"Holy-water dips ({x['dip_bless_total']} in {x['games_with_dip_bless']} games): " + ', '.join(f"{k[1]} {v}" for k, v in x['dips'][:10]) + '.\n')
M.append('Over-enchant losses seen: armor ' + str(len(E['evaporations_armor'])) + ', weapons ' + str(len(E['evaporations_weapon'])) + '.\n')
open(os.path.join(outd, 'armor-summary.md'), 'w').write('\n'.join(M))
print('written', len(keep))
