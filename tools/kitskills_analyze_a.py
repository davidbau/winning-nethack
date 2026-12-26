#!/usr/bin/env python3
"""Intrinsics and resistance kit by stage.

usage: kitskills_analyze_a.py ACQ_JSONL WEAR_JSON DUMP_JSON MILESTONES LVL OUT_JSON
Prints tables; writes OUT_JSON.  All counts are lower bounds (partial recordings, inventory screens).
"""
import json, os, re, sys, random, statistics as st, collections, bisect
acqf, wearf, dumpf, msf, lvlf, outf = sys.argv[1:7]
random.seed(7)
ACQ = {g['name'] + '|' + g['start']: g for g in map(json.loads, open(acqf))}
WEAR = json.load(open(wearf))
DUMP = json.load(open(dumpf))
MS = collections.defaultdict(dict)
for l in open(msf):
    r = json.loads(l)
    MS[r['game']].setdefault(r['tag'], r['t'])
CASTLE = {}
for l in open(lvlf):
    r = json.loads(l)
    if r.get('stage') == 'Castle':
        CASTLE[r['game']] = min(CASTLE.get(r['game'], 10**9), r['t'])

def q(xs, p):
    xs = sorted(x for x in xs if x is not None)
    if not xs: return None
    i = (len(xs) - 1) * p; lo = int(i); hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)
def med(xs): return q(xs, .5)
def acct_boot(items, stat, n=400):
    """items: list of (account, value); resample accounts; stat(list of values)"""
    by = collections.defaultdict(list)
    for a, v in items: by[a].append(v)
    accts = list(by)
    if len(accts) < 3: return None
    vals = []
    for _ in range(n):
        s = [v for a in random.choices(accts, k=len(accts)) for v in by[a]]
        x = stat(s)
        if x is not None: vals.append(x)
    vals.sort()
    return (vals[int(.05 * len(vals))], vals[int(.95 * len(vals)) - 1]) if vals else None

# ---------- (1) first intrinsic ----------
EAT = {'fire_res', 'sleep_res', 'cold_res', 'disint_res', 'shock_res', 'poison_res_eat', 'teleportitis', 'tele_control_eat', 'telepathy'}
ROLE = {k for k in ('role_fast', 'role_stealth', 'role_warning', 'role_search', 'role_telectl', 'role_poison', 'role_fire', 'role_cold', 'role_shock')}
OTHER = {'speed_natural', 'speed_dsm'}
NAMES = {'fire_res': 'fire resistance', 'sleep_res': 'sleep resistance', 'cold_res': 'cold resistance', 'disint_res': 'disintegration resistance',
         'shock_res': 'shock resistance', 'poison_res_eat': 'poison resistance', 'teleportitis': 'teleportitis', 'tele_control_eat': 'teleport control',
         'telepathy': 'telepathy', 'speed_natural': 'intrinsic speed (potion or wand)', 'speed_dsm': 'speed (blue dragon armor or wand)'}
def source(e):
    ctx = ' | '.join(e[4][-5:]) + ' | ' + e[5]
    low = ctx.lower()
    m = re.search(r'(?:the|a|an|this|that|your)? ?([a-z][a-z \-\']{2,28}?) corpse', low)
    if 'tin' in low and ('consume' in low or 'open' in low or 'smells' in low): 
        m2 = re.search(r'you consume (?:[a-z\- ]*?)([a-z ]+?)\.', low)
        return 'tin'
    if 'dressing maneuver' in low or 'now wearing' in low: return 'worn armor'
    if 'corpse' in low or 'you finish eating' in low or 'tastes' in low or 'you resume your meal' in low: return 'corpse'
    if 'consume' in low or 'glob' in low: return 'tin or glob'
    if 'zap' in low or 'wand' in low or 'direction' in low: return 'wand'
    if 'potion' in low or 'drink' in low or 'quaff' in low: return 'potion'
    if 'ring' in low or 'conflict' in low: return 'ring (eaten)'
    return 'unknown'
def corpse_name(e):
    ctx = ' | '.join(e[4][-5:]) + ' | ' + e[5]
    m = re.findall(r'(?:eating|eat|here|see here|this|the|a|an) ?(?:partly eaten )?([A-Za-z][A-Za-z \-\']{2,26}?) corpse', ctx)
    return m[-1].strip().lower() if m else None

first = {'asc': [], 'near': []}
rows = {}
for key, g in ACQ.items():
    evs = [e for e in g['events'] if e[3] in EAT or e[3] in OTHER]
    evs.sort(key=lambda e: e[0])
    role_evs = sorted([e for e in g['events'] if e[3] in ROLE], key=lambda e: e[0])
    rows[key] = dict(cls=g['cls'], role=g['role'], from_start=(g['piece_first'] is not None and g['piece_first'] <= 300),
                     first=evs[0] if evs else None, seq=[e[3] for e in evs], evs=evs, role_first=role_evs[0] if role_evs else None)

