#!/usr/bin/env python3
"""Werecreatures (werejackal, wererat, werewolf; @ and animal form): what strong players do, strong against ordinary.

Run on quadro (reads ~/nao/events/combat/scan2/*.jsonl, the combat_scan pieces; the rawN and ordinary manifests; ~/nao/xlog500.txt):
    python3 were_scan.py scan OUT.json            (read-only)
then, on any machine (repository root):
    python3 tools/were_scan.py analyze OUT.json data/were-summary.json data/were-summary.md

Cohorts as tools/theft_scan.py: strong = ascenders and near-ascenders, ordinary = the ordinary cohort, games of 1,000+ turns, capped accounts left out,
tty pieces only (the only ones combat_scan replays), the pieces of one game merged in time order with records at or before the last turn of an
earlier piece dropped.  Recordings are partial, so every count is a lower bound.  The early game is Dlvl 1 to 10 and XL 1 to 9 at the first line
that names the werecreature.

Reading the screen.  An encounter is a run of top-line messages that name a werejackal, wererat or werewolf (corpse lines, farlook lines and the
"howling at the moon" sound excluded) with gaps of at most 30 turns.  Both forms carry the same name, so the form comes from the messages
("bites!" is the animal form: only the animal attack is AD_WERE; "hits!", "swings", "throws", "wields", "opens a door" and "changes into a human" are
the @ form; "changes into a jackal, rat or wolf" is the animal form) and from the map: a decision screen with an '@' next to the hero is the @ form,
otherwise a 'd' or 'r' next to the hero is the animal form.  Decisions are the screens where the game waits for a key with an engaged letter next
to the hero (a pet drawn underlined or reversed is left out), classified by what the next screen shows as tools/combat_lib.py does.  The hero is
"confined" when at most 2 of the 8 neighbouring squares are open (floor, corridor, doorway, stairs or an occupied square; walls, rock, closed
doors, boulders, trees, water do not count).

C facts checked in nethack-c/upstream (file:line), also stored in the output json under "c_facts":
  see C_FACTS below.
"""
import os, re, json, sys, collections, bisect, multiprocessing

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl

SCAN = os.path.expanduser('~/nao/events/combat/scan2/')
RAW = '/share/u/davidbau/nao/events/rawN/'
ORD = '/share/u/davidbau/scratch-ordinary/ord/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')

