#!/usr/bin/env python3
"""YBC check, items group: analysis step.  Candidates: #5 leprechaun gold theft and gold in containers; contradiction A (cursed share of
untested floor armor, chapter 31); #9 human side (were-creatures, prayer after a cure).

usage: python3 tools/ybccheck_items.py SCAN.json OUT.json OUT.md [ARMORBUY_DIR] [OBJECTS_H]
  SCAN.json    output of tools/ybccheck_items_scan.py (run on minisforum)
  ARMORBUY_DIR minisforum /share/u/davidbau/nao/events/armorbuy copied locally: armor-slots.json, ev/*.json, armorbuy_lib.py, armorbuy-vocab.json
               (the v2 rerun of tools/armorbuy_extract.py and tools/armor_ledger.py; default /tmp/ybcg/ab)
  OBJECTS_H    nethack-c/upstream/include/objects.h (default ~/git/mazesofmenace/teleport/maud/nethack-c/upstream/include/objects.h)
"""
import json, sys, os, re, glob, collections, statistics as st

SCAN, OUTJ, OUTM = sys.argv[1:4]
AB = sys.argv[4] if len(sys.argv) > 4 else '/tmp/ybcg/ab'
OBJH = sys.argv[5] if len(sys.argv) > 5 else os.path.expanduser('~/git/mazesofmenace/teleport/maud/nethack-c/upstream/include/objects.h')
D = json.load(open(SCAN))
G = D['games']
KINDS = ('ascended', 'near', 'ordinary')


def clean(x):
    return x.replace('>>', '').strip()


def med(a):
    return st.median(a) if a else None


def q(a):
    if not a:
        return None
    s = sorted(a)
    n = len(s)

    def at(p):
        i = p * (n - 1)
        lo = int(i)
        hi = min(lo + 1, n - 1)
        return s[lo] + (s[hi] - s[lo]) * (i - lo)
    return [round(at(.25), 1), round(at(.5), 1), round(at(.75), 1)]


def pct(a, b):
    return round(100.0 * a / b, 1) if b else None


GR = {'ascended': [g for g in G if g['kind'] == 'ascended'], 'near': [g for g in G if g['kind'] == 'near'],
      'strong (both)': [g for g in G if g['kind'] != 'ordinary'], 'ordinary': [g for g in G if g['kind'] == 'ordinary']}
R = {'cohort': {k: dict(games=len(v), accounts=len({g['name'] for g in v}), median_turns=med([g['turns'] for g in v])) for k, v in GR.items()},
     'excluded': D['excluded'], 'capped_accounts': D['capped_accounts']}


# ------------------------------------------------------------------ 5. leprechauns and gold
def theft_after(E, i):
    for f in E[i + 1:i + 4]:
        if f['k'] in ('purse', 'snatch') and f['t'] - E[i]['t'] <= 1:
            return f
    return None