def summarize(cls, fs=None):
    R = [(k, r) for k, r in rows.items() if r['cls'] == cls and (fs is None or r['from_start'] == fs)]
    ever = [(k, r) for k, r in R if r['first']]
    out = dict(n=len(R), n_with=len(ever))
    ts = [r['first'][0] for k, r in ever]
    out['first_turn_med'] = med(ts); out['q1'] = q(ts, .25); out['q3'] = q(ts, .75)
    out['ci'] = acct_boot([(k.split('|')[0], r['first'][0]) for k, r in ever], med)
    out['xl_med'] = med([r['first'][2] for k, r in ever if r['first'][2]])
    out['dlvl_med'] = med([r['first'][1] for k, r in ever if r['first'][1]])
    out['by_key'] = collections.Counter(r['first'][3] for k, r in ever).most_common()
    out['by_source'] = collections.Counter(source(r['first']) for k, r in ever).most_common()
    cn = collections.Counter(corpse_name(r['first']) for k, r in ever if source(r['first']) in ('corpse',))
    out['corpses'] = cn.most_common(8)
    for T in (1000, 2000, 5000, 10000, 15000):
        out['by_%d' % T] = sum(1 for k, r in R if r['first'] and r['first'][0] <= T)
    return out
S = {}
for cls in ('asc', 'near'):
    S[cls + '_all'] = summarize(cls); S[cls + '_start'] = summarize(cls, True)
# any acquisition by key (games observed with each, all pieces)
bykey = {}
for cls in ('asc', 'near'):
    c = collections.defaultdict(set); t = collections.defaultdict(list)
    for k, r in rows.items():
        if r['cls'] != cls: continue
        for e in r['evs']:
            if e[3] not in c or True:
                c[e[3]].add(k)
        seen = set()
        for e in r['evs']:
            if e[3] not in seen: seen.add(e[3]); t[e[3]].append((k.split('|')[0], e[0], e[2], e[1]))
    n = sum(1 for r in rows.values() if r['cls'] == cls)
    bykey[cls] = {k: dict(games=len(v), share=round(len(v) / n, 3), med_turn=med([x[1] for x in t[k]]), med_xl=med([x[2] for x in t[k] if x[2]]),
                          med_dlvl=med([x[3] for x in t[k] if x[3]])) for k, v in c.items()}
S['bykey'] = bykey
# order of arrival: first two distinct intrinsics
pairs = collections.Counter(); 
for k, r in rows.items():
    seq = []
    for s in r['seq']:
        if s not in seq: seq.append(s)
    if len(seq) >= 2: pairs[(seq[0], seq[1])] += 1
S['pairs'] = [(a, b, n) for (a, b), n in pairs.most_common(12)]
# rank by median turn for each intrinsic
S['role_first'] = {cls: collections.Counter(r['role_first'][3] for r in rows.values() if r['cls'] == cls and r['role_first']).most_common() for cls in ('asc', 'near')}
# first worn resistance item
RES = ['MR cloak', 'gray DSM', 'Magicbane', 'silver DSM', 'shield of reflection', 'amulet of reflection', 'speed boots', 'blue DSM', 'green DSM', 'red DSM',
       'white DSM', 'orange DSM', 'black DSM', 'yellow DSM', 'ring of free action', 'ring of see invisible', 'helm of telepathy', 'amulet of ESP',
       'ring of fire resistance', 'ring of cold resistance', 'ring of shock resistance', 'ring of poison resistance', 'amulet of life saving']
fw = {'asc': [], 'near': []}; fw_start = {'asc': [], 'near': []}
for key, w in WEAR.items():
    if not w['snaps']: continue
    for sn in w['snaps']:
        hit = [t for t in sn[4] if t in RES and not (w['role'] == 'Wiz' and t == 'MR cloak')]
        if hit:
            rec = (key.split('|')[0], sn[0], sn[2], sn[1], hit)
            fw[w['cls']].append(rec)
            if ACQ[key]['piece_first'] is not None and ACQ[key]['piece_first'] <= 300: fw_start[w['cls']].append(rec)
            break
S['first_worn'] = {cls: dict(n_games=sum(1 for w in WEAR.values() if w['cls'] == cls and w['snaps']), n_with=len(fw[cls]),
                             med_turn=med([r[1] for r in fw[cls]]), med_xl=med([r[2] for r in fw[cls]]), med_dlvl=med([r[3] for r in fw[cls]]),
                             items=collections.Counter(h for r in fw[cls] for h in r[4][:1]).most_common(10)) for cls in fw}
S['first_worn_start'] = {cls: dict(n_with=len(fw_start[cls]), med_turn=med([r[1] for r in fw_start[cls]]),
                                   q1=q([r[1] for r in fw_start[cls]], .25), q3=q([r[1] for r in fw_start[cls]], .75),
                                   items=collections.Counter(h for r in fw_start[cls] for h in r[4][:1]).most_common(8)) for cls in fw_start}

