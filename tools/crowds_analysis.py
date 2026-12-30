#!/usr/bin/env python3
"""Tables for the crowds analysis (tools/crowds_scan.py analyze).  Reads the scan output, writes data/crowds-summary.json and .md.

Intervals: 5th to 95th percentile of 400 resamples of accounts (with replacement) inside each cohort, fixed seed.  A strong and an
ordinary value are NOT DIFFERENT when their intervals overlap.  Strong = ascended + near-ascended pieces; ordinary = the ordinary cohort.
"""
import collections, json, random, statistics, sys
import numpy as np
import crowds_scan as cs

B = 400
rng = np.random.default_rng(20261230)
STAGES = [s[2] for s in cs.STAGES]
GROUPS = ['jackal', 'gnome/dwarf/orc pack', 'soldier ant', 'killer bee', 'giant beetle', 'zombie', 'werecreature', 'soldier', 'other']
BANDS = [('above 2/3', lambda f: f > 2 / 3), ('1/3 to 2/3', lambda f: 1 / 3 < f <= 2 / 3), ('at or below 1/3', lambda f: f <= 1 / 3)]


def pct(x, nd=1): return None if x is None else round(100 * x, nd)


def _arr(recs, num, den):
    acc = {}
    for r in recs:
        a = acc.setdefault(r['account'], [0.0, 0.0])
        a[0] += num(r); a[1] += den(r)
    A = np.array(list(acc.values()), dtype=float).reshape(-1, 2)
    return A


def rate(recs, num, den=lambda r: 1):
    """ratio of sums with an account-resampled interval"""
    n = len(recs)
    if n == 0: return {'n': 0, 'v': None, 'lo': None, 'hi': None}
    A = _arr(recs, num, den)
    tot = A.sum(0)
    v = tot[0] / tot[1] if tot[1] else None
    if len(A) < 2 or v is None: return {'n': n, 'v': v, 'lo': None, 'hi': None}
    idx = rng.integers(0, len(A), (B, len(A)))
    s = A[idx].sum(1)
    ok = s[:, 1] > 0
    r = s[ok, 0] / s[ok, 1]
    return {'n': n, 'v': v, 'lo': float(np.percentile(r, 5)), 'hi': float(np.percentile(r, 95))}


def quant(recs, val, qs=(0.25, 0.5, 0.75)):
    vals = [(r['account'], val(r)) for r in recs if val(r) is not None]
    if not vals: return {'n': 0}
    byacc = collections.defaultdict(list)
    for a, v in vals: byacc[a].append(v)
    accs = list(byacc.values())
    allv = np.array([v for _, v in vals])
    out = {'n': len(vals)}
    for q in qs: out['q%d' % round(q * 100)] = float(np.quantile(allv, q))
    if len(accs) >= 2:
        res = []
        for _ in range(200):
            pick = rng.integers(0, len(accs), len(accs))
            vv = np.concatenate([accs[i] for i in pick])
            res.append(np.quantile(vv, 0.5))
        out['med_lo'] = float(np.percentile(res, 5)); out['med_hi'] = float(np.percentile(res, 95))
    return out


def verdict(a, b):
    if a['v'] is None or b['v'] is None or a.get('lo') is None or b.get('lo') is None: return 'too few'
    if a['hi'] < b['lo']: return 'strong lower'
    if a['lo'] > b['hi']: return 'strong higher'
    return 'NOT DIFFERENT'


def fmt(r, nd=1, pc=True):
    if r['v'] is None: return 'n/a (n=%d)' % r['n']
    k = 100 if pc else 1
    if r.get('lo') is None: return '%s (n=%d)' % (round(k * r['v'], nd), r['n'])
    return '%s (%s to %s); n=%d' % (round(k * r['v'], nd), round(k * r['lo'], nd), round(k * r['hi'], nd), r['n'])


def md_table(head, rows):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows])


def cmp_rows(items, S, O, num, den=lambda r: 1, pc=True, nd=1):
    """items: [(label, filter)]; one row per item: strong, ordinary, verdict"""
    rows = []; js = {}
    for label, flt in items:
        a = rate([r for r in S if flt(r)], num, den); b = rate([r for r in O if flt(r)], num, den)
        v = verdict(a, b)
        rows.append([label, fmt(a, nd, pc), fmt(b, nd, pc), v]); js[label] = {'strong': a, 'ordinary': b, 'verdict': v}
    return rows, js


# ---------------------------------------------------------------- feature helpers
def stand_label(r): return r['stand'].get('stand')
def stand_base(r): return r['stand'].get('base')
def moved(r): return not r['stand']['never_moved']


def tactic(c):
    """what the hero did in the first 3 turns after the crowd appeared, by priority"""
    dec = [d for d in c['decisions'] if d[0] <= 3]
    acts = [a for a in c['acts'] if a[0] <= 3]
    kinds = {a[1] for a in acts}
    dacts = {d[3] for d in dec}
    if 'stairs' in dacts or (c['stairs'] and c['t1'] - c['t0'] <= 3): return 'stairs'
    if 'elbereth' in kinds: return 'Elbereth'
    if kinds & {'zap', 'read', 'quaff', 'cast'}: return 'wand, scroll, potion or spell'
    if 'pray' in kinds: return 'prayer'
    labs = c['labs']
    cut = any(labs[k][1] != labs[k - 1][1] and labs[k][3] < labs[k - 1][3] for k in range(1, len(labs)) if labs[k][0] <= 3)
    if cut or 'step_away' in dacts: return 'step away or to fewer open squares'
    if kinds & {'throw', 'fire'}: return 'throw or fire'
    return 'stand and melee'


TACTICS = ['stand and melee', 'step away or to fewer open squares', 'throw or fire', 'wand, scroll, potion or spell', 'Elbereth', 'stairs', 'prayer']


def act_group(a):
    if a in ('melee', 'kick'): return 'fight'
    if a in ('throw', 'fire', 'ranged'): return 'fight'
    if a in ('step_away', 'stairs', 'elbereth', 'pray', 'zap', 'read', 'quaff', 'cast', 'apply'): return 'flee'
    return 'other'