LEP = {}
EXAMPLES = collections.defaultdict(list)
for name, gs in GR.items():
    c = collections.Counter()
    per_game_hits = []; per_game_thefts = []; carried = []; losses = []; fracs = []; lost_per_game = []
    byst = {s: collections.Counter() for s in ('no stash yet', 'after first stash')}
    byst_carried = {s: [] for s in byst}; byst_frac = {s: [] for s in byst}; byst_loss = {s: [] for s in byst}
    hall = collections.Counter(); first_put_before_hit = 0
    for g in gs:
        E = g['events']
        puts = [e['t'] for e in E if e['k'] == 'put_gold']
        fp = min(puts) if puts else 10 ** 9
        if puts:
            c['games_put_gold'] += 1
        hits = [i for i, e in enumerate(E) if e['k'] == 'lep_hit']
        th_g = 0; lost_g = 0
        if hits:
            c['games_with_hit'] += 1
            if fp < E[hits[0]]['t']:
                first_put_before_hit += 1
        for i in hits:
            e = E[i]; c['hits'] += 1
            s = 'after first stash' if e['t'] > fp else 'no stash yet'
            byst[s]['hits'] += 1
            gp = e['gp'] or 0
            if gp > 0:
                c['hits_with_gold'] += 1; byst[s]['hits_with_gold'] += 1; carried.append(gp); byst_carried[s].append(gp)
                f = theft_after(E, i)
                if f:
                    c['thefts'] += 1; th_g += 1; byst[s]['thefts'] += 1
                    if f['gn'] is not None:
                        loss = gp - f['gn']
                        if loss >= 0:
                            losses.append(loss); fracs.append(loss / gp); lost_g += loss
                            byst_frac[s].append(loss / gp); byst_loss[s].append(loss)
                    if len(EXAMPLES[name]) < 2:
                        EXAMPLES[name].append('%s | %s (gold %s then %s, turn %s)' % (e['x'], f['x'], gp, f['gn'], f['t']))
        if hits:
            per_game_hits.append(len(hits))
        if th_g:
            c['games_with_theft'] += 1; per_game_thefts.append(th_g); lost_per_game.append(lost_g)
        for e in E:
            if e['k'] == 'lep_hall':
                hall['hall_entries'] += 1
                if (e['gp'] or e['g'] or 0) > 0:
                    hall['entered_with_gold'] += 1
                if e['t'] > fp:
                    hall['entered_after_stash'] += 1
        c['games_with_hall'] += any(e['k'] == 'lep_hall' for e in E)
    n = len(gs)
    LEP[name] = dict(games=n, games_put_gold_into_container=c['games_put_gold'], pct_games_put_gold=pct(c['games_put_gold'], n),
                     games_with_leprechaun_hit=c['games_with_hit'], pct_games_with_hit=pct(c['games_with_hit'], n),
                     hits=c['hits'], hits_per_hit_game_quartiles=q(per_game_hits),
                     hits_with_gold_carried=c['hits_with_gold'], pct_hits_with_gold=pct(c['hits_with_gold'], c['hits']),
                     thefts=c['thefts'], pct_theft_of_hits_with_gold=pct(c['thefts'], c['hits_with_gold']),
                     games_with_theft=c['games_with_theft'], thefts_per_theft_game_quartiles=q(per_game_thefts),
                     carried_at_theft_quartiles=q(carried), loss_per_theft_quartiles=q(losses), loss_share_of_carried_quartiles=q(fracs),
                     gold_lost_per_theft_game_quartiles=q(lost_per_game), total_gold_lost=sum(losses),
                     hit_games_that_had_stashed_before_first_hit=first_put_before_hit, hit_games=c['games_with_hit'],
                     hall_games=c['games_with_hall'], hall=dict(hall),
                     by_stash={s: dict(byst[s], pct_hits_with_gold=pct(byst[s]['hits_with_gold'], byst[s]['hits']),
                                       carried_quartiles=q(byst_carried[s]), loss_quartiles=q(byst_loss[s]),
                                       loss_share_quartiles=q(byst_frac[s])) for s in byst})
R['leprechaun'] = LEP
R['leprechaun_examples'] = dict(EXAMPLES)

DUMP = {}
for name in ('ascended', 'near', 'strong (both)'):
    gs = [g for g in GR[name] if g.get('dump')]
    cont = []; carr = []; share = []
    n_any = n_1000 = 0
    for g in gs:
        cg = sum(g['dump']['containers'].values()); ca = g['dump']['carried']
        cont.append(cg); carr.append(ca)
        if cg > 0:
            n_any += 1
        if cg >= 1000:
            n_1000 += 1
        if cg + ca > 0:
            share.append(cg / (cg + ca))
    DUMP[name] = dict(games_with_dumplog=len(gs), containers_with_gold=n_any, pct_containers_with_gold=pct(n_any, len(gs)),
                      container_gold_ge_1000=n_1000, pct_ge_1000=pct(n_1000, len(gs)),
                      carried_quartiles=q(carr), container_quartiles=q(cont),
                      share_of_final_gold_in_containers_quartiles=q(share),
                      games_ending_with_gold=len(share),
                      pct_end_gold_all_in_containers=pct(sum(1 for x in share if x == 1.0), len(share)))
R['dumplog_gold'] = DUMP

BADK = ('pray_displeased', 'pray_arrogant', 'pray_strayed', 'pray_relearn', 'pray_durst')


