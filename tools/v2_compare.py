#!/usr/bin/env python3
"""Old against new for every headline number of my group (commands, early game, Elbereth, role groups, prayer, pets and
food, kit and skills, coverage, nemesis, Ludios).  usage: v2_compare.py NEWDIR NEWTTYDIR OUT_PREFIX
OLD comes from data/ (the first-run outputs); NEW from NEWDIR (all pieces) and NEWTTYDIR (tty pieces only: the menu-title
detectors cannot see curses menu overlays, so they are read from that run).  Writes OUT_PREFIX.md rows and OUT_PREFIX.json.
Flags: '>10%' when |new/old - 1| > 0.10; 'SIGN' when sign(asc - near) or sign(asc - ordinary) differs between old and new."""
import collections, json, math, os, re, statistics, sys
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
NEW, NEWT, OUT = sys.argv[1:4]

_cache = {}
def load(base, name):
    k = (base, name)
    if k not in _cache:
        p = os.path.join(base, name)
        _cache[k] = json.load(open(p)) if os.path.exists(p) else None
    return _cache[k]
def dig(d, path):
    for p in path:
        if d is None: return None
        try: d = d[p]
        except (KeyError, IndexError, TypeError): return None
    return d
def old(name, *path): return dig(load(DATA, name), path)
def new(name, *path, tty=False): return dig(load(NEWT if tty else NEW, name), path)

ROWS = []   # dict(ch, what, grp, old, new, nold, nnew)
def add(ch, what, grp, o, n, no=None, nn=None):
    ROWS.append(dict(ch=ch, what=what, grp=grp, old=o, new=n, nold=no, nnew=nn))

def num(x): return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None
def metric(ch, what, fname, path_fn, groups, tty=False, idx=None, npath=None, newname=None):
    """path_fn(g) -> path; groups = {label: group key}.  idx picks an element of a list leaf; npath(g) -> path to n."""
    vals = {}
    for lab, g in groups.items():
        p = path_fn(g)
        o = old(fname, *p); n = new(newname or fname, *p, tty=tty)
        if idx is not None:
            o = o[idx] if isinstance(o, list) and len(o) > idx else None
            n = n[idx] if isinstance(n, list) and len(n) > idx else None
        no = nn = None
        if npath:
            np_ = npath(g); no = old(fname, *np_); nn = new(newname or fname, *np_, tty=tty)
        add(ch, what, lab, num(o), num(n), no, nn)

AG = {'asc': 'ascended', 'near': 'near', 'ord': 'other'}
AO = {'asc': 'ascended', 'ord': 'other'}

# ---------------- chapter 01: commands (cmds-rates-median.json: key -> group -> [median per account, share of accounts, n accounts])
MENU = {'overview', 'spellmenu', 'pickup_menu'}
for k, lab in (('travel', 'travel prompt'), ('farlook', 'farlook prompt'), ('fl:priest', 'farlook on a priest'), ('fl:floor_obj', 'farlook on a floor object'),
               ('overview', '#overview (tty pieces only)'), ('callmon', '#name / #call'), ('swap', 'swap weapon x'), ('twoweap_on', 'two-weapon begun'),
               ('multishot', 'fire/throw volleys'), ('spellmenu', 'spell menu (tty pieces only)'), ('pickup_menu', 'pickup menu (tty pieces only)')):
    t = k in MENU
    metric('01 commands', lab + ': median uses per 1,000 turns per account', 'cmds-rates-median.json', lambda g, k=k: [k, g], AG, tty=t, idx=0, npath=lambda g, k=k: [k, g, 2])
    metric('01 commands', lab + ': share of accounts using it', 'cmds-rates-median.json', lambda g, k=k: [k, g], AG, tty=t, idx=1, npath=lambda g, k=k: [k, g, 2])

# rc-file options by account class (cmds-rc.json: opts[option][class] = [files with it, files]); the new run uses the cohort test of tools/rawn.py
for opt in ('autopickup', 'autoopen', 'autodig', 'showexp', 'number_pad', 'autopickup_exception'):
    for cls, lb in (('ascender', 'asc'), ('near', 'near'), ('other', 'ord')):
        o = old('cmds-rc.json', 'opts', opt, cls); n = new('cmds-rc.json', 'opts', opt, cls)
        add('01 commands', 'rc files with %s (share)' % opt, lb, (o[0] / o[1]) if o else None, (n[0] / n[1]) if n else None, o[1] if o else None, n[1] if n else None)

