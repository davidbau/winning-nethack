#!/usr/bin/env python3
"""Where does the food come from?  Strong players against ordinary players: kills, corpse meals, pets, pickups, purchases, waste, hunger drain.

Run on minisforum (reads /share/u/davidbau/nao/events/rawN, /share/u/davidbau/scratch-ordinary/ord, ~/nao/xlog500.txt, ~/nao/dumplogs):
    python3 foodsource_scan.py scan OUT.json                      (a few minutes on 12 workers; read-only)
on any machine with the NetHack 5.0 source (nethack-c/upstream):
    python3 tools/foodsource_scan.py nutrition SRC_DIR data/foodsource-nutrition.json
    python3 tools/foodsource_analyze.py OUT.json data/foodsource-nutrition.json data/foodsource-summary.json data/foodsource-summary.md

Cohorts, de-duplication and message reading are those of tools/luckevents_scan.py and tools/holywater_scan.py:
  strong    rawN groups 'ascended' and 'near'; games of 1,000+ turns; accounts over the book caps left out (more than 100 games of 1,000+
            turns or more than 500 of 100+); failed-status and legacy pieces out.
  ordinary  the 656-game ordinary cohort of data/ordinary-summary.md (5,000+ turns, ended above Dlvl 20, not Gehennom), same caps.
One game = (account, start time); pieces merged in time order; a message already seen in an earlier piece (same turn, same text) is
dropped; curses re-displays within 30 turns are dropped.  Recordings are partial, so every count is a lower bound: rates are per 1,000
RECORDED turns (the union of the pieces' first_T..last_T).  Counts are kept in bins of 5,000 game turns so that a window (all turns, or
the first 15,000) can be compared on both sides.  Status-line hunger comes from each message record's 'hg' field; time in a state is the
turn gap to the next record of the same piece when the gap is 200 turns or less.

Message strings were checked against nethack-c/upstream/src:
  eat.c  fprefx (This X is delicious/bland/terrible, Core dumped, My this is a yummy), eatcorpse (This X corpse tastes ..., Ulch - that X corpse
         was tainted, Blecch!  Rotten food!), done_eating (You finish eating X.), lesshungry (You're having a hard time getting all of it down),
         choke ("You choke over your food", "You stuff yourself and then vomit voluminously"), opentin (You succeed in opening the tin)
  dogmove.c dog_eat (<pet> eats|devours <obj>.)      mon.c xkilled (You kill|destroy the X!)      shk.c (You bought X for N zorkmids.)
  pray.c dopray (You begin praying to ...)           spell.c (Choose which spell to cast, You fail to cast the spell correctly.)
A food of delay 1 (apple, K-ration, ...) prints only the "This X is ..." line when eaten; a food of delay 2+ prints "You finish eating X."
(also after a resumed meal), so a meal is a finish line for delay 2+ and a "This X is" line for delay 1 (delays in data/foodsource-nutrition.json).
"""
import os, re, json, sys, collections, multiprocessing

RAW = '/share/u/davidbau/nao/events/rawN/'
ORD = '/share/u/davidbau/scratch-ordinary/ord/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')
DUMP = os.path.expanduser('~/nao/dumplogs/')
BIN = 5000
PAIR_GAP = 200
ONSPOT = 30

# ------------------------------------------------------------------ item names
FOODS = [  # (canonical, regex on lowercase text with count/article/BUC stripped)
    ('food ration', r'food rations?'), ('lembas wafer', r'lembas wafers?'), ('cram ration', r'cram rations?'), ('K-ration', r'k-rations?'),
    ('C-ration', r'c-rations?'), ('tripe ration', r'tripe rations?'), ('tin', r'tins?(?: of|$| \(| named|,)'),
    ('egg', r'(?:\w+ )?eggs?\b'), ('apple', r'apples?'), ('orange', r'oranges?'), ('pear', r'pears?'), ('melon', r'melons?'), ('banana', r'bananas?'),
    ('carrot', r'carrots?'), ('slime mold', r'slime molds?'), ('lump of royal jelly', r'lumps? of royal jelly'), ('cream pie', r'cream pies?'),
    ('candy bar', r'candy bars?'), ('fortune cookie', r'fortune cookies?'), ('pancake', r'pancakes?'), ('meatball', r'meatballs?'),
    ('meat stick', r'meat sticks?'), ('meat ring', r'meat rings?'), ('enormous meatball', r'enormous meatballs?'),
    ('clove of garlic', r'cloves? of garlic'), ('sprig of wolfsbane', r'sprigs? of wolfsbane'), ('kelp frond', r'kelp fronds?'),
    ('eucalyptus leaf', r'eucalyptus leaf|eucalyptus leaves'),
]
FOODS_RX = [(c, re.compile(r'^(?:partly eaten )?(?:' + r + r')')) for c, r in FOODS]
STRIP = re.compile(r'^(?:an?|the|\d+|some|your)\s+')
BUC = re.compile(r'\b(?:uncursed|blessed|cursed|partly eaten|partly used|greased|fresh|dried|rustproof|fireproof)\s+')
FOODISH = re.compile(r'corpse|ration|lembas|\bcram\b|tripe|\begg|apple|orange|\bpear|melon|banana|carrot|garlic|wolfsbane|slime mold|royal jelly|cream pie|candy bar|fortune cookie|pancake|meatball|meat stick|meat ring|\btin\b|\btins\b|kelp|eucalyptus')