C_FACTS = {
    'lycanthropy bite': 'src/uhitm.c:4265-4290 mhitm_ad_were: only the bite attack (AD_WERE; the animal forms) can infect; 1 in 4 per hit (!rn2(4), line 4279) when u.ulycn is NON_PM, no Protection_from_shape_changers, no weapon that defends against AD_WERE, and magic cancellation does not negate (mhitm_mgc_atk_negated); message "You feel feverish."',
    'attack of each form': 'include/monsters.h:220-228 werejackal d: bite AD_WERE 1d4, level 2; 267-275 werewolf d: bite AD_WERE 2d6, level 5; 911-919 wererat r: bite AD_WERE 1d4, level 2; 2609-2635 the @ forms: weapon attack AD_PHYS 2d4 (levels 2, 2, 5), no lycanthropy; all with M1_REGEN (lines 225, 272, 916, 2614, 2623, 2632)',
    'regeneration': 'src/monmove.c:307-310 mon_regen: a regenerating monster heals 1 hit point every turn (others every 20th turn); src/were.c:127 a form change heals 1/4 of the lost hit points',
    'summoning': 'src/mhitu.c:727-733 summonmu runs when the were creature is adjacent (!range2) and not cancelled; src/mhitu.c:974-1030 either form: 1 in 10 per attack turn (!rn2(10), line 989) "The X summons help!"; "You feel hemmed in." when no helper is seen; src/were.c:142-190 rnd(5) helpers placed next to the hero: wererat sewer rat 2/3, giant rat 2/9, rabid rat 1/9; werejackal jackal 6/7, coyote 2/21, fox 1/21; werewolf wolf 4/5, warg 1/10, winter wolf 1/10',
    'form change': 'src/mhitu.c:975-984 when adjacent: @ to animal with chance 1 in 5 (1 in 3 at night), animal to @ 1 in 30; src/were.c:9-45 each turn: @ to animal 1 in 50 by day and 1 in 30 at night (full moon 1 in 10 and 1 in 3), animal to @ 1 in 30; the change prints "The X changes into a jackal/rat/wolf/human." (src/were.c:114)',
    'Elbereth and scare monster': 'src/monmove.c:241-262 onscary: magical scaring (a scroll of scare monster or a written Elbereth, which is tested at the end of the function) does not affect a monster whose mlet is S_HUMAN (line 259-260), so the @ forms (monsters.h:2609-2635 are S_HUMAN) ignore it; the animal forms (S_DOG, S_RODENT) respect Elbereth; src/were.c:135-137 a were that turns into an animal next to a scary square flees 2 to 10 turns',
    'silver': 'src/mondata.c:524-529 hates_silver includes is_were (both forms); src/weapon.c:331-332 a silver weapon adds rnd(20) damage; src/uhitm.c:1663-1691 message "Your silver <weapon> sears the X\'s flesh!"; silver rings and a silver shield of reflection also count (src/uhitm.c:397-413)',
    'cures': 'src/were.c:213-228 you_unwere(TRUE) prints "You feel purified."; callers: prayer fix_worst_trouble TROUBLE_LYCANTHROPE (src/pray.c:84 is a major trouble, priority 6, below stoning, sliming, strangling, lava, sickness, starvation, region danger and low hit points; src/pray.c:2151 safe when the prayer timeout is 200 or less and Luck is not negative; src/pray.c:1126-1157 off an altar action = rn1(Luck+2, 1) capped at 3: action 1 fixes only the worst major trouble, 2 or more fix all major troubles, an alignment record below STRIDENT forces action 1), blessed water quaffed by a hero who is neither chaotic nor undead (src/potion.c:746-754), eating a sprig of wolfsbane (src/eat.c:2513-2516); a chaotic hero quaffing blessed water loses the affinity but takes 2d6 (src/potion.c:725-740)',
    'what lycanthropy does': 'src/allmain.c:326-329 each turn 1 in 80 (1 in 60 at night) the hero turns into the beast form (you_were, src/were.c:192-211; not while a monster is nearby); it gives Drain_resistance (src/attrib.c:885)',
    'night': 'src/calendar.c:215-220 night() is local hours 22 to 5; recordings carry the player real clock, so day or night is not known from the recording',
}

