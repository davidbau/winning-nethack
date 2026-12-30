#!/usr/bin/env python3
"""Passive attackers (monsters that hurt you for hitting them): what strong players do about them, strong against ordinary.

Run on quadro (reads /share/u/davidbau/nao/events/rawN, /share/u/davidbau/nao/events/combat/scan2, /share/u/davidbau/scratch-ordinary/ord,
~/nao/xlog500.txt, ~/nao/dumplogs; needs tools/combat_lib.py beside it):
    python3 passive_scan.py scan OUT.json            (read-only)
then, on any machine (repository root):
    python3 tools/passive_scan.py analyze OUT.json data/passive-summary.json data/passive-summary.md

Cohorts, de-duplication and message reading follow tools/theft_scan.py (strong = ascenders and near-ascenders, ordinary = the ordinary
cohort, games of 1,000+ turns, capped accounts left out, pieces merged in time order, a message seen in an earlier piece dropped,
curses re-displays within 30 turns dropped).  Recordings are partial, so every count is a lower bound.

Species and how each is recognised (the map letter and colour of the monsters next to the hero, 'nb' of the rawN records; for tty pieces
also the letters within 7 squares from the combat scan 'P' samples) and named (top-line messages):
  floating eye  blue e          blue jelly  blue j       spotted jelly  green j       ochre jelly  brown j
  acid blob     green b         green mold  green F      brown mold     brown F       yellow mold  yellow F
  red mold      red F           lichen      bright green F
  violet fungus magenta F (shared with the shrieker: only when a message names it)
  gas spore     gray e (only in a piece whose letters are coloured; a gray e is a floating eye in a colourless piece)
  cockatrice    yellow c        chickatrice brown c
Messages checked against nethack-c/upstream/src (uhitm.c passive(): 'You are frozen by %s gaze!', 'You momentarily stiffen under %s gaze!',
'%s gaze is reflected by your %s.', 'You are suddenly very cold!', 'You feel a mild chill.', 'You are splashed by %s %s!' (acid),
'You are splashed!'; uhitm.c mhitm_ad_ston: 'You hear %s hissing!'; mon.c: gas spore explosion; explode.c: 'You are caught in the %s!'
is built from the killer name 'gas spore's explosion').
"""
import os, re, json, sys, collections, multiprocessing

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RAW = '/share/u/davidbau/nao/events/rawN/'
ORD = '/share/u/davidbau/scratch-ordinary/ord/'
SCAN2 = '/share/u/davidbau/nao/events/combat/scan2/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')
DUMP = os.path.expanduser('~/nao/dumplogs/')

SPECIES = ['floating eye', 'blue jelly', 'spotted jelly', 'ochre jelly', 'acid blob', 'green mold', 'brown mold', 'yellow mold', 'red mold',
           'lichen', 'violet fungus', 'gas spore', 'cockatrice', 'chickatrice']
SPSET = set(SPECIES)
NAME_RX = re.compile(r'\b(' + '|'.join(SPECIES) + r')s?\b')
NOT_ENC = re.compile(r'corpse|corpses|tin of|tins of|statue|figurine|\begg|Status of|remains|nest|glob of|lizard')
GAP = 50               # turns without evidence that end an encounter
DEATH_WINDOW = 50      # a death this many turns after a passive hit counts

# colours: pyte names (tty) and the hex values of curses pieces, to the NetHack names
HEXC = {'0000ee': 'blue', '00cd00': 'green', 'cd0000': 'red', 'cdcd00': 'brown', 'ffff00': 'yellow', 'cd00cd': 'magenta', '00cdcd': 'cyan',
        'e5e5e5': 'gray', 'ffffff': 'brightwhite', '5c5cff': 'brightblue', '00ff00': 'brightgreen', 'ff0000': 'brightred', 'ff00ff': 'brightmagenta'}
PYTE = {'brightbrown': 'yellow', 'white': 'gray', 'default': 'gray', 'brightwhite': 'brightwhite'}
GRAY = {'gray', 'brightwhite'}


def ncolor(c):
    c = HEXC.get(c, c)
    return PYTE.get(c, c)


GLYPH = {('e', 'blue'): 'floating eye', ('j', 'blue'): 'blue jelly', ('j', 'green'): 'spotted jelly', ('j', 'brown'): 'ochre jelly',
         ('b', 'green'): 'acid blob', ('F', 'green'): 'green mold', ('F', 'brown'): 'brown mold', ('F', 'yellow'): 'yellow mold',
         ('F', 'red'): 'red mold', ('F', 'brightgreen'): 'lichen', ('c', 'yellow'): 'cockatrice', ('c', 'brown'): 'chickatrice'}
