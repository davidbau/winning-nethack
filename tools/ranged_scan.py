#!/usr/bin/env python3
"""Ranged attacks in the early game: what strong players throw, fire and apply, strong against ordinary.

Run on quadro (reads rawN and ordinary raw pieces, ~/nao/events/combat/scan2 pieces for the episodes, ~/nao/xlog500.txt):
    python3 ranged_scan.py scan OUT.json            (read-only; needs combat_lib.py and monster_letters.json beside it)
then, on any machine (repository root):
    python3 tools/ranged_analyze.py OUT.json data/ranged-summary.json data/ranged-summary.md

Cohorts and de-duplication are those of tools/theft_scan.py: strong = ascenders and near-ascenders (rawN manifest), ordinary =
the ordinary cohort, games of 1,000+ turns, capped accounts left out, tty and curses pieces for messages (rawN and ordinary raw; combat_lib episodes from the tty pieces only), pieces merged in time
order with a message seen in an earlier piece dropped.  Recordings are partial, so every count is a lower bound.

What one game contributes (all from the top line, as the combat scan reads it):
  actions   a throw prompt ("What do you want to throw?"), a fire prompt ("What do you want to fire?") or, with a quiver, a
            direction prompt with no other prompt that turn followed by a missile line (the way combat_lib reads it).  A single
            throw or shot has no "You throw" line in the game, so an action that misses everything and prints nothing is not seen.
  object    named when a line says it: "You throw 2 daggers." / "You shoot 3 arrows." (multishot only) or "The dagger hits the
            jackal." / "The arrow misses it." inside the action's turn; otherwise the last object named earlier in the game
            (flag 'inf').  A kill by a single missile prints only "You kill the X!", so kills carry the inferred object too.
  verb      "shoot" in the multishot line means a launcher is wielded and matches the ammo; "throw" means it is not.
  kills     "You kill the X!" is by missile when the nearest hero-attack signal before it (this or the previous turn) is a throw or
            a missile line, by melee when it is a "You hit/miss ..." line, else other (zap, spell, kick, pet).
  inventory every "x - <weapon>" line (pickup, wield, quiver, stack merge) with the turn, experience level and depth
  aklys     every line naming an aklys or a thonged club, with its neighbours
  polearm   "Where do you want to hit?" (apply a polearm)
  episodes  combat_lib's episodes per piece: decisions (ranged / melee / ...) and kills by melee, throw, fire, with XL and Dlvl

Messages checked against nethack-c/upstream (file and line in the data file).
"""
import os, re, json, sys, collections, multiprocessing
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

H = os.path.expanduser('~/nao')
SCAN = H + '/events/combat/scan2/'
RAWB = '/share/u/davidbau/nao/events/rawN/'
RAWM = RAWB + 'MANIFEST.json'
ORDB = '/share/u/davidbau/scratch-ordinary/ord/'
ORDM = ORDB + 'MANIFEST.json'
XLOG = H + '/xlog500.txt'

# weapon-class and gem-class names (include/objects.h WEAPON, PROJECTILE, BOW) and unidentified descriptions
WEAPONS = ['arrow', 'runed arrow', 'crude arrow', 'silver arrow', 'ya', 'bamboo arrow', 'crossbow bolt', 'dart', 'shuriken',
           'throwing star', 'boomerang', 'spear', 'runed spear', 'crude spear', 'stout spear', 'silver spear', 'javelin',
           'throwing spear', 'trident', 'dagger', 'runed dagger', 'crude dagger', 'silver dagger', 'athame', 'scalpel', 'knife',
           'stiletto', 'worm tooth', 'crysknife', 'axe', 'double-headed axe', 'short sword', 'runed short sword',
           'crude short sword', 'broad short sword', 'curved sword', 'silver saber', 'broadsword', 'runed broadsword',
           'long sword', 'two-handed sword', 'samurai sword', 'long samurai sword', 'vulgar polearm', 'hilted polearm',
           'forked polearm', 'single-edged polearm', 'angled poleaxe', 'long poleaxe', 'pole cleaver', 'pole sickle',
           'pruning hook', 'hooked polearm', 'pronged polearm', 'beaked polearm', 'broad pick', 'lance', 'mace',
           'silver mace', 'morning star', 'war hammer', 'club', 'rubber hose', 'staff', 'aklys', 'thonged club', 'flail',
           'bullwhip', 'bow', 'runed bow', 'crude bow', 'long bow', 'sling', 'crossbow', 'katana', 'tsurugi', 'runesword',
           'partisan', 'ranseur', 'spetum', 'glaive', 'halberd', 'bardiche', 'voulge', 'fauchard', 'guisarme',
           'bill-guisarme', 'lucern hammer', 'bec de corbin', 'dwarvish mattock', 'scimitar', 'quarterstaff', 'battle-axe']
