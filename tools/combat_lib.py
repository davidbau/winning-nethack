#!/usr/bin/env python3
"""Combat episodes from a combat_scan piece (tools/combat_scan.py).  Pure standard library.

classify(text) -> (kind, fields) for one top-line message.
piece_episodes(records) -> (episodes, piece_totals): the combat episodes of one piece and per-piece totals.

What counts (all from the top line, the status lines and the map letters next to the hero; see
analytics note data/combat-summary.md for the definitions and their measured precision on ybc):

  hero hit / miss / kill   "You hit the X", "You miss the X", "You kill the X!" ("destroy" for undead)
  other kill               "The X is killed!" (a kill the hero saw but did not make: almost always the pet)
  pet strike               "The <pet> bites the X." (a monster attacking another monster, attacker a pet)
  monster attack on hero   "The X bites!", "The X misses!"
  missile                  "The dagger hits the X."  (counted as the hero's when a throw, fire, zap or cast
                           prompt came in the same or the previous turn)
  actions                  from the prompts the game prints: "What do you want to throw?", "... zap?", "... read?",
                           "... drink?", "... use or apply?", "... eat?", "... wield?", "Are you sure you want to
                           pray?", an engrave prompt ending in "Elbereth", the spell menu title, "In what direction?"
                           with no other prompt in the turn (fire from the quiver), "(alternate weapon; not wielded)"
                           (x, swap weapons)
  step away                the hero moves from a square next to an episode monster's letter to a square two or more
                           away from where that letter stood (the samples are the screens before each key)

An episode is one hostile species engaging the hero: it starts at the first hero attack on it or its first attack
on the hero, continues while the next such message comes within GAP turns, and ends with its death, the gap, or a
change of level.
"""
import bisect, json, re

GAP = 15
ART = r'(?:the |an? |your )?'
VERB_HERO = r'(?:hit|smite|strike|kick|bite|butt|sting|touch|claw|joust|bash|punch|slash|thrust|lash|whip|headbutt)'
RX = [
    ('hero_kill', re.compile(r'^You (?:kill|destroy|slay|dissolve) (?P<m>.+?)!$')),
    ('hero_miss', re.compile(r'^You miss (?P<m>.+?)[.!]$')),
    ('hero_hit', re.compile(r'^You ' + VERB_HERO + r' (?P<m>(?!yourself|your head|at |in |the air|thin air|the wall|the door|nothing|a wall|the boulder|the iron bars|the stairs).+?)(?: very hard| with all your might)?[.!]$')),
    ('other_kill', re.compile(r'^(?P<m>.+?) is (?:killed|destroyed)!$')),
    ('swap', re.compile(r'^You (?:swap places with|displace) (?P<m>.+?)\.$')),
    ('swap', re.compile(r'^(?P<m>(?:Your |The )?.+?) is in your way\.$')),
    ('missile', re.compile(r'^(?:The |An? |Your )(?P<o>[a-z \-]*?(?:dagger|arrow|bolt|dart|shuriken|spear|javelin|knife|rock|stone|gem|boomerang|bullet|missile|ray|blast|ball of \w+|potion|egg|pie|axe|hammer|Mjollnir|aklys|flail|ya|stiletto|athame|scalpel|crysknife|cockatrice corpse|bullwhip|spell))s? (?P<v>hits|misses|whizzes by|bounces|is reflected|zaps) (?P<m>.+?)[.!]$')),
    ('mvm', re.compile(r'^(?P<a>(?:The |An? |Your )?[A-Za-z][\w \-\']*?) (?P<v>bites|hits|misses|kicks|claws|butts|stings|touches|thrusts|swings|scratches|lashes|tentacles|engulfs|whips|squeezes|gores|smacks|just misses) (?P<m>(?!you\b)(?:the |an? |your )?[A-Za-z][\w \-\']*?)[.!]$')),
    ('mon_attack', re.compile(r'^(?P<a>(?:The |An? )?[A-Za-z][\w \-\']*?|It) (?:bites|hits|misses|kicks|claws|butts|stings|touches|thrusts|swings|scratches|lashes|engulfs|whips|squeezes|gores|smacks|just misses|breathes|spits|gazes|casts|grabs|swallows|hits you|misses you|touches you)(?: you)?[!.]$')),
    ('throw', re.compile(r'^What do you want to throw\?')),
    ('fire_q', re.compile(r'^What do you want to fire\?')),
    ('shoot', re.compile(r'^You (?:shoot|throw) \d+ ')),
    ('zap', re.compile(r'^What do you want to zap\?')),
    ('read', re.compile(r'^What do you want to read\?')),
    ('quaff', re.compile(r'^What do you want to drink\?')),
    ('apply', re.compile(r'^What do you want to use or apply\?')),
    ('eat', re.compile(r'^What do you want to eat\?|; eat (?:it|one)\? \[ynq\]')),
    ('wield', re.compile(r'^What do you want to wield\?')),
    ('xswap', re.compile(r'\(alternate weapon; not wielded\)')),
    ('pray', re.compile(r'^Are you sure you want to pray\?|^You begin praying to ')),
    ('elbereth', re.compile(r'(?:write|engrave|burn|melt|scribble|scrawl).*\?\s*elbereth\s*$', re.I)),
    ('engrave_q', re.compile(r'^What do you want to (?:write|engrave|burn|melt|scribble) with\?')),
    ('direction', re.compile(r'^In what direction\?')),
    ('kick_msg', re.compile(r'^WHAMM|^Dumb move!|^Ouch! That hurts')),
    ('die', re.compile(r'^You die\.\.\.|^You die\b')),
    ('nonstair', re.compile(r'trap door|hole|fall through|You fall|teleport|You materialize|magic portal|wrenching|You are momentarily|shudder for a moment|level teleport|You rise up, through the ceiling|You dig a hole')),
]
ACTION_KINDS = ('throw', 'fire', 'zap', 'cast', 'read', 'quaff', 'apply', 'eat', 'wield', 'xswap', 'pray', 'elbereth', 'kick')
RANGED = ('throw', 'fire', 'zap', 'cast')
ESCAPE = ('pray', 'elbereth', 'quaff', 'read', 'zap', 'cast', 'apply')
DISENGAGE = ('step_away', 'stairs') + ESCAPE
PET_DEFAULT = {'kitten', 'housecat', 'large cat', 'little dog', 'dog', 'large dog', 'pony', 'horse', 'warhorse'}


