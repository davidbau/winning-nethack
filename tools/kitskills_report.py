#!/usr/bin/env python3
"""Write the table blocks of data/kitskills-summary.md from kitskills-a.json and kitskills-b.json."""
import json
A = json.load(open('data/kitskills-a.json')); B = json.load(open('data/kitskills-b.json'))
def p(x, n): return f'{round(100 * x / n)}%' if n else '-'
o = []
# end state
E = A['end']; a, n = E['ascended'], E['near']
o.append(f"### End state (dumplog Final Attributes; {a['n']} ascenders, {n['n']} near-ascenders)\n\n| | ascenders | near-ascenders |\n|---|---|---|")
for k in a:
    if k != 'n': o.append(f"| {k} | {p(a[k], a['n'])} | {p(n[k], n['n'])} |")
o.append('')
o.append('### End state by role group (ascenders / near-ascenders)\n')
keys = ['magic resistance', 'reflection', 'free action', 'see invisible', 'very fast', 'teleport control', 'life saving amulet', 'warning']
o.append('| group (n asc / near) | ' + ' | '.join(keys) + ' |\n|---|' + '---|' * len(keys))
for g, v in A['end_by_group'].items():
    x, y = v['ascended'], v['near']
    o.append(f"| {g} ({x['n']} / {y['n']}) | " + ' | '.join(f"{p(x[k], x['n'])} / {p(y[k], y['n'])}" for k in keys) + ' |')
o.append('')
# stage
o.append('### Worn kit at a stage (nearest inventory screen within 3,000 turns before the cutoff; ascenders / near-ascenders)\n')
G = A['groups']
o.append('| stage (n asc / near) | ' + ' | '.join(['magic resistance', 'reflection', 'speed item', 'free action ring', 'any dragon scale mail', 'life saving amulet', 'cloak of protection']) + ' |\n|---|' + '---|' * 7)
for st, v in A['stage'].items():
    x, y = v['asc'], v['near']
    cols = ['magic resistance', 'reflection', 'speed item (boots or blue DSM)', 'free action ring', 'any dragon scale mail', 'life saving amulet', 'cloak of protection']
    o.append(f"| {st} ({x['n']} / {y['n']}) | " + ' | '.join(f"{p(x[c], x['n'])} / {p(y[c], y['n'])}" for c in cols) + ' |')
o.append('')
# skills
o.append('### Skills at the end, by role (dumplog skill lists)\n')
o.append('| role | n asc / near | main weapon skill at Expert (asc / near) | two-weapon Skilled+ (asc / near) | skill slots unspent (asc / near) | most common artifact in hand (asc) |\n|---|---|---|---|---|---|')
names = {'Arc': 'Archeologist', 'Bar': 'Barbarian', 'Cav': 'Caveman', 'Hea': 'Healer', 'Kni': 'Knight', 'Mon': 'Monk', 'Pri': 'Priest', 'Ran': 'Ranger', 'Rog': 'Rogue', 'Sam': 'Samurai', 'Tou': 'Tourist', 'Val': 'Valkyrie', 'Wiz': 'Wizard'}
for r, ro in B['roles'].items():
    x, y = ro['ascended'], ro['near']
    def main(e):
        t = e['top_weapon']
        if not t: return '-'
        s, c = t[0]
        return f"{s} {e['exp_share'].get(s, 0)}%"
    def tw(e):
        d = e['twowep']; n = e['n']
        return p(d.get('Skilled', 0) + d.get('Expert', 0) + d.get('Master', 0), n) if n else '-'
    ar = ', '.join(f'{k} {v}' for k, v in x['artifacts'][:3])
    o.append(f"| {names.get(r, r)} | {x['n']} / {y['n']} | {main(x)} / {main(y)} | {tw(x)} / {tw(y)} | {x['unspent_share']}% / {y['unspent_share']}% | {ar} |")
o.append('')
T = B['overall']
o.append(f"Overall: two weapons wielded at the end {T['ascended']['two_weapon_active']}% of ascenders against {T['near']['two_weapon_active']}% of near-ascenders; two-weapon Skilled or better {T['ascended']['twowep_ge_skilled']}% against {T['near']['twowep_ge_skilled']}%; riding above Unskilled {T['ascended']['riding_gt_unskilled']}% against {T['near']['riding_gt_unskilled']}%; at least one skill at Expert {T['ascended']['expert_any']}% against {T['near']['expert_any']}%; unspent skill slots {T['ascended']['unspent']}% against {T['near']['unspent']}%.\n")
open('data/kitskills-tables.md', 'w').write('\n'.join(o))
print('\n'.join(o))