# ------------------------------------------------------------------ 9. were-creatures and prayer
def prayer_outcome(E, i):
    t0 = E[i]['t']; bad = []; good = False
    for f in E[i + 1:i + 14]:
        if f['t'] - t0 > 15 or f['k'] == 'pray':
            break
        k = f['k']
        if k in BADK:
            bad.append(k)
        if k == 'pray_smite' and 'lightning' in f['x']:
            bad.append('lightning')
        if k == 'pray_good':
            good = True
    return dict(bad=bad, good=good)


WERE = {}
for name, gs in GR.items():
    c = collections.Counter(); delays = []; cure_ex = []; after_cure = []; unc = 0
    for g in gs:
        E = g['events']
        fts = []
        for i, e in enumerate(E):
            if e['k'] == 'fever' and (not fts or e['t'] - fts[-1][1] > 3):
                fts.append((i, e['t']))
        if fts:
            c['games_with_fever'] += 1; c['fever_episodes'] += len(fts)
        if any(e['k'] == 'wereform' and 'turn into' in e['x'] for e in E):
            c['games_turned_into_were_form'] += 1
        c['games_fought_werecreature'] += any(e['k'] == 'were_msg' for e in E)
        for i, e in enumerate(E):
            if e['k'] != 'purified':
                continue
            prev = E[max(0, i - 14):i]
            if any(f['k'] == 'wolfsbane' and 'delicious' in f['x'] and e['t'] - f['t'] <= 2 for f in prev):
                route = 'sprig of wolfsbane'
            elif any(f['k'] == 'awe' and e['t'] - f['t'] <= 2 for f in prev):
                route = 'holy water'
            elif any(f['k'] == 'pray' and 0 <= e['t'] - f['t'] <= 15 for f in prev):
                route = 'prayer'
            else:
                route = 'other'
            c['cure_' + route] += 1
            lf = [t for ii, t in fts if t <= e['t']]
            if lf:
                delays.append((route, e['t'] - lf[-1]))
            if route == 'prayer':
                pi = max(j for j in range(max(0, i - 14), i) if E[j]['k'] == 'pray')
                nxt = [j for j in range(i + 1, len(E)) if E[j]['k'] == 'pray']
                if nxt:
                    j = nxt[0]; res = prayer_outcome(E, j)
                    after_cure.append(dict(game='%s-%s' % (g['name'], g['start']), gap=E[j]['t'] - E[pi]['t'], bad=res['bad'], good=res['good']))
                else:
                    c['cure_prayer_no_later_prayer_seen'] += 1
                if len(cure_ex) < 2:
                    cure_ex.append(' / '.join(clean(f['x']) for f in E[max(0, i - 8):i + 1] if f['k'] in ('fever', 'pray', 'pray_good', 'purified', 'wereform')))
        for ii, t in fts:
            if not any(f['t'] >= t and f['k'] == 'purified' for f in E):
                unc += 1
    n = len(gs)
    WERE[name] = dict(games=n, games_with_fever=c['games_with_fever'], pct_games_with_fever=pct(c['games_with_fever'], n),
                      fever_episodes=c['fever_episodes'], games_turned_into_were_form=c['games_turned_into_were_form'],
                      games_fought_werecreature=c['games_fought_werecreature'],
                      pct_games_fought_werecreature=pct(c['games_fought_werecreature'], n),
                      cures={k[5:]: v for k, v in c.items() if k.startswith('cure_') and k != 'cure_prayer_no_later_prayer_seen'},
                      cure_prayer_no_later_prayer_seen=c['cure_prayer_no_later_prayer_seen'],
                      fever_episodes_with_no_cure_message_after=unc,
                      turns_fever_to_cure_quartiles={r: q([d for rr, d in delays if rr == r]) for r in ('prayer', 'sprig of wolfsbane', 'holy water')},
                      next_prayer_after_cure_prayer=after_cure, cure_examples=cure_ex)
R['were'] = WERE

