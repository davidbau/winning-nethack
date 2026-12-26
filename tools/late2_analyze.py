#!/usr/bin/env python3
"""Analyse the late-game tables.

usage: late2_analyze.py LATE2DIR TIMELINE_JSON OUT_JSON
LATE2DIR holds events.jsonl, lvl.jsonl, cov.json, milestones.jsonl (late2_detect.py, late2_milestones.py).
Writes OUT_JSON with sections: timeline (full-game dumplog livelog), deaths, stage_entry, detectors, traverse, levels.
Account resampling: 600 bootstrap draws over accounts for every ratio; ratios are asc/near with 90% intervals.
"""
import json, os, sys, collections, random, statistics as st, re, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from late2_detect import stage_of, DETECTORS

random.seed(7)
D = sys.argv[1]; TL = json.load(open(sys.argv[2])); OUT = sys.argv[3]
EV = [json.loads(l) for l in open(os.path.join(D, 'events.jsonl'))]
LV = [json.loads(l) for l in open(os.path.join(D, 'lvl.jsonl'))]
COV = json.load(open(os.path.join(D, 'cov.json')))
MS = [json.loads(l) for l in open(os.path.join(D, 'milestones.jsonl'))]
KINDS = ('ascended', 'near')


def q(v, ps=(0.25, 0.5, 0.75)):
    v = sorted(x for x in v if x is not None)
    if not v: return None
    return [v[min(len(v) - 1, int(p * len(v)))] for p in ps]


def med(v):
    v = [x for x in v if x is not None]
    return st.median(v) if v else None


def evt(g, tag):
    for e in g['ev']:
        if e[1] == tag: return e[0]
    return None


out = {}

# ------------------------------------------------------------------ A. full-game timeline (all dumplog games)
games = TL
MIL = ['entered_gehennom', 'candelabrum', 'book', 'bell', 'invocation', 'priest', 'amulet', 'planes', 'plane_earth', 'plane_air',
       'plane_fire', 'plane_water', 'astral', 'ascended']
tl = {'n_games': {k: sum(1 for g in games.values() if g['kind'] == k) for k in KINDS}}
tl['reached'] = {}
for k in KINDS:
    gs = [g for g in games.values() if g['kind'] == k]
    ent = [g for g in gs if evt(g, 'entered_gehennom') is not None]
    tl['reached'][k] = {'games': len(gs), 'entered_gehennom': len(ent)}
    for m in MIL[1:]:
        tl['reached'][k][m] = sum(1 for g in ent if evt(g, m) is not None)
    for pr in ('asmodeus', 'juiblex', 'baalzebub', 'orcus', 'yeenoghu', 'demogorgon', 'dispater', 'geryon'):
        tl['reached'][k]['killed_' + pr] = sum(1 for g in ent if evt(g, 'killed_' + pr) is not None)
    tl['reached'][k]['vlad'] = sum(1 for g in ent if evt(g, 'vlad') is not None)
    tl['reached'][k]['wizard_kill'] = sum(1 for g in ent if evt(g, 'wizard_kill') is not None)
    tl['reached'][k]['rider_kill'] = sum(1 for g in ent if evt(g, 'rider_kill') is not None)
# milestone turn quartiles
tl['turn_q'] = {}
for k in KINDS:
    tl['turn_q'][k] = {}
    for m in MIL + ['vlad', 'killed_asmodeus', 'killed_juiblex', 'killed_baalzebub', 'killed_orcus', 'killed_yeenoghu', 'wizard_kill']:
        v = [evt(g, m) for g in games.values() if g['kind'] == k and evt(g, m) is not None]
        tl['turn_q'][k][m] = {'n': len(v), 'q': q(v)}
# durations
PAIRS = [('entered_gehennom', 'candelabrum'), ('entered_gehennom', 'book'), ('entered_gehennom', 'invocation'), ('candelabrum', 'book'),
         ('book', 'invocation'), ('invocation', 'amulet'), ('amulet', 'planes'), ('planes', 'astral'), ('astral', 'ascended'),
         ('entered_gehennom', 'amulet'), ('entered_gehennom', 'astral')]
