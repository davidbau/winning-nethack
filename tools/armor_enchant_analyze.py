#!/usr/bin/env python3
"""Enchantment strategy: scroll reads, targets, levels before/after, holy-water dips, end state.
usage: armor_enchant_analyze.py ENCH.jsonl LEDGER.jsonl SNAPDIR ARMOR-END.json OUT.json"""
import json, os, re, sys, glob, collections, statistics, random
sys.path.insert(0, os.path.dirname(__file__))
from armor_lib import slot_of, base, enchant, buc
ench_f, ledger_f, snapdir, end_f, outf = sys.argv[1:6]
random.seed(11)
ARM = ('body', 'cloak', 'shirt', 'helm', 'gloves', 'boots', 'shield')
pieces = {}
for l in open(ledger_f):
    g = json.loads(l); pieces[(g['name'], g['start'])] = [p['f'].replace('.jsonl', '') for p in g['pieces']]

def snaps_for(key):
    out = []
    for stem in pieces[key]:
        fs = glob.glob(os.path.join(snapdir, stem + '*.snap.json'))
        if not fs: continue
        try: d = json.load(open(fs[0]))
        except Exception: continue
        out += [x for x in d if x[0] != 'm' and x[0] <= 300000]
    out.sort(key=lambda x: x[0]); return out

def flagw(t): return '(being worn)' in t
def nearest(snaps, t, before=True):
    best = None
    for x in snaps:
        if before and x[0] <= t: best = x
        elif not before and x[0] > t: return x
    return best if before else None

def med(v):
    v = [x for x in v if x is not None]; return round(statistics.median(v), 1) if v else None
def find_item(items, name, worn=True):
    nm = name.lower()
    for L, txt, _ in items:
        t = txt.lower()
        if nm in t and (not worn or '(being worn)' in t): return txt
    return None
def find_weapon(items, name):
    nm = name.lower()
    for L, txt, _ in items:
        t = txt.lower()
        if nm in t and re.search(r'\((?:weapon in|wielded in|wielded)', t): return txt
    return None

R = {'asc': collections.defaultdict(list), 'near': collections.defaultdict(list)}
per_game = {'asc': [], 'near': []}
pre_levels = {'asc': collections.Counter(), 'near': collections.Counter()}
gain = {'asc': collections.Counter(), 'near': collections.Counter()}
evap = []; targets = {'asc': collections.Counter(), 'near': collections.Counter()}
nworn = {'asc': collections.Counter(), 'near': collections.Counter()}
cloak_on = {'asc': collections.Counter(), 'near': collections.Counter()}
strip_before = {'asc': [0, 0], 'near': [0, 0]}
conf_targets = {'asc': collections.Counter(), 'near': collections.Counter()}
wpre = {'asc': collections.Counter(), 'near': collections.Counter()}; wgain = {'asc': collections.Counter(), 'near': collections.Counter()}
wevap = []
scroll_buc = {'asc': collections.Counter(), 'near': collections.Counter()}
dips = {'asc': collections.Counter(), 'near': collections.Counter()}
dip_when = {'asc': collections.defaultdict(list), 'near': collections.defaultdict(list)}
while_moment = {'asc': collections.Counter(), 'near': collections.Counter()}
dipped_scroll_before = {'asc': [0, 0], 'near': [0, 0]}
examples = []
Ng = {'asc': 0, 'near': 0}
burst_arm = {'asc': [], 'near': []}; burst_wep = {'asc': [], 'near': []}
def dip_cat(name):
    n = name.lower()
    if 'scroll' in n and 'enchant armor' in n: return 'scroll of enchant armor'
    if 'scroll' in n and 'enchant weapon' in n: return 'scroll of enchant weapon'
    if 'scroll' in n and 'remove curse' in n: return 'scroll of remove curse'
    if 'scroll' in n: return 'other scroll'
    if 'spellbook' in n: return 'spellbook'
    if 'potion' in n: return 'potion'
    if 'wand' in n: return 'wand'
    if 'ring' in n or 'amulet' in n: return 'ring/amulet'
    if 'bag' in n or 'sack' in n or 'chest' in n or 'box' in n: return 'container'
    if 'luckstone' in n or 'gray stone' in n or 'stone' in n or 'gem' in n: return 'stone/gem'
    if 'unicorn horn' in n or 'horn' in n: return 'unicorn horn'
    if 'lamp' in n or 'marker' in n or 'candel' in n or 'tool' in n: return 'tool'
    s = slot_of(n)
    if s in ARM: return 'worn armor piece (' + s + ')'
    return 'weapon/other'
