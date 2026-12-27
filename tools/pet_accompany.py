#!/usr/bin/env python3
"""Pet accompaniment by Dlvl (run on quadro).  usage: pet_accompany.py OUT.json

For each ascender game (rawN pieces, tty/curses layouts, merged by game, duplicate level records dropped), the first
descent from each Dlvl N to a deeper level.  A level record 'before' lists adjacent monsters when the hero leaves; in
games where the player highlights the pet (>= 3 of the early d/f/u cells flagged, the pet_trip_h rule of
events_fix.py) a flagged adjacent cell is the pet.  Accompanied = pet adjacent before and a flagged cell within 4
squares after (same test as pet_trip_h).  Original pet = letter lineage of the starting pet (Cav/Ran/Sam d, Wiz f,
Kni u, others the first flagged d/f seen) while the original is believed alive and with the hero (see state code)."""
import json, os, re, sys, collections
EVERY = os.environ.get('EVERY') == '1'   # count every descent from each Dlvl, not only the first
GROUPS = os.environ.get('PET_GROUPS', 'ascended').split(',')   # ascended, near
RAWN = os.path.expanduser('~/nao/events/rawN')
DEATH = re.compile(r'You have a sad feeling for a moment|^\W*Your [a-z][a-z -]*? is (?:killed|destroyed)!|You hear the shrieks of anguish|You murderer!')
ROLE_LETTER = {'Cav': 'd', 'Ran': 'd', 'Sam': 'd', 'Wiz': 'f', 'Kni': 'u'}
def load():
    m = json.load(open(RAWN + '/MANIFEST.json'))
    games = collections.defaultdict(list)
    for e in m:
        if e['group'] in GROUPS and e['layout_class'] in ('tty', 'curses'):
            games[tuple(e['game'])].append(e)
    return games
HIL_SET = None
if os.environ.get('PET_HIL_FILE'): HIL_SET = {tuple(x) for x in json.load(open(os.environ['PET_HIL_FILE']))}
LETTERS = os.environ.get('PET_BY_LETTER') == '1'   # pet = any adjacent d/f/u, for games without a highlighted pet
PETSET = os.environ.get('PET_LETTERSET', 'dfu')
MSG = os.environ.get('PET_MSG') == '1'   # pet letters per game come from pet-only messages (Your X ..., swap places with your X)
GAMELET = set()
COMB = os.environ.get('PET_COMBINED') == '1'   # highlighted games: the highlight; others: pet-message letters or a magic whistle just before
WH_WIN = int(os.environ.get('PET_WHISTLE_WINDOW', '20'))
WT = []; GAMEHIL = [False]
def flagged(c, t=None):
    if COMB:
        if GAMEHIL[0]: return 'u' in c[2] or 'r' in c[2]
        return c[0] in GAMELET or (t is not None and any(0 <= t - tw <= WH_WIN for tw in WT))
    return (c[0] in (GAMELET if MSG else PETSET)) if LETTERS else ('u' in c[2] or 'r' in c[2])

