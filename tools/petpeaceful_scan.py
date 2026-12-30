#!/usr/bin/env python3
"""Pets that kill peaceful monsters, and what the hero does with the drop: strong players against ordinary players.

Scan on quadro (reads the combat_actions scan of the tty pieces, ~/nao/events/combat/scan3, plus the two manifests and ~/nao/xlog500.txt):
    python3 petpeaceful_scan.py scan SCANDIR OUT.json            (JOBS=12 workers; read-only)
then, on any machine (repository root):
    python3 tools/petpeaceful_scan.py analyze OUT.json data/petpeaceful-summary.json data/petpeaceful-summary.md
and once, from nethack-c/upstream/include/monsters.h:
    python3 tools/petpeaceful_scan.py mkmon monsters.h tools/petpeaceful_monsters.json

The scan output of the committed summary is quadro ~/scratch-pp/full3.json (23 MB, not in the repository).
SCANDIR holds one tools/combat_scan.py output per tty piece (records m = one top-line sentence with turn, status and hero square;
P = a screen where the game waits for a key, with the monster letters within 7 squares and whether each is drawn highlighted).

Cohorts as tools/luckevents_scan.py and tools/theft_scan.py: strong = ascended and near-ascended games of 1,000+ turns, ordinary = the
ordinary cohort (tools/ordinary_*.py), accounts over the book caps flagged and left out of the headline, one game = (account, start time),
only tty pieces (the curses pieces have a different map origin), events seen in two overlapping pieces counted once.

What is read from a screen (strings checked in nethack-c/upstream/src, NetHack 5.0.1; file:line in data/petpeaceful-summary.md):
  pet kill        "The X is killed!" / "is destroyed!" with no "by the" and no "Your": a kill the hero saw and did not make (mon.c monkilled
                  prints it only when the hero can see the square; a pet's kill passes through mhitm.c mdamagem -> monkilled(mdef, "", ...)).
  swap            "You swap places with the peaceful X." (hack.c domove_swap_with_pet, hero walks into a peaceful monster with safe_pet on),
                  "You stop.  The peaceful X doesn't want to swap places."
  farlook         the autodescribe line "peaceful X" (pager.c look_at_monster)
  anger           "The X gets angry!" (mon.c setmangry), "You murderer!", "You hear the rumble of distant thunder..." (hero killed a pet)
Monster instances are tracked from the map letters of consecutive screens (same letter, nearest, at most 3 squares per turn); an instance
is marked peaceful when the hero swapped with it, hostile when it attacked the hero or the hero attacked it while it was the only
adjacent letter of its species.  A kill is classified (see classify()) as peaceful (tracked, always-peaceful species, race-peaceful species,
species seen peaceful on the level), hostile (tracked, rule: alignment differs from the hero's, always hostile, angered) or unknown.
"""
import bisect, collections, json, math, multiprocessing, os, random, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
RAW = '/share/u/davidbau/nao/events/rawN/'
ORD = '/share/u/davidbau/scratch-ordinary/ord/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')
MONFILE = os.path.join(HERE, 'petpeaceful_monsters.json')
WINDOW = 20           # turns after a pet kill in which the hero's visit and pickup count
RAD = 7
HL = ('u', 'r')       # hilite_pet draws the pet underlined or reversed