WN = r'(?:werejackal|wererat|werewolf)'
WNRE = re.compile(r'\b' + WN + r'\b')
SKIP = re.compile(r'corpse|^Status of|^' + WN + r'$|howling at the moon|^You turn into|^Your .* (?:turns|changes)|tin of|egg|statue|figurine|You hear the shrieks')
ANIMAL_LETTER = {'werejackal': 'd', 'werewolf': 'd', 'wererat': 'r'}
PACK = re.compile(r'^(?:You (?:kill|destroy|hit|miss) the )?(?:sewer rat|giant rat|rabid rat|jackal|coyote|fox|wolf|warg|winter wolf)\b')
PACK_KILL = re.compile(r'^You (?:kill|destroy) the (?:sewer rat|giant rat|rabid rat|jackal|coyote|fox|wolf|warg|winter wolf)!?$')
RX_BITE = re.compile(r'^The (' + WN + r') bites!$')
RX_HUMAN = re.compile(r'^The (' + WN + r') (?:hits!|swings|thrusts|throws|wields|zaps|picks up|opens a door|strikes at|fires|shoots|applies)')
RX_CHG = re.compile(r'^The (' + WN + r') changes into an? (human|jackal|rat|wolf)\.$')
RX_SUMMON = re.compile(r'^The (' + WN + r') summons help!$')
RX_HEMMED = re.compile(r'^You feel hemmed in\.$')
RX_APPEAR = re.compile(r'^An? (?:jackal|rat|wolf|creature|sewer rat|giant rat|coyote|fox|warg|winter wolf)s? (?:appears?|appear)')
RX_ATK = re.compile(r'^The (' + WN + r') (?:bites|hits|misses|just misses|swings|thrusts|strikes)')
RX_SEAR = re.compile(r'sears? (?:the )?' + WN)
RX_FLEE = re.compile(r'^The ' + WN + r' turns to flee\.$')
RX_FEVER = re.compile(r'^You feel feverish\.$')
RX_PURIFY = re.compile(r'^You feel purified\.$')
RX_AFFIN = re.compile(r'^Your affinity to \w+ disappears!$')
RX_SELF = re.compile(r'^You turn into an? ' + WN + r'!$')
RX_DOOR = re.compile(r'^The door closes\.$')
NONSTAIR = cl.RX[-1][1]
ENGAGE_GAP = 30
LATE_ACTION = ('throw', 'fire_q', 'zap', 'read', 'quaff', 'apply', 'eat', 'wield', 'xswap', 'pray', 'elbereth')
BLOCKCH = set(' ') | set('|-0}') | set('\u2502\u2500\u250c\u2510\u2514\u2518\u251c\u2524\u252c\u2534\u253c') | set('\u00b3\u00c4\u00da\u00bf\u00c0\u00d9\u00c3\u00b4\u00c2\u00c1\u00c5')
DOORCOL = {'brown', 'yellow', 'cdcd00'}
CORRCOL = {'default', 'white', 'brightwhite', 'brightblack', 'gray', 'ffffff', '7f7f7f', 'cdcdcd', 'e5e5e5'}


def blocked(ch, fg):
    if ch == ' ' or ch in '0}':
        return True
    if ch in '|-' or ch in BLOCKCH:
        return fg not in DOORCOL
    if ch == '+':
        return fg in DOORCOL                      # a closed door; a spellbook has another colour
    if ch == '#':
        return fg not in CORRCOL                  # tree, iron bars, sink
    return False


def open_count(nb):
    return sum(1 for ch, fg in nb if not blocked(ch, fg))


def sp_of(x):
    m = WNRE.search(x)
    return m.group(0) if m else None