def norm(m):
    m = m.strip()
    m = re.sub(r'^(?:the|an?|your)\s+', '', m, flags=re.I)
    m = re.sub(r'^(?:poor|invisible|tame|peaceful)\s+', '', m)
    m = re.sub(r"'s?$", '', m)
    return m.lower()


def classify(text):
    for kind, rx in RX:
        mt = rx.search(text)
        if mt:
            return kind, mt.groupdict()
    return None, None


def is_corridor(ch, fg):
    return (ch == '#' and fg in ('default', 'white', 'brightwhite', 'brightblack', 'gray')) or ch == '\u00b1' or (ch == '\u2592' and fg != 'brown')


def is_door(ch, fg):
    return fg in ('brown', 'yellow') and ch in '|-\u2502\u2500\u00b3\u00c4'


NB_ORDER = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]


def cheb(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


def piece_episodes(records, letters, stage_of=None):
    """records: the decoded lines of one combat_scan file (header first).  letters: species -> map letter
    (tools/monster_letters.json).  Returns (episodes, totals)."""
    letters = {k.lower(): v for k, v in letters.items()}
    msgs = [r for r in records if r['k'] == 'm' and r.get('t') is not None]
    samples = [r for r in records if r['k'] == 'P']
    levels = [r for r in records if r['k'] == 'L' and r.get('t') is not None]
    wins = [r for r in records if r['k'] == 'W' and r.get('t') is not None]
    pets = set(PET_DEFAULT)
    # 1. per-turn actions, in message order
    actions = []          # (t, kind, hp, mhp, xl, d)
    events = []           # (t, kind, species, extra, rec)
    last_prompt = {}      # turn -> last action prompt kind
    for w in wins:
        if w['w'] == 'cast':
            actions.append((w['t'], 'cast', None, None, None, None)); last_prompt[w['t']] = 'cast'
        elif w['w'] == 'pray_conf':
            pass
    seen_dir = set()
    for i, r in enumerate(msgs):
        t, x = r['t'], r['x']
        kind, g = classify(x)
        if kind is None:
            continue
        ctx = (r.get('hp'), r.get('mhp'), r.get('xl'), r.get('d'))
        if kind in ('throw', 'fire_q', 'zap', 'read', 'quaff', 'apply', 'eat', 'wield', 'xswap', 'pray', 'elbereth'):
            k = {'fire_q': 'fire'}.get(kind, kind)
            # a repeated prompt in the same turn (a redraw) is one action
            if actions and actions[-1][0] == t and actions[-1][1] == k and k != 'xswap':
                continue
            if k == 'pray' and actions and actions[-1][1] == 'pray' and t - actions[-1][0] <= 3:
                continue
            actions.append((t, k) + ctx)
            last_prompt[t] = k
        elif kind == 'engrave_q':
            last_prompt[t] = 'engrave'
        elif kind == 'direction':
            if t in seen_dir and last_prompt.get(t) is None:
                continue
            seen_dir.add(t)
            p = last_prompt.get(t)
            if p is None:
                # a direction with no prompt before it this turn: fire from the quiver when a missile follows,
                # a kick when the kick messages follow, else open, close, #force and the like (not counted)
                nxt = [m['x'] for m in msgs[i + 1:i + 4] if m['t'] in (t, t + 1)]
                k = None
                if any(n.startswith('You kick') or classify(n)[0] == 'kick_msg' for n in nxt): k = 'kick'
                elif any(classify(n)[0] in ('missile', 'shoot') for n in nxt): k = 'fire'
                if k:
                    actions.append((t, k) + ctx); last_prompt[t] = k
        elif kind == 'shoot':
            if not (actions and actions[-1][0] in (t, t - 1) and actions[-1][1] in ('throw', 'fire')):
                actions.append((t, 'fire') + ctx)
        elif kind == 'swap':
            pets.add(norm(g['m']))
        else:
            events.append((t, kind, g, r))
    actions.sort(key=lambda a: a[0])
    act_by_t = {}
    for a in actions:
        act_by_t.setdefault(a[0], []).append(a[1])

    def ranged_near(t):
        for tt in (t, t - 1):
            for k in act_by_t.get(tt, ()):
                if k in RANGED: return k
        return None

    # 2. episodes
    eps = []
    active = {}           # species -> episode
    lvl_iter = iter(levels); nxt_lvl = next(lvl_iter, None)

    def close(sp, t, how):
        e = active.pop(sp)
        e['end_t'] = t; e['end'] = how
        eps.append(e)

    def open_ep(sp, t, r):
        e = {'sp': sp, 'start_t': t, 'last_t': t, 'd': r.get('d'), 'xl': r.get('xl'), 'hp0': r.get('hp'),
             'mhp': r.get('mhp'), 'hpmin': r.get('hp'), 'hits': 0, 'misses': 0, 'rhits': 0, 'rmiss': 0, 'mon_atk': 0,
             'pet_strikes': 0, 'kill': None, 'kill_by': None, 'end': None}
        active[sp] = e
        return e

    def touch(sp, t, r):
        e = active.get(sp)
        if e is not None and t - e['last_t'] > GAP:
            close(sp, e['last_t'], 'gap'); e = None
        if e is None:
            e = open_ep(sp, t, r)
        e['last_t'] = t
        if r.get('hp') is not None and (e['hpmin'] is None or r['hp'] < e['hpmin']):
            e['hpmin'] = r['hp']
        return e

    hero_died = None
    ev_by_t = {}
    for ev in events:
        ev_by_t.setdefault(ev[0], []).append(ev)
    for t, kind, g, r in events:
        while nxt_lvl is not None and nxt_lvl['t'] <= t:
            for sp in list(active):
                close(sp, nxt_lvl['t'], 'level')
            nxt_lvl = next(lvl_iter, None)
        for sp in list(active):
            if t - active[sp]['last_t'] > GAP:
                close(sp, active[sp]['last_t'], 'gap')
        if kind == 'die':
            hero_died = t
            for sp in list(active):
                close(sp, t, 'hero_died')
            continue
        sp = norm(g['m']) if g and g.get('m') else None
        if sp == 'it':
            sp = next(iter(active)) if len(active) == 1 else None
        elif sp is not None and sp not in letters and kind in ('hero_hit', 'hero_miss', 'hero_kill', 'missile', 'other_kill'):
            sp = None
        if kind in ('hero_hit', 'hero_miss', 'hero_kill'):
            if sp is None or sp in pets and kind != 'hero_kill':
                continue
            e = touch(sp, t, r)
            if kind == 'hero_hit': e['hits'] += 1
            elif kind == 'hero_miss': e['misses'] += 1
            else:
                rk = ranged_near(t)
                melee_now = any(ev[1] == 'hero_hit' and norm(ev[2]['m']) == sp for ev in ev_by_t.get(t, ()))
                e['kill'] = 'hero'; e['kill_by'] = rk if (rk and not melee_now) else 'melee'
                close(sp, t, 'killed')
        elif kind == 'missile':
            rk = ranged_near(t)
            if sp is None or rk is None or sp in pets:
                continue
            e = touch(sp, t, r)
            if g['v'] == 'hits': e['rhits'] += 1
            else: e['rmiss'] += 1
        elif kind == 'mon_attack':
            a = norm(g['a'])
            if a == 'it':
                a = next(iter(active)) if len(active) == 1 else None
            if a is None or a in pets or a not in letters:
                continue
            e = touch(a, t, r)
            e['mon_atk'] += 1
        elif kind == 'mvm':
            a = norm(g['a']); b = norm(g['m'])
            named = not re.match(r'(?:The|An?|Your) ', g['a'])
            if (a in pets or (named and a not in letters)) and b in active:
                active[b]['pet_strikes'] += 1
                active[b]['last_t'] = t
        elif kind == 'other_kill':
            if sp in active:
                e = active[sp]; e['kill'] = 'other'; close(sp, t, 'killed')
    end_t = max([m['t'] for m in msgs] + [0])
    for sp in list(active):
        close(sp, active[sp]['last_t'], 'open')

    # 3. attach actions, moves and stairs to episodes
    eps.sort(key=lambda e: e['start_t'])
    melee_turns = {t for t, kind, g, r in events if kind in ('hero_hit', 'hero_miss', 'hero_kill')}

    ep_starts = [e2['start_t'] for e2 in eps]
    max_len = max([e2['end_t'] - e2['start_t'] for e2 in eps] + [0])

    def active_letters(t):
        lo = bisect.bisect_left(ep_starts, t - max_len - 1); hi = bisect.bisect_right(ep_starts, t + 1)
        return {letters.get(e2['sp']) for e2 in eps[lo:hi] if e2['start_t'] - 1 <= t <= e2['end_t']}
    lv_t = [l['t'] for l in levels]
    msgs_by_t = {}
    for m in msgs:
        msgs_by_t.setdefault(m['t'], []).append(m)

    def level_in(a, b):
        i = bisect.bisect_left(lv_t, a)
        return levels[i] if i < len(levels) and lv_t[i] <= b else None

    def fell(t):
        return any('?' not in m['x'] and classify(m['x'])[0] == 'nonstair' for tt in (t - 1, t) for m in msgs_by_t.get(tt, ()))
    s_t = [s['t'] for s in samples]
    for e in eps:
        a0, a1 = e['start_t'], e['end_t']
        e['acts'] = {}
        for a in actions:
            if a0 - 1 <= a[0] <= a1:
                e['acts'][a[1]] = e['acts'].get(a[1], 0) + 1
        e['step_away'] = e['sidestep'] = e['to_corridor'] = e['to_door'] = e['adj_samples'] = 0
        e['disengage_hp'] = None
        let = letters.get(e['sp'])
        # samples within the episode: one decision per screen with an episode monster's letter next to the hero
        e['decisions'] = []           # [t, hp, mhp, act]
        i0 = bisect.bisect_left(s_t, a0); i1 = bisect.bisect_right(s_t, a1 + 1)
        for i in range(i0, min(i1, len(samples))):
            s = samples[i]
            s2 = samples[i + 1] if i + 1 < len(samples) else None
            # letters next to the hero: this episode's (not drawn highlighted: hilite_pet underlines or reverses
            # the pet), and for the step-away test every engaged species' letter
            adj = [m for m in s['mon'] if max(abs(m[3]), abs(m[4])) == 1 and (m[0] == let or m[0] == 'I')
                   and not ('u' in m[2] or 'r' in m[2])]
            if not adj:
                continue
            e['adj_samples'] += 1
            t2 = s2['t'] if s2 is not None else s['t'] + 1
            act = None
            lv = level_in(s['t'], max(t2, s['t'] + 1))
            if lv is not None and (s2 is None or s2.get('d') != s.get('d')):
                act = 'fell' if fell(lv['t']) else 'stairs'
            elif s2 is None or t2 - s['t'] > 2 or s.get('d') != s2.get('d'):
                continue
            moved = act is None and s['h'] != s2['h'] and cheb(s['h'], s2['h']) <= 2
            if moved:
                h, h2 = s['h'], s2['h']
                live = active_letters(s['t'])
                spots = [(h[0] + m[3], h[1] + m[4]) for m in s['mon'] if max(abs(m[3]), abs(m[4])) == 1
                         and (m[0] in live or m[0] == 'I') and not ('u' in m[2] or 'r' in m[2])]
                if all(cheb(h2, p) >= 2 for p in spots):
                    act = 'step_away'
                    e['step_away'] += 1
                    e.setdefault('step_turns', []).append(s['t'])
                    if cheb(h, h2) == 1:
                        dx, dy = h2[0] - h[0], h2[1] - h[1]
                        ch, fg = s['nb'][NB_ORDER.index((dx, dy))]
                        if is_corridor(ch, fg): e['to_corridor'] += 1
                        elif is_door(ch, fg): e['to_door'] += 1
                else:
                    act = 'sidestep'
                    e['sidestep'] += 1
            if act is None:
                # prompts print in the turn the key is typed; the outcome prints with the next turn number
                ts = range(s['t'], max(t2, s['t'] + 1))
                tr = range(s['t'], t2 + 1)
                ks = [k for tt in ts for k in act_by_t.get(tt, ())]
                esc = [k for k in ks if k in ESCAPE]
                if esc: act = esc[0]
                elif any(tt in melee_turns for tt in tr): act = 'melee'
                elif any(k in ('throw', 'fire') for k in ks): act = 'ranged'
                elif ks: act = ks[0]
                else: act = 'other'
            e['decisions'].append([s['t'], s.get('hp'), s.get('mhp'), act])
            if e['disengage_hp'] is None and act in DISENGAGE and s.get('hp') is not None and s.get('mhp'):
                e['disengage_hp'] = s['hp'] / s['mhp']
                e['disengage_act'] = act
        # stairs: a change of level that ends the episode, not by a fall or teleport
        e['stairs'] = None
        if e['end'] == 'level':
            lv = level_in(e['end_t'], e['end_t'])
            if lv is not None:
                fall = fell(lv['t'])
                fd, td = lv['from'][1], lv['to'][1]
                j0 = bisect.bisect_left(s_t, lv['t'] - 2); j1 = bisect.bisect_right(s_t, lv['t'])
                before = [s_ for s_ in samples[j0:j1] if s_.get('d') == fd]
                in_view = any(m[0] == let or m[0] == 'I' for s_ in before[-1:] for m in s_['mon'])
                if not fall and in_view and fd is not None and td is not None and abs(fd - td) == 1:
                    e['stairs'] = 'up' if td < fd else 'down'
                    back = next((l for l in levels if lv['t'] < l['t'] <= lv['t'] + 100 and l['to'][1] == fd), None)
                    e['stairs_back'] = back['t'] - lv['t'] if back else None
    totals = {'actions': actions, 'hero_died': hero_died, 'pets': sorted(pets), 'n_samples': len(samples),
              'end_t': end_t}
    return eps, totals


def load(path):
    with open(path) as fh:
        return [json.loads(l) for l in fh]