# ---------- (2) kit by stage from inventory snapshots ----------
GROUPS = {
 'magic resistance': ['MR cloak', 'gray DSM', 'Magicbane'],
 'reflection': ['silver DSM', 'shield of reflection', 'amulet of reflection'],
 'speed item (boots or blue DSM)': ['speed boots', 'blue DSM'],
 'free action ring': ['ring of free action'],
 'see invisible ring': ['ring of see invisible'],
 'telepathy item': ['helm of telepathy', 'amulet of ESP'],
 'life saving amulet': ['amulet of life saving'],
 'any dragon scale mail': ['gray DSM', 'silver DSM', 'blue DSM', 'green DSM', 'red DSM', 'white DSM', 'orange DSM', 'black DSM', 'yellow DSM'],
 'levitation source': ['ring of levitation', 'levitation boots'],
 'teleport control ring': ['ring of teleport control'],
 'regeneration ring': ['ring of regeneration'],
 'cloak of protection': ['cloak of protection'],
}
def state_at(w, C, win=3000):
    sn = w['snaps']; ts = [s[0] for s in sn]
    i = bisect.bisect_right(ts, C) - 1
    if i < 0 or C - sn[i][0] > win: return None
    return set(sn[i][4])
def stage_table(cutfn, label):
    out = {}
    for cls in ('asc', 'near'):
        den = 0; num = collections.Counter()
        for key, w in WEAR.items():
            if w['cls'] != cls or not w['snaps']: continue
            C = cutfn(key)
            if C is None: continue
            s = state_at(w, C)
            if s is None: continue
            den += 1
            for gname, tags in GROUPS.items():
                if any(t in s for t in tags): num[gname] += 1
        out[cls] = dict(n=den, **{g: num[g] for g in GROUPS})
    return out
STAGE = {}
for C in (5000, 15000, 25000, 35000):
    STAGE['turn %d' % C] = stage_table(lambda k, C=C: C if WEAR[k]['turns'] >= C else None, C)
STAGE['at Medusa kill'] = stage_table(lambda k: MS.get(k, {}).get('medusa'), 'medusa')
STAGE['at Castle arrival'] = stage_table(lambda k: CASTLE.get(k), 'castle')
STAGE['at entering Gehennom'] = stage_table(lambda k: MS.get(k, {}).get('entered_gehennom'), 'geh')
S['stage'] = STAGE; S['groups'] = list(GROUPS)

# ---------- (3) end state from dumplogs ----------
END = {'very fast': r'You were very fast\.', 'fast (not very)': r'You were fast\.', 'magic resistance': r'magic-protected', 'reflection': r'You had reflection',
       'free action': r'free action', 'see invisible': r'You saw invisible|You would have seen invisible', 'poison resistance': r'poison resistant',
       'cold resistance': r'cold resistant', 'fire resistance': r'fire resistant', 'shock resistance': r'shock resistant',
       'sleep resistance': r'sleep resistant', 'disintegration resistance': r'disintegration resistant', 'telepathy': r'telepathic',
       'warning': r'You were warned', 'stealth': r'stealthy', 'teleport control': r'teleport control', 'searching': r'automatic searching',
       'regeneration': r'You regenerated', 'life saving amulet': r'Your life would have been saved', 'drain resistance': r'level-drain resistant',
       'conflict': r'caused conflict', 'polymorph control': r'polymorph control', 'slow digestion': r'slower digestion', 'levitation/water walking': r'walk on water|levitat',
       'half physical damage': r'half physical damage', 'half spell damage': r'half spell damage', 'protection (spell/prayer)': r'You were protected\.'}
ENDT = {}
for kind in ('ascended', 'near'):
    D = [r for r in DUMP if r['kind'] == kind and r['attrs']]
    c = {k: sum(1 for r in D if any(re.search(p, a) for a in r['attrs'])) for k, p in END.items()}
    ENDT[kind] = dict(n=len(D), **c)
S['end'] = ENDT
# end state by role group
RG = {'Fighters': ['Val', 'Sam', 'Bar', 'Kni', 'Cav', 'Mon'], 'Casters': ['Wiz', 'Pri'], 'Skirmishers': ['Rog', 'Ran'], 'Weak starts': ['Tou', 'Arc', 'Hea']}
S['end_by_group'] = {}
for g, rs in RG.items():
    S['end_by_group'][g] = {}
    for kind in ('ascended', 'near'):
        D = [r for r in DUMP if r['kind'] == kind and r['attrs'] and r['role'] in rs]
        S['end_by_group'][g][kind] = dict(n=len(D), **{k: sum(1 for r in D if any(re.search(p, a) for a in r['attrs'])) for k, p in END.items()})
json.dump(S, open(outf, 'w'), indent=1, default=str)
print('written', outf)