tl['durations'] = {}
for k in KINDS:
    tl['durations'][k] = {}
    for a, b in PAIRS:
        v = [evt(g, b) - evt(g, a) for g in games.values() if g['kind'] == k and evt(g, a) is not None and evt(g, b) is not None]
        tl['durations'][k][a + '->' + b] = {'n': len(v), 'q': q(v)}
# order of the four main lairs among games that killed >= 2 of them
order = collections.Counter(); first = collections.Counter()
for g in games.values():
    ks = [(evt(g, 'killed_' + p), p) for p in ('asmodeus', 'juiblex', 'baalzebub', 'orcus') if evt(g, 'killed_' + p) is not None]
    if len(ks) >= 2:
        ks.sort(); first[ks[0][1]] += 1
tl['first_of_four_lairs'] = dict(first)
# wizard / rider kill counts
tl['wizard_kills_per_game'] = {k: dict(collections.Counter(min(8, sum(1 for e in g['ev'] if e[1] == 'wizard_kill'))
                                                           for g in games.values() if g['kind'] == k and evt(g, 'entered_gehennom') is not None))
                               for k in KINDS}
tl['rider_kills_per_game'] = {k: dict(collections.Counter(min(10, sum(1 for e in g['ev'] if e[1] == 'rider_kill'))
                                                          for g in games.values() if g['kind'] == k and evt(g, 'astral') is not None))
                              for k in KINDS}
# lifesaving by stage (livelog turn windows)
STG = ['Castle/above', 'Gehennom pre-invocation', 'Sanctum/invocation to Amulet', 'Climb with Amulet', 'Planes', 'Astral']


def stage_at(g, t):
    eg = evt(g, 'entered_gehennom'); inv = evt(g, 'invocation'); am = evt(g, 'amulet'); pl = evt(g, 'planes'); a = evt(g, 'astral')
    if a is not None and t >= a: return 'Astral'
    if pl is not None and t >= pl: return 'Planes'
    if am is not None and t >= am: return 'Climb with Amulet'
    if inv is not None and t >= inv: return 'Sanctum/invocation to Amulet'
    if eg is not None and t >= eg: return 'Gehennom pre-invocation'
    return 'Castle/above'


def stage_span(g, s):
    eg = evt(g, 'entered_gehennom'); inv = evt(g, 'invocation'); am = evt(g, 'amulet'); pl = evt(g, 'planes'); a = evt(g, 'astral')
    end = g['turns']
    bounds = {'Gehennom pre-invocation': (eg, inv or am or pl or a or end), 'Sanctum/invocation to Amulet': (inv, am or pl or a or end),
              'Climb with Amulet': (am, pl or a or end), 'Planes': (pl, a or end), 'Astral': (a, end)}
    lo, hi = bounds.get(s, (None, None))
    return (lo, hi) if lo is not None and hi is not None and hi >= lo else None


ls = {}
for k in KINDS:
    ls[k] = {}
    for s in STG[1:]:
        gs = [g for g in games.values() if g['kind'] == k]
        n = tm = 0
        for g in gs:
            sp = stage_span(g, s)
            if not sp: continue
            tm += sp[1] - sp[0]
            n += sum(1 for e in g['ev'] if e[1] == 'lifesave' and sp[0] <= e[0] <= sp[1])
        ls[k][s] = {'saves': n, 'turns': tm, 'per_1000_turns': round(1000 * n / tm, 3) if tm else None,
                    'games_in_stage': sum(1 for g in gs if stage_span(g, s))}
tl['lifesave_by_stage'] = ls
out['timeline'] = tl