HOSTILE = re.compile(r"^\W*The ([a-z][a-z -]*?) (?:bites|hits|misses|kicks|butts|claws|stings|touches|breathes|spits|grabs|slashes|swings|thrusts|bashes|pricks|gores|lashes|wraps|engulfs|tries)(?: you)?!\W*$")
HOSTILE_ON = os.environ.get('PET_HOSTILE') == '1'
PT = []   # (turn, letter) of pet-only messages (Your X ..., swap places with your X)
RECENT = int(os.environ.get('PET_RECENT', '0'))   # non-d/f/u pets need such a message within this many turns before the descent
ALLRECENT = os.environ.get('PET_ALLRECENT') == '1'   # d, f, u pets too need a recent pet-only message
CAND = []; CURGAME = [None]
END_ON = os.environ.get('PET_END') == '1'; ENDS = []   # per game: the last descent and whether a pet went along (needs EVERY=1)
ANY = os.environ.get('PET_ANY') == '1'
POOL = int(os.environ.get('PET_POOL', '0'))
HT = []   # (turn, letter) of monsters that attack the hero, for the current game
MONL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_letters.json')))
YOUR = re.compile(r"[Yy]ou swap places with your ([a-z][a-z -]*)|(?:^|[^a-z])[Yy]our ([a-z][a-z-]*(?: [a-z-]+){0,3})")
NOTMON = {'corpse', 'egg', 'eggs', 'tin', 'tins', 'figurine', 'statue', 'statues'}
def pet_letters(pieces, role):
    out = set(); del HT[:]; del PT[:]; del WT[:]
    for e in pieces:
        for l in open(os.path.join(RAWN, e['path'])):
            if '"k":"m"' not in l or not ('our ' in l or HOSTILE_ON and 'The ' in l): continue
            try: r_ = json.loads(l); x = r_['x']
            except ValueError: continue
            if not x: continue
            if 'whistling sound' in x and 'creature' in x and r_.get('t') is not None: WT.append(r_['t'])
            if HOSTILE_ON and r_.get('t') is not None:
                h = HOSTILE.match(x)
                if h and h.group(1) in MONL: HT.append((r_['t'], MONL[h.group(1)]))
            for m in YOUR.finditer(x):
                words = (m.group(1) or m.group(2)).split()
                for n in range(min(4, len(words)), 0, -1):
                    nm = ' '.join(words[:n])
                    if nm in MONL and not (len(words) > n and words[n] in NOTMON):
                        out.add(MONL[nm]); PT.append((r_.get('t'), MONL[nm])); break
    return out
def run_game(pieces):
    pieces.sort(key=lambda e: e['first_T'])
    recs = []; seen = set()
    for e in pieces:
        for l in open(os.path.join(RAWN, e['path'])):
            if '"k":"L"' in l or '"k": "L"' in l:
                r = json.loads(l)
                if r.get('hallu') or r['t'] is None or not r['to'] or not r['from'] or not r['to'][1] or not r['from'][1]: continue
                k = (r['t'], tuple(r['from']), tuple(r['to']))
                if k in seen: continue
                seen.add(k); recs.append(('L', r['t'], r))
            elif 'sad feeling' in l or 'is killed' in l or 'is destroyed' in l or 'shrieks of anguish' in l or 'murderer' in l:
                try: r = json.loads(l)
                except ValueError: continue
                if r.get('k') == 'm' and r.get('t') is not None and DEATH.search(r['x']): recs.append(('D', r['t'], r))
    recs.sort(key=lambda a: a[1])
    Ls = [r for k, t, r in recs if k == 'L']
    early = [c for r in Ls if r['t'] < 6000 for c in r['before'] if c[0] in 'dfu']
    hil = len(early) >= 3 and sum(flagged(c) for c in early) / len(early) >= 0.8
    return recs, hil
def classify(recs, role, fromstart):
    lin = ROLE_LETTER.get(role)
    state = 'with'; left = None   # state: with | left | dead
    firstdesc = {}; alldesc = []
    for k, t, r in recs:
        if k == 'D':
            if state == 'with': state = 'dead'
            continue
        fd, td = r['from'][1], r['to'][1]
        pets = [c for c in r['before'] if flagged(c, t)]
        after = set()
        for item in r['after']:
            for c in item[1]:
                if flagged(c, t) and abs(c[3]) <= 4 and abs(c[4]) <= 4: after.add(c[0])
        letters = {c[0] for c in pets}
        if lin is None and letters & set('df') and fd <= 4 and t < 6000: lin = sorted(letters & set('df'))[0]
        kind = None
        if pets:
            orig_here = lin in letters and (state == 'with' or (state == 'left' and left == fd))
            if orig_here:
                kind = 'orig'; pl = lin
                if pl in after: state = 'with'
                else: state = 'left'; left = fd
            else:
                kind = 'new'; pl = sorted(letters)[0]
                if state == 'with' and lin not in letters and False: pass
            if RECENT and (pl not in 'dfu' or ALLRECENT) and not any(tp is not None and t - RECENT <= tp <= t and lp == pl for tp, lp in PT): acc = False
            else: acc = pl in after
            acc = acc and not (HOSTILE_ON and any(t <= th <= t + 8 and hl == pl for th, hl in HT))
            if acc and td > fd and fd >= 15: CAND.append((CURGAME[0], t, fd, td, pl, role))
        else:
            acc = False
            if state == 'with': state = 'left'; left = fd
        if td > fd:
            d_ = (kind if acc else 'none', bool(pets), letters and sorted(letters)[0])
            alldesc.append((fd, d_))
            if fd not in firstdesc: firstdesc[fd] = d_
    return lin, (alldesc if EVERY else list(firstdesc.items()))