# ---------------- chapter 02: early game (early-analysis-min300.json)
E = 'early-analysis-min300.json'
for t in ('2000', '5000', '10000', '15000'):
    for key, lab in (('XL', 'XL'), ('maxHP', 'max HP'), ('AC', 'AC'), ('maxDlvl_fromstart', 'max Dlvl')):
        metric('02 opening', 'pace at turn %s: median %s' % (t, lab), E, lambda g, t=t, key=key: ['pace', g, t, key], AO, idx=0, npath=lambda g, t=t, key=key: ['pace', g, t, key, 3])
for win, sig, lab in (('0-5k', 'weak_msg', 'Weak message'), ('0-5k', 'faint_msg', 'Faint message'), ('5-10k', 'holy_altar', 'holy altar use'),
                      ('5-10k', 'fountain_dip', 'fountain dip'), ('5-10k', 'bought', 'shop purchase'), ('0-5k', 'travel', 'travel prompt'), ('0-5k', 'farlook', 'farlook prompt'),
                      ('0-5k', 'pray_begin', 'prayer begun'), ('0-5k', 'engrave_dust', 'engrave-in-dust prompt'), ('0-15k', 'pray_begin', 'prayer begun'), ('0-15k', 'engrave_dust', 'engrave-in-dust prompt')):
    o = old(E, 'rates', win, 'rows', sig); n = new(E, 'rates', win, 'rows', sig, tty=sig in MENU)
    add('02 opening', '%s %s: pooled rate ratio ascender/ordinary' % (win, lab), 'asc/ord', num(dig(o, ['ratio'])), num(dig(n, ['ratio'])), dig(old(E, 'rates', win), ['n_acc']), dig(new(E, 'rates', win), ['n_acc']))
    for i, g in enumerate(('asc', 'ord')):
        add('02 opening', '%s %s: pooled rate per 1,000 turns' % (win, lab), g, num(dig(o, [g, 0])), num(dig(n, [g, 0])), None, None)
        add('02 opening', '%s %s: share of accounts' % (win, lab), g, num(dig(o, ['share', i])), num(dig(n, ['share', i])), None, None)
for cut in ('5000',):
    for ms, lab in (('temple_entered', 'entered a temple by turn 5,000'), ('holy_water', 'holy water by 5,000'), ('shop_entered', 'entered a shop by 5,000'), ('elbereth', 'Elbereth by 5,000'), ('first_pray', 'prayed by 5,000')):
        for lb, g in (('asc', 'ascended'), ('ord', 'other')):
            o = old(E, 'miles', cut, ms, g); n = new(E, 'miles', cut, ms, g)
            add('02 opening', 'share of from-start games with: ' + lab, lb, (o[0] / o[1]) if o and o[1] else None, (n[0] / n[1]) if n and n[1] else None, o[1] if o else None, n[1] if n else None)
for g, lb in (('ascended', 'asc'), ('other', 'ord')):
    o = old(E, 'ach_end', g, '5000'); n = new(E, 'ach_end', g, '5000')
    add('02 opening', 'games >= 5,000 turns that enter Sokoban (xlog flags)', lb, dig(o, ['entered_sokoban']), dig(n, ['entered_sokoban']), dig(o, ['n']), dig(n, ['n']))
    for k in ('10000', '15000'):
        add('02 opening', 'share of the group still alive at %s' % k, lb, num(old(E, 'surv', g, 'alive', k)), num(new(E, 'surv', g, 'alive', k)), old(E, 'surv', g, 'games_with_xlog'), new(E, 'surv', g, 'games_with_xlog'))
for key, lab, i in (('first_turn', 'first prayer median turn (from-start games)', 0), ('first_turn', 'first prayer lower quartile', 1), ('first_turn', 'first prayer upper quartile', 2)):
    metric('02 opening', lab, E, lambda g, key=key: ['prayer', g, key], AO, idx=i, npath=lambda g, key=key: ['prayer', g, key, 3])
for key, lab in (('low_hp_share', 'share of prayers at low HP, first 15,000 turns'), ('weak_share', 'share of prayers within 1,500 turns after Weak'), ('prayers_in_15k', 'prayers in the first 15,000 turns')):
    metric('02 opening', lab, E, lambda g, key=key: ['prayer', g, key], AO)