def item_kind(text):
    """canonical food name, 'corpse:<monster>', or None"""
    t = text.strip().lower().rstrip('.!')
    t = re.sub(r'\s*\((?:unpaid|for sale|\d+ in total|in total)[^)]*\)', '', t)
    t = re.sub(r'\s*\{[^}]*\}', '', t)
    t = STRIP.sub('', t)
    t = BUC.sub('', t)
    t = re.sub(r'^[+-]?\d+\s+', '', t)
    m = re.match(r'^(.+?) corpses?$', t)
    if m:
        return 'corpse:' + re.sub(r'^(?:partly eaten )', '', m.group(1))
    for c, rx in FOODS_RX:
        if rx.match(t):
            return c
    return None


def qty(text):
    m = re.match(r'^(\d+) ', text.strip())
    return int(m.group(1)) if m else 1


# ------------------------------------------------------------------ message patterns
KILL = re.compile(r'^You (?:kill|destroy|slay|dissolve|exterminate) (?:the |)(.+?)[.!]$')
PETKILL = re.compile(r'^(?:The |An? )?(.+?) is (?:killed|destroyed)!$')
TASTES = re.compile(r'^(?:This|The) (.+?) corpse (?:tastes|is) ')
TAINT = re.compile(r'^Ulch - that (.+?) corpse was tainted')
FINISH = re.compile(r'^You finish eating (.+?)\.$')
STOP = re.compile(r'^You stop eating (.+?)\.$')
THISIS = re.compile(r'^This (.+?) is (?:delicious|bland|terrible|grody|gnarly)[.!]$')
YUMMY = re.compile(r'^My, this is a (?:yummy|primo) (.+?)!$')
PETEAT = re.compile(r'^(Your [a-z -]+|It|[A-Z][a-z]+) (eats|devours) (.+?)\.$')
PICK = re.compile(r'^(?:You have (?:a little )?(?:trouble|difficulty) (?:lifting|removing) )?[a-zA-Z] - (.+?)\.$')
DROP = re.compile(r'^You drop (.+?)\.$')
BOUGHT = re.compile(r'^You bought (.+?) for (\d+) (?:zorkmids|gold pieces)')
RINGS = re.compile(r'(?:ring|amulet) of ([a-z ]+?) \((?:on (?:left|right) hand|being worn)\)')
STOLE = re.compile(r'^(?:The |An? )?(.+?) stole (.+?)\.$')
SIMPLE = [
    ('hungry_msg', re.compile(r'^You are beginning to feel hungry\.|^You feel hungry\.$')),
    ('weak_msg', re.compile(r'^You are beginning to feel weak\.|needs food, badly')),
    ('faint_msg', re.compile(r'^You faint from lack of food')),
    ('hardtime', re.compile(r"^You're having a hard time getting all of it down")),
    ('choke', re.compile(r'^You choke over your food|^You stuff yourself')),
    ('vomit', re.compile(r'^You vomit')),
    ('rotten', re.compile(r'^Rotten food!|^Blecch!\s+Rotten food')),
    ('tin_open', re.compile(r'^You succeed in opening the tin|^You cut open the tin')),
    ('tin_stop', re.compile(r'^You stop opening the tin')),
    ('eat_prompt', re.compile(r'^What do you want to eat\?')),
    ('eat_floor_prompt', re.compile(r'^There (?:is|are) .+ here; eat (?:it|one|them)\? ')),
    ('spell_menu', re.compile(r'^Choose which spell to cast|^Cast which spell\?')),
    ('spell_fail', re.compile(r'^You fail to cast the spell correctly')),
    ('spell_noenergy', re.compile(r"^You don't have enough energy to cast")),
    ('pray', re.compile(r'^You begin praying to')),
    ('swap_pet', re.compile(r'^You swap places with ')),
    ('wish', re.compile(r'^For what do you wish\?|^You may wish for an object')),
]
SOLDIER = re.compile(r'^(?:soldier|sergeant|lieutenant|captain)\b')