PG = {}
for name, gs in GR.items():
    rows = []
    for g in gs:
        E = g['events']; last = None
        for i, e in enumerate(E):
            if e['k'] != 'pray':
                continue
            res = prayer_outcome(E, i)
            if last is not None and e['t'] > last:
                rows.append((e['t'] - last, bool(res['bad'])))
            last = e['t']
    out = {}
    for lo, hi in ((0, 500), (500, 800), (800, 1200), (1200, 10 ** 9)):
        sel = [r for r in rows if lo <= r[0] < hi]
        out['%d-%s' % (lo, hi if hi < 10 ** 9 else 'up')] = dict(n=len(sel), bad=sum(1 for r in sel if r[1]), pct_bad=pct(sum(1 for r in sel if r[1]), len(sel)))
    allbad = collections.Counter(e['k'] for g in gs for e in g['events'] if e['k'] in BADK)
    PG[name] = dict(prayers=sum(1 for g in gs for e in g['events'] if e['k'] == 'pray'), buckets=out, bad_messages=dict(allbad))
R['prayer_gaps'] = PG


# ------------------------------------------------------------------ A. armor
def mkobj_rates():
    """expected cursed share of random armor from mkobj.c (ARMOR_CLASS branch) and the objects.h probabilities"""
    t = open(OBJH).read()
    idx = {'ARMOR': 6, 'HELM': 5, 'CLOAK': 5, 'GLOVES': 5, 'BOOTS': 5, 'SHIELD': 6}
    rows = []
    for m in re.finditer(r'^(ARMOR|HELM|CLOAK|SHIELD|GLOVES|BOOTS)\(', t, re.M):
        i = m.end(); d = 1; j = i
        while d:
            ch = t[j]
            d += (ch == '(') - (ch == ')')
            j += 1
        body = re.sub(r'/\*.*?\*/', '', t[i:j - 1], flags=re.S)
        args = [a.strip() for a in re.sub(r'\s+', ' ', body).split(',')]
        rows.append((m.group(1), args[0].strip('"'), int(args[idx[m.group(1)]])))
    tot = sum(p for _, _, p in rows)
    ALW = ('fumble boots', 'levitation boots', 'helm of opposite alignment', 'gauntlets of fumbling')

    def cur(always):
        c = 0.9 if always else 0.9 / 11            # rn2(10) && (always-bad type || !rn2(11)): curse(), spe = -rne(3)
        return c, c + (1 - c) * 0.9 * 0.05          # else: !rn2(10) blessed or positive; else blessorcurse(10): 1 in 10, half cursed
    neg_n, cur_n = cur(False)
    neg_a, cur_a = cur(True)
    pa = sum(p for mac, n, p in rows if n in ALW) / tot
    boots = [(n, p) for mac, n, p in rows if mac == 'BOOTS']
    bt = sum(p for n, p in boots); pab = sum(p for n, p in boots if n in ALW) / bt
    allneg = pa * neg_a + (1 - pa) * neg_n
    allcur = pa * cur_a + (1 - pa) * cur_n
    return dict(armor_types=len(rows), total_prob=tot, always_cursed_types=ALW, always_cursed_prob_share=round(pa, 4),
                normal_type=dict(curse_branch=round(neg_n, 4), cursed_total=round(cur_n, 4)),
                always_type=dict(curse_branch=round(neg_a, 4), cursed_total=round(cur_a, 4)),
                all_random_armor=dict(curse_branch_negative=round(allneg, 4), cursed_total=round(allcur, 4)),
                boots_only=dict(always_bad_share_of_boots=round(pab, 4), cursed_total=round(pab * cur_a + (1 - pab) * cur_n, 4)),
                cursed_that_are_negative=round(allneg / allcur, 3))


R['mkobj'] = mkobj_rates()