# ---- Elbereth (elb2): chapter 02 cross-check and the Elbereth numbers
EL = 'elb2-analysis.json'
for st in ('all', '0-5k', '5-10k', '30k+'):
    metric('02 Elbereth', 'engravings per 1,000 turns, pooled, stage %s' % st, EL, lambda g, st=st: ['strata', st, g, 'pooled'], AG, npath=lambda g, st=st: ['strata', st, g, 'accts'])
    metric('02 Elbereth', 'share of accounts with an engraving, stage %s' % st, EL, lambda g, st=st: ['strata', st, g, 'share_any'], AG, npath=lambda g, st=st: ['strata', st, g, 'accts'])
metric('02 Elbereth', 'engravings found', EL, lambda g: ['context', g, 'n'], AG)
metric('02 Elbereth', 'median first Elbereth turn (from-start pieces)', EL, lambda g: ['context', g, 'first_turn_fromstart', 'median'], AG, npath=lambda g: ['context', g, 'first_turn_fromstart', 'n'])
metric('02 Elbereth', 'share engraved at 1/3 max HP or less', EL, lambda g: ['context', g, 'hp_le_third'], AG)
metric('02 Elbereth', 'share engraved at half max HP or less', EL, lambda g: ['context', g, 'hp_le_half'], AG)
metric('02 Elbereth', 'prayer within 40 turns after an engraving', EL, lambda g: ['context', g, 'pray_within_40_turns_share'], AG)
metric('02 Elbereth', 'share of one account (top account)', 'elb2-extra.json', lambda g: ['concentration', g, 'top1_share'], AG)
metric('02 Elbereth', 'accounts with any engraving', 'elb2-extra.json', lambda g: ['concentration', g, 'accounts_with_any'], AG, npath=lambda g: ['concentration', g, 'accounts_total'])
for cut in ('1000', '2000', '5000', '10000'):
    metric('02 Elbereth', 'from-start pieces with Elbereth by turn %s (share)' % cut, 'elb2-fromstart.json', lambda g, cut=cut: [g, cut, 'share'], AG, npath=lambda g, cut=cut: [g, cut, 'n'])
metric('02 Elbereth', 'median first Elbereth turn, from-start (elb2-fromstart)', 'elb2-fromstart.json', lambda g: [g, 'first_turn', 'median'], AG, npath=lambda g: [g, 'first_turn', 'n'])

# ---------------- prayer (new chapter)
PR = 'prayer-analysis.json'
for key, lab in (('rate_pooled', 'prayers per 1,000 observed turns (accounts with 1,000+ turns)'), ):
    metric('prayer', lab, PR, lambda g, key=key: ['groups', g, key], AG, idx=0, npath=lambda g: ['groups', g, 'accounts_1k'])
metric('prayer', 'prayers recorded', PR, lambda g: ['groups', g, 'prayers'], AG, npath=lambda g: ['groups', g, 'accounts_with_prayers'])
metric('prayer', 'share of accounts that ever pray', PR, lambda g: ['groups', g, 'share_accounts_any'], AG)
metric('prayer', 'median gap between prayers (turns)', PR, lambda g: ['groups', g, 'gaps', 'median'], AG, npath=lambda g: ['groups', g, 'gaps', 'n'])
metric('prayer', 'critical-HP share of prayers (at or below 1/3 of max)', PR, lambda g: ['groups', g, 'critical_share'], AG)
metric('prayer', 'prayers at 99%+ of max HP: median HP fraction (third quartile)', PR, lambda g: ['groups', g, 'hp_frac_quartiles', 0], AG)
for r in ('low_hp', 'weak_hunger', 'minor_trouble', 'no_trouble_seen'):
    metric('prayer', 'prayers by reason: ' + r, PR, lambda g, r=r: ['groups', g, 'reason', r], AG, npath=lambda g: ['groups', g, 'prayers'])
metric('prayer', 'prayers on an altar with water', PR, lambda g: ['groups', g, 'altar_water_prayers'], AG, npath=lambda g: ['groups', g, 'prayers'])
for st in ('0-5k', '5-10k', '10-15k', '15-30k', '30k+'):
    metric('prayer', 'rate per 1,000 turns, stage ' + st, PR, lambda g, st=st: ['groups', g, 'stage', st, 'rate'], AG, npath=lambda g, st=st: ['groups', g, 'stage', st, 'accounts'])