# ------------------------------------------------------------------ B. deaths and survival by stage (near-ascenders vs those who entered each stage)
PL = {-1: 'Plane of earth', -2: 'Plane of air', -3: 'Plane of fire', -4: 'Plane of water', -5: 'Astral'}
surv = {}
STAGEORDER = ['entered_gehennom', 'invocation', 'amulet', 'planes', 'astral']
NAMES = {'entered_gehennom': 'Gehennom pre-invocation', 'invocation': 'Sanctum/invocation to Amulet', 'amulet': 'Climb with Amulet',
         'planes': 'Planes', 'astral': 'Astral'}
for k in KINDS:
    surv[k] = {}
    gs = [g for g in games.values() if g['kind'] == k]
    ent = collections.Counter(); dead = collections.Counter()
    for g in gs:
        top = None
        for tag in STAGEORDER:
            if evt(g, tag) is not None: top = tag
        for tag in STAGEORDER:
            if evt(g, tag) is not None: ent[NAMES[tag]] += 1
        if top and g['death'] != 'ascended': dead[NAMES[top]] += 1
    for s in NAMES.values(): surv[k][s] = {'entered': ent[s], 'died_in_stage': dead[s]}
out['survival'] = surv

# death causes (killer text normalised) per stage for near-ascenders
def norm_death(d):
    d = re.sub(r'\b(an?|the)\b ', '', d); d = re.sub(r'\d+', 'N', d)
    d = re.sub(r', while .*', '', d)
    return d.strip()[:50]


dc = {}
for g in games.values():
    if g['kind'] != 'near': continue
    top = None
    for tag in STAGEORDER:
        if evt(g, tag) is not None: top = tag
    if not top: continue
    dc.setdefault(NAMES[top], collections.Counter())[norm_death(g['death'])] += 1
out['death_causes'] = {s: c.most_common(12) for s, c in dc.items()}
# death depth profile of near-ascenders in Gehennom: deathlev relative to valley/sanctum
rel = collections.Counter()
for g in games.values():
    if g['kind'] != 'near' or g['ov'].get('valley') is None: continue
    dl = g['deathlev']
    if dl < 0: rel[PL.get(dl, 'plane?')] += 1
    elif g['ov'].get('sanctum') and dl == g['ov']['sanctum']: rel['Sanctum'] += 1
    elif g['ov'].get('sanctum') and dl == g['ov']['sanctum'] - 1: rel['Vibrating square level'] += 1
    elif dl == g['ov']['valley']: rel['Valley'] += 1
    elif dl > g['ov']['valley']: rel['Gehennom d-valley=%s' % ('1-5' if dl - g['ov']['valley'] <= 5 else '6-11' if dl - g['ov']['valley'] <= 11 else '12+')] += 1
    else: rel['above Valley'] += 1
out['near_death_level'] = dict(rel)

# ------------------------------------------------------------------ C. stage-entry profile from milestones (raw record nearest the livelog turn)
prof = {}
for m in MS:
    if 'hp' not in m or m['hp'] is None or m['tag'] not in ('entered_gehennom', 'candelabrum', 'book', 'invocation', 'amulet', 'planes', 'plane_earth',
                                                          'plane_air', 'plane_fire', 'plane_water', 'astral', 'killed_asmodeus', 'killed_juiblex',
                                                          'killed_baalzebub', 'killed_orcus', 'vlad', 'priest'):
        continue
    prof.setdefault((m['kind'], m['tag']), []).append(m)
out['stage_entry'] = {}
for (k, tag), L in sorted(prof.items()):
    shares = [x['hp'] / x['mhp'] for x in L if x['mhp']]
    out['stage_entry'].setdefault(tag, {})[k] = {'n': len(L), 'games': len({x['game'] for x in L}),
        'hp': q([x['hp'] for x in L]), 'mhp': q([x['mhp'] for x in L]), 'hp_share': q(shares), 'ac': q([x['ac'] for x in L]),
        'xl': q([x['xl'] for x in L]), 'turn': q([x['t'] for x in L]), 'depth': q([x['d'] for x in L])}