MENU = re.compile(r'\?\s*(?:\[.*\])?\s*(?:\(.\))?$|\(end\)|\(\d+ of \d+\)|^[A-Z][A-Za-z/ ]+ +\(.{1,3}\)$|^(?:Things that are here|Pick up|Drop|Put in|Take out|Inventory|Weapons|Armor|Comestibles|Tools|Gems|Scrolls|Potions|Rings|Wands|Spellbooks|Coins|Amulets|Iron balls|Boulders|Chains|Venom|All types|Unknown)')
SPORE = ('e', 'gray')       # gas spore: only where letters are coloured

from combat_lib import classify, norm

MISSILE = re.compile(r'^(?:The |An? |Your )(?P<o>.+?) (?P<v>hits|misses|whizzes by|bounces off) (?P<m>.+?)[.!]$')
ACT_PROMPT = [('throw', re.compile(r'^What do you want to throw\?')), ('fire', re.compile(r'^What do you want to fire\?')),
              ('zap', re.compile(r'^What do you want to zap\?')), ('cast', re.compile(r'^Choose which spell to cast')),
              ('shoot', re.compile(r'^You (?:shoot|throw|fire) \d+ ')), ('apply', re.compile(r'^What do you want to use or apply\?'))]
RANGED = ('throw', 'fire', 'zap', 'cast', 'shoot')
WIELD = re.compile(r'\(weapon in hand\)|\(wielded\)|You are empty.handed|You begin bashing|You are now wielding|You now wield|You are wielding|You are bare|You wield|wielding nothing|Your .* (?:welds|slips)')
GLOVE_ON = re.compile(r'(?:gloves|gauntlets|gauntlet)[^.]*\(being worn\)|^You are now wearing .*(?:gloves|gauntlets)')
GLOVE_OFF = re.compile(r'^You were wearing .*(?:gloves|gauntlets)|^You are no longer wearing .*(?:gloves|gauntlets)')
BLIND_ON = re.compile(r'^You are now wearing (?:a|an|the) (?:blindfold|towel)')
KW = re.compile(r'gaze|stiffen|very cold|mild chill|splashed|stagger|explosion|hissing|slowing down|turn to stone|You die|move again|'
                r'mildly warm|shrieks|Boom|steady|is killed|is destroyed|You kill|You destroy|You hit|You miss|You smite|You kick|You bite|You punch|You strike|You bash|You slash|You thrust|You butt|You claw|You sting|You touch|'
                r'hits |misses |whizzes|bounces|You throw|You shoot|You fire|What do you want|Choose which spell|With the|You wield|You are now|'
                r'weapon in hand|being worn|empty.handed|bashing|wielding|You were wearing|no longer wearing|Boom')