metric('prayer', 'first prayer, from-start games: median turn', PR, lambda g: ['first', g, 'first_exact', 'median'], AG, npath=lambda g: ['first', g, 'first_exact', 'n'])
metric('prayer', 'first prayer: games with a prayer recorded', PR, lambda g: ['first', g, 'from_start_with_prayer'], AG, npath=lambda g: ['first', g, 'from_start_games'])
for r in ('low_hp', 'weak_hunger', 'minor_trouble', 'no_trouble_seen'):
    metric('prayer', 'first prayer reason: ' + r, PR, lambda g, r=r: ['first', g, 'first_reason', r], AG, npath=lambda g: ['first', g, 'first_exact', 'n'])
metric('prayer', 'first prayer on altar water', PR, lambda g: ['first', g, 'first_altar_water'], AG)
metric('prayer', 'had prayed by turn 5,000 (share)', PR, lambda g: ['first', g, 'by_5000', 2], AG, npath=lambda g: ['first', g, 'by_5000', 1])
metric('prayer', 'prayer rate ratio to ordinary', 'prayer-extra.json', lambda g: ['rate_ratio', g], {'asc/ord': 'asc_vs_ord', 'near/ord': 'near_vs_ord'}, idx=0)
metric('prayer', 'accounts with an altar-water prayer', 'prayer-extra.json', lambda g: ['altar', g, 'accounts_with_altar_water_prayer'], AG, npath=lambda g: ['altar', g, 'accounts_with_prayers'])
for g, lb in AG.items():
    o = old('prayer-extra.json', 'bad', g); n = new('prayer-extra.json', 'bad', g)
    add('prayer', 'bad outcomes recorded', lb, len(o) if o is not None else None, len(n) if n is not None else None, old(PR, 'groups', g, 'prayers'), new(PR, 'groups', g, 'prayers'))

# ---------------- pets and food
PF = 'petsfood-analysis.json'
for ev in ('first swap places with pet', 'pet kills a monster in view', 'pet eats a corpse', 'pet eats non-corpse food (fed)', 'pet grows up', 'sad feeling (pet died out of sight)', 'hero eats a corpse', 'first Hungry', 'first Weak', 'Fainting', 'mount a steed'):
    metric('pets-food', 'first-event median turn, from-start games: ' + ev, PF, lambda g, ev=ev: ['first', ev, g, 'median'], AG, npath=lambda g, ev=ev: ['first', ev, g, 'n_event'])
for st in ('0-2k', '2-5k', '5-15k', '15-30k', '30k+'):
    metric('pets-food', 'Weak messages per Hungry message, stage ' + st, PF, lambda g, st=st: ['hunger', g, st, 'weak_per_hungry'], AG, npath=lambda g, st=st: ['hunger', g, st, 'accounts_obs'])
    metric('pets-food', 'accounts with a Weak message, stage ' + st, PF, lambda g, st=st: ['hunger', g, st, 'accounts_with_weak'], AG, npath=lambda g, st=st: ['hunger', g, st, 'accounts_obs'])
for rk, lab in (('hero corpse meals', 'corpse meals'), ('meals finished', 'meals finished'), ('rotten food', 'rotten-food messages')):
    for st in ('0-2k', '5-15k', '30k+'):
        metric('pets-food', '%s per 1,000 turns (median account), stage %s' % (lab, st), PF, lambda g, rk=rk, st=st: ['rates', rk, g, st, 'median'], AG, npath=lambda g, rk=rk, st=st: ['rates', rk, g, st, 'n_acc'])
for st in ('5-15k', '30k+'):
    metric('pets-food', 'games with a pet swap or pet-eats line, stage ' + st, PF, lambda g, st=st: ['pet_late', g, st, 'with_swap'], AG, npath=lambda g, st=st: ['pet_late', g, st, 'games_obs'])
metric('pets-food', 'games', PF, lambda g: ['n_games', g], AG)
metric('pets-food', 'accounts', PF, lambda g: ['n_acct', g], AG)

# ---------------- kit and skills (acquisition messages from the message tables; end states are dumplog based and do not move)
KA = 'kitskills-a.json'
for grp, lab in (('asc_start', 'ascenders'), ('near_start', 'near-ascenders')):
    for key, what in (('n', 'from-start games'), ('n_with', 'games with a non-role intrinsic gain'), ('first_turn_med', 'median turn of the first gain'), ('q1', 'first gain lower quartile'), ('q3', 'first gain upper quartile')):
        o = old(KA, grp, key); n = new(KA, grp, key)
        add('kit', '%s: %s' % (what, lab), grp.split('_')[0][:4] if False else grp, num(o), num(n), None, None)