# XL (rank-event lower bound) at stage entry from the livelog for all games
rx = {}
for g in games.values():
    ranks = sorted((e[0], int(e[2])) for e in g['ev'] if e[1] == 'rank')
    for tag in ('entered_gehennom', 'invocation', 'amulet', 'astral'):
        t = evt(g, tag)
        if t is None: continue
        lv = [l for tt, l in ranks if tt <= t]
        rx.setdefault((g['kind'], tag), []).append(max(lv) if lv else 1)
out['rank_level_at_entry'] = {}
for (k, tag), v in rx.items():
    out['rank_level_at_entry'].setdefault(tag, {})[k] = {'n': len(v), 'q': q(v), 'counts': dict(sorted(collections.Counter(v).items()))}
# lair depths (relative to the Valley) from milestone depth at the kill
rl = collections.defaultdict(list)
for m in MS:
    if m['tag'].startswith('killed_') and m.get('d') is not None:
        g = TL.get(m['game']); v = g['ov'].get('valley') if g else None
        if v and m['d'] >= v: rl[m['tag']].append(m['d'] - v)
out['lair_depth_below_valley'] = {t: {'n': len(v), 'q': q(v)} for t, v in rl.items()}
vd = [(TL[m['game']]['ov']['vlad_conn'] - TL[m['game']]['ov']['valley']) for m in MS if m['tag'] == 'vlad' and TL[m['game']]['ov'].get('vlad_conn') and TL[m['game']]['ov'].get('valley')]
out['vlad_conn_below_valley'] = {'n': len(vd), 'q': q(vd)}
gl = [(g['ov']['sanctum'] - g['ov']['valley']) for g in games.values() if g['ov'].get('sanctum') and g['ov'].get('valley')]
out['gehennom_levels'] = {'n': len(gl), 'q': q(gl)}
out['bones_in_gehennom'] = {k: {'games_entered': sum(1 for g in games.values() if g['kind'] == k and g['ov'].get('valley')),
                               'with_grave_levels': sum(1 for g in games.values() if g['kind'] == k and g['ov'].get('valley') and
                                                        any(b >= g['ov']['valley'] for b in g['ov']['bones']))} for k in KINDS}

# ------------------------------------------------------------------ D. detectors: counts, games, medians, exposure rates
def stage_label_for_seg(key, seg):
    g = TL[key]
    t0, t1, d = seg
    return stage_of(g, d, (t0 + t1) // 2, KD.get(key, {}))


KD = {}
for m in MS:
    if m['tag'].startswith('killed_') and m.get('d') is not None:
        g = TL.get(m['game']); v = g['ov'].get('valley') if g else None
        if v and m['d'] >= v: KD.setdefault(m['game'], {})[m['tag'][7:]] = m['d']
    if m['tag'] == 'book' and m.get('d') is not None:
        g = TL.get(m['game']); v = g['ov'].get('valley') if g else None
        if v and m['d'] >= v: KD.setdefault(m['game'], {})['wizard3'] = m['d']
exp = collections.defaultdict(lambda: collections.defaultdict(float))   # (kind, stage) -> account -> turns
exp_game = collections.defaultdict(lambda: collections.defaultdict(float))
for key, segs in COV.items():
    g = TL.get(key)
    if not g: continue
    for seg in segs:
        s = stage_label_for_seg(key, seg)
        dt = seg[1] - seg[0]
        if dt <= 0: continue
        exp[(g['kind'], s)][g['name']] += dt
        exp_game[(g['kind'], s)][key] += dt
stages_seen = sorted({s for (k, s) in exp if s}, key=lambda s: (s is None, str(s)))
out['exposure_turns'] = {str(s): {k: round(sum(exp[(k, s)].values())) for k in KINDS} for s in stages_seen}
out['exposure_games'] = {str(s): {k: len(exp_game[(k, s)]) for k in KINDS} for s in stages_seen}
# detections
bytrick = collections.defaultdict(list)
for e in EV: bytrick[e['trick']].append(e)
cnt_acc = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(int)))   # trick-stage-kind -> account -> n
det = {}
for tid, L in bytrick.items():
    r = {}
    for k in KINDS:
        S = [e for e in L if e['kind'] == k]
        r[k] = {'events': len(S), 'games': len({e['game'] for e in S}), 'accounts': len({e['name'] for e in S}),
                'turn_q': q([e['t'] for e in S]), 'depth_q': q([e['d'] for e in S]), 'xl_q': q([e['xl'] for e in S]),
                'hp_q': q([e['hp'] for e in S]), 'hp_share_q': q([e['hp'] / e['mhp'] for e in S if e['hp'] is not None and e['mhp']]),
                'ac_q': q([e['ac'] for e in S]), 'stages': dict(collections.Counter(e['level_name'] for e in S).most_common(8))}
        for e in S:
            cnt_acc[tid][(e['level_name'])][(k, e['name'])] += 1
    det[tid] = r