def read_game(pieces, base, scan2, colorful_cache):
    """sentences of one game: dicts t,d,xl,x,hp,mhp,cd (str of flags),nb (list of (species, dx, dy, pet)),i; plus sightings (t,d,sp,dist)"""
    S = []
    sight = []
    seen_prior = set()
    seen_p = set()
    last_seen = {}
    for pi, m in enumerate(pieces):
        cls = m['layout_class']
        recs = []
        for l in open(base + m['path']):
            try:
                e = json.loads(l)
            except Exception:
                continue
            if e.get('k') == 'm' and e.get('t') is not None:
                recs.append(e)
        # colourful piece: letters next to the hero are drawn in colour
        tot = col = 0
        for e in recs:
            for n in e.get('nb') or []:
                tot += 1
                if ncolor(n[1]) not in GRAY: col += 1
        colorful = tot >= 20 and col / tot >= 0.2
        this = set()
        for e in recs:
            key = (e['t'], e['x'])
            if key in seen_prior or key in this:
                continue
            this.add(key)
            nbs = []
            for n in e.get('nb') or []:
                ch, col_, att = n[0], ncolor(n[1]), n[2]
                sp = GLYPH.get((ch, col_))
                if sp is None and (ch, col_) == SPORE and colorful: sp = 'gas spore'
                if sp is None and ch == 'F' and col_ == 'magenta': sp = 'violet fungus?'
                if sp is not None:
                    nbs.append((sp, n[3], n[4], ('r' in att or 'u' in att)))
            cd = e.get('cd') or []
            flags = ''.join(f for f, c in (('B', 'Blind'), ('H', 'Hallu'), ('S', 'Stun'), ('C', 'Conf'), ('T', 'Stone'), ('M', 'Slime')) if c in cd)
            d = e.get('d')
            d = d[0] if isinstance(d, list) else d
            for s in re.split(r'  +', e['x'].replace('\u2502', ' ')):
                s = re.sub(r'>>$', '', s.strip())
                if not s:
                    continue
                if cls == 'curses':
                    lt = last_seen.get(s)
                    if lt is not None and 0 <= e['t'] - lt <= 30:
                        continue
                    last_seen[s] = e['t']
                S.append(dict(t=e['t'], d=d, xl=e.get('xl'), x=s, hp=e.get('hp'), mhp=e.get('mhp'), cd=flags, nb=nbs, p=pi))
            for (sp_, dx, dy, pet) in nbs:
                # letters of a menu or prompt drawn next to the hero look like monsters: no sighting from such a screen, and a gray e
                # (gas spore) is taken from tty 'P' samples only (those are taken with the cursor on the hero, no menu open)
                if not pet and sp_ != 'gas spore' and not MENU.search(e['x']):
                    sight.append((e['t'], d, sp_, 1, e.get('xl'), e.get('hp'), e.get('mhp')))
        seen_prior |= this
        if cls == 'tty' and os.path.exists(scan2 + m['path']):
            for l in open(scan2 + m['path']):
                if not l.startswith('{"k":"P"'):
                    continue
                e = json.loads(l)
                key = (e['t'], tuple(e['h']), e['d'])
                if key in seen_p:
                    continue
                seen_p.add(key)
                for mon in e['mon']:
                    ch, col_, att = mon[0], ncolor(mon[1]), mon[2]
                    if 'r' in att or 'u' in att: continue
                    sp = GLYPH.get((ch, col_))
                    if sp is None and (ch, col_) == SPORE and colorful: sp = 'gas spore'
                    if sp is None and ch == 'F' and col_ == 'magenta': sp = 'violet fungus?'
                    if sp is not None:
                        sight.append((e['t'], e['d'], sp, max(abs(mon[3]), abs(mon[4])), e.get('xl'), e.get('hp'), e.get('mhp')))
    return S, sight


def species_of(name):
    n = norm(name)
    return n if n in SPSET else None