ART = r'(?:the |an? |your )?'
RX_KILL = re.compile(r'^(?P<m>.+?) is (?:killed|destroyed)!$')
RX_HKILL = re.compile(r'^You (?:kill|destroy|slay|dissolve) (?P<m>.+?)!$')
RX_HATK = re.compile(r'^You (?:hit|miss|smite|strike|kick|bite|butt|sting|touch|claw|bash|punch|slash|thrust|lash|whip|headbutt) (?P<m>(?!yourself|at |in |the air|thin air|the wall|the door|nothing).+?)(?: very hard| with all your might)?[.!]$')
RX_MATK = re.compile(r'^(?P<a>(?:The |An? )?[A-Za-z][\w \-\']*?) (?:bites|hits|misses|kicks|claws|butts|stings|touches|thrusts|swings|scratches|lashes|whips|squeezes|gores|smacks|just misses|spits|gazes|tentacles|grabs)(?: you)?[!.]$')
RX_MVM = re.compile(r'^(?P<a>(?:The |An? )?[A-Za-z][\w \-\']*?) (?:bites|hits|misses|kicks|claws|butts|stings|touches|thrusts|swings|scratches|lashes|whips|squeezes|gores|smacks|just misses|tentacles) (?P<m>(?!you\b)(?:the |an? )?[A-Za-z][\w \-\']*?)[.!]$')
RX_SWAP_P = re.compile(r'^You swap places with the peaceful (?P<m>.+?)\.$')
RX_SWAP_PET = re.compile(r'^You swap places with (?P<m>.+?)\.$')
RX_NOSWAP = re.compile(r"^You stop\.  (?:The )?(?:peaceful )?(?P<m>.+?) doesn't want to swap places\.$")
RX_PARDON = re.compile(r'^Pardon me, (?P<m>.+?)\.$')
RX_PEACEFUL = re.compile(r'(?:^|\()peaceful (?P<m>[A-Za-z][A-Za-z \-\']+?)\)?$')
RX_ANGRY = re.compile(r'^(?:The )?(?P<m>.+?) gets angry!$')
RX_INWAY = re.compile(r'^(?:Your (?P<s>[a-z][a-z \-]+)|(?P<n>[A-Z][A-Za-z\']+)) is in the way!$')
RX_PICK = re.compile(r'^(?P<l>[a-zA-Z$#]) - (?P<i>.+?)\.?$')
RX_SEE = re.compile(r'^You (?:see|feel) here (?P<i>.+?)\.?$')
RX_MANY = re.compile(r'^There (?:is a staircase|are (?:several|many) objects)|^There are .* objects here')
PETS0 = {'kitten', 'housecat', 'large cat', 'little dog', 'dog', 'large dog', 'pony', 'horse', 'warhorse'}

LOVE = {'Hum': (), 'Elf': ('ELF',), 'Dwa': ('DWARF', 'GNOME'), 'Gno': ('DWARF', 'GNOME'), 'Orc': ()}
HATE = {'Hum': ('GNOME', 'ORC'), 'Elf': ('ORC',), 'Dwa': ('ORC',), 'Gno': ('HUMAN',), 'Orc': ('HUMAN', 'ELF', 'DWARF')}
ALN = {'Law': 1, 'Neu': 0, 'Cha': -1}


def norm(m):
    m = m.strip()
    m = re.sub(r'^(?:the|an?|your)\s+', '', m, flags=re.I)
    m = re.sub(r'^(?:poor|invisible|tame|peaceful|saddled)\s+', '', m)
    m = re.sub(r"'s?$", '', m)
    return m.lower()


def sgn(v):
    return (v > 0) - (v < 0)