out['detectors'] = det


def boot_ratio(ev_acc, stage_keys, nboot=600):
    """ratio of events per 1000 observed turns, ascended / near, resampling accounts; ev_acc: {(kind,acct): n} per stage"""
    accts = {k: sorted({a for (kk, s), d in exp.items() if kk == k and s in stage_keys for a in d}) for k in KINDS}
    def rate(kk, sample):
        ev_n = sum(ev_acc.get((kk, a), 0) for a in sample)
        tt = sum(sum(exp[(kk, s)].get(a, 0) for s in stage_keys) for a in sample)
        return (1000 * ev_n / tt) if tt else None, ev_n, tt
    base = {k: rate(k, accts[k]) for k in KINDS}
    if not base['ascended'][0] or not base['near'][0]: return base, None
    rs = []
    for _ in range(nboot):
        ra = rate('ascended', random.choices(accts['ascended'], k=len(accts['ascended'])))[0]
        rn = rate('near', random.choices(accts['near'], k=len(accts['near'])))[0]
        if ra and rn: rs.append(ra / rn)
    rs.sort()
    return base, (base['ascended'][0] / base['near'][0], rs[int(0.05 * len(rs))], rs[int(0.95 * len(rs))]) if rs else None


# stage groups for exposure
GROUPS = {
    'Valley': ['Valley'],
    'Gehennom mazes and lairs': ['Gehennom maze', "Asmodeus' lair", "Juiblex' swamp", "Baalzebub's lair", 'Orcus Town', "Yeenoghu's lair",
                                 "Demogorgon's lair", "Dispater's lair", "Geryon's lair"],
    "Vlad's Tower": ["Vlad's Tower"],
    "Wizard's tower": ["Wizard's tower (bottom)"],
    'Vibrating square level': ['Vibrating square level'],
    'Sanctum': ['Sanctum'],
    'Planes': ['Plane of earth', 'Plane of air', 'Plane of fire', 'Plane of water', 'Plane of astral', 'Plane of planes'],
    'Castle': ['Castle'],
}
GEH_ALL = sum([GROUPS[g] for g in ('Valley', 'Gehennom mazes and lairs', "Vlad's Tower", "Wizard's tower", 'Vibrating square level', 'Sanctum')], [])
DET_DOMAIN = {}
for tid, stg, rx_, src in DETECTORS:
    if stg in ('valley',): DET_DOMAIN[tid] = ('Valley', GROUPS['Valley'])
    elif stg in ('gehennom', 'lair', 'wizard', 'vlad'): DET_DOMAIN[tid] = ('Gehennom (Valley to Sanctum)', GEH_ALL)
    elif stg in ('invocation',): DET_DOMAIN[tid] = ('Vibrating square level', GROUPS['Vibrating square level'])
    elif stg in ('sanctum',): DET_DOMAIN[tid] = ('Sanctum', GROUPS['Sanctum'])
    elif stg in ('planes',): DET_DOMAIN[tid] = ('Planes', GROUPS['Planes'])
    else: DET_DOMAIN[tid] = ('Gehennom (Valley to Sanctum)', GEH_ALL)