def scan_game(S, sight):
    """-> events list of dicts (t, d, sp, kind, ...), plus game-level feature lists"""
    ev = []
    # prompts by turn
    act_t = collections.defaultdict(set)
    for s in S:
        for k, rx in ACT_PROMPT:
            if rx.search(s['x']):
                act_t[s['t']].add(k)
    # 'f' fires the quiver with only a direction prompt: a direction prompt in a turn with no other action prompt and no kick counts as a fire
    kick_t = {s['t'] for s in S if s['x'].startswith('You kick') or s['x'].startswith('WHAMM') or s['x'].startswith('Dumb move')}
    for s in S:
        if s['x'].startswith('In what direction?') and not (act_t.get(s['t']) or ()) and s['t'] not in kick_t:
            act_t[s['t']].add('fire')

    def ranged_near(t):
        for tt in (t, t - 1):
            for k in act_t.get(tt, ()):
                if k in RANGED: return k
        return None
    melee_turn = collections.defaultdict(set)   # t -> species hit by hero melee
    wield = []; gloves = []; deaths = []; blindfold = []
    last_move_end = None
    hp_by_idx = [s['hp'] for s in S]
    n = len(S)

    def hp_loss(i):
        """hp drop around sentence i: status hp just before the message to the lowest within the next 3 sentences of the same or next turn"""
        t = S[i]['t']
        before = None
        for j in range(i, max(-1, i - 6), -1):
            if S[j]['hp'] is not None and S[j]['t'] >= t - 1:
                before = S[j]['hp'] if before is None else max(before, S[j]['hp'])
        after = None
        for j in range(i, min(n, i + 12)):
            if S[j]['t'] > t + 2: break
            if S[j]['hp'] is not None:
                after = S[j]['hp'] if after is None else min(after, S[j]['hp'])
        if before is None or after is None: return None
        return max(0, before - after)

    def nb_species(s, pool=None):
        c = [x[0] for x in s['nb'] if not x[3] and x[0] in SPSET and abs(x[1]) <= 1 and abs(x[2]) <= 1 and (pool is None or x[0] in pool)]
        return set(c)

    for i, s in enumerate(S):
        x, t = s['x'], s['t']
        hallu = 'H' in s['cd']
        if WIELD.search(x): wield.append([t, x[:100]])
        if GLOVE_ON.search(x): gloves.append([t, 1])
        if GLOVE_OFF.search(x): gloves.append([t, 0])
        if BLIND_ON.search(x): blindfold.append([t, 1])
        if x.startswith('You die') or x.startswith('You turn to stone') or x.startswith('You are a statue'): deaths.append([t, x[:60]])
        if hallu: continue
        if not KW.search(x) and not NAME_RX.search(x): continue
        base = dict(t=t, d=s['d'], xl=s['xl'], i=i, b=('B' in s['cd']), flags=s['cd'], hp=s['hp'], mhp=s['mhp'])
        # --- named lines
        kind, g = classify(x)
        if kind in ('hero_hit', 'hero_miss', 'hero_kill', 'missile', 'other_kill') and g and g.get('m'):
            sp = species_of(g['m'])
            if norm(g['m']) == 'it':
                c = nb_species(s)
                sp = next(iter(c)) if len(c) == 1 else None
            if sp:
                if kind in ('hero_hit', 'hero_miss'):
                    ev.append(dict(base, sp=sp, kind='melee', how='hit' if kind == 'hero_hit' else 'miss', kick=x.startswith('You kick'), unseen=norm(g['m']) == 'it'))
                    melee_turn[t].add(sp)
                elif kind == 'hero_kill':
                    mk = ranged_near(t)
                    melee_now = sp in melee_turn.get(t, ())
                    ev.append(dict(base, sp=sp, kind='kill', by=(mk if (mk and not melee_now) else 'melee'), unseen=norm(g['m']) == 'it'))
                elif kind == 'other_kill':
                    ev.append(dict(base, sp=sp, kind='other_kill'))
                continue
        mm = MISSILE.match(x)
        if mm:
            sp = species_of(mm.group('m'))
            if sp and ranged_near(t):
                ev.append(dict(base, sp=sp, kind='ranged', how=mm.group('v'), obj=mm.group('o')[:30]))
                continue
        # --- passive effects
        if 'gaze' in x:
            mt = re.match(r"^You are frozen by (?:the )?(.+?)'s? gaze!", x)
            if mt and species_of(mt.group(1)) == 'floating eye':
                ev.append(dict(base, sp='floating eye', kind='passive', eff='frozen', loss=hp_loss(i))); continue
            mt = re.match(r"^You momentarily stiffen under (?:the )?(.+?)'s? gaze!", x)
            if mt and species_of(mt.group(1)) == 'floating eye':
                ev.append(dict(base, sp='floating eye', kind='passive', eff='stiffen', loss=0)); continue
            mt = re.match(r"^(?:The )?(.+?)'s? gaze is reflected by your", x)
            if mt and species_of(mt.group(1)) == 'floating eye':
                ev.append(dict(base, sp='floating eye', kind='passive', eff='reflected', loss=0)); continue
        if x.startswith('You are suddenly very cold!'):
            cand = [sp for sp in ('blue jelly', 'brown mold') if sp in melee_turn.get(t, ()) or sp in melee_turn.get(t - 1, ())] or sorted(nb_species(s, {'blue jelly', 'brown mold'}))
            ev.append(dict(base, sp=(cand[0] if len(cand) == 1 else '?cold'), kind='passive', eff='cold', loss=hp_loss(i))); continue
        if x.startswith('You feel a mild chill'):
            cand = [sp for sp in ('blue jelly', 'brown mold') if sp in melee_turn.get(t, ()) or sp in melee_turn.get(t - 1, ())] or sorted(nb_species(s, {'blue jelly', 'brown mold'}))
            if cand:
                ev.append(dict(base, sp=(cand[0] if len(cand) == 1 else '?cold'), kind='passive', eff='chill_resisted', loss=0)); continue
        mt = re.match(r"^You are splashed by (?:the )?(.+?)'s? acid!", x)
        if mt and species_of(mt.group(1)):
            ev.append(dict(base, sp=species_of(mt.group(1)), kind='passive', eff='acid', loss=hp_loss(i))); continue
        if x == 'You are splashed!':
            pool = {'acid blob', 'green mold', 'spotted jelly', 'ochre jelly'}
            cand = [sp for sp in pool if sp in melee_turn.get(t, ()) or sp in melee_turn.get(t - 1, ())] or sorted(nb_species(s, pool))
            if cand:
                ev.append(dict(base, sp=(cand[0] if len(cand) == 1 else '?acid'), kind='passive', eff='acid', loss=hp_loss(i))); continue
        if x.startswith('You stagger') and ('yellow mold' in melee_turn.get(t, ()) or 'yellow mold' in melee_turn.get(t - 1, ())):
            ev.append(dict(base, sp='yellow mold', kind='passive', eff='stun', loss=0)); continue
        mt = re.match(r"^You are caught in (?:the )?(.+?)'s explosion!", x)
        if mt and mt.group(1) == 'gas spore':
            ev.append(dict(base, sp='gas spore', kind='passive', eff='explosion', loss=hp_loss(i))); continue
        mt = re.match(r"^You hear (?:the )?(.+?)'s hissing!", x)
        if mt and species_of(mt.group(1)):
            ev.append(dict(base, sp=species_of(mt.group(1)), kind='hiss')); continue
        if x.startswith('You are slowing down'):
            ev.append(dict(base, sp='?stone', kind='slowing')); continue
        if x.startswith('You can move again'):
            ev.append(dict(base, sp='?move', kind='moveagain')); continue
        # --- mere mention
        if not NOT_ENC.search(x):
            for sp in set(NAME_RX.findall(x)):
                if sp in SPSET and not x.startswith('You hit') and not x.startswith('You miss'):
                    ev.append(dict(base, sp=sp, kind='name'))
    return ev, wield, gloves, blindfold, deaths