def decisions(samples, s_t, levels, lv_t, msgs_by_t, act_by_t, melee_turns, a0, a1, engaged_letters):
    """one decision per screen with an engaged letter next to the hero, as combat_lib does; returns list of dicts"""
    out = []
    i0 = bisect.bisect_left(s_t, a0); i1 = bisect.bisect_right(s_t, a1 + 1)
    for i in range(i0, min(i1, len(samples))):
        s = samples[i]
        s2 = samples[i + 1] if i + 1 < len(samples) else None
        adjall = [m for m in s['mon'] if max(abs(m[3]), abs(m[4])) == 1 and not ('u' in m[2] or 'r' in m[2])]
        adj = [m for m in adjall if m[0] in engaged_letters or m[0] == 'I']
        if not adj:
            continue
        human = any(m[0] == '@' for m in adj)
        t2 = s2['t'] if s2 is not None else s['t'] + 1
        act = None
        j = bisect.bisect_left(lv_t, s['t'])
        lv = levels[j] if j < len(levels) and lv_t[j] <= max(t2, s['t'] + 1) else None
        if lv is not None and (s2 is None or s2.get('d') != s.get('d')):
            fell = any('?' not in m['x'] and NONSTAIR.search(m['x']) for tt in (lv['t'] - 1, lv['t']) for m in msgs_by_t.get(tt, ()))
            fd, td = lv['from'][1], lv['to'][1]
            act = 'fell' if fell else ('stairs_up' if (td is not None and fd is not None and td < fd) else 'stairs_down')
        elif s2 is None or t2 - s['t'] > 2 or s.get('d') != s2.get('d'):
            continue
        spots = [(s['h'][0] + m[3], s['h'][1] + m[4]) for m in adj]
        if act is None and s['h'] != s2['h'] and cl.cheb(s['h'], s2['h']) <= 2:
            if all(cl.cheb(s2['h'], p) >= 2 for p in spots):
                act = 'step_away'
            else:
                act = 'sidestep'
        step_to = None
        if act == 'step_away' and cl.cheb(s['h'], s2['h']) == 1:
            dx, dy = s2['h'][0] - s['h'][0], s2['h'][1] - s['h'][1]
            ch, fg = s['nb'][cl.NB_ORDER.index((dx, dy))]
            step_to = 'corridor' if (ch == '#' and fg in CORRCOL) else ('door' if (ch in '|-+.' and fg in DOORCOL) else 'other')
        if act is None:
            ts = range(s['t'], max(t2, s['t'] + 1)); tr = range(s['t'], t2 + 1)
            ks = [k for tt in ts for k in act_by_t.get(tt, ())]
            if any(m['x'].startswith('Status of ') for tt in tr for m in msgs_by_t.get(tt, ())):
                ks = [k for k in ks if k != 'apply']; stetho = True       # a stethoscope is a free action, not an escape
            else:
                stetho = False
            esc = [k for k in ks if k in cl.ESCAPE]
            if stetho and not esc: act = 'stethoscope'
            elif esc: act = {'pray': 'pray', 'elbereth': 'elbereth', 'zap': 'zap_cast', 'cast': 'zap_cast'}.get(esc[0], 'quaff_read_apply')
            elif any(tt in melee_turns for tt in tr): act = 'melee'
            elif any(k in ('throw', 'fire') for k in ks): act = 'ranged'
            elif any(m['x'] and RX_DOOR.search(m['x']) for tt in tr for m in msgs_by_t.get(tt, ())): act = 'close_door'
            else: act = 'other'
        out.append(dict(t=s['t'], hp=s.get('hp'), mhp=s.get('mhp'), act=act, form='human' if human else 'animal',
                        open=open_count(s['nb']), nadj=len(adjall), step_to=step_to, d=s.get('d')))
    return out