def read_game(pieces, base):
    """deduped sentences of one game in order: dict(t,d,xl,x,p,hg,hallu,first)"""
    out = []
    seen_prior = set()
    last_seen = {}
    for pi, m in enumerate(pieces):
        cls = m['layout_class']
        this = set()
        for l in open(base + m['path']):
            try:
                e = json.loads(l)
            except Exception:
                continue
            if e.get('k') != 'm' or e.get('t') is None:
                continue
            key = (e['t'], e['x'])
            if key in seen_prior or key in this:
                continue
            this.add(key)
            hallu = 'Hallu' in (e.get('cd') or [])
            parts = [s.strip() for s in re.split(r'  +', e['x'].replace('\u2502', ' ')) if s.strip()]
            for j, s in enumerate(parts):
                if cls == 'curses':
                    lt = last_seen.get(s)
                    if lt is not None and 0 <= e['t'] - lt <= 30:
                        continue
                    last_seen[s] = e['t']
                d = e.get('d')
                out.append(dict(t=e['t'], d=(d[0] if isinstance(d, list) else d), xl=e.get('xl'), x=s, p=pi, hg=e.get('hg') or '', hallu=hallu, first=(j == 0)))
        seen_prior |= this
    return out


def cov_intervals(ps):
    iv = sorted((m.get('first_T') or 0, m.get('last_T') or 0) for m in ps)
    merged = []
    for a, b in iv:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return merged