NEWLET = collections.Counter(); ORIGLET = collections.Counter()
def main():
    games = load()
    stats = collections.defaultdict(lambda: collections.Counter())
    ng = nh = ns = 0; per = {}; hilgames = []
    for g, pieces in sorted(games.items()):
        ng += 1
        if MSG:
            global GAMELET
            GAMELET = pet_letters(pieces, pieces[0]['role']) | ({ROLE_LETTER[pieces[0]['role']]} if pieces[0]['role'] in ROLE_LETTER else set('df'))
        CURGAME[0] = g
        recs, hil = run_game(pieces)
        if COMB: hil = True; GAMEHIL[0] = g in HIL_SET
        elif LETTERS: hil = HIL_SET is None or g in HIL_SET   # letter rule: all games, or only those in the highlighted set
        if not hil: continue
        nh += 1; hilgames.append(g)
        fromstart = min(e['first_T'] for e in pieces) <= 60
        ns += fromstart
        role = pieces[0]['role']
        lin, fd = classify(recs, role, fromstart)
        if END_ON and EVERY and fd: ENDS.append([role, fd[-1][0], fd[-1][1][0], max(d for d, _ in fd)])   # last descent of the game: depth, pet kind, deepest descent
        if ANY:   # one count per game and level: 1 if any descent from that level had a pet along (original beats new)
            best = {}
            for d, v in fd:
                if POOL and d >= POOL: d = POOL   # levels POOL and deeper form one level
                rank = {'orig': 2, 'new': 1}.get(v[0], 0)
                if d not in best or rank > best[d][0]: best[d] = (rank, v)
            fd = [(d, v) for d, (r, v) in best.items()]
        for d, (kind, adj, let) in fd:
            if kind == 'new': NEWLET[let] += 1
            if kind == 'orig': ORIGLET[(role, let)] += 1
            for scope in ('all', 'start'):
                if scope == 'start' and not fromstart: continue
                stats[(scope, d)][kind] += 1
                stats[(scope, d)]['n'] += 1
                if adj: stats[(scope, d)]['adj'] += 1
    if os.environ.get('PET_DUMP_HIL'): json.dump([list(g) for g in hilgames], open(os.environ['PET_DUMP_HIL'], 'w'))
    if os.environ.get('PET_DUMP_CAND'): json.dump(CAND, open(os.environ['PET_DUMP_CAND'], 'w'))
    out = {'games_total': ng, 'games_highlight': nh, 'games_highlight_fromstart': ns,
           'by_dlvl': {s: {str(d): dict(stats[(s, d)]) for (sc, d) in sorted(stats) if sc == s} for s in ('all', 'start')}}
    if END_ON: out['ends'] = ENDS
    out['new_pet_letters'] = dict(NEWLET); out['orig_pet_letters'] = {r + ':' + l: n for (r, l), n in ORIGLET.items()}
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
    print(ng, nh, ns)
    for d in sorted({d for sc, d in stats if sc == 'all'}):
        a = stats[('all', d)]; b = stats[('start', d)]
        print(d, dict(a), '|', dict(b))
main()