def scan_game(pieces_records):
    """pieces_records: list of record lists (combat_scan pieces of one game, in order)"""
    M, S, L, W = [], [], [], []
    tmin = -1
    for recs in pieces_records:
        hdr = recs[0]
        lastT = hdr.get('last_T') or 0
        for r in recs[1:]:
            t = r.get('t')
            if t is None or t <= tmin:
                continue
            k = r['k']
            (M if k == 'm' else S if k == 'P' else L if k == 'L' else W if k == 'W' else []).append(r)
        tmin = max(tmin, lastT)
    # observed turns by stage; early = Dlvl 1-10 and XL 1-9
    early = total = 0
    prev = None
    for r in M:
        if prev is not None:
            dt = r['t'] - prev['t']
            if 0 < dt <= 200:
                total += dt
                if prev.get('d') is not None and prev.get('xl') is not None and prev['d'] <= 10 and prev['xl'] <= 9:
                    early += dt
        prev = r
    # baseline: confinement at screens with any (non-pet) letter next to the hero, early stage
    base = [0, 0, 0, 0]
    for s in S:
        if s.get('d') is None or s.get('xl') is None or s['d'] > 10 or s['xl'] > 9:
            continue
        if any(max(abs(m[3]), abs(m[4])) == 1 and not ('u' in m[2] or 'r' in m[2]) and m[0] not in '@' for m in s['mon']):
            o = open_count(s['nb'])
            base[0] += 1
            base[1 if o <= 2 else 2 if o <= 5 else 3] += 1
    # whole-game events: lycanthropy
    lyc = False
    bites_clean = bites_all = 0
    fever, purified, selfwere = [], [], []
    last_bite = None
    recent = collections.deque(maxlen=60)
    died = None
    for r in M:
        x = r['x']; t = r['t']
        recent.append((t, x))
        if 'bites!' in x:
            mb = RX_BITE.match(x)
            if mb:
                bites_all += 1
                if not lyc: bites_clean += 1
                last_bite = (t, mb.group(1))
        elif 'feverish' in x and RX_FEVER.match(x):
            lyc = True
            fever.append(dict(t=t, d=r.get('d'), xl=r.get('xl'), sp=last_bite[1] if last_bite and t - last_bite[0] <= 3 else None,
                              hp=r.get('hp'), mhp=r.get('mhp')))
        elif 'purified' in x and RX_PURIFY.match(x):
            how = 'other'
            tx = [(tt, xx) for tt, xx in recent if t - tt <= 25]
            if any('begin praying' in xx or 'You are surrounded by a shimmering light' in xx for tt, xx in tx): how = 'prayer'
            elif any(t - tt <= 3 and 'full of awe' in xx for tt, xx in tx): how = 'holy water'
            elif any(t - tt <= 8 and ('wolfsbane' in xx or 'What do you want to eat' in xx) for tt, xx in tx): how = 'wolfsbane'
            purified.append(dict(t=t, how=how)); lyc = False
        elif 'affinity to' in x and RX_AFFIN.match(x):
            purified.append(dict(t=t, how='holy water (chaotic)')); lyc = False
        elif 'You turn into' in x and RX_SELF.match(x):
            selfwere.append(t)
        elif x.startswith('You die'):
            died = t
    # encounters
    idx = [i for i, r in enumerate(M) if WNRE.search(r['x']) and not SKIP.search(r['x'])]
    clusters = []
    for i in idx:
        if clusters and M[i]['t'] - M[clusters[-1][-1]]['t'] <= ENGAGE_GAP:
            clusters[-1].append(i)
        else:
            clusters.append([i])
    m_t = [r['t'] for r in M]
    s_t = [s['t'] for s in S]
    lv_t = [l['t'] for l in L]
    msgs_by_t = collections.defaultdict(list)
    for r in M:
        msgs_by_t[r['t']].append(r)
    encs = []
    for cidx in clusters:
        first, last = M[cidx[0]], M[cidx[-1]]
        t0, t1 = first['t'], last['t']
        lo = bisect.bisect_left(m_t, t0 - 3); hi = bisect.bisect_right(m_t, t1 + 3)
        win = M[lo:hi]
        spset = collections.Counter(sp_of(M[i]['x']) for i in cidx)
        species = spset.most_common(1)[0][0]
        engaged = {'@', ANIMAL_LETTER[species]}
        # actions in the window (prompts), as combat_lib does
        actions = []
        for r in win:
            kind, g = cl.classify(r['x'])
            if kind in LATE_ACTION:
                k = {'fire_q': 'fire'}.get(kind, kind)
                if actions and actions[-1][0] == r['t'] and actions[-1][1] == k and k != 'xswap': continue
                actions.append((r['t'], k))
        for w in W:
            if t0 - 3 <= w['t'] <= t1 + 3 and w['w'] == 'cast':
                actions.append((w['t'], 'cast'))
        act_by_t = collections.defaultdict(list)
        for t, k in actions: act_by_t[t].append(k)
        melee_turns = set(); hit_turns = set(); hero_hits = hero_miss = 0; kill = None; kill_t = None; kill_msg = None
        bites = hum_hits = atks = pet_strikes = flee = summons = hemmed = sears = 0
        summon_t = []
        forms = []                              # (t, form) evidence from messages
        door = 0
        pack_kills = []
        for r in win:
            x = r['x']; t = r['t']
            kind, g = cl.classify(x)
            if RX_SUMMON.match(x): summons += 1; summon_t.append(t)
            elif RX_HEMMED.match(x): hemmed += 1; summon_t.append(t)
            if RX_BITE.match(x): bites += 1; forms.append((t, 'animal'))
            elif RX_HUMAN.match(x):
                forms.append((t, 'human'))
                if x.endswith('hits!'): hum_hits += 1
            mc = RX_CHG.match(x)
            if mc: forms.append((t, 'human' if mc.group(2) == 'human' else 'animal'))
            if RX_ATK.match(x): atks += 1
            if RX_SEAR.search(x): sears += 1
            if RX_FLEE.match(x): flee += 1
            if RX_DOOR.match(x): door += 1
            if PACK_KILL.match(x): pack_kills.append(t)
            if kind in ('hero_hit', 'hero_miss', 'hero_kill') and g.get('m') and sp_of(g['m']):
                melee_turns.add(t)
                if kind == 'hero_hit': hero_hits += 1; hit_turns.add(t)
                elif kind == 'hero_miss': hero_miss += 1
                else: kill = 'hero'; kill_t = t
            elif kind == 'other_kill' and sp_of(g['m']):
                if kill is None: kill = 'other'; kill_t = t
            elif kind == 'mvm' and g and sp_of(g.get('m', '')) and not sp_of(g['a']):
                pet_strikes += 1
            elif kind == 'missile' and g and sp_of(g.get('m', '')):
                pass
        # kill by melee or ranged (combat_lib's rule: a ranged prompt this or the previous turn and no melee hit this turn)
        kill_by = None
        if kill == 'hero':
            rk = any(k in cl.RANGED for tt in (kill_t, kill_t - 1) for k in act_by_t.get(tt, ()))
            kill_by = 'ranged' if (rk and kill_t not in hit_turns) else 'melee'
        # decisions (engaged letters next to the hero)
        decs = decisions(S, s_t, L, lv_t, msgs_by_t, act_by_t, melee_turns, t0, t1, engaged)
        kill_form = None
        if kill == 'hero':
            sj = bisect.bisect_right(s_t, kill_t) - 1
            for j in range(sj, max(-1, sj - 3), -1):
                s = S[j]
                if kill_t - s['t'] > 2: break
                near = sorted((max(abs(m[3]), abs(m[4])), m[0]) for m in s['mon'] if not ('u' in m[2] or 'r' in m[2]) and m[0] in engaged)
                if near:
                    kill_form = 'human' if near[0][1] == '@' else 'animal'      # the nearest engaged letter: the kill may be a missile
                    break
            if kill_form is None:
                ev = [f for f in forms if kill_t - 8 <= f[0] <= kill_t]
                if ev: kill_form = ev[-1][1]
        t_adj = decs[0]['t'] if decs else None
        ranged_before = any(k in cl.RANGED and (t_adj is None or t < t_adj) for t, k in actions)
        first_form = None
        if decs: first_form = decs[0]['form']
        elif forms: first_form = forms[0][1]
        # hp
        hps = [(r['hp'], r['mhp']) for r in win if r.get('hp') is not None and r.get('mhp')]
        hp0 = hps[0][0] / hps[0][1] if hps else None
        hp1 = hps[-1][0] / hps[-1][1] if hps else None
        hpmin = min(h / m for h, m in hps) if hps else None
        # summon aftermath: first summon
        sa = None
        if summon_t:
            ts = summon_t[0]
            after = [d for d in decs if ts <= d['t'] <= ts + 5]
            lvl_after = any(ts <= l['t'] <= ts + 30 for l in L)
            lo2 = bisect.bisect_left(m_t, ts); hi2 = bisect.bisect_right(m_t, ts + 40)
            hp_after = [(r['hp'], r['mhp']) for r in M[lo2:hi2] if r.get('hp') is not None and r.get('mhp')]
            hp_at = next(((r['hp'], r['mhp']) for r in M[lo2:hi2] if r.get('hp') is not None and r.get('mhp')), None)
            sa = dict(t=ts, first_act=after[0]['act'] if after else None, left_level=lvl_after,
                      pack_kills=sum(1 for t in pack_kills if ts <= t <= ts + 40),
                      hp_at=hp_at[0] / hp_at[1] if hp_at else None, hp_min=min(h / m for h, m in hp_after) if hp_after else None,
                      died=bool(died is not None and ts <= died <= ts + 60), hero_kill_were_after=bool(kill == 'hero' and kill_t >= ts))
        feverish = [f for f in fever if t0 <= f['t'] <= t1 + 3]
        engr = [(t, k) for t, k in actions if k == 'elbereth']
        encs.append(dict(t0=t0, t1=t1, d=first.get('d'), xl=first.get('xl'), species=species, nmsg=len(cidx),
                         hp0=hp0, hp1=hp1, hpmin=hpmin, mhp=first.get('mhp'),
                         kill=kill, kill_by=kill_by, kill_form=kill_form, first_form=first_form,
                         hero_hits=hero_hits, hero_miss=hero_miss, ranged_before=ranged_before, t_adj=t_adj, bites=bites, hum_hits=hum_hits, atks=atks, pet_strikes=pet_strikes, flee=flee,
                         summons=summons, hemmed=hemmed, sears=sears, door_closes=door, status_lines=sum(1 for r in win if r['x'].startswith('Status of ') and WNRE.search(r['x'])), feverish=len(feverish),
                         actions=[a[1] for a in actions], elbereth=[(t, ('human' if any(f[1] == 'human' and 0 <= t - f[0] <= 8 for f in forms)
                                                                          else 'animal' if any(f[1] == 'animal' and 0 <= t - f[0] <= 8 for f in forms) else None)) for t, k in engr],
                         died=bool(died is not None and t0 <= died <= t1 + 30), die_t=died if died is not None and t0 <= died <= t1 + 30 else None,
                         level_changes=sum(1 for l in L if t0 <= l['t'] <= t1 + 2), summon=sa, decs=decs))
    return dict(early=early, total=total, base=base, bites_all=bites_all, bites_clean=bites_clean, fever=fever, purified=purified,
                selfwere=selfwere, encs=encs, died=died, howls=sum(1 for r in M if 'howling at the moon' in r['x']),
                last_t=M[-1]['t'] if M else None, first_t=M[0]['t'] if M else None)


