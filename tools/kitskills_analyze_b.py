#!/usr/bin/env python3
"""Skills and weapons by role from dumplog skill lists.

usage: kitskills_analyze_b.py DUMP_JSON U_INIT_C OUT_JSON
Skill caps per role are parsed from the Skill_X tables in u_init.c (5.0).
"""
import json, re, sys, collections, random, statistics as st
dumpf, uinit, outf = sys.argv[1:4]
DUMP = json.load(open(dumpf))
LV = {'Unskilled': 1, 'Basic': 2, 'Skilled': 3, 'Expert': 4, 'Master': 5, 'Grand Master': 6}
CAP = {'P_ISRESTRICTED': 0, 'P_UNSKILLED': 1, 'P_BASIC': 2, 'P_SKILLED': 3, 'P_EXPERT': 4, 'P_MASTER': 5, 'P_GRAND_MASTER': 6}
ROLEMAP = {'A': 'Arc', 'B': 'Bar', 'C': 'Cav', 'H': 'Hea', 'K': 'Kni', 'Mon': 'Mon', 'P': 'Pri', 'R': 'Rog', 'Ran': 'Ran', 'S': 'Sam', 'T': 'Tou', 'V': 'Val', 'W': 'Wiz'}
SK = {'P_DAGGER': 'dagger', 'P_KNIFE': 'knife', 'P_AXE': 'axe', 'P_PICK_AXE': 'pick-axe', 'P_SHORT_SWORD': 'short sword', 'P_BROAD_SWORD': 'broadsword',
      'P_LONG_SWORD': 'long sword', 'P_TWO_HANDED_SWORD': 'two-handed sword', 'P_SABER': 'saber', 'P_CLUB': 'club', 'P_MACE': 'mace',
      'P_MORNING_STAR': 'morning star', 'P_FLAIL': 'flail', 'P_HAMMER': 'hammer', 'P_QUARTERSTAFF': 'quarterstaff', 'P_POLEARMS': 'polearms',
      'P_SPEAR': 'spear', 'P_TRIDENT': 'trident', 'P_LANCE': 'lance', 'P_BOW': 'bow', 'P_SLING': 'sling', 'P_CROSSBOW': 'crossbow', 'P_DART': 'dart',
      'P_SHURIKEN': 'shuriken', 'P_BOOMERANG': 'boomerang', 'P_WHIP': 'whip', 'P_UNICORN_HORN': 'unicorn horn',
      'P_ATTACK_SPELL': 'attack spells', 'P_HEALING_SPELL': 'healing spells', 'P_DIVINATION_SPELL': 'divination spells', 'P_ENCHANTMENT_SPELL': 'enchantment spells',
      'P_CLERIC_SPELL': 'clerical spells', 'P_ESCAPE_SPELL': 'escape spells', 'P_MATTER_SPELL': 'matter spells', 'P_RIDING': 'riding',
      'P_TWO_WEAPON_COMBAT': 'two weapon combat', 'P_BARE_HANDED_COMBAT': 'bare handed combat', 'P_MARTIAL_ARTS': 'martial arts'}
CAPS = {}
src = open(uinit).read()
for m in re.finditer(r'static const struct def_skill Skill_(\w+)\[\] = \{(.*?)\n\};', src, re.S):
    r = ROLEMAP.get(m.group(1))
    if not r: continue
    CAPS[r] = {}
    for a, b in re.findall(r'\{\s*(P_\w+),\s*(P_\w+)\s*\}', m.group(2)):
        if a in SK: CAPS[r][SK[a]] = CAP.get(b)