SOURCE_CHECKS = {
    'Elbereth scares (onscary)': 'nethack-c/upstream/src/monmove.c:241-302. Humans (S_HUMAN, so @) and unique monsters ignore magical scaring at monmove.c:259-261; shopkeepers in their shop and priests in their temple at 266-268; the Elbereth rule itself (sengr_at strict, hero on the square, not shopkeeper, guard, blind, peaceful, minotaur, Gehennom, endgame) at 295-302 (minotaur at 301).',
    'strict Elbereth text': 'engrave.c:251-262 (sengr_at: the engraving must be exactly Elbereth, case-insensitive, engr_time reached).',
    'monster scared and flees': 'monmove.c:535-567 (distfleeck: a nearby monster that sees onscary(u.ux,u.uy) gets scared=1 and monflee(rnd(10) or rnd(100))); dochug skips its melee attack when scared, monmove.c:968.',
    'attacking erases Elbereth': 'mon.c:4262-4285 (setmangry via_attack: hero standing on Elbereth who attacks a monster vulnerable to it loses alignment and "The engraving beneath you fades", del_engr_at); also u_wipe_engr at uhitm.c:553, dothrow.c:138, dokick.c:1384, apply.c:3561, dig.c:1335; monsters wipe dust under their own feet at monmove.c:734.',
    'no scuff when a monster flees': 'every sengr_at("Elbereth") call in src: mon.c:4267, monmove.c:295, teleport.c:75 (none erases on a monster fleeing); the user note that 5.0 scuffs on flee is not in this tree.',
    'diagonal attacks into doorways': 'monnear, mon.c:2476-2483: a monster attacks any square at distance 1 or diagonal except grid-bug forms (NODIAG); the hero attacks before the movement test, hack.c:1987 (do_attack) against test_move at hack.c:2843; so a doorway does not remove the diagonal room-side attackers and the open-square count, not the doorway label, is what limits attackers.',
    'ray and scroll messages used as flags': 'zap.c:71-77 (flash_types: "sleep ray", "bolt of fire", "bolt of cold", "death ray", "bolt of lightning", "magic missile"); zap.c:2860 ("The sleep ray hits you!"); read.c:1476-1486 (scare monster read: "You hear maniacal laughter in the distance" or "sad wailing" when confused or cursed).',
}
CAVEATS = [
    'Recordings are partial and ascender pieces are weighted toward later play: strong crowds are mostly Dlvl 10+ (2,984 of 3,804), ordinary mostly Dlvl 1-9 (801 of 923), so cohort rows pooled over stage mix depth with skill; the stage rows and the by-group rows are the fair comparison.',
    'The stand square is the square with most of the hero\'s attacks in the first 30 turns of the crowd, read from the screen before each key; a hero who moves while fighting has several squares and the mode is taken. The recordings hold output only, so keys are inferred from the next screen (as in the combat analysis).',
    'Position classes are read from the glyphs the screen shows. A square is closed when blank, wall or boulder; unlit floor never displayed reads as closed, so dark rooms can look narrower, and the ring two squares out (used for "next to a doorway") is not shown in the dark. The glyph under the hero comes from what that square showed earlier on the level (cells within 2 of the hero at every command wait, within 7 when a monster is in view); a square first reached by teleport or falling, or one covered by an object, has no known glyph and falls back to geometry (corridor when only # and no floor around). Monsters standing next to the hero hide the terrain under them, so a doorway or wall behind a monster is read as open or not a wall. Doorway = a door glyph under the hero, or walls on two opposite sides with an open square on a third; this also catches gaps in a wall that are not doors.',
    'Cave levels (the Gnomish Mines and the like) have no rooms or corridors: a stay on a level with 30 or more screens and no corridor or door glyph beside the hero is labelled "cave level" and its position classes are folded into that label (stairs kept); this is a heuristic and can mislabel a very short Mines visit as a room.',
    'The scan has no branch, so the elemental planes and the Astral Plane, which the status parse reads as Dlvl 1-4, are removed (Dlvl 1-4 at XL 14 or more, or elemental and vortex plane monsters in the crowd): 1,442 crowds, 672 single fights and 17,587 decisions dropped.',
    '"Hostile" is an inference: a letter not drawn underlined or reversed (the pet highlight) whose species has an open combat episode; peaceful monsters of an engaged species and a pet drawn without highlight count as hostile. F is left out.',
    'Crowd measures (stand square, minimum HP, kills, actions) cover the first 30 turns of a crowd; hero kills include kills in the 3 turns after, and kills per crowd are skewed by a few long wipe-outs (the mean is above the median).',
    'Moving to a stand is chosen with knowledge of how the fight is going: the comparison with crowds that never moved is selection-prone. Ordinary players move mostly when already hurt (min HP 0.13 lower, deaths 7 points higher than comparable stayers); strong players move at no cost (min HP unchanged, deaths 1 point lower). Neither is the effect of the square.',
    'First-3-turn tactics are chosen in response to the crowd: stairs, Elbereth, prayer and items are used when the fight is already going badly, so their lower minimum HP does not show they cause it; step-away and stand-and-melee are the only tactics chosen about equally often at all HP levels. Holding stage, start HP and monster group fixed does not remove this selection.',
    'Elbereth: the action is read from the engrave prompt ending in Elbereth; about 3 in 4 engravings are made with no engaged hostile within 2 squares (resting or precaution), and about two thirds are followed by another within 30 turns, so a count of engravings is not a count of emergencies. "Fled or killed" is no hostile letter next to the hero 5 turns later. Elbereth scuffing by monsters fleeing is not in this source (SOURCE_CHECKS); the engraving is erased by the hero\'s own attacks, which 44% of strong engravings in a low-HP fight are followed by within 10 turns.',
    'Unseen-target volleys: a throw or fire counts as unseen when the status line shows Blind, the result line names "it", or no monster letter is on the screen at the last sample; a throw at a monster beyond the 7-square window or around a corner is counted only if no letter is drawn. Melee at "it" counts "You hit/miss/kill it".',
    'Intervals are 5th to 95th percentile of 400 account resamples; ordinary has 186 accounts and 923 crowds, so group-by-stage cells for ordinary are small (soldier ant, soldier, beetle cells have 4 to 11 crowds and are not evidence).',
]
SENTENCES = [
    'Strong players start moving 45% of the time when a crowd arrives, against 30% for ordinary players, and walk 5 or more squares to their stand in 5% of crowds against 1%.',
    'Doorways and the room squares beside them hold 42% of strong stands and 39% of ordinary stands; corridors hold 3% of strong stands and 7% of ordinary stands.',
    'Ordinary players stand on or beside stairs in 10% of crowds against 4% for strong players, and 72% of their stands on the stairs end by taking them.',
    'The square does not decide the outcome inside a cohort: strong crowds bottom out at 85% of HP and ordinary crowds at 71% whether the stand is a doorway, a wall or open floor.',
    'No opening move beats standing and fighting: stepping away ties it on minimum HP, and Elbereth, stairs, prayer and items all end lower because they are used when the crowd is already winning.',
]
FINDINGS = '''## Findings

Crowd = 3 or more hostile letters within 2 squares of the hero at a screen where the game waits for a key; the first 30 turns are measured. After dropping the elemental planes: 3,804 strong crowds (868 pieces, 186 accounts) and 923 ordinary crowds (515 pieces, 186 accounts). Intervals are 5th to 95th percentile over account resamples; "NOT DIFFERENT" means they overlap. Stand square tables are first because the main question is where the hero decides to fight.

1. Where the hero stands (table 1): doorways and the room squares beside them hold 42% of strong stands and 39% of ordinary stands (NOT DIFFERENT). Room wall or corner 14% and 14%. Open room floor 22% and 17% (strong higher). A cave level (Mines-like, no rooms) 15% and 14%. Corridors hold 3% of strong stands and 7% of ordinary stands (strong lower); no corridor class other than a junction (2.1% and 4.9%) has even 1% of stands. Nobody in either group hunts for a corridor in a crowd.
2. Open squares, not labels, limit attackers (source checks: monsters and the hero attack diagonally through doorways). A stand with 2 or fewer open squares is 7.0% of strong stands and 4.2% of ordinary stands (strong higher); the mean is 5.5 and 5.65 open squares (NOT DIFFERENT). Strong players are at a choke point when the crowd appears in 7.2% of crowds against 3.3%, and 4.9% against 2.3% reach one afterwards, but 93% of strong stands still have 3 or more open squares.
3. Whether the hero moves (table 2): 54.5% of strong crowds and 69.9% of ordinary crowds never see the hero change square (strong lower). Strong players move 1 to 4 squares before the stand in 25% of crowds against 15%, and 5 or more in 5.4% against 1.0%. When the stand is elsewhere it is toward the monsters in 69% of strong cases and 61% of ordinary cases, away in 25% and 32% (NOT DIFFERENT); the median stand is 1 square from the start, reached in 2 turns.
4. Escape route: strong players stand on or beside the stairs in 4.0% of crowds, ordinary players in 10.0% (strong lower). 72% of ordinary stands on the stairs end by taking them, 44% of strong ones (strong lower; 79 and 54 crowds). 4.0% of strong crowds and 8.7% of ordinary crowds end in stair use. Stairs are a retreat chosen by hurt ordinary players more than a planned stand.
5. Outcome by stand square: inside a cohort the class barely matters. Strong crowds bottom out at 0.84 to 0.89 of max HP at doorways, room squares, walls, open floor, caves and corridor junctions; ordinary at 0.71 to 0.73 for the same (0.79 at junctions). The exceptions are stairs (0.72 strong, 0.49 ordinary) and room corners (0.75, 0.59), squares chosen when the fight is already going badly (small n for corners). Deaths within 50 turns: 0.6% to 1.8% for strong stands at doorways, room squares and walls; 4% to 8% for ordinary.
6. Moving against staying: strong players who move to a stand end with the same minimum HP as comparable stayers (-0.004, interval -0.025 to 0.011) and 1.2 points fewer deaths; ordinary movers end 0.13 lower with 7 points more deaths, because they move after they are hurt (selection, not an effect of the squares). By stand class the strong rows are all inside their intervals of zero except stairs and room corners (lower: chosen in trouble) and a doorway (-0.026, interval touching 0).
7. Cohort gap that does not depend on position: strong crowds are bigger (3.7 monsters at the start against 3.35) and longer, yet reach a higher minimum HP (0.85 against 0.71) and die less (1.7% against 5.1% within 50 turns) at every stage: Dlvl 1-4 0.82 against 0.72, Dlvl 5-9 0.85 against 0.74, Dlvl 10+ 0.85 against 0.60. They kill 4.2 monsters per crowd against 2.1.
8. By monster group (table in stage and group sections; small cells flagged): the stand-square mix is NOT DIFFERENT for jackals, gnome/dwarf/orc packs, killer bees, giant beetles, zombies and werecreatures, except that strong players stand on open floor more against werecreatures (29% against 11%) and the "other" group has fewer corridor stands (2.1% against 6.5%). Minimum HP is higher for strong players against gnome/dwarf/orc packs, killer bees, zombies, werecreatures, soldier ants and soldiers; jackals and giant beetles are NOT DIFFERENT. The hero never moves in 39% of strong killer bee crowds and 37% of beetle crowds against 71% and 90% for ordinary (strong lower); soldier ant and soldier ordinary cells have 4 to 11 crowds.
9. By stage: at Dlvl 1-4 strong and ordinary stand squares are NOT DIFFERENT except more strong stands on open floor (24% against 13%) and fewer in corridors; at Dlvl 5-9 NOT DIFFERENT in every class; at Dlvl 10+ strong stand in doorways more (25% against 13%), beside or on stairs less (3.6% against 20%) and at squares with fewer open squares (5.4 against 6.3).
10. Fight or flee by HP band (table 10; decisions with an engaged monster next to the hero). Crowd against single monster, same cohort: above 2/3 HP the strong hero flees 13.6% of crowd decisions against 9.0% for single monsters, at 1/3 to 2/3 it flees 19.1% against 13.8% and fights 56% against 71%; ordinary players fight less and flee more in a crowd at the top two bands (fight 66% against 76% and 56% against 71%, flee 17.6% against 9.2% and 24% against 17%). At or below 1/3 HP flee rates are the same in a crowd and against one monster in both cohorts (strong 30% and 32%, ordinary 39% and 37%). Strong against ordinary: no difference in a crowd at any band except fleeing at full health (13.6% against 17.6%, strong lower); against single monsters ordinary players fight more at full health (76% against 66%) and nothing else differs.
11. First 3 turns (decision inferred from the next screen; no keys in the recordings): stand and melee 57% strong, 53% ordinary (NOT DIFFERENT); step away or to fewer open squares 22% and 19% (NOT DIFFERENT); wand, scroll, potion or spell 16% and 14% (NOT DIFFERENT); throw or fire 0.9% and 3.8%, stairs 2.7% and 6.8%, Elbereth 0.6% and 2.3%, prayer 0.2% and 0.8% (strong lower for all four). Strong players zap wands in 9.6% of crowds against 5.7% and see a fire, cold, lightning or death ray in 8.8% against 1.6% (strong higher); sleep rays 1.3% and 0.8%, read scrolls 2.5% and 2.2%, spells 10% and 12%, first attack ranged 12% and 14% (NOT DIFFERENT). A pet is within 2 squares in 8% of strong crowds and 21% of ordinary ones.
12. Best tactic: none beats standing and fighting. With stage, start HP band and monster group held fixed, stepping away (or to fewer open squares) is no different from standing and meleeing in minimum HP (+0.00 to +0.01) or deaths; wand, scroll, potion or spell is 0.02 to 0.04 lower; throw or fire 0.02 to 0.08 lower; Elbereth 0.23 to 0.33 lower; stairs 0.15 lower with 4.6 points more deaths; prayer 0.34 to 0.66 lower. This is selection: those tactics are used when the crowd is already winning (prayer starts at 0.50 HP and 31% at or below 1/3; Elbereth at 0.72), and holding the three controls fixed does not remove it. The honest reading: what strong players do in the first 3 turns differs from ordinary play by using fewer escapes, not by a better opening.
13. Unseen targets: 2.1% of strong melee attacks and 1.8% of ordinary ones are on a monster the hero cannot see (NOT DIFFERENT); 11.1% and 11.2% of thrown or fired volleys are at an unseen target (blind 3.1% and 2.1%, result naming "it" 3.0% and 2.5%, no monster letter on screen 6.2% and 7.5%; all NOT DIFFERENT), and 15.7% and 16.9% of those unseen volleys are fired from a corridor square (NOT DIFFERENT). Per 1,000 observed turns strong players attack unseen monsters in melee 2.1 times against 0.9 (strong higher), a rate difference from fighting more, not a different share.
14. Elbereth: 1,883 strong and 1,805 ordinary engravings; 77% and 73% are made with no engaged hostile within 2 squares (resting or precaution), 20% and 25% in a fight with 1 to 2 monsters near, 2.7% and 1.6% in a crowd (51 and 28 engravings). In a crowd the median HP fraction is 0.56 strong and 0.51 ordinary, quartiles 0.30 to 0.79 and 0.24 to 0.74 (NOT DIFFERENT), the median absolute HP 46 and 26 (differ), 3 and 2 monsters adjacent, 6 and 4.5 turns into the fight. In a fight with 1 to 2 monsters near the median is 0.75 and 0.61 of max HP (NOT DIFFERENT). After a crowd engraving the hero attacked within 10 turns in 67% (strong) and 32% (ordinary), which erases it in this source (strong higher); 10% and 7% died within 50 turns (NOT DIFFERENT). @ or H is among the adjacent letters in 22% and 11% of crowd engravings; humans ignore Elbereth (monmove.c:259-261) and in the H class only minotaurs do (monmove.c:301); this source has no scuff when a monster flees.
\n## Tables'''