def clusters(ev, sight):
    """encounters: per species, evidence sorted by time, split on level change or a gap of GAP turns"""
    by = collections.defaultdict(list)
    for e in ev:
        if e['kind'] in ('melee', 'kill', 'ranged', 'other_kill', 'passive', 'name', 'hiss') and not e['sp'].startswith('?'):
            by[e['sp']].append(('e', e['t'], e['d'], e))
    named_vf = [e['t'] for e in ev if e['sp'] == 'violet fungus']
    for (t, d, sp, dist, xl, hp, mhp) in sight:
        if sp == 'violet fungus?':
            # a magenta F is a violet fungus only where a message names one nearby in time; else it may be a shrieker
            if not any(abs(t - u) <= GAP for u in named_vf): continue
            sp = 'violet fungus'
        by[sp].append(('s', t, d, (dist, xl, hp, mhp)))
    out = []
    for sp, L in by.items():
        L.sort(key=lambda r: r[1])
        cur = None
        for r in L:
            if cur is None or r[1] - cur['t1'] > GAP or (r[2] is not None and cur['d'] is not None and r[2] != cur['d']):
                cur = dict(sp=sp, t0=r[1], t1=r[1], d=r[2], items=[])
                out.append(cur)
            cur['t1'] = max(cur['t1'], r[1])
            cur['items'].append(r)
    return out