random.seed(3)
def pct(a, b): return round(100 * a / b) if b else None
res = {'caps': CAPS}
# skills naming: martial arts appears as 'martial arts' in dumplog for Monk/Samurai; bare handed otherwise
by = collections.defaultdict(list)
for r in DUMP: by[(r['role'], r['kind'])].append(r)
roles = sorted({r['role'] for r in DUMP})
out = {}
for role in roles:
    o = {}
    for kind in ('ascended', 'near'):
        D = by.get((role, kind), [])
        n = len(D)
        entry = dict(n=n)
        sk_exp = collections.Counter(); sk_cap = collections.Counter(); sk_lv = collections.defaultdict(list)
        nexp = []; unspent = 0; top = collections.Counter(); wield = collections.Counter(); art = collections.Counter(); twowep = collections.Counter()
        spell = collections.defaultdict(collections.Counter)
        for r in D:
            sk = r['skills']
            caps = CAPS.get(role, {})
            e = 0
            best = None
            for s, lv in sk.items():
                l = LV.get(lv, 0)
                sk_lv[s].append(l)
                if l >= 4: sk_exp[s] += 1; e += 1
                cp = caps.get(s)
                if cp and l >= cp and cp >= 2: sk_cap[s] += 1
            nexp.append(e)
            # main weapon skill = highest-level weapon skill (ties: broken by order of cap)
            wskills = [(LV.get(l, 0), s) for s, l in sk.items() if s in caps and s not in ('riding', 'two weapon combat', 'bare handed combat', 'martial arts') and 'spells' not in s]
            if wskills:
                mx = max(w[0] for w in wskills); best = sorted(s for l, s in wskills if l == mx)[0]
                if mx >= 3: top[best] += 1
            if any('could have enhanced' in x for x in r['status']): unspent += 1
            tw = sk.get('two weapon combat'); 
            if tw: twowep[tw] += 1
            for s in sk:
                if 'spells' in s: spell[s][sk[s]] += 1
            # wielded at end
            w = [x for x in r['status'] if x.startswith('You were wielding') or x.startswith('You were empty') or x.startswith('You were bare')]
            if w: wield[w[0].replace('You were ', '')[:40]] += 1
            for it in r['inv']:
                if re.search(r'\((?:weapon in (?:hand|right hand|left hand)|wielded(?: in (?:right|left) hand)?)\)', it) or 'alternate weapon' in it:
                    m = re.search(r'(Excalibur|Mjollnir|Magicbane|Grayswandir|Stormbringer|Frost Brand|Fire Brand|Snickersnee|Cleaver|Sting|Orcrist|Vorpal Blade|Sunsword|Dragonbane|Werebane|Trollsbane|Ogresmasher|Demonbane|Giantslayer|Skullcrusher|Sceptre of Might|Tsurugi of Muramasa|Longbow of Diana|Master Key of Thievery|Reaper|Dragonbane|Cleaver|Mjollnir)', it)
                    if m: art[m.group(1)] += 1; break
        entry.update(exp_share={s: pct(sk_exp[s], n) for s in sk_exp if pct(sk_exp[s], n) >= 10},
                     cap_share={s: pct(sk_cap[s], n) for s in sk_cap if pct(sk_cap[s], n) >= 10},
                     n_expert_med=st.median(nexp) if nexp else None, unspent_share=pct(unspent, n), top_weapon=top.most_common(4),
                     wield=wield.most_common(5), artifacts=art.most_common(6), twowep=dict(twowep),
                     spells={s: dict(c) for s, c in spell.items()})
        o[kind] = entry
    out[role] = o
res['roles'] = out
# overall: skill slots: games with unspent, expert counts, riding, martial arts
tot = {}
for kind in ('ascended', 'near'):
    D = [r for r in DUMP if r['kind'] == kind]
    tot[kind] = dict(n=len(D), unspent=pct(sum(1 for r in D if any('could have enhanced' in x for x in r['status'])), len(D)),
                     two_weapon_active=pct(sum(1 for r in D if any('two weapons' in x for x in r['status'])), len(D)),
                     twowep_ge_skilled=pct(sum(1 for r in D if LV.get(r['skills'].get('two weapon combat'), 0) >= 3), len(D)),
                     riding_gt_unskilled=pct(sum(1 for r in D if LV.get(r['skills'].get('riding'), 0) >= 2), len(D)),
                     expert_any=pct(sum(1 for r in D if any(LV.get(l, 0) >= 4 for l in r['skills'].values())), len(D)))
res['overall'] = tot
json.dump(res, open(outf, 'w'), indent=1, default=str)
print('ok')
