#!/usr/bin/env python3
"""Role-group tables from the xlog cohort and the 954 dumplogs: counts, rates, race/alignment mix, end-state kit,
milestone turns, first wish. usage: rolegroups_static.py DUMPLOG_DIR OUT.json"""
import os, re, sys, json, collections, statistics
sys.path.insert(0, os.path.dirname(__file__))
from rolegroups_lib import *
DL, OUT = sys.argv[1], sys.argv[2]
C = cohort(); key = {(r['name'], r['starttime']): r for r in C}
res = {'groups': {g: rs for g, rs in GROUPS.items()}}

# 1. counts, rates, mix
cnt = {}
for g in GROUPS:
    rows = [r for r in C if r['grp'] == g]
    d = {}
    for k in ('asc', 'near', 'oth'):
        R = [r for r in rows if r['cls'] == k]
        d[k] = {'games': len(R), 'accounts': len({r['name'] for r in R}),
                'race': collections.Counter(r['race'] for r in R).most_common(),
                'align': collections.Counter(r['align0'] for r in R).most_common(),
                'gender': collections.Counter(r['gender0'] for r in R).most_common(),
                'roles': collections.Counter(r['role'] for r in R).most_common()}
    n = len(rows)
    byacc = collections.defaultdict(lambda: [0, 0, 0])
    for r in rows:
        byacc[r['name']][0] += 1; byacc[r['name']][1] += r['cls'] == 'asc'; byacc[r['name']][2] += r['cls'] in ('asc', 'near')
    U = list(byacc.values())
    d['games'] = n; d['asc_rate'] = d['asc']['games'] / n; d['deep_rate'] = (d['asc']['games'] + d['near']['games']) / n
    d['asc_rate_ci'] = boot(U, lambda s: sum(x[1] for x in s) / sum(x[0] for x in s))
    d['deep_rate_ci'] = boot(U, lambda s: sum(x[2] for x in s) / sum(x[0] for x in s))
    d['asc_per_100_deep'] = 100 * d['asc']['games'] / max(1, d['asc']['games'] + d['near']['games'])
    cnt[g] = d
res['counts'] = cnt
per_role = collections.defaultdict(lambda: collections.Counter())
for r in C: per_role[r['role']][r['cls']] += 1
res['per_role'] = {k: dict(v) for k, v in per_role.items()}

# 2. dumplog parse
MS = [('mines', r'entered the Gnomish Mines'), ('minetown', r'reached Mine Town'), ('soko', r'entered Sokoban'),
      ('luckstone', r"acquired the Mines' End luckstone"), ('sokoprize', r'acquired the Sokoban'), ('quest', r'entered Home 1, the Quest'),
      ('medusa', r'killed Medusa'), ('gehennom', r'entered Gehennom'), ('castle_wand', r'acquired the Wand of Wishing|wand of wishing'),
      ('bell', r'acquired the Bell of Opening'), ('candelabrum', r'acquired the Candelabrum'), ('book', r'acquired the Book of the Dead'),
      ('invocation', r'performed the invocation'), ('astral', r'entered the Astral Plane')]
def wishclass(t):
    t = t.lower()
    if 'dragon scale' in t: return 'dragon scale mail'
    if 'marker' in t: return 'magic marker'
    if 'cloak of magic resistance' in t or 'magic resistance' in t: return 'cloak of magic resistance'
    if 'speed boots' in t or 'boots' in t: return 'boots'
    if 'reflection' in t: return 'reflection item'
    if 'genocide' in t: return 'scrolls of genocide'
    if 'bag' in t or 'sack' in t: return 'bag'
    if 'gauntlets' in t: return 'gauntlets'
    if 'wand' in t: return 'wand'
    if 'ring' in t: return 'ring'
    if 'amulet' in t: return 'amulet'
    if 'figurine' in t or 'blessed' in t and 'scroll' in t: return 'scrolls'
    if any(w in t for w in ('sword', 'axe', 'dagger', 'bow', 'mace', 'lance', 'katana', 'artifact', 'excalibur', 'stormbringer', 'mjollnir')): return 'weapon'
    return 'other'