for grp, lab in (('asc_all', 'ascenders'), ('near_all', 'near-ascenders')):
    for key, what in (('n', 'games'), ('n_with', 'games with a non-role gain'), ('first_turn_med', 'median turn of the first gain')):
        add('kit', '%s: %s (all recordings)' % (what, lab), grp, num(old(KA, grp, key)), num(new(KA, grp, key)), None, None)
    ob = dict(old(KA, grp, 'by_key') or []); nb = dict(new(KA, grp, 'by_key') or [])
    for k in ('telepathy', 'poison_res_eat', 'speed_natural', 'speed_dsm', 'disint_res', 'fire_res'):
        add('kit', 'first gain is %s (all recordings, %s)' % (k, lab), grp, ob.get(k), nb.get(k), None, None)

# ---------------- role groups (base variant)
RR = 'rolegroups-rec-base.json'
for grp in ('Fighters', 'Casters', 'Skirmishers', 'Weak starts', 'All'):
    for cmd in ('travel', 'farlook', 'swap'):
        o = old(RR, 'ratio_asc_vs_ordinary', grp, cmd); n = new(RR, 'ratio_asc_vs_ordinary', grp, cmd)
        for key, lab in (('med_asc', 'ascender median/acct'), ('med_oth', 'ordinary median/acct'), ('med_ratio', 'median ratio asc/ord'), ('share_asc', 'ascender share of accounts'), ('share_oth', 'ordinary share')):
            add('roles', '%s %s: %s' % (grp, cmd, lab), grp, num(dig(o, [key])), num(dig(n, [key])), dig(o, ['n_med']), dig(n, ['n_med']))
for grp in ('Fighters', 'Casters', 'Skirmishers', 'Weak starts', 'All'):
    for k in ('asc', 'near', 'oth'):
        add('roles', '%s: accounts with whole-game observation (%s)' % (grp, k), k, num(old(RR, 'whole_game', grp, k, 'accounts') if grp != 'All' else None), num(new(RR, 'whole_game', grp, k, 'accounts') if grp != 'All' else None), None, None)
        o = old('rolegroups-elb-base.json', grp, k); n = new('rolegroups-elb-base.json', grp, k)
        add('roles', '%s: Elbereth engravings per 1,000 turns, per-account median (%s)' % (grp, k), k, num(dig(o, ['median'])), num(dig(n, ['median'])), dig(o, ['accounts']), dig(n, ['accounts']))
        add('roles', '%s: share of accounts engraving Elbereth (%s)' % (grp, k), k, num(dig(o, ['share_using'])), num(dig(n, ['share_using'])), dig(o, ['accounts']), dig(n, ['accounts']))
for t in ('2000', '5000', '10000', '15000'):
    for k in ('asc', 'oth'):
        for key in ('XL', 'maxHP', 'AC'):
            add('roles', 'All roles pace at %s: median %s (%s)' % (t, key, k), k, num(old(RR, 'pace', 'All', k, t, key)), num(new(RR, 'pace', 'All', k, t, key)), old(RR, 'pace', 'All', k, t, 'n'), new(RR, 'pace', 'All', k, t, 'n'))
for k in ('asc', 'oth'):
    for key in ('low_hp_share', 'weak_share', 'prayers'):
        add('roles', 'All roles, first 15,000 turns: prayer %s (%s)' % (key, k), k, num(old(RR, 'prayer', 'All', k, key)), num(new(RR, 'prayer', 'All', k, key)), None, None)

# ---------------- coverage audit (message scan)
def cov(fname, tag):
    O = {r['key']: r for r in (old(fname, 'rows') or [])}; N = {r['key']: r for r in (new(fname, 'rows') or [])}
    keys = [k for k, r in O.items() if ':' not in k and r.get('ascended', {}).get('events', 0) >= 30 and r.get('ratio') is not None]
    keys.sort(key=lambda k: -O[k]['ascended']['events'])
    for k in keys[:16]:
        for g, lb in (('ascended', 'asc'), ('near', 'near'), ('other', 'ord')):
            add('coverage ' + tag, '%s: share of accounts showing it' % k, lb, num(dig(O[k], [g, 'share'])), num(dig(N.get(k), [g, 'share'])), dig(O[k], [g, 'n_acc']), dig(N.get(k), [g, 'n_acc']))
        add('coverage ' + tag, '%s: pooled rate ratio asc/ord' % k, 'asc/ord', num(O[k].get('ratio')), num(dig(N.get(k), ['ratio'])), None, None)