for l in open(ench_f):
    g = json.loads(l); c = g['cls']; key = (g['name'], g['start'])
    if key not in pieces: continue
    snaps = snaps_for(key)
    if not snaps: continue
    Ng[c] += 1
    arm_evs = []; wep_evs = []
    ev = g['ev']; n_arm = n_wep = n_conf = n_black = n_dipb = n_dipu = 0
    stripped = [e['t'] for e in ev if e['k'] == 'stripped']
    dip_events = [e for e in ev if e['k'] == 'dip_bless']
    for e in ev:
        k = e['k']; x = e['x']
        mm = re.match(r'^Your (.+?) (?:violently )?(?:glows?|glow|vibrates?|flashes|is covered|are covered|looks?|feels?)', x)
        nm = mm.group(1) if mm else ''
        if k in ('dip_bless', 'dip_unc'):
            cat = dip_cat(nm)
            dips[c][(k, cat)] += 1
            dip_when[c][k].append(e['t'])
            if k == 'dip_bless': n_dipb += 1
            else: n_dipu += 1
            continue
        if k == 'arm_ench' and ('violently' in x or 'evaporat' in x):
            evap.append([g['name'], c, 'armor', nm, e['t'], e['d'], x[:80]]); continue
        if k == 'wep_ench' and ('violently' in x or 'evaporat' in x):
            wevap.append([g['name'], c, nm, e['t'], e['d'], x[:80]]); continue
        if k == 'arm_ench':
            n_arm += 1
            sl = slot_of(nm) or '?'
            targets[c][sl] += 1
            wm = 'while' if 'for a while' in x else 'moment'; while_moment[c][wm] += 1
            pre = nearest(snaps, e['t'] - 1, True)
            arm_evs.append((e['t'], nm))
            if pre:
                worn = [i for i in pre[4] if '(being worn)' in i[1] and slot_of(i[1]) in ARM]
                nworn[c][len(worn)] += 1
                cloak_on[c][any(slot_of(i[1]) == 'cloak' for i in worn)] += 1
                # was there a take-off in the 200 turns before?
                st = any(e['t'] - 200 <= t <= e['t'] for t in stripped)
                strip_before[c][0] += 1 if st else 0; strip_before[c][1] += 1
                # BUC of enchant armor stack in inventory
                for L, txt, _ in pre[4]:
                    if re.search(r'scrolls? of enchant armor', txt):
                        scroll_buc[c][buc(txt) or 'unknown'] += 1; break
                # did the hero dip (bless) a scroll of enchant armor in the 600 turns before?
                dipped = any(d['t'] <= e['t'] and e['t'] - d['t'] <= 600 and 'enchant armor' in d['x'] for d in dip_events)
                dipped_scroll_before[c][0] += 1 if dipped else 0; dipped_scroll_before[c][1] += 1
            R[c]['arm_t'].append(e['t']); R[c]['arm_d'].append(e['d']); R[c]['arm_xl'].append(e['xl'])
        elif k == 'arm_black': n_black += 1
        elif k == 'arm_conf_good':
            n_conf += 1; conf_targets[c][slot_of(nm) or '?'] += 1; R[c]['conf_t'].append(e['t'])
        elif k == 'wep_ench':
            n_wep += 1
            wep_evs.append((e['t'], nm))
            R[c]['wep_t'].append(e['t']); R[c]['wep_d'].append(e['d']); R[c]['wep_xl'].append(e['xl'])
    def bursts(evs, finder):
        evs = sorted(evs); out_b = []; cur = None
        for t, nm in evs:
            if cur and cur['nm'] == nm and t - cur['t1'] <= 80: cur['t1'] = t; cur['k'] += 1
            else:
                if cur: out_b.append(cur)
                cur = {'nm': nm, 't0': t, 't1': t, 'k': 1}
        if cur: out_b.append(cur)
        res = []
        for b_ in out_b:
            pre = nearest(snaps, b_['t0'] - 1, True); post = nearest(snaps, b_['t1'], False)
            ip = finder(pre[4], b_['nm']) if pre else None; iq = finder(post[4], b_['nm']) if post else None
            if ip and iq and enchant(ip) is not None and enchant(iq) is not None and b_['t0'] - pre[0] < 600 and post[0] - b_['t1'] < 600:
                res.append((enchant(ip), enchant(iq), b_['k'], b_['nm']))
        return res
    for e0, e1, k_, nm_ in bursts(arm_evs, find_item):
        burst_arm[c].append((e0, e1, k_))
    for e0, e1, k_, nm_ in bursts(wep_evs, find_weapon):
        burst_wep[c].append((e0, e1, k_))
    per_game[c].append({'name': g['name'], 'turns': g['turns'], 'arm': n_arm, 'wep': n_wep, 'conf': n_conf, 'black': n_black, 'dipb': n_dipb, 'dipu': n_dipu,
                        'span': snaps[-1][0] - snaps[0][0], 'first': snaps[0][0]})