LV = {'Unskilled': 0, 'Basic': 1, 'Skilled': 2, 'Expert': 3, 'Master': 4, 'Grand Master': 5}
G = []
for fn in os.listdir(DL):
    m = re.match(r'^(.*)\.(\d{9,10})\.txt$', fn)
    if not m: continue
    r = key.get((m.group(1), m.group(2)))
    if not r or r['cls'] == 'oth': continue
    t = open(os.path.join(DL, fn), errors='replace').read()
    inv = t.split('Inventory:')[1].split('\n\n')[0] if 'Inventory:' in t else ''
    cont = ''
    for blk in re.findall(r'Contents of the [^\n]*:\n((?:  [^\n]*\n)+)', t): cont += blk
    items = [mm.group(1) for mm in (re.match(r'^\s+[A-Za-z] - (.*)$', l) for l in inv.split('\n')) if mm]
    worn = [i for i in items if re.search(r'\((being worn|on (left|right) hand)', i)]
    allitems = items + [l.strip() for l in cont.split('\n') if l.strip()]
    attrs = set(re.findall(r'^ (You (?:were|had|could|saw) [^\n]*?)\.$', t.split('Final Attributes:')[1].split('\n\n')[0] if 'Final Attributes:' in t else '', re.M))
    ev = {}; wishes = []
    i = t.find('Major events:')
    if i >= 0:
        for l in t[i:].splitlines()[2:]:
            mm = re.match(r'\s*(\d+): (.*)', l)
            if not mm:
                if not l.strip(): break
                continue
            for k, p in MS:
                if k not in ev and re.search(p, mm.group(2)): ev[k] = int(mm.group(1))
            w = re.search(r'wish - "([^"]*)"|wished for "([^"]*)"', mm.group(2))
            if w: wishes.append((int(mm.group(1)), (w.group(1) if w.group(1) is not None else w.group(2)) or ''))
    wield = re.findall(r'^\s*\w - (.+?) \(weapon in (?:left |right )?hands?\)', t, re.M) + re.findall(r'^\s*\w - (.+?) \(wielded in (?:left|right) hand\)', t, re.M) + re.findall(r'^\s*\w - (.+?) \(wielded\)', t, re.M)
    alt = bool(re.search(r'\(alternate weapon', t))
    two = 'You were wielding two weapons at once.' in t
    sk = dict((mm.group(1).strip(), mm.group(2)) for mm in re.finditer(r'^   ([a-z -]+?)\s+\[(\w+)\]', t, re.M))
    ac = re.search(r'armor class was (-?\d+)', t); xl = re.search(r'a level (\d+)', t)
    hp = re.search(r'You had (\d+) out of (\d+) hit points', t)
    low = lambda *p: any(re.search(x, i) for i in allitems for x in p)
    lw = lambda *p: any(re.search(x, i) for i in worn for x in p)
    G.append({'name': r['name'], 'grp': r['grp'], 'role': r['role'], 'cls': r['cls'], 'turns': int(r['turns']), 'ev': ev,
        'wishes': wishes, 'wield': wield, 'alt': alt, 'two': two, 'ac': int(ac.group(1)) if ac else None, 'xl': int(xl.group(1)) if xl else None,
        'maxhp': int(hp.group(2)) if hp else None, 'two_skill': sk.get('two weapon combat'),
        'f': {'very_fast': 'You were very fast' in attrs, 'mr_attr': 'You were magic-protected' in attrs, 'reflection': 'You had reflection' in attrs,
              'free_action': 'You had free action' in attrs, 'see_invis': ('You saw invisible' in attrs) or ('You would have seen invisible when not blind' in attrs),
              'disint': 'You were disintegration resistant' in attrs, 'tele_ctl': 'You had teleport control' in attrs,
              'speed_boots': lw(r'speed boots'), 'gauntlets_power': lw(r'gauntlets of power'), 'dsm': lw(r'dragon scale mail'),
              'dsm_gray': lw(r'gray dragon scale mail'), 'dsm_silver': lw(r'silver dragon scale mail'), 'scales': lw(r'dragon scales'),
              'cloak_mr': lw(r'cloak of magic resistance'), 'shield_refl': lw(r'shield of reflection'), 'amulet_refl': lw(r'amulet of reflection'),
              'helm_brill': lw(r'helm of brilliance'), 'life_saving_worn': lw(r'amulet of life saving'), 'boh': low(r'bag of holding'),
              'holy_water': low(r'potions? of holy water'), 'wand_poly': low(r'wand of polymorph'), 'marker': low(r'magic marker'),
              'wishing_wand': low(r'wand of wishing'), 'luckstone': low(r'luckstone'), 'unihorn': low(r'unicorn horn'),
              'excalibur': low(r'Excalibur'), 'two_weapon': two, 'alt_weapon': alt, 'bag_any': low(r'bag of (holding|tricks)|sack|oilskin|bag')}})
