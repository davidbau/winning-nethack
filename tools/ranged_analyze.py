#!/usr/bin/env python3
"""Analysis of tools/ranged_scan.py output: ranged attacks in the early game (XL under 9 and Dlvl under 10), strong against ordinary.

usage: ranged_analyze.py SCAN.json OUT.json OUT.md [HEAD.md TAIL.md]   (repository root; standard library only; HEAD and TAIL are
the findings and the caveats and source checks, written by hand from this output: tools/ranged_head.md, tools/ranged_tail.md)

Cells give a pooled point value and a 90% interval from resampling accounts (500 draws); two cells are NOT DIFFERENT when
their intervals overlap.  Games with fewer than MIN_EARLY recorded early turns are left out of every early-game table.
"""
import sys, json, re, random, collections, statistics

MIN_EARLY = 300
WIELD = re.compile(r'weapon in (?:right |left )?hands?\)|tethered to (?:right |left )?hand\)')
B = 500
random.seed(20261230)
FAMS = ['dagger', 'dart', 'arrow', 'spear', 'javelin', 'knife', 'shuriken', 'boomerang', 'aklys', 'flint/rock', 'gem/gray stone',
        'bolt', 'trident', 'axe', 'war hammer', 'cream pie', 'potion', 'egg', 'club/mace', 'polearm', 'sword', 'launcher', 'other']
ROLE_NAME = dict(Arc='Archeologist', Bar='Barbarian', Cav='Caveman', Hea='Healer', Kni='Knight', Mon='Monk', Pri='Priest',
                 Rog='Rogue', Ran='Ranger', Sam='Samurai', Tou='Tourist', Val='Valkyrie', Wiz='Wizard')
# starting weapons from nethack-c/upstream/src/u_init.c (Valkyrie 160-166, Rogue 133, Ranger 124, Samurai 142, Tourist 150, Caveman 68)
# the weapon the hero starts wielding (u_init.c ini_inv wields the first weapon of the kit: Ranger's dagger; Tourist and Monk wield nothing)
START_WIELD = dict(Ran='dagger', Tou='none', Mon='none')
START = dict(Val='spear, dagger', Rog='daggers (6-15)', Ran='dagger, bow, arrows', Sam='katana, short sword, yumi, ya',
             Tou='darts (21-40)', Cav='club, sling, flint, rocks')


def fmt(x, nd=1):
    return '-' if x is None else ('%.*f' % (nd, x))


def pct(x):
    return '-' if x is None else '%.0f%%' % (100 * x)


class Cohort:
    def __init__(self, games):
        self.g = games
        self.by_acct = collections.defaultdict(list)
        for x in games:
            self.by_acct[x['name']].append(x)

    def boot(self, fn):
        """fn(list of games) -> number or None; returns (point, lo, hi)"""
        pt = fn(self.g)
        accts = list(self.by_acct)
        vals = []
        for _ in range(B):
            gs = []
            for a in random.choices(accts, k=len(accts)):
                gs.extend(self.by_acct[a])
            v = fn(gs)
            if v is not None:
                vals.append(v)
        if len(vals) < B * 0.8 or pt is None:
            return pt, None, None
        vals.sort()
        return pt, vals[int(0.05 * len(vals))], vals[int(0.95 * len(vals)) - 1]

    def sub(self, pred):
        return Cohort([x for x in self.g if pred(x)])


def cell(c, fn, nd=1, scale=1.0, p=False):
    pt, lo, hi = c.boot(fn)
    if pt is None:
        return '-'
    f = (lambda v: pct(v)) if p else (lambda v: fmt(v * scale, nd))
    return '%s (%s to %s)' % (f(pt), f(lo) if lo is not None else '?', f(hi) if hi is not None else '?')


def disjoint(a, b):
    """intervals (pt, lo, hi) do not overlap"""
    if None in (a[1], a[2], b[1], b[2]):
        return None
    return a[2] < b[1] or b[2] < a[1]


# ---- per-game measures ----------------------------------------------------
def early_actions(g, kinds=None):
    return [a for a in g['actions'] if a[1] is not None and a[2] is not None and a[1] < 9 and a[2] < 10 and (kinds is None or a[3] in kinds)]


def rate_fn(num, scale=1000.0):
    def fn(gs):
        t = sum(g['early_turns'] for g in gs)
        return scale * sum(num(g) for g in gs) / t if t else None
    return fn


def share_fn(num, den):
    def fn(gs):
        d = sum(den(g) for g in gs)
        return sum(num(g) for g in gs) / d if d else None
    return fn


def per_game_fn(num):
    def fn(gs):
        return sum(num(g) for g in gs) / len(gs) if gs else None
    return fn


def kills_early(g, by=None, fam=None):
    return [k for k in g['kills'] if k[1] is not None and k[2] is not None and k[1] < 9 and k[2] < 10 and (by is None or k[3] == by) and (fam is None or k[4] == fam)]


def dec_early(g, act=None):
    return sum(v for k, v in g['dec'].items() if k.startswith('early:') and (act is None or k == 'early:' + act))