ODD = ['rock', 'flint stone', 'flint', 'gray stone', 'stone', 'gem', 'worthless piece', 'glass', 'cream pie', 'pie', 'flask',
       'potion', 'egg', 'pick-axe', 'unicorn horn', 'boulder', 'iron chain', 'heavy iron ball', 'tin opener', 'candle']
VOCAB = sorted(set(WEAPONS + ODD), key=lambda s: -len(s))
VOC_RX = '|'.join(re.escape(w) for w in VOCAB)

FAMILIES = [   # (family, regex on the object noun), first match wins
    ('aklys', r'aklys|thonged club'),
    ('boomerang', r'boomerang'),
    ('shuriken', r'shuriken|throwing star'),
    ('dart', r'\bdarts?\b'),
    ('arrow', r'\barrows?\b|\bya\b|bamboo arrow'),
    ('bolt', r'crossbow bolt'),
    ('javelin', r'javelin|throwing spear'),
    ('spear', r'spear'),
    ('trident', r'trident'),
    ('dagger', r'dagger|athame'),
    ('knife', r'knife|stiletto|scalpel|crysknife|worm tooth'),
    ('flint/rock', r'\brocks?\b|flint'),
    ('gem/gray stone', r'gray stone|gem|worthless piece|glass|stone'),
    ('cream pie', r'pie'),
    ('potion', r'flask|potion'),
    ('egg', r'\beggs?\b'),
    ('axe', r'\baxe'),
    ('war hammer', r'war hammer'),
    ('polearm', r'polearm|poleaxe|pole cleaver|pole sickle|pruning hook|halberd|bardiche|voulge|fauchard|guisarme|glaive|ranseur|spetum|partisan|lucern|bec de|glaive'),
    ('club/mace', r'club|mace|flail|morning star|rubber hose|staff|quarterstaff'),
    ('sword', r'sword|saber|scimitar|katana|tsurugi|runesword'),
    ('launcher', r'\bbow\b|sling|crossbow|yumi|long bow'),
    ('boulder', r'boulder'),
]
FAM_RX = [(f, re.compile(r, re.I)) for f, r in FAMILIES]


def family(noun):
    for f, rx in FAM_RX:
        if rx.search(noun):
            return f
    return 'other'


RX_PRE = re.compile(r'^(?:an? |the |\d+ |your )', re.I)
INV = re.compile(r'^([a-zA-Z]) - (.+)$')
SHIP = re.compile(r'^You (throw|shoot) (\d+) (.+?)\.$')
MHIT = re.compile(r'^(?:The|Your) (' + VOC_RX + r')s?(?: of [a-z ]+)? (hits|misses|whizzes by|bounces|is reflected|splashes|shatters|breaks)\b(?: (?:the |an? )?(.+?))?[.!]?$')
FLASK = re.compile(r'^The (flask|bottle)s? (?:of [a-z \-]+ )?(crashes on|breaks)')
KILL = re.compile(r'^You (?:kill|destroy|slay|dissolve) (.+?)!$')
MELEE = re.compile(r'^You (?:hit|smite|strike|kick|bite|butt|sting|touch|claw|joust|bash|punch|slash|thrust|lash|whip|headbutt|miss) (?!yourself|your head|at |in |the air|thin air|the wall|the door|nothing|a wall|the boulder|the iron bars|the stairs)')
KICK = re.compile(r'^WHAMM|^Dumb move!|^Ouch! That hurts|^You kick')
INVW = re.compile(r'^[a-zA-Z] - .*\b(?:' + VOC_RX + r')\b', re.I)
ACKL = re.compile(r'aklys|thonged club', re.I)
RETURN = re.compile(r'returns? to your hand|fails? to return|back to you|back toward you|returns? back|hit the ceiling')
PROMPT = re.compile(r'^What do you want to (throw|fire|zap|read|drink|use or apply|wield|eat|engrave|write)')
WIELD_LINES = re.compile(r'\((?:weapon in hand|in quiver|alternate weapon; not wielded|wielded)')
POLE = re.compile(r'^Where do you want to hit\?')
PIE = re.compile(r'cream pie', re.I)