res['n_dumplogs'] = collections.Counter(g['cls'] for g in G)
def share_cell(rows, pred):
    U = collections.defaultdict(list)
    for g in rows: U[g['name']].append(1 if pred(g) else 0)
    U = list(U.values()); n = sum(len(u) for u in U)
    st = lambda s: sum(sum(u) for u in s) / sum(len(u) for u in s)
    return {'n': n, 'acc': len(U), 'p': sum(sum(u) for u in U) / n if n else None, 'ci': boot(U, st) if n else None}
FEATS = ['very_fast', 'mr_attr', 'reflection', 'free_action', 'see_invis', 'disint', 'tele_ctl', 'speed_boots', 'gauntlets_power', 'dsm', 'dsm_gray', 'dsm_silver',
         'cloak_mr', 'shield_refl', 'amulet_refl', 'helm_brill', 'boh', 'holy_water', 'wand_poly', 'marker', 'wishing_wand', 'luckstone', 'unihorn', 'excalibur', 'two_weapon', 'alt_weapon']
kit = {}
for g in list(GROUPS) + ['All']:
    kit[g] = {}
    for k in ('asc', 'near'):
        rows = [x for x in G if x['cls'] == k and (g == 'All' or x['grp'] == g)]
        kit[g][k] = {'n': len(rows), 'acc': len({x['name'] for x in rows}),
                     'feat': {f: share_cell(rows, lambda x, f=f: x['f'][f]) for f in FEATS}}
        for nm, fn in (('ac', lambda x: x['ac']), ('xl', lambda x: x['xl']), ('maxhp', lambda x: x['maxhp'])):
            v = sorted(fn(x) for x in rows if fn(x) is not None)
            kit[g][k][nm] = [v[len(v) // 4], v[len(v) // 2], v[3 * len(v) // 4]] if v else None
        # weapons
        wn = collections.Counter(); en = []
        for x in rows:
            if x['wield']:
                w = x['wield'][0]
                e = re.search(r'([+-]\d+)', w)
                base = re.sub(r'^(?:the |a |an )?(?:blessed |uncursed |cursed |rustproof |fireproof |rotproof |greased |thoroughly |very |fixed |erodeproof )*(?:[+-]\d+ )?', '', w)
                base = re.sub(r'\s*\(.*$', '', base)
                wn[base[:28]] += 1
                if e: en.append(int(e.group(1)))
        kit[g][k]['weapons'] = wn.most_common(8); kit[g][k]['wield_enchant_mean'] = sum(en) / len(en) if en else None
        kit[g][k]['wield_enchant_n'] = len(en)
        kit[g][k]['two_skill'] = collections.Counter(x['two_skill'] for x in rows).most_common()
res['kit'] = kit

# milestone turns by group
mil = {}
for g in list(GROUPS) + ['All']:
    mil[g] = {}
    for k in ('asc', 'near'):
        rows = [x for x in G if x['cls'] == k and (g == 'All' or x['grp'] == g)]
        mil[g][k] = {}
        for m in [a for a, _ in MS] + ['end']:
            U = collections.defaultdict(list)
            for x in rows:
                v = x['turns'] if m == 'end' else x['ev'].get(m)
                if v is not None: U[x['name']].append(v)
            allv = sorted(v for u in U.values() for v in u)
            if not allv: continue
            U2 = list(U.values())
            st = lambda s: statistics.median([v for u in s for v in u])
            mil[g][k][m] = {'n': len(allv), 'acc': len(U2), 'med': statistics.median(allv), 'q1': allv[len(allv) // 4], 'q3': allv[3 * len(allv) // 4],
                            'ci': boot(U2, st)}
res['milestones'] = mil

# first wish by group
fw = {}
for g in list(GROUPS) + ['All']:
    fw[g] = {}
    for k in ('asc', 'near'):
        rows = [x for x in G if x['cls'] == k and (g == 'All' or x['grp'] == g)]
        c1 = collections.Counter(); c2 = collections.Counter(); nw = []; nwish_games = 0
        for x in rows:
            nw.append(len(x['wishes']))
            if x['wishes']: nwish_games += 1; c1[wishclass(x['wishes'][0][1])] += 1
            if len(x['wishes']) > 1: c2[wishclass(x['wishes'][1][1])] += 1
        fw[g][k] = {'games': len(rows), 'with_wish': nwish_games, 'first': c1.most_common(), 'second': c2.most_common(), 'mean_wishes': sum(nw) / len(nw) if nw else None,
                    'first_turn_med': statistics.median([x['wishes'][0][0] for x in rows if x['wishes']]) if nwish_games else None}
res['first_wish'] = fw
json.dump(res, open(OUT, 'w'), indent=1, default=str)
print('ok', res['n_dumplogs'])