def ckill_early(g, by=None):
    return sum(v for k, v in g['ckill'].items() if k.startswith('early:') and (by is None or k == 'early:' + by))


def inv_early(g, rx):
    return [i for i in g['inv'] if i[1] is not None and i[2] is not None and i[1] < 9 and i[2] < 10 and re.search(rx, i[4])]


def habit(g):
    return 1000.0 * len(early_actions(g)) / g['early_turns'] >= 3.0


def first_early_action(g, fam=None):
    xs = [a for a in early_actions(g) if fam is None or a[4] == fam]
    return min(xs, key=lambda a: a[0]) if xs else None


def main():
    d = json.load(open(sys.argv[1]))
    games = d['games']
    games = [g for g in games if not g['capped']]
    strong = [g for g in games if g['kind'] == 'strong']
    ordin = [g for g in games if g['kind'] == 'ordinary']
    S = Cohort([g for g in strong if g['early_turns'] >= MIN_EARLY])
    O = Cohort([g for g in ordin if g['early_turns'] >= MIN_EARLY])
    out = dict(excluded=d['excluded'], n=dict(strong_all=len(strong), ordinary_all=len(ordin), strong=len(S.g), ordinary=len(O.g),
                                               strong_accounts=len(S.by_acct), ordinary_accounts=len(O.by_acct),
                                               strong_early_turns=sum(g['early_turns'] for g in S.g), ordinary_early_turns=sum(g['early_turns'] for g in O.g)))
    md = []
    P = md.append

    # ---------- 1. overall ----------
    P('## 1. How often: early game (XL under 9 and Dlvl under 10), all roles\n')
    P('Games with %d+ recorded early turns: strong %d (%d accounts, %d early turns), ordinary %d (%d accounts, %d early turns).  Cells: pooled value (90%% interval by account resampling).\n' % (
        MIN_EARLY, len(S.g), len(S.by_acct), out['n']['strong_early_turns'], len(O.g), len(O.by_acct), out['n']['ordinary_early_turns']))
    rows = [
        ('throw or fire actions per 1,000 early turns', rate_fn(lambda g: len(early_actions(g))), 1),
        ('  by the throw command (t)', rate_fn(lambda g: len(early_actions(g, ('throw',)))), 1),
        ('  by fire (f, quiver)', rate_fn(lambda g: len(early_actions(g, ('fire', 'quiver')))), 1),
        ('hero melee lines per 1,000 early turns', rate_fn(lambda g: g['melee'].get('early', 0)), 1),
        ('polearm applications per 1,000 early turns', rate_fn(lambda g: len([p for p in g['poles'] if p[1] < 9 and p[2] < 10])), 2),
    ]
    T1 = {}
    P('| | strong | ordinary |\n|---|---|---|')
    for name, fn, nd in rows:
        a, b = S.boot(fn), O.boot(fn)
        T1[name.strip()] = dict(strong=a, ordinary=b, different=disjoint(a, b))
        P('| %s | %s | %s |' % (name, cell(S, fn, nd), cell(O, fn, nd)))
    shares = [
        ('share of games with 1+ throw or fire in the early game', lambda g: 1 if early_actions(g) else 0, lambda g: 1),
        ('share of games with 10+', lambda g: 1 if len(early_actions(g)) >= 10 else 0, lambda g: 1),
        ('share of games with 50+', lambda g: 1 if len(early_actions(g)) >= 50 else 0, lambda g: 1),
        ('ranged share of attack actions (throw+fire over throw+fire+melee lines)', lambda g: len(early_actions(g)), lambda g: len(early_actions(g)) + g['melee'].get('early', 0)),
        ('ranged share of combat decisions (a monster adjacent; combat_lib)', lambda g: dec_early(g, 'ranged'), lambda g: dec_early(g)),
        ('share of hero kills by missile (combat_lib episodes)', lambda g: ckill_early(g, 'throw') + ckill_early(g, 'fire'), lambda g: ckill_early(g, 'melee') + ckill_early(g, 'throw') + ckill_early(g, 'fire')),
        ('share of "You kill" lines by missile (this scan: nearest attack signal)', lambda g: len(kills_early(g, 'missile')), lambda g: len(kills_early(g))),
    ]
    for name, num, den in shares:
        fn = share_fn(num, den)
        a, b = S.boot(fn), O.boot(fn)
        T1[name] = dict(strong=a, ordinary=b, different=disjoint(a, b))
        P('| %s | %s | %s |' % (name, cell(S, fn, p=True), cell(O, fn, p=True)))
    P('')
    out['overall'] = T1

    # ---------- 2. by role ----------
    P('## 2. By role: early throws and fires\n')
    roles = sorted({g['role'] for g in S.g + O.g})
    P('| role | n strong / ordinary | actions per 1,000 early turns, strong | ordinary | share of games with 10+ actions, strong | ordinary | share of kills by missile, strong | ordinary |\n|---|---|---|---|---|---|---|---|')
    T2 = {}
    f_rate = rate_fn(lambda g: len(early_actions(g)))
    f_ten = share_fn(lambda g: 1 if len(early_actions(g)) >= 10 else 0, lambda g: 1)
    f_kill = share_fn(lambda g: len(kills_early(g, 'missile')), lambda g: len(kills_early(g)))
    for r in roles:
        s, o = S.sub(lambda g: g['role'] == r), O.sub(lambda g: g['role'] == r)
        if len(s.g) < 5 and len(o.g) < 5:
            continue
        T2[r] = dict(n_strong=len(s.g), n_ordinary=len(o.g), rate=[s.boot(f_rate) if s.g else None, o.boot(f_rate) if o.g else None],
                     ten=[s.boot(f_ten) if s.g else None, o.boot(f_ten) if o.g else None], kill=[s.boot(f_kill) if s.g else None, o.boot(f_kill) if o.g else None])
        P('| %s | %d / %d | %s | %s | %s | %s | %s | %s |' % (ROLE_NAME.get(r, r), len(s.g), len(o.g),
          cell(s, f_rate) if len(s.g) >= 5 else '-', cell(o, f_rate) if len(o.g) >= 5 else '-',
          cell(s, f_ten, p=True) if len(s.g) >= 5 else '-', cell(o, f_ten, p=True) if len(o.g) >= 5 else '-',
          cell(s, f_kill, p=True) if len(s.g) >= 5 else '-', cell(o, f_kill, p=True) if len(o.g) >= 5 else '-'))
    P('')
    out['by_role'] = T2

    # ---------- 3. families ----------
    P('## 3. Which missiles (early game; object named in the game text, else the next pickup or the last missile named: see caveats)\n')
    P('Share of games with 1+ early action in the family, and actions per 100 games.  "Ordinary, strong role mix" = ordinary share direct-standardized to the strong role mix (so a role-driven difference does not count).  SURPRISING = strong share at least 10% and the standardized ordinary interval entirely below the strong interval.  "Polearm/grapple applied" counts the prompt "Where do you want to hit?", not a throw.\n')
    P('| missile | strong share of games | ordinary share | ordinary, strong role mix | strong accounts using | strong actions per 100 games | ordinary per 100 | named share of strong actions | flag |\n|---|---|---|---|---|---|---|---|---|')
    T3 = {}
    srole = collections.Counter(g['role'] for g in S.g)

    def std_fn(nf):
        def std(gs):
            byr = collections.defaultdict(list)
            for g in gs:
                byr[g['role']].append(1 if nf(g) else 0)
            tot = 0.0; wsum = 0.0
            for r, w in srole.items():
                if byr.get(r):
                    tot += w * sum(byr[r]) / len(byr[r]); wsum += w
            return tot / wsum if wsum else None
        return std
    fam_defs = [(f, (lambda g, f=f: len([a for a in early_actions(g) if a[4] == f]))) for f in FAMS]
    fam_defs.append(('polearm/grapple applied', lambda g: len([p for p in g['poles'] if p[1] < 9 and p[2] < 10])))
    for f, nf in fam_defs:
        fs = per_game_fn(nf)
        fsh = share_fn(lambda g, nf=nf: 1 if nf(g) else 0, lambda g: 1)
        a, b, bs = S.boot(fsh), O.boot(fsh), O.boot(std_fn(nf))
        acts = S.boot(fs); acts_o = O.boot(fs)
        accts = len({g['name'] for g in S.g if nf(g)})
        tot = sum(nf(g) for g in S.g)
        named = sum(len([x for x in early_actions(g) if x[4] == f and not x[7]]) for g in S.g) / tot if tot and f in FAMS else None
        flag = ''
        if a[0] is not None and a[0] >= 0.10:
            flag = 'SURPRISING' if (bs[2] is not None and a[1] is not None and bs[2] < a[1]) else 'not different'
        T3[f] = dict(strong_share=a, ordinary_share=b, ordinary_share_std=bs, strong_accounts=accts, strong_actions_per_game=acts, ordinary_actions_per_game=acts_o, named_share=named, flag=flag)
        if a[0] == 0 and b[0] == 0: continue
        P('| %s | %s | %s | %s | %d | %s | %s | %s | %s |' % (f, cell(S, fsh, p=True), cell(O, fsh, p=True), cell(O, std_fn(nf), p=True), accts,
                                                    cell(S, fs, 1, 100), cell(O, fs, 1, 100), pct(named) if named is not None else '-', flag))
    P('')
    out['families'] = T3
    # role x family: where strong players use a missile that ordinary players of the same role seldom use
    P('### Within a role: missiles that 10%+ of strong games use early, strong against ordinary of the same role\n')
    P('| role | missile | strong n | strong share | ordinary n | ordinary share | different |\n|---|---|---|---|---|---|---|')
    T3x = []
    for r in roles:
        sg = S.sub(lambda g, r=r: g['role'] == r); og = O.sub(lambda g, r=r: g['role'] == r)
        if len(sg.g) < 8 or len(og.g) < 4: continue
        for f, nf in fam_defs:
            fsh = share_fn(lambda g, nf=nf: 1 if nf(g) else 0, lambda g: 1)
            a = sg.boot(fsh)
            if a[0] is None or a[0] < 0.10: continue
            b = og.boot(fsh)
            dj = disjoint(a, b)
            T3x.append(dict(role=r, family=f, n_strong=len(sg.g), n_ordinary=len(og.g), strong=a, ordinary=b, different=dj))
            P('| %s | %s | %d | %s | %d | %s | %s |' % (ROLE_NAME.get(r, r), f, len(sg.g), cell(sg, fsh, p=True), len(og.g), cell(og, fsh, p=True),
                                                      ('YES, strong higher' if dj and a[0] > b[0] else 'YES, ordinary higher' if dj else 'not different') if dj is not None else 'not different'))
    P('')
    out['family_by_role'] = T3x
    # family by role (strong): where do the missiles come from
    P('### Strong players: actions per game by role and missile (early game; roles with 5+ games)\n')
    fam_use = [f for f in FAMS if T3[f]['strong_share'][0] and T3[f]['strong_share'][0] >= 0.02]
    P('| role | n | ' + ' | '.join(fam_use) + ' |\n|---|---|' + '---|' * len(fam_use))
    T3r = {}
    for r in roles:
        gs = [g for g in S.g if g['role'] == r]
        if len(gs) < 5: continue
        T3r[r] = {f: sum(len([a for a in early_actions(g) if a[4] == f]) for g in gs) / len(gs) for f in fam_use}
        P('| %s | %d | ' % (ROLE_NAME.get(r, r), len(gs)) + ' | '.join(fmt(T3r[r][f], 1) for f in fam_use) + ' |')
    P('')
    out['family_by_role_strong'] = T3r

    # ---------- 3b. what missiles kill ----------
    PASSIVE = re.compile(r'floating eye|blue jelly|spotted jelly|cockatrice|chickatrice|gas spore|acid blob|brown mold|yellow mold|green mold|red mold|shrieker|lichen|violet fungus')
    P('### What the missile kills are (early game)\n')
    P('Passive-danger species = floating eye, blue jelly, spotted jelly, cockatrice, chickatrice, gas spore, acid blob, brown, yellow, green and red mold (melee against them hurts or kills the hero).\n')
    P('| | strong | ordinary |\n|---|---|---|')
    f_pass_share = share_fn(lambda g: len([k for k in kills_early(g, 'missile') if PASSIVE.search(k[5])]), lambda g: len(kills_early(g, 'missile')))
    f_pass_all = share_fn(lambda g: len([k for k in kills_early(g, 'missile') if PASSIVE.search(k[5])]), lambda g: 1)
    f_pass_game = share_fn(lambda g: 1 if [k for k in kills_early(g, 'missile') if PASSIVE.search(k[5])] else 0, lambda g: 1)
    T3b = {}
    for nm, f, kw in (('share of missile kills that are passive-danger species', f_pass_share, dict(p=True)),
                      ('share of games with a missile kill of one', f_pass_game, dict(p=True)),
                      ('missile kills of passive-danger species per 100 games', f_pass_all, dict(nd=1, scale=100))):
        T3b[nm] = dict(strong=S.boot(f), ordinary=O.boot(f))
        P('| %s | %s | %s |' % (nm, cell(S, f, **kw), cell(O, f, **kw)))
    sp_s = collections.Counter(re.sub(r'^(?:the |an? )', '', k[5]) for g in S.g for k in kills_early(g, 'missile'))
    sp_o = collections.Counter(re.sub(r'^(?:the |an? )', '', k[5]) for g in O.g for k in kills_early(g, 'missile'))
    P('\nMost common missile kills (early game), strong: ' + ', '.join('%s %d' % kv for kv in sp_s.most_common(12)))
    P('\nOrdinary: ' + ', '.join('%s %d' % kv for kv in sp_o.most_common(12)) + '\n')
    T3b['species_strong'] = dict(sp_s.most_common(20)); T3b['species_ordinary'] = dict(sp_o.most_common(20))
    out['missile_kills'] = T3b

    # ---------- 4. primary weapon by role ----------
    P('## 4. Primary early ranged weapon by role\n')
    P('Primary = the missile family with most early actions among the role\'s strong games.  "Uses" = 1+ early action, "heavy" = 10+, in the game.\n')
    P('| role | n strong | starting kit (u_init.c) | primary missile | strong uses | strong heavy | ordinary uses (n) | ordinary heavy | 2nd missile (strong uses) |\n|---|---|---|---|---|---|---|---|---|')
    T4 = {}
    for r in roles:
        sg = [g for g in S.g if g['role'] == r]; og = [g for g in O.g if g['role'] == r]
        if len(sg) < 5: continue
        tot = collections.Counter()
        for g in sg:
            for a in early_actions(g):
                tot[a[4] or 'unnamed'] += 1
        ranked = [f for f, _ in tot.most_common() if f != 'unnamed']
        if not ranked:
            T4[r] = dict(n=len(sg), primary=None)
            P('| %s | %d | %s | none | 0% | 0% | - | - | - |' % (ROLE_NAME.get(r, r), len(sg), START.get(r, 'none')))
            continue
        f = ranked[0]
        use = lambda gs, f=f, k=1: sum(1 for g in gs if len([a for a in early_actions(g) if a[4] == f]) >= k) / len(gs) if gs else None
        f2 = ranked[1] if len(ranked) > 1 else None
        T4[r] = dict(n=len(sg), n_ord=len(og), primary=f, strong_use=use(sg), strong_heavy=use(sg, k=10), ord_use=use(og), ord_heavy=use(og, k=10),
                     second=f2, second_use=(use(sg, f=f2) if f2 else None), start=START.get(r, 'none'))
        P('| %s | %d | %s | %s | %s | %s | %s (%d) | %s | %s |' % (ROLE_NAME.get(r, r), len(sg), START.get(r, 'none'), f, pct(use(sg)), pct(use(sg, k=10)),
                                                              pct(use(og)) if og else '-', len(og), pct(use(og, k=10)) if og else '-',
                                                              ('%s (%s)' % (f2, pct(use(sg, f=f2))) if f2 else '-')))
    P('')
    out['primary'] = T4

    # ---------- 5. launchers ----------
    P('## 5. Ammunition with and without a launcher (multishot lines only: "You shoot N arrows." means a matching launcher is wielded, "You throw N arrows." means not)\n')
    P('The game prints that line only when more than one missile leaves the hand, so single shots are not in this table.\n')
    P('| ammunition | strong shoot lines | strong throw lines | strong games shooting | ordinary shoot lines | ordinary throw lines | ordinary games shooting |\n|---|---|---|---|---|---|---|')
    T5 = {}
    for f, label in (('arrow', 'arrows (incl. ya)'), ('dart', 'darts'), ('dagger', 'daggers'), ('flint/rock', 'flint and rocks (sling)'), ('gem/gray stone', 'gems and gray stones'), ('spear', 'spears'), ('javelin', 'javelins'), ('shuriken', 'shuriken'), ('bolt', 'crossbow bolts')):
        row = {}
        for nm, C in (('strong', S), ('ordinary', O)):
            sh = th = ng = 0
            for g in C.g:
                a = [x for x in early_actions(g) if x[4] == f and x[6]]
                s1 = len([x for x in a if x[6] == 'shoot']); t1 = len([x for x in a if x[6] == 'throw'])
                sh += s1; th += t1; ng += 1 if s1 else 0
            row[nm] = (sh, th, ng, len(C.g))
        T5[f] = row
        P('| %s | %d | %d | %d (%s) | %d | %d | %d (%s) |' % (label, row['strong'][0], row['strong'][1], row['strong'][2], pct(row['strong'][2] / row['strong'][3]),
                                                           row['ordinary'][0], row['ordinary'][1], row['ordinary'][2], pct(row['ordinary'][2] / row['ordinary'][3])))
    P('')
    out['launcher'] = T5

    # ---------- 6. aklys ----------
    P('## 6. The aklys (thonged club), all of each game (not only the early game)\n')
    ak_rx = r'aklys|thonged club'
    allS = strong; allO = ordin
    P('Caveman starting kit in 5.0 has no aklys (club, sling, flint, rocks; u_init.c Cave_man), so every aklys is found.\n')
    P('| | strong | ordinary |\n|---|---|---|')

    def aklys_stats(gs):
        r = dict(n=len(gs))
        r['seen'] = sum(1 for g in gs if any(re.search(ak_rx, i[4]) for i in g['inv']))
        r['wielded'] = sum(1 for g in gs if any(re.search(ak_rx, i[4]) and WIELD.search(i[4]) for i in g['inv']))
        r['thrown'] = sum(1 for g in gs if any(a[4] == 'aklys' for a in g['actions']))
        r['thrown_n'] = sum(1 for g in gs for a in g['actions'] if a[4] == 'aklys')
        r['returned'] = sum(1 for g in gs if any(re.search(r'returns? to your hand', i[3]) for i in g['ackl']))
        r['returns'] = sum(1 for g in gs for i in g['ackl'] if re.search(r'returns? to your hand', i[3]))
        r['fails'] = sum(1 for g in gs for i in g['ackl'] if re.search(r'fails? to return', i[3]) and not re.search(r' (?:the|a|an) [a-z ]+\'s hand', i[3]))
        r['kills'] = sum(1 for g in gs for k in g['kills'] if k[3] == 'missile' and k[4] == 'aklys')
        r['accounts_seen'] = len({g['name'] for g in gs if any(re.search(ak_rx, i[4]) for i in g['inv'])})
        r['accounts_thrown'] = len({g['name'] for g in gs if any(a[4] == 'aklys' for a in g['actions'])})
        r['accounts_kills'] = len({g['name'] for g in gs if any(k[3] == 'missile' and k[4] == 'aklys' for k in g['kills'])})
        r['early_seen'] = sum(1 for g in gs if inv_early(g, ak_rx))
        r['early_thrown'] = sum(1 for g in gs if any(a[4] == 'aklys' for a in early_actions(g)))
        r['kills_all_missile'] = sum(1 for g in gs for k in g['kills'] if k[3] == 'missile')
        r['kills_all'] = sum(1 for g in gs for k in g['kills'])
        r['wield_then_throw'] = sum(1 for g in gs if any(re.search(ak_rx, i[4]) and WIELD.search(i[4]) for i in g['inv']) and any(a[4] == 'aklys' for a in g['actions']))
        r['ret_lines'] = collections.Counter()
        for g in gs:
            for i in g['ackl']:
                if re.search(r'returns? to your hand|fails? to return!|back to you|back toward you|hit the ceiling', i[3]) and not re.search(r"'s? (?:hand|foreclaw|claw)|the (?:gnome|troll|marilith|devil)", i[3]):
                    r['ret_lines'][re.sub(r'^(?:The|Your) (?:aklys|thonged club)', 'The aklys', i[3])[:70]] += 1
        r['ret_lines'] = dict(r['ret_lines'].most_common(8))
        return r
    ak = dict(strong=aklys_stats(allS), ordinary=aklys_stats(allO))
    ak['strong_by_role'] = {r: aklys_stats([g for g in allS if g['role'] == r]) for r in roles}
    for key, lab in (('seen', 'games with an aklys line (pickup, wield or quiver)'), ('wielded', 'games wielding one (inventory line shows "tethered to right hand")'), ('thrown', 'games throwing one'),
                     ('returned', 'games with "returns to your hand"'), ('early_seen', 'games with an aklys line before XL 9 and Dlvl 10'), ('early_thrown', 'games throwing one before XL 9 and Dlvl 10'),
                     ('wield_then_throw', 'games that wielded (tethered) and threw one'),
                     ('thrown_n', 'throw actions with an aklys'), ('kills', 'kills by thrown aklys (named or inferred)'),
                     ('accounts_seen', 'accounts with an aklys line'), ('accounts_thrown', 'accounts throwing one'), ('accounts_kills', 'accounts with a thrown-aklys kill')):
        a, b = ak['strong'], ak['ordinary']
        if key.endswith('_n') or key == 'kills' or key.startswith('accounts'):
            P('| %s | %d | %d |' % (lab, a[key], b[key]))
        else:
            P('| %s | %d (%s of %d) | %d (%s of %d) |' % (lab, a[key], pct(a[key] / a['n']), a['n'], b[key], pct(b[key] / b['n']), b['n']))
    P('')
    sp = collections.Counter(re.sub(r'^(?:the |an? )', '', k[5]) for g in allS for k in g['kills'] if k[3] == 'missile' and k[4] == 'aklys')
    ak['strong_kill_species'] = dict(sp.most_common(12))
    P('Species killed by a thrown aklys (strong): ' + ', '.join('%s %d' % kv for kv in sp.most_common(10)) + '\n')
    P('Aklys messages seen (strong + ordinary):\n')
    lines = collections.Counter()
    for k in ('strong', 'ordinary'):
        for x, v in ak[k]['ret_lines'].items(): lines[x] += v
    for x, v in lines.most_common(8): P('- %d x "%s"' % (v, x))
    P('\nStrong games with an aklys line, by role: ' + ', '.join('%s %d/%d' % (ROLE_NAME.get(r, r), v['seen'], v['n']) for r, v in ak['strong_by_role'].items() if v['seen']))
    P('')
    # comparison with dagger and dart
    P('| comparison (strong, all roles, whole game) | games with a line | wielded | thrown 1+ | thrown 10+ |\n|---|---|---|---|---|')
    cmp = {}
    for f, rx in (('aklys', ak_rx), ('dagger', r'dagger'), ('dart', r'\bdarts?\b'), ('spear', r'spear'), ('javelin', r'javelin|throwing spear')):
        sn = [g for g in allS]
        seen = sum(1 for g in sn if any(re.search(rx, i[4]) for i in g['inv']))
        wld = sum(1 for g in sn if any(re.search(rx, i[4]) and WIELD.search(i[4]) for i in g['inv']))
        t1 = sum(1 for g in sn if len([a for a in g['actions'] if a[4] == f]) >= 1)
        t10 = sum(1 for g in sn if len([a for a in g['actions'] if a[4] == f]) >= 10)
        cmp[f] = dict(seen=seen, wielded=wld, thrown=t1, thrown10=t10, n=len(sn))
        P('| %s | %s | %s | %s | %s |' % (f, pct(seen / len(sn)), pct(wld / len(sn)), pct(t1 / len(sn)), pct(t10 / len(sn))))
    P('')
    ak['compare'] = cmp
    out['aklys'] = ak

    # ---------- 7. daggers ----------
    P('## 7. Daggers, by role (strong games; early game; games with 300+ early turns)\n')
    P('Pickup = any dagger inventory line ("x - 3 daggers") before XL 9 and Dlvl 10; for Valkyrie, Rogue and Ranger (daggers in the starting kit) the lines include picking thrown daggers back up.  Stacks = distinct inventory letters carrying a dagger line.  Wielded = a dagger line ending "(weapon in right hand)".  First throw = turn and XL of the first early dagger action.\n')
    P('| role | n | any dagger line | wielded a dagger | threw 1+ | threw 10+ | stacks, median (max seen) | largest stack seen, median | first dagger throw, median turn | median XL | dagger kills share of missile kills | some other weapon (or none) in hand at the first dagger throw |\n|---|---|---|---|---|---|---|---|---|---|---|---|')
    T7 = {}
    for r in roles:
        gs = [g for g in S.g if g['role'] == r]
        if len(gs) < 5: continue
        dl = [inv_early(g, r'dagger|athame') for g in gs]
        anyd = sum(1 for x in dl if x)
        wd = sum(1 for x in dl if any(WIELD.search(i[4]) for i in x))
        th = [len([a for a in early_actions(g) if a[4] == 'dagger']) for g in gs]
        stacks = [len({i[3] for i in x}) for x in dl if x]
        big = []
        for x in dl:
            q = [int(m.group(1)) for i in x for m in [re.match(r'(\d+) ', i[4])] if m]
            q += [int(m.group(1)) for i in x for m in [re.search(r'\((\d+) in total\)', i[4])] if m]
            q2 = [1 for i in x if re.match(r'an? ', i[4])]
            if q or q2: big.append(max(q + q2))
        ft = [first_early_action(g, 'dagger') for g in gs]
        ft = [a for a in ft if a]
        kd = sum(len(kills_early(g, 'missile', 'dagger')) for g in gs); km = sum(len(kills_early(g, 'missile')) for g in gs)
        # throws of daggers by a game that also shows some other weapon "(weapon in hand)" before the first dagger throw
        other = 0; thrower = 0
        for g, x in zip(gs, th):
            f = first_early_action(g, 'dagger')
            if not f: continue
            thrower += 1
            hand = [i for i in g['inv'] if WIELD.search(i[4]) and i[0] <= f[0]]
            if hand:
                other += 0 if re.search(r'dagger|athame', hand[-1][4]) else 1
            elif START_WIELD.get(r, 'other') == 'other':
                other += 1
        T7[r] = dict(n=len(gs), any=anyd, wielded=wd, threw=sum(1 for x in th if x >= 1), threw10=sum(1 for x in th if x >= 10),
                     stacks_med=statistics.median(stacks) if stacks else None, stacks_max=max(stacks) if stacks else None,
                     big_med=statistics.median(big) if big else None, first_t=statistics.median([a[0] for a in ft]) if ft else None,
                     first_xl=statistics.median([a[1] for a in ft]) if ft else None, kill_share=(kd / km if km else None),
                     other_in_hand=other, throwers=thrower)
        t = T7[r]
        P('| %s | %d | %s | %s | %s | %s | %s (%s) | %s | %s | %s | %s | %s |' % (ROLE_NAME.get(r, r), len(gs), pct(anyd / len(gs)), pct(wd / len(gs)),
            pct(t['threw'] / len(gs)), pct(t['threw10'] / len(gs)), fmt(t['stacks_med'], 0), fmt(t['stacks_max'], 0), fmt(t['big_med'], 0),
            fmt(t['first_t'], 0), fmt(t['first_xl'], 0), pct(t['kill_share']), ('%d of %d' % (other, thrower)) if thrower else '-'))
    P('')
    out['daggers'] = T7

    # ---------- 8. other things: polearm, pies, potions ----------
    P('## 8. Applied and odd throwables (early game, strong and ordinary)\n')
    P('| | strong, per 100 games | ordinary, per 100 games |\n|---|---|---|')
    T8 = {}
    for name, fn in (('polearm applications ("Where do you want to hit?")', lambda g: len([p for p in g['poles'] if p[1] < 9 and p[2] < 10])),
                     ('throws of a potion (flask)', lambda g: len([a for a in early_actions(g) if a[4] == 'potion'])),
                     ('boulders thrown', lambda g: len([a for a in early_actions(g) if a[4] == 'boulder']))):
        f = per_game_fn(fn)
        T8[name] = dict(strong=S.boot(f), ordinary=O.boot(f))
        P('| %s | %s | %s |' % (name, cell(S, f, 1, 100), cell(O, f, 1, 100)))
    P('')
    out['odd'] = T8

    # ---------- 9. survival ----------
    P('## 9. Does the ranged habit predict getting through the early game?\n')
    P('Games recorded from the start (first recorded turn 100 or earlier) with 500+ early turns.  Habit = 3 or more early throws or fires per 1,000 early turns (the cohort means are about 4), so a longer recording does not make the habit likelier.  XL 9 and Dlvl 10 = the recording shows them reached.  Both cohorts are games of 5,000+ turns (the ordinary cohort was drawn from such games; the strong games are ascensions and near-ascensions), so lasting 5,000 turns cannot be compared.  A recording that ends before XL 9 understates the outcome, equally for both habits.  Within-role = Mantel-Haenszel weighted difference over roles, interval by account resampling.\n')
    P('| cohort | habit | n | reached XL 9 | reached Dlvl 10 |\n|---|---|---|---|---|')
    T9 = {}

    def surv(Cn, nm):
        base = [g for g in Cn.g if (g['lv']['t0'] or 9999) <= 100 and g['early_turns'] >= 500]
        C2 = Cohort(base)
        res = {}
        for hab in (1, 0):
            gs = [g for g in base if (habit(g)) == bool(hab)]
            xl9 = sum(1 for g in gs if g['lv']['maxxl'] >= 9) / len(gs) if gs else None
            t5 = sum(1 for g in gs if g['lv']['maxd'] >= 10) / len(gs) if gs else None
            res[hab] = (len(gs), xl9, t5)
            P('| %s | %s | %d | %s | %s |' % (nm, 'ranged (3+ per 1,000 turns)' if hab else 'little or none', len(gs), pct(xl9), pct(t5)))

        def mh(outcome):
            def fn(gs):
                num = den = 0.0
                for r in {g['role'] for g in gs}:
                    a = [g for g in gs if g['role'] == r and habit(g)]
                    b = [g for g in gs if g['role'] == r and not habit(g)]
                    if len(a) < 3 or len(b) < 3: continue
                    w = len(a) * len(b) / (len(a) + len(b))
                    pa = sum(outcome(g) for g in a) / len(a); pb = sum(outcome(g) for g in b) / len(b)
                    num += w * (pa - pb); den += w
                return num / den if den else None
            return fn
        r1 = C2.boot(mh(lambda g: 1 if g['lv']['maxxl'] >= 9 else 0))
        r2 = C2.boot(mh(lambda g: 1 if g['lv']['maxd'] >= 10 else 0))
        P('| %s | within-role difference, ranged minus little | | %s | %s |' % (nm, ('%+.0f points (%+.0f to %+.0f)' % tuple(100 * v for v in r1)) if r1[0] is not None and r1[1] is not None else '-',
                                                                              ('%+.0f points (%+.0f to %+.0f)' % tuple(100 * v for v in r2)) if r2[0] is not None and r2[1] is not None else '-'))
        # by role raw
        byr = {}
        for r in sorted({g['role'] for g in base}):
            gs = [g for g in base if g['role'] == r]
            hv = [g for g in gs if habit(g)]
            byr[r] = dict(n=len(gs), habit_share=len(hv) / len(gs), xl9=sum(1 for g in gs if g['lv']['maxxl'] >= 9) / len(gs),
                          t5=sum(1 for g in gs if g['lv']['maxd'] >= 10) / len(gs))
        return dict(groups={str(k): v for k, v in res.items()}, mh_xl9=r1, mh_5000=r2, by_role=byr)
    T9['strong'] = surv(S, 'strong')
    T9['ordinary'] = surv(O, 'ordinary')
    P('')
    P('By role (share of games with the habit, share reaching XL 9, share reaching Dlvl 10):\n')
    P('| role | strong n | habit | XL 9 | Dlvl 10 | ordinary n | habit | XL 9 | Dlvl 10 |\n|---|---|---|---|---|---|---|---|---|')
    for r in roles:
        a = T9['strong']['by_role'].get(r); b = T9['ordinary']['by_role'].get(r)
        if not a and not b: continue
        P('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (ROLE_NAME.get(r, r), a['n'] if a else '-', pct(a['habit_share']) if a else '-', pct(a['xl9']) if a else '-', pct(a['t5']) if a else '-',
                                                          b['n'] if b else '-', pct(b['habit_share']) if b else '-', pct(b['xl9']) if b else '-', pct(b['t5']) if b else '-'))
    P('')
    out['survival'] = T9

    # first throw timing, all roles
    P('## 10. When the first early throw comes (strong, games recorded from the start)\n')
    P('| role | n | share with an early throw | median turn of first | median XL |\n|---|---|---|---|---|')
    T10 = {}
    for r in roles:
        gs = [g for g in S.g if g['role'] == r and (g['lv']['t0'] or 9999) <= 100]
        if len(gs) < 5: continue
        fs = [first_early_action(g) for g in gs]; fs = [a for a in fs if a]
        T10[r] = dict(n=len(gs), share=len(fs) / len(gs), turn=statistics.median([a[0] for a in fs]) if fs else None, xl=statistics.median([a[1] for a in fs]) if fs else None)
        P('| %s | %d | %s | %s | %s |' % (ROLE_NAME.get(r, r), len(gs), pct(T10[r]['share']), fmt(T10[r]['turn'], 0), fmt(T10[r]['xl'], 0)))
    P('')
    out['first_throw'] = T10

    json.dump(out, open(sys.argv[2], 'w'), indent=1, default=lambda o: list(o) if isinstance(o, tuple) else str(o))
    head = open(sys.argv[4]).read() if len(sys.argv) > 4 else ''
    tail = open(sys.argv[5]).read() if len(sys.argv) > 5 else ''
    open(sys.argv[3], 'w').write(head + '\n'.join(md) + '\n' + tail)
    print('\n'.join(md))


if __name__ == '__main__':
    main()