def read_pieces(pieces, base):
    """messages of one game as dicts, pieces in time order, a message seen in an earlier piece dropped, curses re-displays
    within 30 turns dropped (as theft_scan.read_game); tty and curses pieces both"""
    out = []
    seen_prior = set()
    last_seen = {}
    for pi, m in enumerate(pieces):
        cls = m['layout_class']
        this = set()
        for l in open(base + m['path']):
            if not l.startswith('{"k":"m"'):
                continue
            try:
                e = json.loads(l)
            except Exception:
                continue
            if e.get('t') is None:
                continue
            key = (e['t'], e['x'])
            if key in seen_prior or key in this:
                continue
            this.add(key)
            for s in re.split(r'  +', e['x'].replace('\u2502', ' ')):
                s = re.sub(r'>>$', '', s.strip())
                if not s:
                    continue
                if cls == 'curses':
                    lt = last_seen.get(s)
                    if lt is not None and 0 <= e['t'] - lt <= 30:
                        continue
                    last_seen[s] = e['t']
                d = e.get('d')
                out.append(dict(t=e['t'], d=(d[0] if isinstance(d, list) else d), xl=e.get('xl'), x=s, p=pi))
        seen_prior |= this
    return out


def early(xl, d):
    return xl is not None and d is not None and xl < 9 and d < 10