def armor_ledger():
    sys.path.insert(0, AB)
    os.chdir(AB)
    import armorbuy_lib as L
    ev = {}
    for f in glob.glob(AB + '/ev/*.json'):
        d = json.load(open(f)); ev[(d['name'], d['start'])] = d
    led = {(g['name'], str(g['start'])): g for g in json.load(open(AB + '/armor-slots.json')) if g.get('slots')}
    T = collections.defaultdict(collections.Counter); EX = collections.defaultdict(list)
    for g, Gd in led.items():
        if g not in ev or g[0] in ('Jamiro', 'rsa', 'recuerdo', 'Hamfist'):
            continue
        E = ev[g]['events']; k = ev[g]['kind']
        picks = [e for e in E if e['ev'] == 'pick' and not e.get('worn')]
        for slot, sts in Gd['slots'].items():
            for s in sts:
                if s['left_cens']:
                    continue
                L0 = s['L']; tf = s['t_first']
                pk = [e for e in picks if e['letter'] == L0 and L.slot_of(e['item']) == slot and tf - 6000 <= e['t'] <= tf + 3]
                if not pk:
                    continue
                p = pk[-1]; stem = L.stem(p['item']); tp = p['t']
                tested = (any(e['ev'] in ('flash', 'altarok') and L.stem(e['item']) == stem and tp - 800 <= e['t'] <= tf for e in E)
                          or any(e['ev'] == 'petpick' and L.stem(e['item']) == stem and tp - 500 <= e['t'] <= tp + 3 for e in E)
                          or p.get('unpaid'))
                lab = 'tested' if tested else 'untested'
                raw = s['raw'].lower()
                m = re.search(r'(?<![\w])([+-]\d+)\b', raw)
                neg = bool(m and m.group(1).startswith('-'))
                cur = bool(re.search(r'\bcursed\b', raw) and not re.search(r'\buncursed\b', raw))
                for key in (lab, lab + ' | ' + slot):
                    c = T[(k, key)]
                    c['n'] += 1
                    if m:
                        c['ench_shown'] += 1
                    c['negative'] += neg
                    c['labeled_cursed'] += cur
                    c['negative_or_labeled_cursed'] += (neg or cur)
                if not tested and neg and len(EX[k]) < 3:
                    EX[k].append(s['raw'][:70])
    out = {}
    for (k, key), c in T.items():
        out.setdefault(k, {})[key] = dict(c, pct_negative=pct(c['negative'], c['n']), pct_labeled_cursed=pct(c['labeled_cursed'], c['n']),
                                           pct_negative_or_labeled_cursed=pct(c['negative_or_labeled_cursed'], c['n']))
    return out, dict(EX)


R['armor_ledger'], R['armor_negative_examples'] = armor_ledger()
R['stuck_cursed_games'] = {name: dict(games=len(gs), games_with_message=sum(any(e['k'] == 'stuck' for e in g['events']) for g in gs),
                                      pct=pct(sum(any(e['k'] == 'stuck' for e in g['events']) for g in gs), len(gs))) for name, gs in GR.items()}
json.dump(R, open(OUTJ, 'w'), indent=1)

# ------------------------------------------------------------------ markdown
M = []
w = M.append
w('# YBC check, items group: leprechaun gold, floor-armor cursed rate, were-creatures and prayer\n')
w('Made by `tools/ybccheck_items_scan.py` (message tables, run on minisforum) and `tools/ybccheck_items.py` (this analysis). Numbers: `data/ybccheck-items.json`.\n')
w('## Cohorts\n')
w('Strong = ascenders and near-ascenders (rawNs native-size pieces); ordinary = the ordinary cohort (rawOrd, rawOrdC). Games of 1,000+ turns, accounts over the caps left out (more than 100 games of 1,000+ turns or more than 500 of 100+ turns), legacy 80x24 pieces left out. Recordings are partial, so every count is a lower bound.\n')
w('| group | games | accounts | median game turns |\n|---|---:|---:|---:|')
for k, v in R['cohort'].items():
    w('| %s | %d | %d | %s |' % (k, v['games'], v['accounts'], v['median_turns']))
w('')

w('## Candidate 5: leprechauns and gold in a container\n')
w('**C check (steal.c stealgold, 5.0.1).** The theft takes gold from two places only: a gold stack lying on the hero\'s own square (taken when it is larger than the carried stack or on a 1 in 5 roll; message "quickly snatches some gold from between your feet"), and the top-level gold stack in the inventory chain (`findgold(gi.invent)`: "Your purse feels lighter", `somegold()` of it, then the leprechaun teleports and flees). `findgold` does not open containers, whatever its comment says. Gold inside a sack, bag or box is safe. The agent\'s claim is verified.\n')
w('A "hit" is the message "The leprechaun hits!". A theft is "Your purse feels lighter." (or the snatch message) within a turn after a hit while the status line showed gold. Loss = status-line gold before minus the first reading a turn or more later.\n')
w('| | ascended | near | ordinary |\n|---|---:|---:|---:|')


def row(label, f):
    w('| %s | %s |' % (label, ' | '.join(str(f(LEP[k])) for k in ('ascended', 'near', 'ordinary'))))