cov('coverage-msgs.json', 'full game'); cov('coverage-msgs-early.json', 'Dlvl 1-14')

# ---------------- nemesis and Ludios
def nem(fl):
    if not fl: return {}
    def usable(d): return bool(d.get('arrive_t')) and d.get('nem_msgs_in_stay', 0) >= 1 and d.get('n_stay_records', 0) >= 30 and (d.get('kill') or d.get('died_by_nemesis'))
    out = collections.Counter(); fights = collections.defaultdict(list)
    for k, d in fl.items():
        kk = d['kind'][:3]; out[kk + '_games'] += 1
        if d.get('kill'): out[kk + '_dumpkill'] += 1
        if d.get('died_by_nemesis'): out[kk + '_died'] += 1
        if usable(d): out[kk + '_fight'] += 1; fights[kk].append(d)
    for kk, L in fights.items():
        for key, f in (('arrive_xl', lambda d: d['state_arrive']['xl']), ('arrive_mhp', lambda d: d['state_arrive']['mhp']), ('arrive_ac', lambda d: d['state_arrive']['ac']), ('fight_turns', lambda d: d['fight_t'])):
            v = [f(d) for d in L if f(d) is not None]
            out[kk + '_' + key] = statistics.median(v) if v else None
    return out
NO = nem(load(DATA, 'nemesis-fights.json')); NN = nem(load(NEW, 'nemesis-fights.json'))
for kk, lab in (('asc', 'asc'), ('nea', 'near')):
    for key, what in (('games', 'recorded games'), ('dumpkill', 'nemesis kill in the dumplog'), ('fight', 'fights recorded on tape'), ('arrive_xl', 'median XL at arrival'), ('arrive_mhp', 'median max HP at arrival'), ('arrive_ac', 'median AC at arrival'), ('fight_turns', 'median fight turns')):
        add('nemesis', what, lab, num(NO.get(kk + '_' + key)), num(NN.get(kk + '_' + key)), None, None)
add('nemesis', 'near-ascenders killed by the nemesis', 'near', num(NO.get('nea_died')), num(NN.get('nea_died')), None, None)
def lud(rows):
    if not rows: return {}
    out = {}
    games = collections.defaultdict(list)
    for r in rows: games[(r['grp'], r['key'])].append(r)
    for g in ('asc', 'near', 'ord'):
        S = [r for (gg, k), v in games.items() if gg == g for r in v]
        L = [r for r in S if (r['dur'] or 0) >= 100]
        out[g + '_games'] = len({k for (gg, k) in games if gg == g}); out[g + '_stays'] = len(S); out[g + '_long'] = len(L)
        out[g + '_short'] = len([r for r in S if r['dur'] is not None and r['dur'] < 30])
        out[g + '_long_games'] = len({r['key'] for r in L}); out[g + '_long_accts'] = len({r['key'].split('|')[0] for r in L})
        for key in ('T0', 'xl', 'mhp', 'ac', 'dur', 'depth'):
            v = [r[key] for r in L if r[key] is not None]
            out['%s_long_%s' % (g, key)] = statistics.median(v) if v else None
        out[g + '_long_killsol'] = sum(1 for r in L if r['ev'].get('killsol')); out[g + '_long_ration'] = sum(1 for r in L if r['rations'])
        out[g + '_long_krat'] = sum(1 for r in L if any(x[2] == 'K' for x in r['rations'])); out[g + '_long_levfly'] = sum(1 for r in L if 'Lev' in r['conds'] or 'Fly' in r['conds'])
        out[g + '_long_hidden'] = sum(1 for r in L if r['ev'].get('hidden')); out[g + '_long_water'] = sum(1 for r in L if r['ev'].get('water'))
        out[g + '_long_mine'] = sum(1 for r in L if r['ev'].get('mine'))
    return out