rates = {}
for tid, (lab, sk) in DET_DOMAIN.items():
    skeys = set(sk)
    acc = collections.defaultdict(int)
    for e in bytrick.get(tid, []):
        if e['level_name'] in skeys: acc[(e['kind'], e['name'])] += 1
    base, ratio = boot_ratio(acc, skeys)
    rates[tid] = {'domain': lab, 'asc': {'events': base['ascended'][1], 'obs_turns': round(base['ascended'][2]),
                                          'per_1000': round(base['ascended'][0], 3) if base['ascended'][0] is not None else None},
                  'near': {'events': base['near'][1], 'obs_turns': round(base['near'][2]),
                           'per_1000': round(base['near'][0], 3) if base['near'][0] is not None else None},
                  'ratio': [round(x, 2) for x in ratio] if ratio else None}
out['rates'] = rates
# depth-matched ratio for the 'any' detectors by stage group strata (Mantel-Haenszel-style direct standardisation on exposure)
def matched(tid, strata):
    acc = {s: collections.defaultdict(int) for s in strata}
    for e in bytrick.get(tid, []):
        for s, names in strata.items():
            if e['level_name'] in names: acc[s][(e['kind'], e['name'])] += 1
    accts = {k: sorted({a for (kk, ss), d in exp.items() if kk == k and any(ss in n for n in strata.values()) for a in d}) for k in KINDS}
    def val(sample_a, sample_n):
        num = den = 0.0
        for s, names in strata.items():
            Ta = sum(exp[('ascended', nm)].get(a, 0) for nm in names for a in sample_a)
            Tn = sum(exp[('near', nm)].get(a, 0) for nm in names for a in sample_n)
            if Ta <= 0 or Tn <= 0: continue
            ra = sum(acc[s].get(('ascended', a), 0) for a in sample_a) / Ta
            rn = sum(acc[s].get(('near', a), 0) for a in sample_n) / Tn
            w = Ta + Tn
            num += ra * w; den += rn * w
        return num / den if den else None
    b = val(accts['ascended'], accts['near'])
    if b is None: return None
    rs = []
    for _ in range(400):
        v = val(random.choices(accts['ascended'], k=len(accts['ascended'])), random.choices(accts['near'], k=len(accts['near'])))
        if v: rs.append(v)
    rs.sort()
    return [round(b, 2), round(rs[int(.05 * len(rs))], 2), round(rs[int(.95 * len(rs))], 2)] if rs else [round(b, 2)]


STRATA = {'Valley': GROUPS['Valley'], 'Gehennom mazes and lairs': GROUPS['Gehennom mazes and lairs'] + ["Vlad's Tower", "Wizard's tower (bottom)"],
          'Vibrating square level': GROUPS['Vibrating square level'], 'Sanctum': GROUPS['Sanctum'], 'Planes': GROUPS['Planes']}
out['matched_ratio'] = {tid: matched(tid, STRATA) for tid in ('engrave_prompt', 'elbereth_read', 'magic_mapping', 'trapdoor', 'dig_hole', 'levelport_trap',
                                                           'conflict_on', 'wiz_revive_taunt', 'wiz_curse_glow', 'wiz_nervous', 'fire_trap', 'pray_begin',
                                                           'protection_reward', 'boulder_lava', 'lava_freezes', 'death_touch', 'pestilence_touch',
                                                           'elemental_killed', 'portal_activated', 'moloch_donation') if bytrick.get(tid)}
# per-stage counts for each detector
out['stage_counts'] = {tid: {k: dict(collections.Counter(e['level_name'] for e in L if e['kind'] == k)) for k in KINDS} for tid, L in bytrick.items()}

# ------------------------------------------------------------------ E. traversal of Gehennom (level changes)
LVl = collections.defaultdict(list)
for r in LV: LVl[r['game']].append(r)
EVg = collections.defaultdict(list)
for e in EV: EVg[e['game']].append(e)
trav = {k: {'moves': collections.Counter(), 'pet': collections.Counter(), 'stay': collections.defaultdict(list), 'down_methods': collections.Counter(),
            'ups': 0, 'downs': 0, 'camp': 0, 'camp_stays': [], 'entry_method': collections.Counter(), 'new_depth_turns': collections.defaultdict(list)} for k in KINDS}