row('games', lambda x: x['games'])
row('games with a leprechaun hit', lambda x: '%d (%s%%)' % (x['games_with_leprechaun_hit'], x['pct_games_with_hit']))
row('games that entered a leprechaun hall', lambda x: x['hall_games'])
row('hits', lambda x: x['hits'])
row('hits per game with a hit (Q1, median, Q3)', lambda x: x['hits_per_hit_game_quartiles'])
row('hits while carrying gold', lambda x: '%d (%s%%)' % (x['hits_with_gold_carried'], x['pct_hits_with_gold']))
row('thefts (of hits while carrying gold)', lambda x: '%d (%s%%)' % (x['thefts'], x['pct_theft_of_hits_with_gold']))
row('games with a theft', lambda x: x['games_with_theft'])
row('thefts per theft game (Q1, median, Q3)', lambda x: x['thefts_per_theft_game_quartiles'])
row('gold carried at a theft (Q1, median, Q3)', lambda x: x['carried_at_theft_quartiles'])
row('gold lost per theft (Q1, median, Q3)', lambda x: x['loss_per_theft_quartiles'])
row('share of carried gold lost per theft (Q1, median, Q3)', lambda x: x['loss_share_of_carried_quartiles'])
row('gold lost per theft game (Q1, median, Q3)', lambda x: x['gold_lost_per_theft_game_quartiles'])
row('games that ever put gold into a container', lambda x: '%d (%s%%)' % (x['games_put_gold_into_container'], x['pct_games_put_gold']))
row('hit games with a container stash before the first hit', lambda x: '%d of %d' % (x['hit_games_that_had_stashed_before_first_hit'], x['hit_games']))
w('')
w('By stash state at the time of the hit (stash = the hero had already put gold into a container earlier in the game; later in the game is confounded with depth):\n')
w('| | ascended | near | ordinary |\n|---|---:|---:|---:|')
for s in ('no stash yet', 'after first stash'):
    w('| hits, %s | %s |' % (s, ' | '.join(str(LEP[k]['by_stash'][s]['hits']) for k in ('ascended', 'near', 'ordinary'))))
    w('| ... share carrying gold (%%) | %s |' % ' | '.join(str(LEP[k]['by_stash'][s]['pct_hits_with_gold']) for k in ('ascended', 'near', 'ordinary')))
    w('| ... gold carried at theft (Q1, median, Q3) | %s |' % ' | '.join(str(LEP[k]['by_stash'][s]['carried_quartiles']) for k in ('ascended', 'near', 'ordinary')))
    w('| ... gold lost per theft (Q1, median, Q3) | %s |' % ' | '.join(str(LEP[k]['by_stash'][s]['loss_quartiles']) for k in ('ascended', 'near', 'ordinary')))
w('')
w('End of game, from dumplogs (strong players; ordinary games have none):\n')
w('| | ascended | near | both |\n|---|---:|---:|---:|')
for lab, key in (('games with a dumplog', 'games_with_dumplog'), ('a container holds gold (%)', 'pct_containers_with_gold'),
                 ('containers hold 1,000+ gold (%)', 'pct_ge_1000'), ('gold carried (Q1, median, Q3)', 'carried_quartiles'),
                 ('gold in containers (Q1, median, Q3)', 'container_quartiles'),
                 ('share of final gold in containers (Q1, median, Q3)', 'share_of_final_gold_in_containers_quartiles'),
                 ('games ending with gold, all of it in containers (%)', 'pct_end_gold_all_in_containers')):
    w('| %s | %s |' % (lab, ' | '.join(str(DUMP[k][key]) for k in ('ascended', 'near', 'strong (both)'))))
w('')
w('Verbatim examples:')
for k, v in EXAMPLES.items():
    if k == 'strong (both)':
        continue
    for x in v:
        w('- %s: %s' % (k, x))
w('')

