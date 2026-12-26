#!/usr/bin/env python3
"""Enchantment, erodeproofing, dip and weapon-enchant events per game from raw message logs.
usage: armor_enchant_extract.py RAWDIR LEDGER OUT
Strings checked in read.c seffect_enchant_armor / wield.c chwepon / potion.c dip."""
import glob, json, os, re, sys, collections
raw, ledger, outf = sys.argv[1:4]
games = {}
for l in open(ledger):
    g = json.loads(l)
    games[(g['name'], g['start'])] = {'cls': g['cls'], 'files': [p['f'] for p in g['pieces']], 'role': g['role'], 'turns': g['turns']}
PAT = [
 ('arm_ench', re.compile(r'^Your (.+?) (?:glows|glow) (?:silver )?for a (while|moment)\.?')),
 ('arm_black', re.compile(r'^Your (.+?) (?:glows|glow) black for a (while|moment)')),
 ('arm_evap', re.compile(r'^Your (.+?) (?:violently )?(?:glows|glow|vibrates|vibrate)(?: silver| black)? for a while, then evaporates?|^Your (.+?) violently (?:glows|glow) (?:silver |black )?for a while, then')),
 ('arm_conf_good', re.compile(r'^Your (.+?) (?:is|are) covered by a shimmering golden (shield|layer)')),
 ('arm_conf_bad', re.compile(r'^Your (.+?) (?:is|are) covered by a mottled black glow')),
 ('asgood', re.compile(r'^Your (.+?) (?:looks?|feels?) as good as new')),
 ('wep_ench', re.compile(r'^Your (.+?) (?:glows|glow) blue for a (while|moment)')),
 ('wep_black', re.compile(r'^Your (.+?) (?:glows|glow) black for a (while|moment)')),
 ('wep_evap', re.compile(r'^Your (.+?) violently (?:glows|glow) (?:blue|black) for a while and then evaporates')),
 ('wep_confused', re.compile(r'^Your (.+?) (?:is|are) covered by a (?:shimmering golden|mottled black) (?:shield|glow)|^Your (.+?) is covered by a shimmering')),
 ('dip_bless', re.compile(r'^Your (.+?) glows? with a light blue aura')),
 ('dip_unc', re.compile(r'^Your (.+?) glows? with an amber aura')),
 ('read', re.compile(r'^As you read the scroll, it disappears|^The scroll disappears|^You read the scroll')),
 ('rcurse', re.compile(r'^You feel like someone is helping you|^You feel like you need some help|Your .* (?:softly )?(?:glow|glows) (?:with )?(?:an )?amber|You feel as if you need some help')),
 ('enchant_weapon_unarm', re.compile(r'^Your hands twitch|^Your hands itch')),
 ('greased', re.compile(r'^Your (.+?) (?:is|are) (?:now )?(?:covered with|slippery)|^You cover (?:your|the) .* with a thick layer of grease')),
 ('stripped', re.compile(r'^You finish taking off|^You were wearing')),
]
out = open(outf, 'w')
for key, g in games.items():
    ev = []
    seen = set()
    for pi, fn in enumerate(g['files']):
        f = os.path.join(raw, fn)
        if not os.path.exists(f): continue
        for l in open(f):
            try: e = json.loads(l)
            except: continue
            if e.get('k') != 'm' or e.get('t') is None or e['t'] > 300000: continue
            for sub in re.split(r'  +', e['x']):
                sub = sub.strip()
                for name, p in PAT:
                    m = p.match(sub) if name != 'rcurse' else p.search(sub)
                    if m:
                        k = (e['t'], name, sub[:40])
                        if k in seen: break
                        seen.add(k)
                        ev.append({'t': e['t'], 'd': e.get('d'), 'xl': e.get('xl'), 'k': name, 'x': sub[:110],
                                   'conf': 'Conf' in (e.get('cd') or []), 'blind': 'Blind' in (e.get('cd') or []), 'hallu': 'Hallu' in (e.get('cd') or []), 'ac': e.get('ac'), 'p': pi})
                        break
    out.write(json.dumps({'name': key[0], 'start': key[1], 'cls': g['cls'], 'role': g['role'], 'turns': g['turns'], 'ev': ev}, separators=(',', ':')) + '\n')