LO = lud(load(DATA, 'ludios-stays.json')); LN = lud(load(NEW, 'ludios-stays.json'))
for g, lb in (('asc', 'asc'), ('near', 'near'), ('ord', 'ord')):
    for key, what in (('games', 'games with a stay on tape'), ('stays', 'stays'), ('long', 'stays of 100+ turns'), ('long_games', 'games with a long stay'), ('long_accts', 'accounts with a long stay'), ('short', 'stays under 30 turns'),
                      ('long_T0', 'long stays: median entry turn'), ('long_xl', 'long stays: median XL'), ('long_mhp', 'long stays: median max HP'), ('long_ac', 'long stays: median AC'),
                      ('long_dur', 'long stays: median duration'), ('long_depth', 'long stays: median portal level'), ('long_killsol', 'long stays with soldier kills'), ('long_ration', 'long stays with ration pickups'),
                      ('long_krat', 'long stays with K-rations'), ('long_levfly', 'long stays with Lev or Fly in the status'), ('long_hidden', 'long stays finding a hidden door'), ('long_water', 'long stays falling in the water'), ('long_mine', 'long stays with a land mine')):
        if g == 'ord': continue   # the old ordinary stays came from games outside the ordinary labels (ranchero, adamn, ic1, dutu); not extracted, so not rerun
        add('ludios', what, lb, num(LO.get(g + '_' + key)), num(LN.get(g + '_' + key)), None, None)

# ---------------- flags, signs, output
def rel(o, n):
    if o is None or n is None: return None
    if o == 0: return None if n == 0 else math.inf
    return (n - o) / abs(o)
groups_by_what = collections.defaultdict(dict)
for r in ROWS:
    r['rel'] = rel(r['old'], r['new'])
    r['flag'] = []
    if r['rel'] is not None and abs(r['rel']) > 0.10: r['flag'].append('>10%')
    groups_by_what[(r['ch'], r['what'])][r['grp']] = r
def sgn(x): return (x > 0) - (x < 0)
for (ch, what), gs in groups_by_what.items():
    for a, b in (('asc', 'near'), ('asc', 'ord'), ('ascended', 'near'), ('ascended', 'other'), ('asc_start', 'near_start'), ('asc_all', 'near_all')):
        if a in gs and b in gs and None not in (gs[a]['old'], gs[a]['new'], gs[b]['old'], gs[b]['new']):
            so = sgn(gs[a]['old'] - gs[b]['old']); sn = sgn(gs[a]['new'] - gs[b]['new'])
            if so != sn and (so != 0 or sn != 0):
                for k in (a, b): gs[k]['flag'].append('SIGN(%s vs %s)' % (a, b))
def f(x):
    if x is None: return '-'
    if isinstance(x, float): return ('%.3g' % x) if abs(x) < 100 else '%d' % round(x)
    return str(x)
def fn(x): return '-' if x is None else str(x)
L = ['| group | quantity | old | new | change | n old / new | flag |', '|---|---|---|---|---|---|---|']
cur = None; nflag = 0; nsign = 0
for r in ROWS:
    if r['old'] is None and r['new'] is None: continue
    if r['ch'] != cur:
        cur = r['ch']; L.append('| **%s** | | | | | | |' % cur)
    ch = '' if r['rel'] is None else ('new from 0' if r['rel'] == math.inf else '%+.0f%%' % (100 * r['rel']))
    L.append('| %s | %s | %s | %s | %s | %s / %s | %s |' % (r['grp'], r['what'], f(r['old']), f(r['new']), ch, fn(r['nold']), fn(r['nnew']), ' '.join(r['flag'])))
    nflag += '>10%' in r['flag']; nsign += any(x.startswith('SIGN') for x in r['flag'])
rb = load(NEW, 'cmds-robust.json')
if rb:
    L += ['', '**Robustness of the curses counts (new run only; per-account median per 1,000 turns, accounts with 3,000+ observed turns)**', '',
          '| prompt | group | accounts | message records | curses pieces from header frame counts | tty pieces only (accounts) |', '|---|---|---|---|---|---|']
    for k, d in rb.items():
        for g, v in d.items():
            L.append('| %s | %s | %s | %.2f | %.2f | %s (%s) |' % (k, g, v['accounts'], v['median_messages'], v['median_header_for_curses'], '-' if v['median_tty_pieces_only'] is None else '%.2f' % v['median_tty_pieces_only'], v['accounts_tty']))
open(OUT + '.md', 'w').write('\n'.join(L) + '\n')
json.dump(ROWS, open(OUT + '.json', 'w'), default=str, indent=0)
print(len(ROWS), 'rows;', nflag, 'moved more than 10%;', nsign, 'with a sign change')