w('## Contradiction A: cursed share of untested floor armor (chapter 31)\n')
mk = R['mkobj']
w('**C check (mkobj.c mksobj, ARMOR_CLASS).** `if (rn2(10) && (fumble boots || levitation boots || helm of opposite alignment || gauntlets of fumbling || !rn2(11))) { curse(); spe = -rne(3); } else if (!rn2(10)) { blessed = rn2(2); spe = rne(3); } else blessorcurse(10);`. `blessorcurse(10)` is a 1 in 10 chance, then cursed or blessed evenly. Monster inventories (`mongets`) and floor objects call the same code; only lawful minions and bones piles differ. With the armor probabilities in objects.h (%d armor types, total %d):\n' % (mk['armor_types'], mk['total_prob']))
w('| | negative (curse branch) | cursed in total |\n|---|---:|---:|')
w('| ordinary armor type | %.1f%% | %.1f%% |' % (100 * mk['normal_type']['curse_branch'], 100 * mk['normal_type']['cursed_total']))
w('| the four always-bad types | %.1f%% | %.1f%% |' % (100 * mk['always_type']['curse_branch'], 100 * mk['always_type']['cursed_total']))
w('| all random armor (the four types are %.1f%% of armor) | %.1f%% | %.1f%% |' % (100 * mk['always_cursed_prob_share'], 100 * mk['all_random_armor']['curse_branch_negative'], 100 * mk['all_random_armor']['cursed_total']))
w('| random boots only (%.0f%% of boots are fumble or levitation) | | %.1f%% |' % (100 * mk['boots_only']['always_bad_share_of_boots'], 100 * mk['boots_only']['cursed_total']))
w('')
w('So about one random piece in %.0f is cursed, and %.0f%% of the cursed ones also have a minus enchantment (the rest are plain +0 cursed pieces from blessorcurse).\n' % (1 / mk['all_random_armor']['cursed_total'], 100 * mk['cursed_that_are_negative']))
w('**How the book\'s 2 to 3% was made** (`tools/armorbuy_buc.py`, `data/v2/armorbuy-summary.md`): worn pieces with a recorded pickup and no recorded test, with the BUC word in the inventory name at the first screen that showed the piece worn. "Cursed" appears in a name only when the hero already knew it: an altar flash, a failed take-off ("You can\'t. It is cursed."), holy water or a scroll. A cursed piece the hero never tried to take off stays unlabeled. So 11 of 506 (ascenders) and 16 of 509 (near-ascenders) counts pieces whose curse showed in the log, not the cursed share. 192 of the 506 and 310 of the 509 carried no BUC word at all. "Untested" means no altar, pet pick-up or shop try-on was seen in the log; it does not mean nothing was done.\n')
w('A more direct detector: boots, cloak, helm and gloves show their enchantment as soon as they are worn (do_wear.c sets `known` for these four, the status line AC changes), and in the generator every minus piece is cursed. Worn pieces with a recorded pickup, by the first screen that showed them:\n')
w('| group | piece set | pieces | minus sign shown | labeled cursed | minus or labeled cursed |\n|---|---|---:|---:|---:|---:|')
for k in ('ascended', 'near'):
    for key in ('untested', 'tested', 'untested | boots', 'untested | cloak', 'untested | helm', 'untested | gloves', 'untested | body', 'untested | shield'):
        c = R['armor_ledger'][k].get(key)
        if c:
            w('| %s | %s | %d | %d (%s%%) | %d (%s%%) | %d (%s%%) |' % (k, key.replace(' | ', ', '), c['n'], c['negative'], c['pct_negative'], c['labeled_cursed'], c['pct_labeled_cursed'], c['negative_or_labeled_cursed'], c['pct_negative_or_labeled_cursed']))