def bins_of_intervals(merged):
    ob = collections.Counter()
    for a, b in merged:
        t = a
        while t < b:
            e = min(b, (t // BIN + 1) * BIN)
            ob[t // BIN] += e - t
            t = e
    return {str(k): v for k, v in ob.items()}


def scan_game(S):
    """-> (events {bin: {key: count}}, states {bin: {hunger state: turns}}, rings seen worn)"""
    B = collections.defaultdict(collections.Counter)

    def add(t, key, n=1):
        B[t // BIN][key] += n

    ST = collections.defaultdict(collections.Counter)
    last = None
    for s in S:
        if not s['first']:
            continue
        if last is not None and last['p'] == s['p'] and 0 <= s['t'] - last['t'] <= PAIR_GAP:
            ST[last['t'] // BIN][last['hg'] or 'Normal'] += s['t'] - last['t']
        last = s
    kills = collections.defaultdict(list)    # name -> [t, matched]
    tasted = []                              # (t, name)
    last_soldier = -999
    wish_t = -999
    rings = set()
    for s in S:
        x = s['x']
        t = s['t']
        nm = lambda v: '?' if s['hallu'] else v
        for k, rx in SIMPLE:
            if rx.search(x):
                add(t, 'msg|' + k)
                if k == 'pray':
                    add(t, 'pray_hg|' + (s['hg'] or 'Normal'))
                if k == 'wish':
                    wish_t = t
        for rm in RINGS.finditer(x):
            rings.add(rm.group(1))
        m = KILL.match(x)
        if m:
            name = nm(m.group(1).strip())
            if not name.startswith('poor '):
                add(t, 'kill|' + name)
                kills[name].append([t, False])
                if SOLDIER.match(name):
                    last_soldier = t
            continue
        m = PETKILL.match(x)
        if m and not x.startswith('You'):
            add(t, 'petkill|' + nm(m.group(1)))
            continue
        m = TASTES.match(x) or TAINT.match(x)
        if m:
            name = nm(re.sub(r'^(?:partly eaten )', '', m.group(1)))
            add(t, 'corpse_start|' + name)
            tasted.append((t, name))
            ks = [k for k in kills.get(name, []) if not k[1] and 0 <= t - k[0] <= ONSPOT]
            if ks:
                ks[-1][1] = True
                add(t, 'corpse_onspot|' + name)
                add(ks[-1][0], 'kill_eaten|' + name)
            continue
        m = FINISH.match(x)
        if m:
            k = item_kind(m.group(1))
            if k is None:
                add(t, 'finish|other')
            elif k.startswith('corpse:'):
                name = nm(k[7:])
                add(t, 'corpse_finish|' + name)
                if not any(tn == name and 0 <= t - tt <= 80 for tt, tn in tasted):
                    add(t, 'corpse_start|' + name)
                    ks = [k2 for k2 in kills.get(name, []) if not k2[1] and 0 <= t - k2[0] <= ONSPOT + 10]
                    if ks:
                        ks[-1][1] = True
                        add(t, 'corpse_onspot|' + name)
                        add(ks[-1][0], 'kill_eaten|' + name)
            else:
                add(t, 'finish|' + k)
            continue
        m = STOP.match(x)
        if m:
            add(t, 'stop|' + (item_kind(m.group(1)) or 'other'))
            continue
        m = THISIS.match(x) or YUMMY.match(x)
        if m:
            k = item_kind(m.group(1))
            if k and not k.startswith('corpse:'):
                add(t, 'thisis|' + k)
            continue
        if x == 'Core dumped.':
            add(t, 'thisis|apple')
            continue
        m = PETEAT.match(x)
        if m and not x.startswith('You'):
            it = m.group(3)
            if FOODISH.search(it.lower()):
                k = item_kind(it)
                if k is None:
                    add(t, 'peteat|other')
                elif k.startswith('corpse:'):
                    add(t, 'peteat_corpse|' + nm(k[7:]))
                else:
                    add(t, 'peteat_food|' + k)
            continue
        m = BOUGHT.match(x)
        if m:
            k = item_kind(m.group(1))
            if k and not k.startswith('corpse:'):
                add(t, 'bought|' + k, qty(m.group(1)))
            continue
        m = PICK.match(x)
        if m:
            it = m.group(1)
            if FOODISH.search(it.lower()):
                k = item_kind(it)
                if k:
                    n = qty(it)
                    paid = ('unpaid' in it) or ('{buy' in it)
                    if k.startswith('corpse:'):
                        add(t, 'pick_corpse|' + k[7:], n)
                    else:
                        add(t, ('pick_shop|' if paid else 'pick|') + k, n)
                        if not paid:
                            if t - last_soldier <= 12 and k in ('K-ration', 'C-ration'):
                                add(t, 'pick_soldier|' + k, n)
                            if t - wish_t <= 3:
                                add(t, 'pick_wish|' + k, n)
            continue
        m = DROP.match(x)
        if m and FOODISH.search(m.group(1).lower()):
            k = item_kind(m.group(1))
            if k and not k.startswith('corpse:'):
                add(t, 'drop|' + k, qty(m.group(1)))
            continue
        m = STOLE.match(x)
        if m and FOODISH.search(m.group(2).lower()):
            k = item_kind(m.group(2))
            if k:
                add(t, 'stolen|' + k.replace('corpse:', 'corpse '), 1)
    return ({str(b): dict(c) for b, c in B.items()}, {str(b): dict(c) for b, c in ST.items()}, sorted(rings))


def dump_info(name, start):
    f = DUMP + '%s.%s.txt' % (name, start)
    if not os.path.exists(f):
        return None
    txt = open(f, errors='replace').read()
    inv = re.search(r'\nInventory:\n(.*?)\n\n(?=[A-Z])', txt, re.S)
    body = inv.group(1) if inv else ''
    conts = re.findall(r'\nContents of [^\n]*:\n(.*?)\n\n', txt, re.S)
    food = collections.Counter()
    for blob in [body] + conts:
        for l in blob.split('\n'):
            l = re.sub(r'^\s*[a-zA-Z] - ', '', l.strip())
            if not l or not FOODISH.search(l.lower()):
                continue
            k = item_kind(l)
            if k:
                food[k] += qty(l)
    worn = sorted(set(RINGS.findall(body)))
    vq = re.search(r'(\d+) creatures vanquished', txt)
    stat = re.search(r'T:(\d+)\s+(\w*)\s*$', txt, re.M)
    return dict(has_inv=bool(inv), food=dict(food), worn=worn, slower_digestion='You had slower digestion' in txt,
                vanquished=int(vq.group(1)) if vq else None, end_hunger=(stat.group(2) if stat else None),
                vegetarian=bool(re.search(r'You were a (?:strict )?(?:vegetarian|vegan)|vegetarian|vegan', txt)))


def do(job):
    kind, name, start, base, ps, r = job
    ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
    S = read_game(ps, base)
    ev, st, rings = scan_game(S)
    merged = cov_intervals(ps)
    return dict(kind=kind, group=ps[0]['group'], name=name, start=start, role=r.get('role'), race=r.get('race'), align0=r.get('align0') or r.get('align'),
                turns=int(r['turns']), capped=bool(r.get('capped')), death=r.get('death'), maxlvl=r.get('maxlvl'),
                observed=sum(b - a for a, b in merged), first_T=merged[0][0] if merged else None, n_pieces=len(ps),
                obs_bins=bins_of_intervals(merged), ev=ev, states=st, rings=rings)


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
        games.setdefault(('strong', name, start), (RAW, r, []))[2].append(m)
    nstrong = len(games)
    for m in json.load(open(ORD + 'MANIFEST.json')):
        name, start = m['game']
        r = X.get((name, start))
        if r is None: drop['ord no xlog row'] += 1; continue
        if int(r['turns']) < 1000: drop['ord under 1000 turns'] += 1; continue
        if name in skip: r = dict(r, capped='1')
        games.setdefault(('ordinary', name, start), (ORD + 'raw/', r, []))[2].append(m)
    jobs = [(k[0], k[1], k[2], v[0], v[2], v[1]) for k, v in games.items()]
    print(len(jobs), 'games', nstrong, 'strong', dict(drop), flush=True)
    with multiprocessing.Pool(12) as p:
        res = p.map(do, jobs, chunksize=4)
    for g in res:
        if g['kind'] == 'strong':
            g['dump'] = dump_info(g['name'], g['start'])
    json.dump(dict(games=res, excluded=dict(drop), capped_accounts=len(skip)), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res), 'games', len({g['name'] for g in res}), 'accounts')


# ====================================================================== nutrition table from the C source
def nutrition(src, outf):
    inc = os.path.join(src, 'include')
    txt = open(os.path.join(inc, 'objects.h')).read()
    foods = {}
    for m in re.finditer(r'^FOOD\("([^"]+)",\s*(\d+),\s*(\d+),\s*(\d+),\s*\d+,\s*\w+,\s*(\d+),', txt, re.M):
        foods[m.group(1)] = dict(prob=int(m.group(2)), delay=int(m.group(3)), wt=int(m.group(4)), nutrition=int(m.group(5)))
    mt = open(os.path.join(inc, 'monsters.h')).read()
    mons = {}
    for ent in re.split(r'MON\(NAMS?\(', mt)[1:]:
        names = re.findall(r'"([^"]+)"', ent.split(')')[0])[:2]     # NAM("x") or NAMS("male", "female", "neuter"): the first two are the names the game prints
        gen = re.search(r'LVL\([^)]*\),\s*(.+?),\s*A\(', ent[:600], re.S)
        sz = re.search(r'SIZ\((\w+),\s*(\d+),\s*(\w+),\s*(\w+)\)', ent)
        if not names or not sz or not gen:
            continue
        flags = set(re.findall(r'\bM[123]_\w+', ent))
        keep = ('M1_POIS', 'M1_ACID', 'M2_UNDEAD', 'M2_WERE', 'M2_HUMAN', 'M2_DOMESTIC', 'M2_ELF', 'M2_DWARF', 'M2_GNOME', 'M2_ORC')
        sym = re.search(r'S_\w+', ent).group(0)
        genf = gen.group(1)
        last = genf.strip('() ').split('|')[-1].strip()
        row = dict(cwt=int(sz.group(1)) if sz.group(1).isdigit() else 0, cnutrit=int(sz.group(2)), size=sz.group(4), freq=int(last) if last.isdigit() else 0,
                   nocorpse='G_NOCORPSE' in genf, flags=sorted(f for f in flags if f in keep), sym=sym)
        for n in names:
            mons[n] = row
    json.dump(dict(foods=foods, monsters=mons), open(outf, 'w'), indent=1, sort_keys=True)
    print(len(foods), 'foods', len(mons), 'monsters')


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        scan(sys.argv[2])
    elif sys.argv[1] == 'nutrition':
        nutrition(sys.argv[2], sys.argv[3])