def scan_game(S):
    actions = []      # [t, xl, d, kind, fam, name, verb, inferred, idx]
    kills = []        # [t, xl, d, by, fam, species]
    inv = []          # [t, xl, d, letter, text]
    ackl = []         # [t, xl, d, text]
    poles = []
    pies = []
    melee = collections.Counter()    # hero melee lines (You hit/miss/...) by early or late
    cur = None        # last named missile family and noun
    last_prompt_t = {}
    n = len(S)
    i = 0

    def named_near(i0, t0):
        """first object named by a ship or a missile line in the next messages of the same or next turn"""
        for j in range(i0, min(n, i0 + 8)):
            if S[j]['t'] > t0 + 1:
                break
            x = S[j]['x']
            m = SHIP.match(x)
            if m:
                return m.group(3), m.group(1), j
            m = MHIT.match(x)
            if m:
                return m.group(1), None, j
            m = FLASK.match(x)
            if m:
                return m.group(1), None, j
        return None, None, None

    THROWN = {'aklys', 'boomerang', 'shuriken', 'dart', 'arrow', 'bolt', 'javelin', 'spear', 'trident', 'dagger', 'knife',
              'flint/rock'}
    nextpick = [None] * (n + 1)      # the next weapon pickup line after message i, within 40 turns: (family, noun)
    nxt = None
    for j in range(n - 1, -1, -1):
        nextpick[j] = nxt if (nxt and nxt[2] - S[j]['t'] <= 40) else None
        mm = INV.match(S[j]['x'])
        if mm and INVW.match(S[j]['x']):
            fm = family(re.sub(r'\(.*?\)', '', mm.group(2)))
            if fm in THROWN:
                nxt = (fm, mm.group(2)[:50], S[j]['t'])
    signals = []      # (idx, t, kind, fam)  kind in missile, melee, magic
    for i, s in enumerate(S):
        t, x = s['t'], s['x']
        xl, d = s['xl'], s['d']
        pm = PROMPT.match(x)
        if pm:
            k = pm.group(1)
            last_prompt_t[t] = k
            if k in ('throw', 'fire'):
                if actions and actions[-1][0] == t and actions[-1][3] == k:
                    continue
                noun, verb, j = named_near(i + 1, t)
                fam = family(noun) if noun else None
                inferred = 0
                if fam is None and nextpick[i]:
                    fam, noun, inferred = nextpick[i][0], nextpick[i][1], 2
                elif fam is None and cur:
                    fam, noun, inferred = cur[0], cur[1], 1
                elif fam is not None:
                    cur = (fam, noun)
                actions.append([t, xl, d, k, fam, noun, verb, inferred, i])
                signals.append((i, t, 'missile', fam))
            elif k == 'zap':
                signals.append((i, t, 'magic', None))
            continue
        if x == 'In what direction?':
            if last_prompt_t.get(t) is None:
                noun, verb, j = named_near(i + 1, t)
                nxt = [S[j]['x'] for j in range(i + 1, min(n, i + 4)) if S[j]['t'] in (t, t + 1)]
                if noun and not any(KICK.search(q) for q in nxt):
                    fam = family(noun)
                    cur = (fam, noun)
                    actions.append([t, xl, d, 'quiver', fam, noun, verb, 0, i])
                    signals.append((i, t, 'missile', fam))
            continue
        m = SHIP.match(x)
        if m:
            prior = [a for a in actions[-1:] if a[0] >= t - 1 and i - a[8] <= 6]
            if not prior:
                actions.append([t, xl, d, 'quiver', family(m.group(3)), m.group(3), m.group(1), 0, i])
            cur = (family(m.group(3)), m.group(3))
            signals.append((i, t, 'missile', family(m.group(3))))
            continue
        m = MHIT.match(x) or FLASK.match(x)
        if m and any(a[0] >= t - 1 for a in actions[-1:]):
            fam = family(m.group(1))
            signals.append((i, t, 'missile', fam))
            continue
        if MELEE.match(x):
            signals.append((i, t, 'melee', None))
            melee[('early' if early(xl, d) else 'late')] += 1
            continue
        km = KILL.match(x)
        if km:
            by, fam = 'other', None
            for (j, tj, kd, fm) in reversed(signals[-6:]):
                if t - tj <= 1:
                    by, fam = kd, fm
                    break
            if by == 'missile' and fam is None:
                fam = cur[0] if cur else None
            kills.append([t, xl, d, by, fam, km.group(1)[:40]])
            continue
        if POLE.match(x):
            poles.append([t, xl, d])
        if INVW.match(x):
            mm = INV.match(x)
            if len(inv) < 4000:
                inv.append([t, xl, d, mm.group(1), mm.group(2)[:100]])
        if ACKL.search(x) and len(ackl) < 600:
            ackl.append([t, xl, d, x[:140]])
        elif RETURN.search(x) and S[i - 1:i] and ACKL.search(S[i - 1]['x']) and len(ackl) < 600:
            ackl.append([t, xl, d, x[:140]])
        if PIE.search(x) and len(pies) < 200:
            pies.append([t, xl, d, x[:120]])
    return dict(actions=[a[:8] for a in actions], kills=kills, inv=inv, ackl=ackl, poles=poles, pies=pies, melee=dict(melee))


def observed(S):
    """observed turns: forward steps of t between consecutive messages (steps over 200 dropped), by the earlier message's
    class: early (XL under 9 and Dlvl under 10), other"""
    e = o = 0
    prev = None
    for s in S:
        if prev is not None:
            dt = s['t'] - prev['t']
            if 0 < dt <= 200:
                if early(prev['xl'], prev['d']):
                    e += dt
                else:
                    o += dt
        prev = s
    return e, o


def levels(S):
    """first turn at XL 9 and at Dlvl 10, deepest Dlvl, highest XL, first and last turn"""
    r = dict(t_xl9=None, t_d10=None, maxd=0, maxxl=0, t0=S[0]['t'] if S else None, t1=S[-1]['t'] if S else None)
    for s in S:
        if s['xl'] is not None:
            r['maxxl'] = max(r['maxxl'], s['xl'])
            if s['xl'] >= 9 and r['t_xl9'] is None: r['t_xl9'] = s['t']
        if s['d'] is not None:
            r['maxd'] = max(r['maxd'], s['d'])
            if s['d'] >= 10 and r['t_d10'] is None: r['t_d10'] = s['d'] and s['t']
    return r