w('')
w('Examples of untested pieces that showed a minus: %s\n' % '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in R['armor_negative_examples'].items()))
w('Games with at least one "You can\'t." followed by "It is cursed." (a cursed armor piece, ring or amulet that would not come off): ' + ', '.join('%s %s of %s (%s%%)' % (k, v['games_with_message'], v['games'], v['pct']) for k, v in R['stuck_cursed_games'].items()) + '.\n')
w('**Reading.** The generator makes about 16% of random armor cursed (about 12% for ordinary types) and about 12% minus. Strong players who wore pieces untested showed a minus on 3% (ascenders) and 5% (near-ascenders). That is a quarter to a half of the generated rate, so they did not wear random pieces blindly: price checks, altar drops before the recording began, preferring identified types, and pieces that never reached a worn screen all fit. The book\'s 2 to 3% is a floor on what a careless wearer faces, not the risk of the piece. The agent\'s 10% sits between the logged human numbers and the generator.\n')

w('## Candidate 9, human side: were-creatures and prayer\n')
w('**C check.** pray.c `can_pray`: p_type 0 (too soon) when the timeout is above 200 with major trouble (lycanthropy is major trouble), above 100 with minor trouble, above 0 with none. Praying too soon (`dopray`): timeout `+= rnz(250)`, Luck -3, then `gods_upset` raises anger by one and calls `angrygods`. There `maxanger = 3*ugangr + (Luck > 0 or alignment >= STRIDENT ? -Luck/3 : -Luck)`, so with anger 1 and Luck -3 it is 4 or 6; `rn2(maxanger)` 0 or 1 gives "You feel that X is displeased.", 2 or 3 gives "Thou art arrogant, mortal." (or "Thou hast strayed from the path" when the alignment record is negative) then "Thou must relearn thy lessons!" (lose a Wisdom point and an experience level), 4 and 5 curse items, 7 and 8 summon a minion, higher is a lightning bolt. The claim holds. A successful cure prayer resets the timeout to `rnz(350)`. Lycanthropy comes from uhitm.c AD_WERE: a were creature in animal form bites, 1 in 4, if you are not already infected: "You feel feverish." Cures: prayer (`you_unwere`, "You feel purified."), holy water for a non-chaotic hero ("You feel full of awe."; chaotic or undead heroes get "This burns like acid" and are still cured), eating a sprig of wolfsbane (eat.c).\n')
w('| | ascended | near | ordinary |\n|---|---:|---:|---:|')


def wrow(label, f):
    w('| %s | %s |' % (label, ' | '.join(str(f(WERE[k])) for k in ('ascended', 'near', 'ordinary'))))


wrow('games', lambda x: x['games'])
wrow('games that fought a were-creature (message seen)', lambda x: '%d (%s%%)' % (x['games_fought_werecreature'], x['pct_games_fought_werecreature']))
wrow('games with "You feel feverish."', lambda x: '%d (%s%%)' % (x['games_with_fever'], x['pct_games_with_fever']))
wrow('infections (fever episodes)', lambda x: x['fever_episodes'])
wrow('games that turned into an animal form', lambda x: x['games_turned_into_were_form'])
wrow('cured by prayer', lambda x: x['cures'].get('prayer', 0))
wrow('cured by sprig of wolfsbane', lambda x: x['cures'].get('sprig of wolfsbane', 0))
wrow('cured by holy water', lambda x: x['cures'].get('holy water', 0))
wrow('cured, route not seen', lambda x: x['cures'].get('other', 0))
wrow('infections with no cure message afterward in the recording', lambda x: x['fever_episodes_with_no_cure_message_after'])
wrow('turns from fever to cure by prayer (Q1, median, Q3)', lambda x: x['turns_fever_to_cure_quartiles']['prayer'])
w('')
w('Verbatim cure sequences: ' + '; '.join('%s' % x for k in ('ascended', 'near', 'ordinary') for x in WERE[k]['cure_examples'][:1]) + '\n')
w('The next prayer in the same game after a cure prayer:\n')
w('| group | game | turns after the cure prayer | outcome of the next prayer |\n|---|---|---:|---|')
for k in ('ascended', 'near', 'ordinary'):
    for r in WERE[k]['next_prayer_after_cure_prayer']:
        w('| %s | %s | %d | %s |' % (k, r['game'], r['gap'], ', '.join(r['bad']) if r['bad'] else ('good' if r['good'] else 'no clear message')))
w('')
w('All prayers, by turns since the previous prayer in the same game (bad = displeased, arrogant, strayed, relearn, durst or lightning within 15 turns):\n')
w('| group | prayers | gap under 500 | 500-800 | 800-1200 | 1200 or more | bad messages overall |\n|---|---:|---|---|---|---|---|')
for k in ('ascended', 'near', 'ordinary'):
    b = PG[k]['buckets']
    w('| %s | %d | %s | %s | %s | %s | %s |' % (k, PG[k]['prayers'], *('%d of %d' % (b[x]['bad'], b[x]['n']) for x in b), PG[k]['bad_messages']))
w('')
open(OUTM, 'w').write('\n'.join(M) + '\n')
print('wrote', OUTJ, OUTM)