out = {'games': Ng}
for c in ('asc', 'near'):
    pg = per_game[c]
    out[c] = {
        'games_with_any_enchant_armor_read': sum(1 for p in pg if p['arm']), 'games': len(pg),
        'arm_reads_total': sum(p['arm'] for p in pg), 'wep_reads_total': sum(p['wep'] for p in pg),
        'arm_reads_per_game_median_among_readers': med([p['arm'] for p in pg if p['arm']]),
        'confused_reads_total': sum(p['conf'] for p in pg), 'games_with_confused_read': sum(1 for p in pg if p['conf']),
        'cursed_black_total': sum(p['black'] for p in pg),
        'arm_read_T_median': med(R[c]['arm_t']), 'arm_read_D_median': med(R[c]['arm_d']), 'arm_read_XL_median': med(R[c]['arm_xl']),
        'wep_read_T_median': med(R[c]['wep_t']), 'wep_read_D_median': med(R[c]['wep_d']), 'wep_read_XL_median': med(R[c]['wep_xl']),
        'targets': targets[c].most_common(), 'conf_targets': conf_targets[c].most_common(),
        'while_vs_moment': dict(while_moment[c]),
        'armor_bursts': len(burst_arm[c]), 'armor_burst_start_hist': sorted(collections.Counter(b[0] for b in burst_arm[c]).items()),
        'armor_burst_end_hist': sorted(collections.Counter(b[1] for b in burst_arm[c]).items()),
        'armor_burst_reads_hist': sorted(collections.Counter(b[2] for b in burst_arm[c]).items()),
        'armor_burst_examples': burst_arm[c][:25],
        'weapon_bursts': len(burst_wep[c]), 'weapon_burst_start_hist': sorted(collections.Counter(b[0] for b in burst_wep[c]).items()),
        'weapon_burst_end_hist': sorted(collections.Counter(b[1] for b in burst_wep[c]).items()),
        'weapon_burst_reads_hist': sorted(collections.Counter(b[2] for b in burst_wep[c]).items()),
        'pieces_worn_at_read': sorted(nworn[c].items()), 'cloak_on_at_read': dict(cloak_on[c]),
        'stripped_within_200_turns': strip_before[c], 'scroll_stack_buc': dict(scroll_buc[c]),
        'dipped_scroll_before_read_600': dipped_scroll_before[c],
        'dips': sorted(dips[c].items(), key=lambda kv: -kv[1])[:24],
        'dip_bless_T_median': med(dip_when[c]['dip_bless']), 'dip_unc_T_median': med(dip_when[c]['dip_unc']),
        'games_with_dip_bless': sum(1 for p in pg if p['dipb']), 'dip_bless_total': sum(p['dipb'] for p in pg),
    }
out['evaporations_armor'] = evap; out['evaporations_weapon'] = wevap
json.dump(out, open(outf, 'w'), indent=1, default=list)
print(json.dumps({c: {k: v for k, v in out[c].items() if k in ('games', 'arm_reads_total', 'wep_reads_total', 'games_with_any_enchant_armor_read')} for c in ('asc', 'near')}))