def main(inp, outj, outm):
    D = json.load(open(inp))
    pieces = D['pieces']
    crowds, fights, elb, singles, un = [], [], [], [], []
    turns = {True: collections.Counter(), False: collections.Counter()}
    pc_acc = {True: set(), False: set()}
    n_pieces = collections.Counter()
    for p in pieces:
        n_pieces[p['strong']] += 1; pc_acc[p['strong']].add(p['account'])
        crowds += p['crowds']; fights += p['fights']; elb += p['elbereth']
        for k, v in p['turns'].items(): turns[p['strong']][k] += v
        for d in p['decisions']:
            singles.append({'account': p['account'], 'strong': p['strong'], 'd': d[1], 'hp': d[2], 'mhp': d[3], 'act': d[4], 'n7': d[5], 'n2': d[6], 'xl': d[7], 'piece': p['id']})
        u = dict(p['unseen']); u.update(account=p['account'], strong=p['strong'], turns=sum(p['turns'].values())); un.append(u)
    # the elemental planes and the Astral Plane read as Dlvl 1-4 in the scan's status parse: drop anything at Dlvl 1-4 with XL 14 or more
    # (no one revisits the top four levels at XL 14 and meets a crowd there) and the plane monsters
    PLANE = {'water elemental', 'air elemental', 'fire elemental', 'earth elemental', 'energy vortex', 'steam vortex', 'electric eel', 'giant eel'}
    def endgame(r): return (r.get('d') is not None and r['d'] <= 4 and (r.get('xl') or 0) >= 14) or bool(PLANE & set(r.get('species', ())))
    ndrop = {'crowds': sum(1 for c in crowds if endgame(c)), 'fights': sum(1 for c in fights if endgame(c)), 'elbereth': sum(1 for e in elb if endgame(e)),
             'decisions': sum(1 for d in singles if d['d'] is not None and d['d'] <= 4 and (d['xl'] or 0) >= 14)}
    crowds = [c for c in crowds if not endgame(c)]; fights = [c for c in fights if not endgame(c)]; elb = [e for e in elb if not endgame(e)]
    singles = [d for d in singles if not (d['d'] is not None and d['d'] <= 4 and (d['xl'] or 0) >= 14)]
    keep = ('stairs', 'next to stairs')
    cv = lambda l: l if l in keep else cs.CAVE
    for c in crowds:
        if c['cave']:
            c['labs'] = [[l[0], l[1], cv(l[2])] + l[3:] for l in c['labs']]
            c['decisions'] = [d[:4] + [cv(d[4]) if d[4] else d[4]] + d[5:] for d in c['decisions']]
            st = c['stand']; st['label0'] = cv(st['label0'])
            if st.get('stand'): st['stand'] = cv(st['stand']); st['base'] = 'cave'
            c['visited'] = sorted({cv(v) for v in c['visited']})
    for f in fights:
        if f['cave'] and f['stand'].get('stand'): f['stand']['stand'] = cv(f['stand']['stand']); f['stand']['base'] = 'cave'
    CS = [c for c in crowds if c['strong'] and c['stage']]; CO = [c for c in crowds if not c['strong'] and c['stage']]
    out = {'meta': {'pieces_strong': n_pieces[True], 'pieces_ordinary': n_pieces[False], 'accounts_strong': len(pc_acc[True]),
                    'accounts_ordinary': len(pc_acc[False]), 'crowds_strong': len(CS), 'crowds_ordinary': len(CO),
                    'observed_turns_strong': sum(turns[True].values()), 'observed_turns_ordinary': sum(turns[False].values()),
                    'errors': len(D.get('errors', [])), 'dropped_as_endgame': ndrop}}
    md = []
    M = out['meta']
    out['source_checks'] = SOURCE_CHECKS
    out['caveats'] = CAVEATS
    out['book_sentences'] = SENTENCES
    # ---------- 1. stand square
    def stand_tables(S, O, name):
        sres = {}
        S1 = [c for c in S if c['stand'].get('stand') is not None]; O1 = [c for c in O if c['stand'].get('stand') is not None]
        rows = []; js = {}
        for l in cs.LABELS:
            a = rate(S1, lambda r, l=l: 1 if stand_label(r) == l else 0); b = rate(O1, lambda r, l=l: 1 if stand_label(r) == l else 0)
            v = verdict(a, b); rows.append([l, fmt(a), fmt(b), v]); js[l] = {'strong': a, 'ordinary': b, 'verdict': v}
        for nm, f in (('any corridor class', lambda r: stand_base(r) == 'corridor' or stand_label(r) == 'corridor next to opening'),
                      ('doorway or room next to doorway', lambda r: stand_label(r) in ('doorway', 'room next to doorway')),
                      ('stairs or next to stairs', lambda r: stand_label(r) in ('stairs', 'next to stairs')),
                      ('room wall or corner', lambda r: stand_label(r) in ('room wall', 'room corner'))):
            a = rate(S1, lambda r, f=f: 1 if f(r) else 0); b = rate(O1, lambda r, f=f: 1 if f(r) else 0)
            v = verdict(a, b); rows.append(['**' + nm + '**', fmt(a), fmt(b), v]); js[nm] = {'strong': a, 'ordinary': b, 'verdict': v}
        sres['label'] = js
        md.append('### %s: stand square class (share of %s with at least one attack)\n\n' % (name[0], name[1]) + md_table(['stand square', 'strong %', 'ordinary %', 'verdict'], rows))
        rows = []; js = {}
        for bname, f in (('2 or fewer open squares', lambda r: stand_open(r) <= 2), ('3', lambda r: stand_open(r) == 3), ('4 to 5', lambda r: 4 <= stand_open(r) <= 5), ('6 to 8', lambda r: stand_open(r) >= 6)):
            a = rate(S1, lambda r: 1 if f(r) else 0); b = rate(O1, lambda r: 1 if f(r) else 0)
            v = verdict(a, b); rows.append([bname, fmt(a), fmt(b), v]); js[bname] = {'strong': a, 'ordinary': b, 'verdict': v}
        a = rate(S1, lambda r: stand_open(r)); b = rate(O1, lambda r: stand_open(r))
        rows.append(['mean open squares', fmt(a, 2, False), fmt(b, 2, False), verdict(a, b)]); js['mean'] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
        sres['open8'] = js
        md.append('Open squares around the stand square (' + name[1] + '):\n\n' + md_table(['open of 8', 'strong %', 'ordinary %', 'verdict'], rows))
        return sres

    def stand_open(r): return r['stand']['open']

    out['stand_crowds'] = stand_tables(CS, CO, ('Crowds', 'crowds'))
    # movement
    def move_tables(S, O, name):
        items = [('never moved (stood where the crowd found them)', lambda r: r['stand']['never_moved']),
                 ('moved, stand square 0 moves from start (stand = start square)', lambda r: (not r['stand']['never_moved']) and r['stand'].get('dist') == 0),
                 ('stand 1 to 4 moves from the start', lambda r: r['stand'].get('moves_to') is not None and 1 <= r['stand']['moves_to'] <= 4),
                 ('walked 5 or more moves to the stand', lambda r: r['stand'].get('moves_to') is not None and r['stand']['moves_to'] >= 5)]
        rows = []; js = {}
        for l, f in items:
            a = rate(S, lambda r, f=f: 1 if f(r) else 0); b = rate(O, lambda r, f=f: 1 if f(r) else 0)
            v = verdict(a, b); rows.append([l, fmt(a), fmt(b), v]); js[l] = {'strong': a, 'ordinary': b, 'verdict': v}
        S1 = [c for c in S if c['stand'].get('stand') is not None and not c['stand']['never_moved'] and c['stand'].get('dist', 0) > 0]
        O1 = [c for c in O if c['stand'].get('stand') is not None and not c['stand']['never_moved'] and c['stand'].get('dist', 0) > 0]
        for dname in ('toward', 'away', 'sideways'):
            a = rate(S1, lambda r, d=dname: 1 if r['stand']['dir'] == d else 0); b = rate(O1, lambda r, d=dname: 1 if r['stand']['dir'] == d else 0)
            v = verdict(a, b); rows.append(['of crowds with a stand elsewhere: stand is %s the monsters' % dname, fmt(a), fmt(b), v]); js['dir ' + dname] = {'strong': a, 'ordinary': b, 'verdict': v}
        for lab in ('stairs',):
            pass
        for nm, key in (('moves to the stand, median', 'moves_to'), ('turns to the first attack at the stand, median', 'turns_to'), ('distance of stand from start, median (squares)', 'dist')):
            a = quant(S1, lambda r, k=key: r['stand'].get(k)); b = quant(O1, lambda r, k=key: r['stand'].get(k))
            rows.append([nm, '%s (%s to %s); n=%d' % (a.get('q50'), a.get('med_lo'), a.get('med_hi'), a['n']), '%s (%s to %s); n=%d' % (b.get('q50'), b.get('med_lo'), b.get('med_hi'), b['n']), 'NOT DIFFERENT' if (a.get('med_hi', 0) >= b.get('med_lo', 1e9) and b.get('med_hi', 0) >= a.get('med_lo', 1e9)) else 'differ']); js[nm] = {'strong': a, 'ordinary': b}
        md.append('### %s: how far the hero went to stand\n\n' % name + md_table(['', 'strong', 'ordinary', 'verdict'], rows))
        return js
    out['move_crowds'] = move_tables(CS, CO, 'Crowds')
    # escape route
    def stair_tables(S, O):
        rows = []; js = {}
        S1 = [c for c in S if c['stand'].get('stand') is not None]; O1 = [c for c in O if c['stand'].get('stand') is not None]
        for nm, f in (('stand on stairs', lambda r: stand_label(r) == 'stairs'), ('stand next to stairs', lambda r: stand_label(r) == 'next to stairs'),
                      ('stand on or next to stairs', lambda r: stand_label(r) in ('stairs', 'next to stairs'))):
            a = rate(S1, lambda r, f=f: 1 if f(r) else 0); b = rate(O1, lambda r, f=f: 1 if f(r) else 0)
            v = verdict(a, b); rows.append([nm + ' (share of crowds with a stand)', fmt(a), fmt(b), v]); js[nm] = {'strong': a, 'ordinary': b, 'verdict': v}
            Sf = [c for c in S1 if f(c)]; Of = [c for c in O1 if f(c)]
            a = rate(Sf, lambda r: 1 if r['stairs'] else 0); b = rate(Of, lambda r: 1 if r['stairs'] else 0)
            v = verdict(a, b); rows.append(['  of those: crowd ends in stair use', fmt(a), fmt(b), v]); js[nm + ' ends in stairs'] = {'strong': a, 'ordinary': b, 'verdict': v}
        a = rate(S, lambda r: 1 if r['stairs'] else 0); b = rate(O, lambda r: 1 if r['stairs'] else 0)
        rows.append(['any crowd ends in stair use', fmt(a), fmt(b), verdict(a, b)]); js['any stairs'] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
        md.append('### Escape route: stands on stairs\n\n' + md_table(['', 'strong %', 'ordinary %', 'verdict'], rows))
        return js
    out['stairs'] = stair_tables(CS, CO)
    # position at start and moves into classes
    rows = []; js = {}
    for l in cs.LABELS:
        a = rate(CS, lambda r, l=l: 1 if r['labs'][0][2] == l else 0); b = rate(CO, lambda r, l=l: 1 if r['labs'][0][2] == l else 0)
        a2 = rate(CS, lambda r, l=l: 1 if l in r['visited'] else 0); b2 = rate(CO, lambda r, l=l: 1 if l in r['visited'] else 0)
        d1 = rate(CS, lambda r, l=l: sum(1 for d in r['decisions'] if d[4] == l), lambda r: len(r['decisions']))
        d2 = rate(CO, lambda r, l=l: sum(1 for d in r['decisions'] if d[4] == l), lambda r: len(r['decisions']))
        rows.append([l, fmt(a), fmt(b), verdict(a, b), fmt(a2), fmt(b2), verdict(a2, b2), fmt(d1), fmt(d2), verdict(d1, d2)])
        js[l] = {'start': {'strong': a, 'ordinary': b}, 'moved_into': {'strong': a2, 'ordinary': b2}, 'decisions': {'strong': d1, 'ordinary': d2}}
    out['position'] = js
    md.append('### Position at the start of the crowd, moves into each class, and position at decisions\n\n"moved into" = share of crowds in which the hero stood on a square of that class other than the starting square at some later sample.\n\n' +
              md_table(['position', 'at start: strong %', 'ordinary %', 'verdict', 'moved into: strong %', 'ordinary %', 'verdict', 'decisions: strong %', 'ordinary %', 'verdict'], rows))
    # open squares at start vs at stand
    rows = []
    for nm, fn in (('open squares at the start', lambda r: r['labs'][0][3]), ('open squares at the stand', lambda r: r['stand'].get('open')), ('fewest open squares reached in the crowd', lambda r: min(l[3] for l in r['labs']))):
        a = rate([c for c in CS if fn(c) is not None], fn); b = rate([c for c in CO if fn(c) is not None], fn)
        rows.append([nm, fmt(a, 2, False), fmt(b, 2, False), verdict(a, b)])
    md.append('Mean open squares around the hero:\n\n' + md_table(['', 'strong', 'ordinary', 'verdict'], rows))

    # ---------- outcomes by stand class
    def outc(recs):
        return {'n': len(recs), 'hpmin': rate(recs, lambda r: r['hpmin']), 'kills': rate(recs, lambda r: r['kills_h']), 'died50': rate(recs, lambda r: 1 if r['died50'] else 0),
                'cleared': rate(recs, lambda r: 1 if r['outcome'] == 'cleared' else 0), 'left': rate(recs, lambda r: 1 if r['outcome'] == 'left level' else 0)}
    rows = []; js = {}
    for coh, R in (('strong', CS), ('ordinary', CO)):
        for l in cs.LABELS + [None]:
            sub = [c for c in R if (stand_label(c) == l if l else c['stand'].get('stand') is None)]
            o = outc(sub); js.setdefault(l or 'no attack', {})[coh] = o
            rows.append([coh, l or 'no attack made', o['n'], fmt(o['hpmin'], 2, False), fmt(o['kills'], 2, False), fmt(o['died50']), fmt(o['cleared']), fmt(o['left'])])
    out['outcome_by_stand'] = js
    md.append('### Outcome by stand square class (pooled over stage; see the stage-controlled table below)\n\n' +
              md_table(['cohort', 'stand square', 'crowds', 'minimum HP fraction, mean', 'hero kills per crowd', 'died within 50 turns %', 'cleared %', 'left level %'], rows))
    # controlled: stand class vs stayer baseline
    def baseline_delta(R, coh):
        stay = collections.defaultdict(list)
        for c in CS + CO:
            if c['stand']['never_moved']: stay[(c['labs'][0][2], c['stage'])].append((c['hpmin'], 1 if c['died50'] else 0))
        res = collections.defaultdict(list)
        for c in R:
            if c['stand']['never_moved'] or c['stand'].get('stand') is None: continue
            b = stay.get((c['labs'][0][2], c['stage']))
            if not b or len(b) < 5: continue
            hb = sum(x[0] for x in b) / len(b); db = sum(x[1] for x in b) / len(b)
            r2 = dict(account=c['account'], d_hp=c['hpmin'] - hb, d_died=(1 if c['died50'] else 0) - db)
            res[c['stand']['stand']].append(r2); res['ALL'].append(r2)
        return res
    rows = []; js = {}
    for coh, R in (('strong', CS), ('ordinary', CO)):
        res = baseline_delta(R, coh)
        for l in cs.LABELS + ['ALL']:
            if l not in res: continue
            a = rate(res[l], lambda r: r['d_hp']); b = rate(res[l], lambda r: r['d_died'])
            js.setdefault(l, {})[coh] = {'d_hpmin': a, 'd_died50': b}
            rows.append([coh, l, a['n'], fmt(a, 3, False), fmt(b, 3, False)])
    out['stand_vs_stay'] = js
    md.append('### Moving to a stand square against staying put\n\nFor each crowd where the hero moved and then stood at a square: its minimum HP fraction and death rate minus the mean of crowds where the hero never moved from a square of the same class as this crowd\'s starting square, same stage (stayer groups of 5 or more). This is where the hero would have fought had they stayed, estimated from other crowds. Selection caveat in the caveats section.\n\n' +
              md_table(['cohort', 'stand square reached', 'moved crowds', 'min HP fraction minus stayers (mean)', 'death within 50 turns minus stayers (mean)'], rows))

    # ---------- by stage and by group
    def by_cut(cut_name, cuts, fkey):
        rows = []; js = {}
        for cname in cuts:
            S = [c for c in CS if c[fkey] == cname]; O = [c for c in CO if c[fkey] == cname]
            S1 = [c for c in S if c['stand'].get('stand') is not None]; O1 = [c for c in O if c['stand'].get('stand') is not None]
            cell = {'crowds': [len(S), len(O)]}
            r = [cname, '%d / %d' % (len(S), len(O))]
            for nm, f in (('corridor', lambda c: stand_base(c) == 'corridor'), ('doorway', lambda c: stand_base(c) == 'doorway'), ('stairs or next to stairs', lambda c: stand_label(c) in ('stairs', 'next to stairs')),
                          ('room wall or corner', lambda c: stand_label(c) in ('room wall', 'room corner')), ('room open floor', lambda c: stand_label(c) == 'room open floor'), ('room next to doorway', lambda c: stand_label(c) == 'room next to doorway')):
                a = rate(S1, lambda c, f=f: 1 if f(c) else 0); b = rate(O1, lambda c, f=f: 1 if f(c) else 0)
                r.append('%s / %s %s' % (pct(a['v']), pct(b['v']), '' if verdict(a, b) == 'NOT DIFFERENT' else '(' + verdict(a, b) + ')')); cell[nm] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
            a = rate(S1, lambda c: c['stand']['open']); b = rate(O1, lambda c: c['stand']['open'])
            r.append('%s / %s %s' % (round(a['v'], 2) if a['v'] is not None else None, round(b['v'], 2) if b['v'] is not None else None, '' if verdict(a, b) == 'NOT DIFFERENT' else '(' + verdict(a, b) + ')'))
            cell['open'] = {'strong': a, 'ordinary': b}
            a = rate(S, lambda c: 1 if c['stand']['never_moved'] else 0); b = rate(O, lambda c: 1 if c['stand']['never_moved'] else 0)
            r.append('%s / %s %s' % (pct(a['v']), pct(b['v']), '' if verdict(a, b) == 'NOT DIFFERENT' else '(' + verdict(a, b) + ')')); cell['never_moved'] = {'strong': a, 'ordinary': b}
            for nm, key in (('hpmin', lambda c: c['hpmin']), ('died', lambda c: 1 if c['died50'] else 0)):
                a = rate(S, key); b = rate(O, key)
                r.append('%s / %s %s' % (round(a['v'], 2) if a['v'] is not None else None, round(b['v'], 2) if b['v'] is not None else None, '' if verdict(a, b) == 'NOT DIFFERENT' else '(' + verdict(a, b) + ')')); cell[nm] = {'strong': a, 'ordinary': b}
            rows.append(r); js[cname] = cell
        md.append('### Stand square by %s (strong / ordinary, %%; "(strong higher/lower)" marks non-overlapping intervals)\n\n' % cut_name +
                  md_table([cut_name, 'crowds s/o', 'corridor', 'doorway', 'stairs or next', 'room wall or corner', 'room open floor', 'room next to doorway', 'open squares at stand', 'never moved', 'min HP fraction', 'died in 50 turns'], rows))
        return js
    out['by_stage'] = by_cut('stage', STAGES, 'stage')
    out['by_group'] = by_cut('monster group', GROUPS, 'group')

    # ---------- single serious fights
    FS = [f for f in fights if f['strong'] and f['stage']]; FO = [f for f in fights if not f['strong'] and f['stage']]
    serious = lambda f: f['hpmin'] <= 0.5
    out['fights'] = {'strong': len(FS), 'ordinary': len(FO)}
    for nm, flt in (('single-monster fights with 4 or more adjacent screens', lambda f: True), ('serious single fights (HP fell to 1/2 or below)', serious)):
        S1 = [f for f in FS if flt(f) and f['stand'].get('stand') is not None]; O1 = [f for f in FO if flt(f) and f['stand'].get('stand') is not None]
        rows = []; js = {}
        for l in cs.LABELS:
            a = rate(S1, lambda r, l=l: 1 if stand_label(r) == l else 0); b = rate(O1, lambda r, l=l: 1 if stand_label(r) == l else 0)
            rows.append([l, fmt(a), fmt(b), verdict(a, b)]); js[l] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
        a = rate(S1, lambda r: r['stand']['open']); b = rate(O1, lambda r: r['stand']['open'])
        rows.append(['mean open squares at stand', fmt(a, 2, False), fmt(b, 2, False), verdict(a, b)])
        a = rate([f for f in FS if flt(f)], lambda r: 1 if r['stand']['never_moved'] else 0); b = rate([f for f in FO if flt(f)], lambda r: 1 if r['stand']['never_moved'] else 0)
        rows.append(['never moved', fmt(a), fmt(b), verdict(a, b)]); js['never moved'] = {'strong': a, 'ordinary': b}
        out['fights_' + nm[:6]] = js
        md.append('### Stand square in %s\n\n' % nm + md_table(['stand square', 'strong %', 'ordinary %', 'verdict'], rows))

    # ---------- crowd measures (earlier questions)
    def chokes(c): return c['labs'][0][3] <= 2
    items = [('hero at a choke point (2 or fewer open squares) at the start', lambda c: chokes(c)),
             ('reached a choke point later (start was not one)', lambda c: (not chokes(c)) and min(l[3] for l in c['labs']) <= 2),
             ('moved to a square with fewer open squares during the crowd', lambda c: any(c['labs'][k][1] != c['labs'][k - 1][1] and c['labs'][k][3] < c['labs'][k - 1][3] for k in range(1, len(c['labs'])))),
             ('stair use ends the crowd', lambda c: bool(c['stairs'])), ('Elbereth engraved', lambda c: any(a[1] == 'elbereth' for a in c['acts'])),
             ('first attack ranged', lambda c: c['first_attack'] == 'ranged'),
             ('any wand zap', lambda c: any(a[1] == 'zap' for a in c['acts'])), ('any scroll read', lambda c: any(a[1] == 'read' for a in c['acts'])),
             ('any potion quaffed', lambda c: any(a[1] == 'quaff' for a in c['acts'])), ('any spell cast', lambda c: any(a[1] == 'cast' for a in c['acts'])),
             ('sleep ray message', lambda c: 'sleep_ray' in c['flags']), ('fire, cold, lightning or death ray message', lambda c: bool({'fire_ray', 'cold_ray', 'lightning_ray', 'death_ray'} & set(c['flags']))),
             ('scare monster read message', lambda c: 'scare_read' in c['flags']), ('prayer', lambda c: any(a[1] == 'pray' for a in c['acts'])),
             ('pet within 2 squares at the start', lambda c: c['pet2']), ('pet in view (7 squares) at the start', lambda c: c['pet7']),
             ('hero HP at or below 1/2 at the start', lambda c: c['hp0'] <= 0.5)]
    rows = []; js = {}
    for l, f in items:
        a = rate(CS, lambda r, f=f: 1 if f(r) else 0); b = rate(CO, lambda r, f=f: 1 if f(r) else 0)
        rows.append([l, fmt(a), fmt(b), verdict(a, b)]); js[l] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
    for l, f in (('HP fraction at the start, mean', lambda c: c['hp0']), ('minimum HP fraction, mean', lambda c: c['hpmin']), ('hero kills per crowd', lambda c: c['kills_h']),
                 ('monsters within 2 at the start, mean', lambda c: c['n0']), ('peak monsters within 2, mean', lambda c: c['npeak']), ('turns from first to last crowd screen, mean', lambda c: c['t1'] - c['t0'])):
        a = rate(CS, f); b = rate(CO, f)
        rows.append([l, fmt(a, 2, False), fmt(b, 2, False), verdict(a, b)]); js[l] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
    for o in ('cleared', 'left level', 'dispersed', 'died'):
        a = rate(CS, lambda r, o=o: 1 if r['outcome'] == o else 0); b = rate(CO, lambda r, o=o: 1 if r['outcome'] == o else 0)
        rows.append(['outcome: ' + o + ('' if o != 'died' else ' (within 50 turns of the crowd)'), fmt(a), fmt(b), verdict(a, b)]); js['outcome ' + o] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
    out['measures'] = js
    md.append('### What the hero does in a crowd (share of crowds unless stated)\n\n' + md_table(['', 'strong', 'ordinary', 'verdict'], rows))
    # crowds per 1,000 turns
    def per1000(R, coh):
        tn = sum(turns[coh].values()); return len(R) / tn * 1000
    out['crowds_per_1000_turns'] = {'strong': per1000(CS, True), 'ordinary': per1000(CO, False)}

    # by group x stage outcomes
    rows = []; js = {}
    for g in GROUPS:
        for st in STAGES:
            S = [c for c in CS if c['group'] == g and c['stage'] == st]; O = [c for c in CO if c['group'] == g and c['stage'] == st]
            if len(S) + len(O) < 10: continue
            cell = {}
            r = [g, st, '%d / %d' % (len(S), len(O))]
            for nm, key in (('hpmin', lambda c: c['hpmin']), ('died', lambda c: 1 if c['died50'] else 0), ('kills', lambda c: c['kills_h']), ('choke', lambda c: 1 if chokes(c) else 0)):
                a = rate(S, key); b = rate(O, key)
                r.append('%s / %s %s' % (round(a['v'], 2) if a['v'] is not None else None, round(b['v'], 2) if b['v'] is not None else None, '' if verdict(a, b) in ('NOT DIFFERENT', 'too few') else '(' + verdict(a, b) + ')')); cell[nm] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
            rows.append(r); js[g + ' | ' + st] = cell
    out['group_stage'] = js
    md.append('### Monster group by stage (strong / ordinary; cells with fewer than 10 crowds omitted)\n\n' +
              md_table(['group', 'stage', 'crowds s/o', 'min HP fraction', 'died within 50 turns', 'hero kills per crowd', 'at a choke point at the start'], rows))

    # ---------- fight vs flee by HP band
    SS = [d for d in singles if d['strong'] and d['hp'] is not None and d['mhp']]; SO = [d for d in singles if not d['strong'] and d['hp'] is not None and d['mhp']]
    rows = []; js = {}
    for ctxn, cf in (('crowd (3+ within 2)', lambda d: d['n2'] >= 3), ('single monster in view', lambda d: d['n7'] == 1), ('two monsters in view', lambda d: d['n7'] == 2 and d['n2'] < 3)):
        for bn, bf in BANDS:
            for grp in ('fight', 'flee'):
                f = lambda d, cf=cf, bf=bf: cf(d) and bf(d['hp'] / d['mhp'])
                a = rate([d for d in SS if f(d)], lambda d, grp=grp: 1 if act_group(d['act']) == grp else 0); b = rate([d for d in SO if f(d)], lambda d, grp=grp: 1 if act_group(d['act']) == grp else 0)
                rows.append([ctxn, bn, grp, fmt(a), fmt(b), verdict(a, b)]); js['%s | %s | %s' % (ctxn, bn, grp)] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
    out['fight_flee'] = js
    md.append('### Fight or flee by HP band, crowd against single monster (decisions with an engaged monster next to the hero)\n\nfight = melee, throw or fire; flee = step away, stairs, Elbereth, prayer, wand, scroll, potion, spell or apply; the rest is wait, search, sidestep and unread actions.\n\n' +
              md_table(['situation', 'HP', 'action', 'strong %', 'ordinary %', 'verdict'], rows))

    # ---------- first 3 turns and best tactic
    for c in CS + CO: c['tactic'] = tactic(c)
    rows = []; js = {}
    for t in TACTICS:
        a = rate(CS, lambda r, t=t: 1 if r['tactic'] == t else 0); b = rate(CO, lambda r, t=t: 1 if r['tactic'] == t else 0)
        rows.append([t, fmt(a), fmt(b), verdict(a, b)]); js[t] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
    out['first3'] = js
    md.append('### First 3 turns after the crowd appears: the main tactic (priority: stairs, Elbereth, wand/scroll/potion/spell, prayer, step away, throw or fire, else stand and melee)\n\nReads actions from the screens and prompts; key presses are not in the recordings.\n\n' + md_table(['tactic', 'strong %', 'ordinary %', 'verdict'], rows))
    ALL = CS + CO
    def hpband(f): return 0 if f > 2 / 3 else 1 if f > 1 / 3 else 2
    CONTROLS = {'stage': lambda c: c['stage'], 'stage x start HP': lambda c: (c['stage'], hpband(c['hp0'])),
                'stage x monster group': lambda c: (c['stage'], c['group'])}
    def baselines(kf):
        g = collections.defaultdict(list)
        for c in ALL:
            if c['tactic'] == 'stand and melee': g[kf(c)].append(c)
        return {k: (np.mean([c['hpmin'] for c in v]), np.mean([1 if c['died50'] else 0 for c in v])) for k, v in g.items() if len(v) >= 5}
    BASE = {n: baselines(kf) for n, kf in CONTROLS.items()}
    def adj(recs, kf, base, which):
        byacc = collections.defaultdict(list)
        for c in recs:
            b = base.get(kf(c))
            if b is None: continue
            byacc[c['account']].append((c['hpmin'] if which == 0 else (1 if c['died50'] else 0)) - b[which])
        n = sum(len(v) for v in byacc.values())
        if n == 0: return {'v': None, 'n': 0, 'lo': None, 'hi': None}
        arr = np.array([[sum(v), len(v)] for v in byacc.values()], dtype=float)
        v = arr[:, 0].sum() / arr[:, 1].sum()
        if n < 10 or len(arr) < 2: return {'v': float(v), 'n': n, 'lo': None, 'hi': None}
        idx = rng.integers(0, len(arr), (B, len(arr))); s_ = arr[idx].sum(1); r = s_[:, 0] / np.maximum(s_[:, 1], 1)
        return {'v': float(v), 'n': n, 'lo': float(np.percentile(r, 5)), 'hi': float(np.percentile(r, 95))}
    rows = []; js = {}
    for t in TACTICS:
        sub = [c for c in ALL if c['tactic'] == t]
        raw = rate(sub, lambda c: c['hpmin']); rawd = rate(sub, lambda c: 1 if c['died50'] else 0); h0 = rate(sub, lambda c: c['hp0'])
        low = rate(sub, lambda c: 1 if c['hp0'] <= 1 / 3 else 0)
        js[t] = {'n': len(sub), 'hpmin_raw': raw, 'died_raw': rawd, 'hp0': h0, 'start_below_third': low}
        row = [t, len(sub), fmt(h0, 2, False), fmt(low), fmt(raw, 2, False), fmt(rawd)]
        for nm, kf in CONTROLS.items():
            a1 = adj(sub, kf, BASE[nm], 0); a2 = adj(sub, kf, BASE[nm], 1)
            js[t]['hpmin_minus_melee ' + nm] = a1; js[t]['died_minus_melee ' + nm] = a2
            row += [fmt(a1, 3, False), fmt(a2, 3, False)]
        rows.append(row)
    out['tactic_outcomes'] = js
    heads = ['tactic', 'crowds', 'start HP fraction mean', 'start at or below 1/3 %', 'min HP fraction mean', 'died in 50 turns %']
    for nm in CONTROLS: heads += ['min HP minus melee (%s)' % nm, 'death rate minus melee (%s)' % nm]
    md.append('### Outcome by first-3-turns tactic, strong and ordinary pooled, controlled for stage, start HP and monster group\n\n"minus melee (control)": the tactic\'s minimum HP fraction (or death rate) minus the mean of stand-and-melee crowds in the same stratum of the control (strata with at least 5 melee crowds; start HP bands above 2/3, 1/3 to 2/3, at or below 1/3), averaged over the tactic\'s crowds; interval = account resamples. Death columns are differences in rate (fraction).\n\n' +
              md_table(heads, rows))
    # tactic by cohort
    rows = []; js2 = {}
    for t in TACTICS:
        for coh, R in (('strong', CS), ('ordinary', CO)):
            sub = [c for c in R if c['tactic'] == t]
            a = rate(sub, lambda c: c['hpmin']); b = rate(sub, lambda c: 1 if c['died50'] else 0)
            rows.append([t, coh, len(sub), fmt(a, 2, False), fmt(b)]); js2.setdefault(t, {})[coh] = {'hpmin': a, 'died': b}
    out['tactic_by_cohort'] = js2
    md.append('Same, by cohort (raw):\n\n' + md_table(['tactic', 'cohort', 'crowds', 'min HP fraction', 'died in 50 turns %'], rows))

    # ---------- unseen targets
    U = [u for u in un if u['strong']]; V = [u for u in un if not u['strong']]
    def urate(num, den):
        a = rate(U, lambda u: u.get(num, 0), lambda u: u.get(den, 0) if isinstance(den, str) else 1000.0 * 0 + den(u)); b = rate(V, lambda u: u.get(num, 0), lambda u: u.get(den, 0) if isinstance(den, str) else den(u))
        return a, b
    rows = []; js = {}
    for nm, num, den in (('melee attacks on an unseen monster ("You hit it") per melee attack', 'melee_it', 'melee'),
                         ('thrown or fired volleys that are at an unseen target (blind, result names "it", or no monster letter on screen) per volley', 'ranged_unseen', 'ranged'),
                         ('  of volleys: hero Blind', 'ranged_blind', 'ranged'), ('  of volleys: result names "it"', 'ranged_it', 'ranged'), ('  of volleys: no monster letter on screen', 'ranged_noletter', 'ranged'),
                         ('volleys fired from a corridor square per volley', 'ranged_corridor', 'ranged'), ('unseen-target volleys fired from a corridor square per unseen volley', 'ranged_unseen_corridor', 'ranged_unseen')):
        a, b = urate(num, den); rows.append([nm, fmt(a), fmt(b), verdict(a, b)]); js[nm] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
    for nm, num in (('volleys thrown or fired per 1,000 observed turns', 'ranged'), ('unseen-target volleys per 1,000 observed turns', 'ranged_unseen'), ('melee attacks on an unseen monster per 1,000 observed turns', 'melee_it')):
        a = rate(U, lambda u: u.get(num, 0), lambda u: u['turns'] / 1000.0); b = rate(V, lambda u: u.get(num, 0), lambda u: u['turns'] / 1000.0)
        rows.append([nm, fmt(a, 2, False), fmt(b, 2, False), verdict(a, b)]); js[nm] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
    tot = lambda L, k: sum(u.get(k, 0) for u in L)
    out['unseen'] = js; out['unseen_counts'] = {'strong': {k: tot(U, k) for k in ('melee', 'melee_it', 'ranged', 'ranged_unseen', 'ranged_blind', 'ranged_it', 'ranged_noletter', 'ranged_corridor', 'ranged_unseen_corridor')},
                                                  'ordinary': {k: tot(V, k) for k in ('melee', 'melee_it', 'ranged', 'ranged_unseen', 'ranged_blind', 'ranged_it', 'ranged_noletter', 'ranged_corridor', 'ranged_unseen_corridor')}}
    md.append('### Attacks on monsters the hero cannot see\n\nPer piece sums, ratio of sums with account-resampled intervals. Raw counts are in the json (`unseen_counts`).\n\n' + md_table(['', 'strong', 'ordinary', 'verdict'], rows))

    # ---------- Elbereth
    ES = [e for e in elb if e['strong']]; EO = [e for e in elb if not e['strong']]
    rows = []; js = {}
    for ctxn, cf in (('all engravings', lambda e: True), ('in a crowd (3+ within 2)', lambda e: e['crowd']), ('in a fight with 1 to 2 within 2', lambda e: 1 <= e['n2'] < 3),
                     ('no engaged hostile within 2 (precaution or rest)', lambda e: e['n2'] == 0)):
        for nm, val in (('HP fraction', lambda e: e['frac']), ('absolute HP', lambda e: e['hp']), ('turns since the fight began', lambda e: e['age']), ('hostiles adjacent', lambda e: e['n1'])):
            a = quant([e for e in ES if cf(e)], val); b = quant([e for e in EO if cf(e)], val)
            f = lambda q: '%s / %s / %s' % (round(q.get('q25', float('nan')), 2), round(q.get('q50', float('nan')), 2), round(q.get('q75', float('nan')), 2)) if q['n'] else 'n/a'
            ov = 'NOT DIFFERENT' if (a['n'] and b['n'] and a.get('med_hi', 0) >= b.get('med_lo', 9e9) and b.get('med_hi', 0) >= a.get('med_lo', 9e9)) else ('too few' if not (a['n'] > 4 and b['n'] > 4) else 'differ')
            rows.append([ctxn, nm, f(a) + '; n=%d' % a['n'], f(b) + '; n=%d' % b['n'], ov]); js['%s | %s' % (ctxn, nm)] = {'strong': a, 'ordinary': b}
    out['elbereth_when'] = js
    md.append('### Elbereth: when it is engraved (quartiles 25 / 50 / 75; verdict compares the medians\' intervals)\n\n' + md_table(['situation', 'measure', 'strong', 'ordinary', 'verdict'], rows))
    rows = []; js = {}
    for ctxn, cf in (('all engravings', lambda e: True), ('in a crowd (3+ within 2)', lambda e: e['crowd']), ('in a fight with 1 to 2 within 2', lambda e: 1 <= e['n2'] < 3),
                     ('no engaged hostile within 2 (precaution or rest)', lambda e: e['n2'] == 0), ('in a fight (1+ within 2), HP at or below 1/3', lambda e: e['n2'] >= 1 and e['frac'] <= 1 / 3), ('in a fight (1+ within 2), HP above 1/3', lambda e: e['n2'] >= 1 and e['frac'] > 1 / 3)):
        for nm, f in (('died within 50 turns', lambda e: 1 if e['died50'] else 0), ('engraved again within 30 turns', lambda e: 1 if e['again30'] else 0),
                      ('hero attacks within 10 turns (Elbereth erased by the hero\'s attack)', lambda e: 1 if e['attacks10'] else 0),
                      ('hero stays on the square 5 turns', lambda e: 1 if e['stay5'] else 0),
                      ('no hostile adjacent 5 turns later (fled or killed)', lambda e: 1 if e['adj5'] == 0 else 0),
                      ('hostile letter is @ or H (humans and minotaurs ignore it; other H do not)', lambda e: 1 if ('@' in e['letters'] or 'H' in e['letters']) else 0)):
            den = (lambda e: 1 if e['adj5'] is not None else 0) if nm.startswith('no hostile') else (lambda e: 1 if e['stay5'] is not None else 0) if nm.startswith('hero stays') else (lambda e: 1)
            a = rate([e for e in ES if cf(e)], f, den); b = rate([e for e in EO if cf(e)], f, den)
            rows.append([ctxn, nm, fmt(a), fmt(b), verdict(a, b)]); js['%s | %s' % (ctxn, nm)] = {'strong': a, 'ordinary': b, 'verdict': verdict(a, b)}
        a = rate([e for e in ES if cf(e) and e['hp20'] is not None], lambda e: e['hp20'] - e['frac']); b = rate([e for e in EO if cf(e) and e['hp20'] is not None], lambda e: e['hp20'] - e['frac'])
        rows.append([ctxn, 'HP fraction 20 turns later minus at engraving, mean', fmt(a, 2, False), fmt(b, 2, False), verdict(a, b)]); js['%s | hp change' % ctxn] = {'strong': a, 'ordinary': b}
    out['elbereth_after'] = js
    out['elbereth_counts'] = {'strong': len(ES), 'ordinary': len(EO), 'strong_crowd': sum(1 for e in ES if e['crowd']), 'ordinary_crowd': sum(1 for e in EO if e['crowd'])}
    md.append('### Elbereth: what follows\n\n' + md_table(['situation', 'outcome', 'strong %', 'ordinary %', 'verdict'], rows))

    json.dump(out, open(outj, 'w'), indent=1, default=str)
    head = ['# Crowds: where strong players stand when several monsters come at once\n']
    head.append('Made by `tools/crowds_scan.py` (scan on quadro from the rescan of `tools/crowds_rescan.py`; analysis in `tools/crowds_analysis.py`). Definitions are in the `tools/crowds_scan.py` docstring.\n')
    head.append('- strong: %d pieces, %d accounts, %d crowd moments; ordinary: %d pieces, %d accounts, %d crowd moments. Observed turns: %d strong, %d ordinary. Crowds per 1,000 observed turns: %.2f strong, %.2f ordinary.\n' % (
        M['pieces_strong'], M['accounts_strong'], M['crowds_strong'], M['pieces_ordinary'], M['accounts_ordinary'], M['crowds_ordinary'], M['observed_turns_strong'], M['observed_turns_ordinary'], out['crowds_per_1000_turns']['strong'], out['crowds_per_1000_turns']['ordinary']))
    open(outm, 'w').write('\n'.join(head) + '\n\n' + FINDINGS + '\n\n' + '\n\n'.join(md) + '\n\n## Caveats\n\n' + '\n'.join('- ' + c for c in CAVEATS) + '\n\n## Source checks (NetHack 5.0 tree, nethack-c/upstream/src)\n\n' + '\n'.join('- %s: %s' % kv for kv in SOURCE_CHECKS.items()) + '\n\n## Candidate book sentences\n\n' + '\n'.join('- ' + c for c in SENTENCES) + '\n')
    print(open(outm).read()[:200])


if __name__ == '__main__':
    main(*sys.argv[1:4])