def summarize(c, ev, wield, gloves, deaths, xlog_death, game_turns):
    sp = c['sp']
    t0, t1 = c['t0'], c['t1']
    items = c['items']
    its = [r[3] for r in items if r[0] == 'e']
    ss = [r[3] for r in items if r[0] == 's']
    rec = dict(sp=sp, t0=t0, t1=t1, d=c['d'])
    rec['xl'] = next((e['xl'] for e in its if e.get('xl') is not None), None) or next((s[1] for s in ss if s[1] is not None), None)
    rec['dist_min'] = min(s[0] for s in ss) if ss else None
    hp0 = next((s for s in ss if s[2] is not None and s[3]), None)
    if hp0: rec['hpf'] = round(hp0[2] / hp0[3], 2)
    elif its:
        e0 = its[0]
        if e0.get('hp') is not None and e0.get('mhp'): rec['hpf'] = round(e0['hp'] / e0['mhp'], 2)
    # evidence class
    act = [e for e in its if e['kind'] in ('melee', 'kill', 'ranged', 'passive', 'hiss')]
    rec['src'] = 'action' if act else ('glyph' if ss else 'name')
    rec['adj'] = bool(any(s[0] <= 1 for s in ss)) or bool(any(e['kind'] in ('melee', 'passive', 'hiss') for e in its))
    mel = [e for e in its if e['kind'] == 'melee']
    kills = [e for e in its if e['kind'] == 'kill']
    rec['hit'] = sum(1 for e in mel if e['how'] == 'hit')
    rec['miss'] = sum(1 for e in mel if e['how'] == 'miss')
    rec['kick'] = sum(1 for e in mel if e.get('kick'))
    rec['mel_blind'] = sum(1 for e in mel if e['b']) + sum(1 for e in kills if e['by'] == 'melee' and e['b'])
    rec['mel_unseen'] = sum(1 for e in mel if e.get('unseen')) + sum(1 for e in kills if e.get('unseen'))
    rec['kill_by'] = kills[0]['by'] if kills else None
    rec['kill_blind'] = bool(kills and kills[0]['b'])
    rec['other_kill'] = any(e['kind'] == 'other_kill' for e in its)
    rec['ranged'] = sum(1 for e in its if e['kind'] == 'ranged')
    rec['ranged_hit'] = sum(1 for e in its if e['kind'] == 'ranged' and e['how'] == 'hits')
    rec['rkill'] = bool(kills and kills[0]['by'] != 'melee')
    # melee swings with a hit that left it alive: where the passive can fire (not for the swing that killed it)
    nonkill_hits = rec['hit']
    rec['alive_hits'] = nonkill_hits
    rec['hiss'] = sum(1 for e in its if e['kind'] == 'hiss')
    # passive effects: events of this species within the encounter window; unattributed cold/acid events inside the window
    pas = []
    for e in ev:
        if e['kind'] != 'passive': continue
        if not (t0 - 2 <= e['t'] <= t1 + 2) or e['d'] != c['d'] and e['d'] is not None and c['d'] is not None: continue
        if e['sp'] == sp:
            pas.append(e)
    rec['passive'] = [dict(t=e['t'], eff=e['eff'], loss=e.get('loss'), b=e['b']) for e in pas]
    # paralysis durations: from each 'frozen' to the next 'You can move again' within 300 turns
    durs = []
    for e in pas:
        if e['eff'] == 'frozen':
            nxt = next((m for m in ev if m['kind'] == 'moveagain' and m['t'] >= e['t'] and m['t'] - e['t'] <= 300), None)
            durs.append(nxt['t'] - e['t'] if nxt else None)
    rec['frozen_dur'] = durs
    # death within DEATH_WINDOW turns of a harmful passive hit (frozen, cold, acid, explosion) or of a hiss or slowing
    harmful = [e for e in pas if e['eff'] in ('frozen', 'cold', 'acid', 'explosion', 'stun')]
    dd = None
    for e in harmful:
        for dt, txt in deaths:
            if e['t'] <= dt <= e['t'] + DEATH_WINDOW + (max([d for d in durs if d] or [0]) if e['eff'] == 'frozen' else 0):
                dd = dict(t=e['t'], eff=e['eff'], dt=dt - e['t'], txt=txt, xlog=xlog_death); break
        if dd: break
    rec['death'] = dd
    # hero state at the start: wielding, gloves
    w = None
    for tt, txt in wield:
        if tt <= t0: w = txt
    if w is None: rec['wield'] = 'unknown'
    elif re.search(r'empty.handed|bare|wielding nothing', w): rec['wield'] = 'empty'
    else: rec['wield'] = 'weapon'
    gl = None
    for tt, on in gloves:
        if tt <= t0: gl = on
    rec['gloves'] = 'unknown' if gl is None else ('on' if gl else 'off')
    return rec


def cov(ps):
    iv = sorted((m.get('first_T') or 0, m.get('last_T') or 0) for m in ps)
    c = 0; cur = None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: c += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur: c += cur[1] - cur[0]
    return c


def dump_info(name, start):
    f = DUMP + '%s.%s.txt' % (name, start)
    if not os.path.exists(f):
        return None
    txt = open(f, errors='replace').read()
    fa = re.search(r'\nFinal Attributes:\n(.*?)\n\n', txt, re.S)
    attrs = fa.group(1) if fa else ''
    inv = re.search(r'\nInventory:\n(.*?)\n\n', txt, re.S)
    invt = inv.group(1) if inv else ''
    wld = re.search(r'You were wielding ([^.\n]+)', txt)
    return dict(free_action='free action' in attrs, reflection='had reflection' in attrs, cold_res='cold resistant' in attrs, poison_res='poison resistant' in attrs,
                telepathy='telepathic' in attrs, acid_res='acid resistant' in attrs,
                gloves_worn=bool(re.search(r'(?:gloves|gauntlets)[^\n]*\(being worn\)', invt)),
                wielding=(wld.group(1) if wld else None), has_attrs=bool(fa), has_inv=bool(inv))