for key, L in LVl.items():
    g = TL[key]; k = g['kind']; ov = g['ov']
    v = ov.get('valley'); eg = evt(g, 'entered_gehennom')
    if not v or eg is None: continue
    L.sort(key=lambda r: r['t'])
    ev_g = EVg.get(key, [])
    # entry to Gehennom
    ent = [r for r in L if r['d_to'] is not None and r['d_to'] >= v and r['t'] >= eg - 50]
    if ent:
        r0 = ent[0]; cand = [e['trick'] for e in ev_g if r0['t'] - 40 <= e['t'] <= r0['t'] + 2]
        meth = 'trap door' if 'trapdoor' in cand else 'hole dug' if ('dig_hole' in cand or 'fall_through' in cand) else \
            'level teleport' if ('levelport_arrive' in cand or 'levelport_trap' in cand) else 'other/unseen'
        trav[k]['entry_method'][meth] += 1
    # stays in Gehennom levels
    prev = None; maxd = v - 1
    for i, r in enumerate(L):
        if r['d_to'] is None or r['d_from'] is None: continue
        if r['d_to'] >= v and r['t'] >= eg - 50:
            delta = r['d_to'] - r['d_from']
            kind_mv = 'down1' if delta == 1 else 'down2+' if delta > 1 else 'up1' if delta == -1 else 'up2+'
            trav[k]['moves'][kind_mv] += 1
            trav[k]['pet'][('pet' if r['pet'] else 'nopet')] += 1
            if delta > 0:
                trav[k]['downs'] += 1
                cand = [e['trick'] for e in ev_g if r['t'] - 25 <= e['t'] <= r['t'] + 2]
                m = 'dug a hole' if ('dig_hole' in cand or 'fall_through' in cand) else 'trap door' if 'trapdoor' in cand else \
                    'level teleport' if ('levelport_arrive' in cand or 'levelport_trap' in cand or delta > 1) else 'stairs/other'
                trav[k]['down_methods'][m] += 1
                if r['d_to'] > maxd:
                    maxd = r['d_to']
                    trav[k]['new_depth_turns']['all'].append(r['t'])
            else:
                trav[k]['ups'] += 1
        # stay length at the arrival level
        if i + 1 < len(L) and L[i + 1]['t'] - r['t'] < 20000 and r['d_to'] is not None and r['d_to'] >= v:
            stay = L[i + 1]['t'] - r['t']; rel = r['d_to'] - v
            trav[k]['stay'][rel].append(stay)
            if stay >= 2500: trav[k]['camp'] += 1; trav[k]['camp_stays'].append((g['name'], r['d_to'], r.get('stage'), stay))
tr = {}
for k in KINDS:
    T = trav[k]
    stays = {rel: v for rel, v in T['stay'].items()}
    allst = [x for v in stays.values() for x in v]
    # new-depth speed: turns per new deepest level, between consecutive new records (per game)
    speeds = []
    tr[k] = {'moves': dict(T['moves']), 'pet_at_change': dict(T['pet']), 'down_methods': dict(T['down_methods']), 'ups': T['ups'], 'downs': T['downs'],
             'entry_method': dict(T['entry_method']), 'camp_stays_ge2500': T['camp'], 'stay_all_q': q(allst), 'n_stays': len(allst),
             'stay_by_rel_depth': {str(r_): {'n': len(v), 'q': q(v)} for r_, v in sorted(stays.items()) if len(v) >= 8},
             'camp_examples': T['camp_stays'][:12]}
out['traverse'] = tr
# ------------------------------------------------------------------ F. top-line detector summary (compact)
json.dump(out, open(OUT, 'w'), default=str, indent=1)
print('wrote', OUT, len(json.dumps(out)))