def do(job):
    kind, name, start, files, r = job
    recs = []
    for f in files:
        recs.append(cl.load(f))
    recs = [x for x in recs if x and x[0].get('k') == 'H']
    recs.sort(key=lambda x: x[0].get('first_T') or 0)
    g = scan_game(recs)
    return dict(kind=kind, name=name, start=start, role=r.get('role'), race=r.get('race'), align0=r.get('align0') or r.get('align'),
                turns=int(r['turns']), death=r.get('death'), maxlvl=r.get('maxlvl'), n_pieces=len(recs), **g)


def scan(outf):
    rows = []
    for l in open(XLOG, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' in d and 'starttime' in d and 'turns' in d:
            rows.append(d)
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    drop = collections.Counter()
    games = collections.OrderedDict()
    seen = set()
    for kind, base, mpath in (('strong', RAW, RAW + 'MANIFEST.json'), ('ordinary', ORD + 'raw/', ORD + 'MANIFEST.json')):
        for m in json.load(open(mpath)):
            name, start = m['game']
            r = X.get((name, start))
            if r is None: drop[kind + ' no xlog row'] += 1; continue
            if name in skip: drop[kind + ' capped account'] += 1; continue
            if int(r['turns']) < 1000: drop[kind + ' under 1000 turns'] += 1; continue
            if m['layout_class'] != 'tty': drop[kind + ' not tty'] += 1; continue
            if kind == 'strong' and not m.get('status_ok'): drop['strong failed status piece'] += 1; continue
            f = SCAN + m['id'].removesuffix('.bz2') + '.jsonl'
            if not os.path.exists(f): drop[kind + ' piece not scanned'] += 1; continue
            if (kind, m['id']) in seen: continue
            seen.add((kind, m['id']))
            games.setdefault((kind, name, start), (r, []))[1].append(f)
    jobs = [(k[0], k[1], k[2], v[1], v[0]) for k, v in games.items()]
    print(len(jobs), 'games', dict(drop), flush=True)
    with multiprocessing.Pool(int(os.environ.get('JOBS', '24'))) as p:
        res = p.map(do, jobs, chunksize=2)
    json.dump(dict(games=res, excluded=dict(drop), capped_accounts=len(skip), c_facts=C_FACTS), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res), 'games', sum(len(g['encs']) for g in res), 'encounters')


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        scan(sys.argv[2])
    else:
        from were_analysis import analyze
        analyze(*sys.argv[2:5])