def do(job):
    kind, name, start, base, scan2, ps, r = job
    ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
    S, sight = read_game(ps, base, scan2, {})
    ev, wield, gloves, blindfold, deaths = scan_game(S, sight)
    cl = clusters(ev, sight)
    encs = [summarize(c, ev, wield, gloves, deaths, r.get('death'), int(r['turns'])) for c in cl]
    # game-level counts of effect messages (resistance evidence): the event list is already attributed, count raw lines too
    fx = collections.Counter()
    for s in S:
        x = s['x']
        if x.startswith('You momentarily stiffen under'): fx['stiffen_eye'] += 1
        elif x.startswith('You momentarily stiffen'): fx['stiffen_other'] += 1
        elif 'gaze is reflected by' in x and 'floating eye' in x: fx['eye_reflected'] += 1
        elif x.startswith('You feel a mild chill'): fx['mild_chill'] += 1
        elif x.startswith('You are slowing down'): fx['slowing_down'] += 1
        elif x.startswith('You feel limber'): fx['limber'] += 1
        elif x.startswith('You turn to stone'): fx['turn_to_stone'] += 1
        elif re.match(r"^You hear (?:the )?(?:cockatrice|chickatrice)'s hissing!", x): fx['hissing'] += 1
    return dict(kind=kind, group=ps[0]['group'], name=name, start=start, role=r.get('role'), race=r.get('race'), align0=r.get('align0') or r.get('align'),
                turns=int(r['turns']), capped=bool(r.get('capped')), death=r.get('death'), maxlvl=r.get('maxlvl'), observed=cov(ps), n_pieces=len(ps),
                first_T=min((m.get('first_T') or 0) for m in ps), last_T=max((m.get('last_T') or 0) for m in ps),
                encs=encs, deaths=deaths, fx=dict(fx), nsent=len(S), n_tty=sum(1 for m in ps if m['layout_class'] == 'tty'), n_curses=sum(1 for m in ps if m['layout_class'] == 'curses'),
                blindfold=blindfold[:50], dump=dump_info(name, start) if kind == 'strong' else None)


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
    for m in json.load(open(RAW + 'MANIFEST.json')):
        name, start = m['game']
        r = X.get((name, start))
        if r is None: drop['no xlog row'] += 1; continue
        if name in skip: drop['capped account'] += 1; continue
        if int(r['turns']) < 1000: drop['under 1000 turns'] += 1; continue
        if m['id'] in seen: continue
        seen.add(m['id'])
        if not m.get('status_ok') or m['layout_class'].startswith('legacy'):
            drop['legacy or failed status piece'] += 1; continue
        games.setdefault(('strong', name, start), (RAW, SCAN2, r, []))[3].append(m)
    nstrong = len(games)
    for m in json.load(open(ORD + 'MANIFEST.json')):
        name, start = m['game']
        r = X.get((name, start))
        if r is None: drop['ord no xlog row'] += 1; continue
        if int(r['turns']) < 1000: drop['ord under 1000 turns'] += 1; continue
        if name in skip: r = dict(r, capped='1')
        games.setdefault(('ordinary', name, start), (ORD + 'raw/', SCAN2, r, []))[3].append(m)
    jobs = [(k[0], k[1], k[2], v[0], v[1], v[3], v[2]) for k, v in games.items()]
    print(len(jobs), 'games', nstrong, 'strong', dict(drop), flush=True)
    with multiprocessing.Pool(24) as p:
        res = p.map(do, jobs, chunksize=1)
    # whole-cohort deaths from the xlog (not limited to recorded turns): every cohort game with a death line
    xl = []
    for (k, name, start), v in games.items():
        r = v[2]
        xl.append(dict(kind=k, name=name, start=start, death=r.get('death'), turns=int(r['turns']), role=r.get('role'), capped=bool(r.get('capped')) or name in skip))
    json.dump(dict(games=res, xlog=xl, excluded=dict(drop), capped_accounts=len(skip)), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res), 'games', sum(len(g['encs']) for g in res), 'encounters')


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        scan(sys.argv[2])
    else:
        from passive_analysis import analyze
        analyze(*sys.argv[2:5])