def cheb(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


def mkmon(src, out):
    s = open(src).read()
    res = {}
    for p in re.split(r'\n\s*MON\(', s)[1:]:
        m = re.match(r'NAMS?\(((?:"[^"]*"\s*,?\s*)+)\)', p)
        l = re.search(r'LVL\((-?\d+),\s*(-?\d+),\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)\)', p)
        if not m or not l:
            continue
        sz = re.search(r'SIZ\([^,]+,[^,]+,\s*(MS_\w+)', p)
        rec = dict(lvl=int(l.group(1)), aln=int(l.group(5)), snd=sz.group(1) if sz else None, m2=sorted(set(re.findall(r'M2_(\w+)', p))))
        for n in re.findall(r'"([^"]*)"', m.group(1)):
            res[n] = rec
    json.dump(res, open(out, 'w'), separators=(',', ':'), sort_keys=True)
    print(len(res), 'monsters')


class Rules:
    """peace_minded() of makemon.c as far as it is decidable from the species and the hero's race and alignment"""

    def __init__(self, race, align0):
        self.mon = json.load(open(MONFILE))
        self.mon_l = {k.lower(): v for k, v in self.mon.items()}
        self.love = set(LOVE.get(race, ()))
        self.hate = set(HATE.get(race, ()))
        self.ual = ALN.get(align0)
        self.race = race

    def kind(self, sp):
        """'always_peaceful' | 'race_peaceful' | 'hostile' | None (coaligned or unknown: may be peaceful), with the reason"""
        if sp.endswith(' of moloch'):
            return 'hostile', 'Moloch minion'
        m = self.mon_l.get(sp)
        if m is None or self.ual is None:
            return None, 'no table'
        f = set(m['m2'])
        if 'PEACEFUL' in f or m['snd'] in ('MS_LEADER', 'MS_GUARDIAN'):
            return 'always_peaceful', 'M2_PEACEFUL'
        if 'HOSTILE' in f or m['snd'] == 'MS_NEMESIS':
            return 'hostile', 'always hostile'
        if f & self.love:
            return 'race_peaceful', 'race'
        if f & self.hate:
            return 'hostile', 'race hostile'
        if sgn(m['aln']) != self.ual:
            return 'hostile', 'other alignment'
        return None, 'coaligned'


def classify(sp, inst, lvl, t, ctx, rules):
    """returns (class, evidence).  class in
    A_angered  the hero angered that species (a "gets angry" line) 60 turns or less before: it was peaceful, the hero attacked it, the pet finished it
    P_tracked  the instance was swapped with as a peaceful monster   P_rule an always-peaceful species   P_race a species the hero's race keeps peaceful
    P_species  the species was seen peaceful on this level within 150 turns (swap or farlook; the victim itself is not known to be that one)
    H_tracked  the instance attacked the hero or was attacked by the hero   H_angry  angered on this level 60 to 1,500 turns before
    H_rule     alignment differs from the hero's, always hostile or race hostile   U  nothing decides it"""
    if any(0 <= t - a <= 60 for a in ctx['angry'].get((sp, lvl), ())):
        return 'A_angered', 'gets angry'
    if inst is not None and inst['pe']:
        return 'P_tracked', 'swap'
    if inst is not None and inst['ho']:
        return 'H_tracked', 'attacked'
    if any(60 < t - a <= 1500 for a in ctx['angry'].get((sp, lvl), ())):
        return 'H_angry', 'angered earlier'
    k, why = rules.kind(sp)
    if k == 'hostile':
        return 'H_rule', why
    if k == 'always_peaceful':
        return 'P_rule', why
    if k == 'race_peaceful':
        return 'P_race', why
    pe = [a for a in ctx['peace'].get((sp, lvl), ()) if 0 <= t - a <= 150]
    if pe:
        return 'P_species', 'seen peaceful %d turns before' % (t - max(pe))
    return 'U', why


def scan_piece(args):
    path, meta = args
    rules = Rules(meta.get('race'), meta.get('align0'))
    letters = {k.lower(): v for k, v in json.load(open(os.path.join(HERE, 'monster_letters.json'))).items()}
    recs = []
    for l in open(path):
        try:
            recs.append(json.loads(l))
        except Exception:
            pass
    hdr = recs[0] if recs and recs[0].get('k') == 'H' else {}
    pets = set(PETS0)
    ev = []                        # events
    insts = []                     # live instances
    nid = [0]
    ctx = dict(angry=collections.defaultdict(list), peace=collections.defaultdict(list))
    lvl = 0
    last_d = None
    lastP = None
    pend = []                      # pending resolutions at the next sample
    recent = collections.deque(maxlen=12)       # (t, text) of the sentences just before
    pos_msgs = []                  # (t, hero pos, text, lvl) for the loot pass
    samples = []                   # (t, hero, lvl) for visits
    petsec = 0                     # observed turns with a highlighted monster within 7 squares
    hl_seen = False
    n_samples = 0
    kills_hero = 0
    seq = collections.Counter()
    pn = {}                        # instance id -> [start t, last t, still turns, hero square at last sample]

    def adj_insts(L, hero):
        return [i for i in insts if i['L'] == L and lastP is not None and i['t'] == lastP['t'] and i['lv'] == lvl and cheb((i['x'], i['y']), hero) == 1]

    def sample(P):
        nonlocal lastP, lvl, last_d, petsec, hl_seen, n_samples
        d = P.get('d')
        if last_d is not None and d != last_d:
            lvl += 1
            del insts[:]
        last_d = d
        t = P['t']
        hx, hy = P['h']
        cur = []
        for m in P['mon']:
            L = m[0]
            if L == 'I':
                continue
            cur.append((L, hx + m[3], hy + m[4], bool(set(HL) & set(m[2]))))
        if any(c[3] for c in cur):
            hl_seen = True
            if lastP is not None and lastP['lvl'] == lvl:
                petsec += max(0, min(5, t - lastP['t']))
        n_samples += 1
        alive = [i for i in insts if i['lv'] == lvl and t - i['t'] <= 4]
        pairs = []
        for ci, c in enumerate(cur):
            for i in alive:
                if i['L'] != c[0]:
                    continue
                dt = max(1, t - i['t'])
                dist = cheb((i['x'], i['y']), (c[1], c[2]))
                if dist <= 1 + 2 * dt:
                    pairs.append((dist, ci, i['id']))
        pairs.sort()
        used_c = set(); used_i = set()
        byid = {i['id']: i for i in alive}
        for dist, ci, iid in pairs:
            if ci in used_c or iid in used_i:
                continue
            used_c.add(ci); used_i.add(iid)
            i = byid[iid]
            i['px'], i['py'] = i['x'], i['y']
            i['x'], i['y'], i['t'] = cur[ci][1], cur[ci][2], t
            i['hl'] = i['hl'] or cur[ci][3]
        for ci, c in enumerate(cur):
            if ci not in used_c:
                nid[0] += 1
                insts.append(dict(id=nid[0], L=c[0], x=c[1], y=c[2], px=c[1], py=c[2], t=t, lv=lvl, hl=c[3], pe=0, ho=0))
        prev = lastP
        for i in insts:
            if i['lv'] != lvl or not i['pe']:
                continue
            nearpet = i['t'] == t and any(q['hl'] and q is not i and q['t'] == t and cheb((q['x'], q['y']), (i['x'], i['y'])) <= 1 for q in insts if q['lv'] == lvl)
            run = pn.get(i['id'])
            if nearpet:
                if run is None:
                    pn[i['id']] = [t, t, 0, (hx, hy), d, i['L']]
                else:
                    if (hx, hy) == run[3]:
                        run[2] += max(0, t - run[1])
                    run[1] = t; run[3] = (hx, hy)
            elif run is not None:
                ev.append(dict(k='pn', vid=i['id'], t=run[0], dur=run[1] - run[0], still=run[2], d=run[4], lvl=lvl, L=run[5]))
                del pn[i['id']]
        # resolve pendings against the sample just before (prev) and this one
        for p in pend:
            if p['kind'] == 'kill':
                missing = [i for i in insts if i['id'] in p['cands'] and i['t'] != t]
                vic = None
                if p['lvl'] == lvl:
                    if len(missing) == 1:
                        vic = missing[0]
                    elif len(missing) > 1:
                        pets_near = [i for i in insts if i['hl'] and i['lv'] == lvl and abs(i['t'] - t) <= 1]
                        sc = sorted((min([cheb((m['x'], m['y']), (q['x'], q['y'])) for q in pets_near] or [99]), m['id']) for m in missing)
                        if sc and sc[0][0] <= 2 and (len(sc) == 1 or sc[1][0] > sc[0][0]):
                            vic = next(m for m in missing if m['id'] == sc[0][1])
                e = p['ev']
                e['tracked'] = vic is not None
                e['vid'] = vic['id'] if vic is not None else None
                if vic is not None:
                    e['vpos'] = [vic['x'], vic['y']]
                    e['pet_adj'] = any(q['hl'] and q is not vic and q['t'] == prev['t'] and cheb((q['x'], q['y']), (vic['x'], vic['y'])) <= 2 for q in insts) if prev else False
                c, why = classify(e['sp'], vic, p['lvl'], e['t'], ctx, rules)
                e['cls'], e['why'] = c, why
            elif p['kind'] == 'swap':
                cands = [i for i in insts if i['id'] in p['cands']]
                pick = [i for i in cands if (i['px'], i['py']) == (hx, hy) or (i['x'], i['y']) == (p['h0'][0], p['h0'][1])]
                if len(pick) == 1:
                    pick[0]['pe'] = 1
                elif len(cands) == 1:
                    cands[0]['pe'] = 1
        pend.clear()
        lastP = dict(t=t, h=(hx, hy), lvl=lvl, d=d)
        samples.append((t, (hx, hy), lvl))

    for r in recs:
        k = r.get('k')
        if k == 'P':
            if r.get('t') is None or not r.get('h'):
                continue
            sample(r)
        elif k == 'L':
            if r.get('t') is not None:
                lvl += 1
                del insts[:]
                lastP = None
                pend.clear()
        elif k == 'm':
            t = r.get('t'); x = r.get('x')
            if t is None or not x:
                continue
            d = r.get('d'); h = tuple(r['h']) if r.get('h') else None
            if last_d is not None and d is not None and d != last_d and lastP is not None and lastP['d'] != d:
                pass
            pos_msgs.append((t, h, x, lvl))
            xl = r.get('xl')
            m = RX_INWAY.match(x)
            if m:
                pets.add((m.group('s') or m.group('n')).lower())
            m = RX_SWAP_PET.match(x)
            if m and 'peaceful' not in m.group('m'):
                pets.add(norm(m.group('m')))
            m = RX_SWAP_P.match(x) or RX_NOSWAP.match(x) or RX_PARDON.match(x)
            if m and lastP is not None and h is not None:
                sp = norm(m.group('m'))
                L = letters.get(sp)
                ctx['peace'][(sp, lvl)].append(t)
                if L:
                    cands = adj_insts(L, lastP['h'])
                    pend.append(dict(kind='swap', cands={i['id'] for i in cands}, h0=lastP['h']))
            else:
                m = RX_PEACEFUL.search(x)
                if m:
                    ctx['peace'][(norm(m.group('m')), lvl)].append(t)
            m = RX_ANGRY.match(x)
            if m:
                sp = norm(m.group('m'))
                ctx['angry'][(sp, lvl)].append(t)
                L = letters.get(sp)
                if L and lastP is not None:
                    a = adj_insts(L, lastP['h'])
                    if len(a) == 1:
                        a[0]['ho'] = 1
            m = RX_MATK.match(x)
            if m and not RX_MVM.match(x) and lastP is not None:
                sp = norm(m.group('a')); L = letters.get(sp)
                if L and sp not in pets:
                    a = adj_insts(L, lastP['h'])
                    if len(a) == 1:
                        a[0]['ho'] = 1
            m = RX_HATK.match(x)
            if m and lastP is not None:
                sp = norm(m.group('m')); L = letters.get(sp)
                if L and sp not in pets:
                    a = adj_insts(L, lastP['h'])
                    if len(a) == 1 and not a[0]['pe']:
                        a[0]['ho'] = 1
            m = RX_HKILL.match(x)
            if m:
                sp = norm(m.group('m'))
                ang = [a for a in ctx['angry'].get((sp, lvl), ()) if 0 <= t - a <= 60]
                kills_hero += 1
                e = dict(k='herokill', t=t, d=d, xl=xl, sp=sp, lvl=lvl, angered=bool(ang), murderer=False)
                ev.append(e)
                continue
            if x.startswith('You murderer!'):
                ev.append(dict(k='murderer', t=t, d=d, xl=xl, lvl=lvl))
                continue
            if x.startswith('You hear the rumble of distant thunder') or x.startswith('You hear the studio audience applaud'):
                ev.append(dict(k='petmurder', t=t, d=d, xl=xl, lvl=lvl))
                continue
            if x.startswith('You feel like a hypocrite'):
                ev.append(dict(k='hypocrite', t=t, d=d, xl=xl, lvl=lvl))
                continue
            if x.startswith('You have a sad feeling for a moment'):
                ev.append(dict(k='sad', t=t, d=d, xl=xl, lvl=lvl))
                continue
            if re.search(r"under arrest|Halt, (?:thief|vandal)", x):
                for w in ('watchman', 'watch captain'):
                    ctx['angry'][(w, lvl)].append(t)
            m = RX_KILL.match(x)
            if m and not re.match(r'^(?:Your|Poor) ', m.group('m')) and ' by ' not in x and not re.search(r'[():]', m.group('m')):
                nm = m.group('m')
                sp = norm(nm)
                named = not re.match(r'(?:The|An?) ', nm)
                if named and sp in pets:
                    ev.append(dict(k='petdied', t=t, d=d, xl=xl, lvl=lvl))      # a named pet killed by something else
                    recent.append((t, x))
                    continue
                L = letters.get(sp)
                mv = [RX_MVM.match(y) for (tt, y) in recent if t - tt <= 1]
                att = None
                for q in reversed(mv):
                    if q and norm(q.group('m')) == sp:
                        att = norm(q.group('a')); break
                seq[(t, sp)] += 1
                e = dict(k='petkill', t=t, d=d, xl=xl, sp=sp, lvl=lvl, hero=list(h) if h else None, att=att, att_pet=(att in pets) if att else None,
                         named=named, tracked=False, vpos=None, cls='U', why='no screen', idx=seq[(t, sp)], si=len(samples), mi=len(pos_msgs) - 1)
                ev.append(e)
                if sp == 'it':
                    e['why'] = 'unseen'
                elif lastP is not None and L:
                    cands = {i['id'] for i in insts if i['L'] == L and i['t'] == lastP['t'] and i['lv'] == lvl}
                    pend.append(dict(kind='kill', cands=cands, lvl=lvl, ev=e))
                else:
                    c, why = classify(sp, None, lvl, t, ctx, rules)
                    e['cls'], e['why'] = c, why
            recent.append((t, x))
    for iid, run in pn.items():
        ev.append(dict(k='pn', vid=iid, t=run[0], dur=run[1] - run[0], still=run[2], d=run[4], lvl=lvl, L=run[5]))
    # a kill still pending at the end of the piece has no next screen: classify without a track
    for p in pend:
        e = p['ev']
        c, why = classify(e['sp'], None, p['lvl'], e['t'], ctx, rules)
        e['cls'], e['why'] = c, why
    # loot pass: the hero's visit to the death square and pickups there within WINDOW turns
    for e in ev:
        if e['k'] != 'petkill':
            continue
        D = tuple(e['vpos']) if e.get('vpos') else None
        e['visit'] = None; e['pick'] = []; e['seen'] = []
        if D is None:
            continue
        for t2, hp, lv2 in samples[e['si']:]:
            if lv2 != e['lvl'] or t2 > e['t'] + WINDOW:
                break
            if hp == D:
                e['visit'] = t2 - e['t']; break
        for t2, hp, x, lv2 in pos_msgs[e['mi'] + 1:]:
            if lv2 != e['lvl'] or t2 > e['t'] + WINDOW:
                break
            if hp != D:
                continue
            if e['visit'] is None:
                e['visit'] = t2 - e['t']
            m = RX_PICK.match(x)
            if m and not x.startswith('You '):
                e['pick'].append([t2 - e['t'], m.group('i')[:70]])
            else:
                m = RX_SEE.match(x)
                if m:
                    e['seen'].append([t2 - e['t'], m.group('i')[:70]])
                elif RX_MANY.match(x):
                    e['seen'].append([t2 - e['t'], 'several objects'])
        e['pick'] = e['pick'][:8]; e['seen'] = e['seen'][:4]
    # pets near known-peaceful instances is left to the instance pass above; summary of the piece
    return dict(id=meta['id'], events=ev, petsec=petsec, hl_seen=hl_seen, n_samples=n_samples, first_T=hdr.get('first_T'), last_T=hdr.get('last_T'),
                pets=sorted(pets - PETS0), hero_kills=kills_hero)


def cov(ivs):
    c = 0; cur = None
    for a, b in sorted(ivs):
        if cur is None or a > cur[1]:
            if cur:
                c += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur:
        c += cur[1] - cur[0]
    return c


def scan(scandir, outf):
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
    for kind, base, mf in (('strong', RAW, RAW + 'MANIFEST.json'), ('ordinary', ORD + 'raw/', ORD + 'MANIFEST.json')):
        for m in json.load(open(mf)):
            name, start = m['game']
            r = X.get((name, start))
            if r is None:
                drop[kind + ' no xlog row'] += 1; continue
            if int(r['turns']) < 1000:
                drop[kind + ' under 1000 turns'] += 1; continue
            if kind == 'strong' and name in skip:
                drop['strong capped account'] += 1; continue
            if m['layout_class'] != 'tty':
                drop[kind + ' not tty'] += 1; continue
            if kind == 'strong' and not m.get('status_ok'):
                drop['strong failed status piece'] += 1; continue
            pid = m['id'].removesuffix('.bz2')
            p = os.path.join(scandir, pid + '.jsonl')
            if not os.path.exists(p):
                drop[kind + ' not scanned'] += 1; continue
            if pid in seen:
                continue
            seen.add(pid)
            g = games.setdefault((kind, name, start), dict(r=r, ps=[], capped=(kind == 'ordinary' and name in skip)))
            g['ps'].append((p, dict(id=pid, race=r.get('race'), align0=r.get('align0') or r.get('align'), first_T=m.get('first_T'), last_T=m.get('last_T'))))
    jobs = [(p, meta) for g in games.values() for p, meta in g['ps']]
    if os.environ.get('LIMIT'):
        jobs = jobs[:int(os.environ['LIMIT'])]
    print(len(games), 'games', len(jobs), 'pieces', dict(drop), flush=True)
    with multiprocessing.Pool(int(os.environ.get('JOBS', '12'))) as pool:
        res = pool.map(scan_piece, jobs, chunksize=2)
    byid = {r['id']: r for r in res}
    out = []
    for (kind, name, start), g in games.items():
        r = g['r']
        ps = [byid[meta['id']] for p, meta in g['ps'] if meta['id'] in byid]
        if not ps:
            continue
        out.append(dict(kind=kind, name=name, start=start, role=r.get('role'), race=r.get('race'), align0=r.get('align0') or r.get('align'),
                        turns=int(r['turns']), capped=g['capped'], death=r.get('death'), maxlvl=r.get('maxlvl'),
                        observed=cov([(p['first_T'] or 0, p['last_T'] or 0) for p in ps]), n_pieces=len(ps),
                        petsec=sum(p['petsec'] for p in ps), hl_seen=any(p['hl_seen'] for p in ps), n_samples=sum(p['n_samples'] for p in ps),
                        pets=sorted({q for p in ps for q in p['pets']}),
                        pieces=[dict(id=p['id'], first_T=p['first_T'], last_T=p['last_T']) for p in ps],
                        events=[dict(e, piece=p['id']) for p in ps for e in p['events']]))
    json.dump(dict(games=out, excluded=dict(drop), capped_accounts=len(skip)), open(outf, 'w'), separators=(',', ':'))
    print('done', len(out), 'games', sum(len(g['events']) for g in out), 'events')


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        scan(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'mkmon':
        mkmon(sys.argv[2], sys.argv[3])
    else:
        import petpeaceful_analysis
        petpeaceful_analysis.main(sys.argv[2], sys.argv[3], sys.argv[4])