def episodes_of(piece, letters, t_floor):
    import combat_lib as cl
    rec = cl.load(SCAN + piece['path'])
    eps, tot = cl.piece_episodes(rec, letters)
    # xl and depth by turn from the messages
    xlt = {}
    for r in rec:
        if r['k'] == 'm' and r.get('t') is not None and r.get('xl') is not None:
            xlt[r['t']] = (r['xl'], r.get('d'))
    ts = sorted(xlt)
    import bisect
    def at(t):
        j = bisect.bisect_right(ts, t) - 1
        return xlt[ts[j]] if j >= 0 else (None, None)
    dec = collections.Counter(); kill = collections.Counter(); epn = collections.Counter()
    for e in eps:
        if e['start_t'] <= t_floor:
            continue
        xl, d = at(e['start_t'])
        em = 'early' if early(xl, d) else 'late'
        epn[em] += 1
        if e['kill'] == 'hero':
            kill[em + ':' + e['kill_by']] += 1
        for t, hp, mhp, act in e['decisions']:
            xl2, d2 = at(t)
            dec[('early' if early(xl2, d2) else 'late') + ':' + act] += 1
    return dict(dec=dict(dec), kill=dict(kill), eps=dict(epn))


def cov_last(ps):
    return max((m.get('last_T') or 0) for m in ps)


def do(job):
    kind, group, name, start, ps, r = job
    ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
    letters = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monster_letters.json')))
    S = read_pieces(ps, RAWB if kind == 'strong' else ORDB + 'raw/')
    g = scan_game(S)
    e_t, o_t = observed(S)
    lv = levels(S)
    eps = collections.Counter(); dec = collections.Counter(); kill = collections.Counter(); epn = collections.Counter()
    floor = -1
    for m in ps:
        if m['layout_class'] != 'tty' or not os.path.exists(SCAN + m['path']):
            continue
        try:
            ep = episodes_of(m, letters, floor)
        except Exception as ex:
            ep = dict(dec={}, kill={}, eps={})
        for k, v in ep['dec'].items(): dec[k] += v
        for k, v in ep['kill'].items(): kill[k] += v
        for k, v in ep['eps'].items(): epn[k] += v
        floor = max(floor, m.get('last_T') or -1)
    return dict(kind=kind, group=group, name=name, start=start, role=r.get('role'), race=r.get('race'), align=r.get('align0') or r.get('align'),
                turns=int(r['turns']), capped=bool(r.get('capped')), death=r.get('death'), maxlvl=r.get('maxlvl'), n_pieces=len(ps),
                early_turns=e_t, other_turns=o_t, lv=lv, dec=dict(dec), ckill=dict(kill), ceps=dict(epn), nsent=len(S), **g)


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
    have = set(os.listdir(SCAN))
    for man, kind in ((RAWM, 'strong'), (ORDM, 'ordinary')):
        for m in json.load(open(man)):
            if m['layout_class'].startswith('legacy'):
                drop['legacy layout'] += 1; continue
            name, start = m['game']
            r = X.get((name, start))
            if r is None: drop['no xlog row'] += 1; continue
            if kind == 'strong' and name in skip: drop['capped account'] += 1; continue
            if int(r['turns']) < 1000: drop['under 1000 turns'] += 1; continue
            if m['id'] in seen: continue
            seen.add(m['id'])
            if kind == 'strong' and not m.get('status_ok', True):
                drop['failed status piece'] += 1; continue
            if kind == 'ordinary' and name in skip: r = dict(r, capped='1')
            games.setdefault((kind, name, start), (m['group'], r, []))[2].append(m)
    jobs = [(k[0], v[0], k[1], k[2], v[2], v[1]) for k, v in games.items()]
    print(len(jobs), 'games', sum(1 for j in jobs if j[0] == 'strong'), 'strong', dict(drop), flush=True)
    with multiprocessing.Pool(int(os.environ.get('JOBS', '16'))) as p:
        res = p.map(do, jobs, chunksize=2)
    json.dump(dict(games=res, excluded=dict(drop), capped_accounts=len(skip)), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res), 'games', sum(len(g['actions']) for g in res), 'actions')


if __name__ == '__main__':
    scan(sys.argv[2])
