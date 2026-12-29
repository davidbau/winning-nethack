#!/usr/bin/env python3
"""How strong and ordinary players get rid of curses on armor: remove curse scrolls, holy water, prayer, altar, strip.

Two steps.
  1. on minisforum (reads /share/u/davidbau/nao/events/v2/{rawNs,rawOrd,rawOrdC}, ~/nao/xlog500.txt, /share/u/davidbau/nao/dumplogs; ~2-4 min):
       python3 uncurse_scan.py scan rawn-MANIFEST.json OUT.json        (MANIFEST = data/v2/rawn-MANIFEST.json copied beside the script)
  2. anywhere:
       python3 tools/uncurse_scan.py analyze OUT.json data/uncurse-summary.json data/uncurse-summary.md

Cohorts, as tools/ybccheck_items_scan.py: strong = rawNs pieces of ascended and near-ascended games (status-parsed, not legacy),
ordinary = rawOrd (tty) and rawOrdC (curses) pieces (games of 5,000+ turns, not near-ascended).  Games of 1,000+ turns, accounts over
the caps left out (more than 100 games of 1,000+ turns or 500 of 100+).  One game = (account, start time).  Sentences split on runs
of two spaces; a message already seen in an earlier piece of the game (same turn, same text) is dropped; curses pieces drop a
sentence repeated within 30 turns.  Recordings are partial: every count is a lower bound.

Message strings, checked in nethack-c/upstream/src:
  read.c seffect_remove_curse   "You feel like someone is helping you." (confused: "like you need some help."; hallucinating: "in touch
        with the Universal Oneness." / "the power of the Force against you!"); a cursed scroll: "The scroll disintegrates." and nothing
        else.  Uncursed or confused scroll: only items with owornmask (worn armor, rings, amulet, wielded weapon, quiver of missiles,
        leash in use) and loadstones; blessed: every item in the pack.  Confused: blessorcurse(obj, 2) on those same items (1 in 2
        chance of changing an uncursed one to blessed or cursed, 50/50).  No per-item message.  doread: "As you read the scroll, it
        disappears." first.
  potion.c H2Opotion_dip        "Your X glows amber." (blessed water uncurses), "Your X glows with a light blue aura." (blesses);
        cursed water: "glows with a black aura" (curses), "glows brown" (unblesses).
  pray.c fix_worst_trouble      TROUBLE_CURSED_ITEMS: worst_cursed_item() then fix_curse_trouble(): "Your X softly glows amber." (left/right
        ring: "Your left ring softly glows amber.").  Minor trouble: fixed when the prayer is safe and Luck > 0 or alignment is
        good enough (pat_on_head cases 1-3); worst_cursed_item order: welded weapon, gloves, shield, cloak, suit, helmet, boots,
        shirt, amulet, rings, eyewear, other.  Only ONE item per fix, so a prayer can need several fixes.
  do_wear.c cursed()            "You can't.  It is cursed." / "They are cursed." (boots, gloves, lenses, stacks) on take-off of any worn
        armor, ring, amulet; sets bknown.
  dogmove.c                     "<pet> steps reluctantly onto/over <object>." = pet test of a cursed object on the floor.
  do.c doaltarobj               "There is a black flash as <obj> hits the altar." = cursed object dropped (amber = blessed).
"""
import os, re, sys, json, glob, collections, multiprocessing, statistics

V2 = '/share/u/davidbau/nao/events/v2/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')
DUMP = '/share/u/davidbau/nao/dumplogs/'
SPLIT = re.compile(r'  +')

SLOTS = [
    ('shirt', r'T-shirt|Hawaiian shirt|\bshirt\b'),
    ('shield', r'shield|roundshield|buckler'),
    ('boots', r'boots|shoes|\bkicking\b'),
    ('gloves', r'gloves|gauntlets'),
    ('cloak', r'cloak|\brobe\b|mummy wrapping|alchemy smock|\bapron\b|\bcope\b|piece of cloth|tattered cape|opera cloak|ornamental'),
    ('helm', r'helm\b|helmet|hard hat|fedora|cornuthaum|dunce cap|conical hat|\bcap\b|dented pot|\bhat\b'),
    ('body', r'dragon scale|dragon mail|dragon scales|armor|\bmail\b|mithril|jacket|plate mail|\bcoat\b'),
    ('amulet', r'amulet'),
    ('ring', r'\bring\b'),
    ('eyes', r'blindfold|towel|lenses'),
]
SLOTRE = [(s, re.compile(p)) for s, p in SLOTS]
ARMOR_SLOTS = {'shirt', 'shield', 'boots', 'gloves', 'cloak', 'helm', 'body'}


def slot_of(name):
    # a scroll, potion, wand or other item whose name contains an armor word is not armor
    if re.search(r'\b(scrolls?|potions?|wands?|spellbooks?|tins?|corpses?|egg|statue|figurine|ring mail)\b', name) and not re.search(r'ring mail', name):
        return None
    for s, p in SLOTRE:
        if p.search(name):
            return s
    return None


PAT = [
    ('rc_ok', re.compile(r'^You feel like someone is helping you\.|^You feel in touch with the Universal Oneness')),
    ('rc_conf', re.compile(r'^You feel like you need some help\.|^You feel the power of the Force against you')),
    ('rc_disint', re.compile(r'^The scroll disintegrates\.')),
    ('read_scroll', re.compile(r'^As you read the scroll, it disappears\.')),
    ('cant', re.compile(r"^You can't\.?$|^Despite your slippery .*, you can't\.")),
    ('is_cursed', re.compile(r'^(?:It is|They are) cursed\.$')),
    ('wear', re.compile(r'^You are now wearing (.+?)\.?$')),
    ('off', re.compile(r'^You (?:were wearing|finish taking off your) (.+?)\.?$')),
    ('dressing', re.compile(r'^You finish your dressing maneuver')),
    ('pray', re.compile(r'^You begin praying to')),
    ('enchant', re.compile(r'^Your (.+?) (?:glows?|vibrates?) (?:silver|black) for a (?:moment|while)')),
    ('glow_amber', re.compile(r'^Your (.+?) (softly )?glows? amber')),
    ('aura_blue', re.compile(r'^Your (.+?) glows? with a light blue aura')),
    ('aura_black', re.compile(r'^Your (.+?) glows? with a black aura|^Your (.+?) glows? brown')),
    ('flash', re.compile(r'^There is an? (black|amber) flash as (?:an?|\d+) (.+?) hits? the altar')),
    ('cursed_worn', re.compile(r'^[a-zA-Z] - (?:an?|the|\d+) (?:\w+ )*?(?<!un)cursed (.+?) \(being worn\)')),
    ('cursed_inv', re.compile(r'^[a-zA-Z] - (?:an?|the|\d+) (?<!un)cursed (.+?)\.?$')),
    ('reluct', re.compile(r'steps? reluctantly (?:onto|over)')),
    ('cancel_self', re.compile(r'^You are covered in sparkling lights')),
    ('pray_pleased', re.compile(r'^You feel (?:a hopeful feeling|that .+ is (?:well-pleased|satisfied|pleased))|^You have a (?:hopeful feeling|feeling of reconciliation)|^You feel a feeling of hopefulness')),
]


def read_game(pieces):
    out = []
    seen_prior = set()
    last_seen = {}
    for pi, m in enumerate(pieces):
        cls = m['layout_class']
        this = set()
        for l in open(m['full']):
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
            for s in SPLIT.split(e['x'].replace('\u2502', '  ')):
                s = s.strip()
                if not s:
                    continue
                if cls == 'curses':
                    lt = last_seen.get(s)
                    if lt is not None and 0 <= e['t'] - lt <= 30:
                        continue
                    last_seen[s] = e['t']
                out.append(dict(t=e['t'], d=e.get('d'), ac=e.get('ac'), cd=e.get('cd') or [], x=s))
        seen_prior |= this
    out.sort(key=lambda s: s['t'])
    return out


def scan(S):
    ev = []
    acs = [(s['t'], s['ac']) for s in S if s['ac'] is not None]
    for i, s in enumerate(S):
        x = s['x']
        for k, rx in PAT:
            m = rx.search(x)
            if not m:
                continue
            e = dict(k=k, t=s['t'], d=s['d'], ac=s['ac'], conf='Conf' in s['cd'], hallu='Hallu' in s['cd'], blind='Blind' in s['cd'], x=x[:130])
            if k in ('glow_amber', 'aura_blue', 'aura_black'):
                nm = m.group(1) or (m.group(2) if m.lastindex and m.lastindex >= 2 else '')
                e['item'] = nm
                e['slot'] = slot_of(nm) if nm else None
                if k == 'glow_amber':
                    e['soft'] = bool(m.group(2))
                if re.search(r'scrolls? (?:of|called|labeled)|scrolls?$', nm):
                    e['scroll'] = nm
            elif k == 'flash':
                e['color'] = m.group(1); e['item'] = m.group(2); e['slot'] = slot_of(m.group(2))
            elif k in ('cursed_worn', 'cursed_inv'):
                e['item'] = m.group(1); e['slot'] = slot_of(m.group(1))
                if k == 'cursed_inv' and e['slot'] is None:
                    continue
            elif k == 'enchant':
                e['item'] = m.group(1); e['slot'] = slot_of(m.group(1)); e['black'] = ' black ' in x
            elif k in ('wear', 'off'):
                e['item'] = m.group(1); e['slot'] = slot_of(m.group(1))
            elif k == 'is_cursed':
                # must follow "You can't." in the same turn
                prev = [S[j]['x'] for j in range(max(0, i - 3), i) if S[j]['t'] == s['t']]
                if not any(PAT[4][1].search(p) for p in prev):
                    continue
                e['plural'] = x.startswith('They')
            ev.append(e)
            break
    # AC windows around each remove curse read
    for e in ev:
        if e['k'] in ('rc_ok', 'rc_conf', 'rc_disint'):
            t = e['t']
            e['ac_before'] = [(a - t, c) for a, c in acs if t - 40 <= a <= t]
            e['ac_after'] = [(a - t, c) for a, c in acs if t < a <= t + 40]
            e['ac_2000'] = [c for a, c in acs if t - 2000 <= a <= t]
    return ev, acs[:1]


def do(args):
    key, kind, pieces = args
    pieces.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
    S = read_game(pieces)
    iv = sorted((m.get('first_T') or 0, m.get('last_T') or 0) for m in pieces)
    cov = 0; cur = None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: cov += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur: cov += cur[1] - cur[0]
    ev, _ = scan(S)
    acv = [s['ac'] for s in S if s['ac'] is not None]
    return dict(name=key[0], start=key[1], kind=kind, observed=cov, first_T=min(a for a, b in iv), events=ev,
                ac_min=min(acv) if acv else None, ac_max=max(acv) if acv else None, ac_first=acv[0] if acv else None)


def dump_state(name, start):
    f = DUMP + '%s.%s.txt' % (name, start)
    if not os.path.exists(f):
        return None
    worn = []; carried_cursed = []
    inv = False
    for l in open(f, errors='replace'):
        l = l.rstrip('\n')
        if l.startswith('Inventory:'):
            inv = True; continue
        if inv and l and not l.startswith(' ') and not l.startswith('\t'):
            inv = inv  # headers inside the inventory are indented by one space; the section ends at the next unindented heading
        m = re.match(r'^\s+([a-zA-Z]) - (.+)$', l)
        if m and inv:
            nm = m.group(2)
            if re.search(r'(?<!un)\bcursed\b', nm):
                sl = slot_of(nm)
                if '(being worn)' in nm:
                    worn.append((sl, nm[:80]))
                elif sl in ARMOR_SLOTS:
                    carried_cursed.append((sl, nm[:80]))
        if inv and re.match(r'^[A-Z][a-z]+.*:$', l) and not l.startswith('Inventory'):
            if l.startswith('Contents') or l.startswith('Final') or l.startswith('Vanquished'):
                inv = False
    return dict(cursed_worn=worn, cursed_carried_armor=carried_cursed)


def main_scan():
    man = json.load(open(sys.argv[2]))
    outf = sys.argv[3]
    rows = []
    for l in open(XLOG, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' in d and 'starttime' in d and 'turns' in d:
            rows.append(d)
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    games = collections.OrderedDict()
    drop = collections.Counter()
    seen = set()
    for m in man:
        name, start = m['game']
        r = X.get((name, start))
        if r is None: drop['no xlog row'] += 1; continue
        if name in skip: drop['capped account'] += 1; continue
        if int(r['turns']) < 1000: drop['under 1000 turns'] += 1; continue
        if m['id'] in seen: continue
        seen.add(m['id'])
        if not m.get('status_ok') or m['layout_class'].startswith('legacy'):
            drop['legacy or failed status piece'] += 1; continue
        m = dict(m); m['full'] = V2 + 'rawNs/' + m['path']
        if not os.path.exists(m['full']):
            drop['missing piece file'] += 1; continue
        games.setdefault(((name, start), m['group']), []).append(m)
    nstrong = len(games)
    for sub, cls in (('rawOrd', 'tty'), ('rawOrdC', 'curses')):
        for f in sorted(glob.glob(V2 + sub + '/*.jsonl')):
            b = os.path.basename(f)
            mm = re.match(r'^(.+?)-(\d{9,10})(?:[-.])', b)
            if not mm: continue
            name, start = mm.group(1), mm.group(2)
            r = X.get((name, start))
            if r is None: drop['ord no xlog row'] += 1; continue
            if name in skip: drop['ord capped account'] += 1; continue
            if int(r['turns']) < 1000: drop['ord under 1000 turns'] += 1; continue
            hdr = json.loads(open(f).readline())
            m = dict(id=b, path=b, full=f, layout_class=cls, first_T=hdr.get('first_T'), last_T=hdr.get('last_T'), group='ordinary', game=[name, start])
            games.setdefault(((name, start), 'ordinary'), []).append(m)
    jobs = [(k[0], k[1], v) for k, v in games.items()]
    print(len(jobs), 'games', nstrong, 'strong', dict(drop), flush=True)
    res = []
    with multiprocessing.Pool(12) as p:
        for i, g in enumerate(p.imap_unordered(do, jobs, chunksize=2)):
            r = X[(g['name'], g['start'])]
            g['role'] = r.get('role'); g['turns'] = int(r['turns']); g['death'] = r.get('death')
            g['dump'] = dump_state(g['name'], g['start']) if g['kind'] != 'ordinary' else None
            res.append(g)
            if i % 100 == 0: print(i, flush=True)
    json.dump(dict(games=res, excluded=dict(drop), capped_accounts=len(skip)), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res))


# ----------------------------------------------------------------------------------------------------------------- analysis

def med(v):
    return statistics.median(v) if v else None


def quart(v):
    if len(v) < 2:
        return (v[0], v[0]) if v else (None, None)
    q = statistics.quantiles(v, n=4, method='inclusive')
    return q[0], q[2]


def wilson(k, n, z=1.645):
    if n == 0:
        return (None, None)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** .5) / d
    return (max(0, c - h), min(1, c + h))


def pct(k, n):
    return 0.0 if n == 0 else 100.0 * k / n


def fmt_share(k, n):
    lo, hi = wilson(k, n)
    if lo is None:
        return 'n/a'
    return '%d of %d (%.0f%%, 90%% interval %.0f to %.0f)' % (k, n, pct(k, n), 100 * lo, 100 * hi)


def distr(vals):
    if not vals:
        return 'none'
    q1, q3 = quart(vals)
    return 'median %s, quartiles %s to %s, max %s (n=%d)' % (med(vals), q1, q3, max(vals), len(vals))


def overlap(k1, n1, k2, n2):
    a = wilson(k1, n1); b = wilson(k2, n2)
    if a[0] is None or b[0] is None:
        return None
    return not (a[1] < b[0] or b[1] < a[0])


def account_boot(games, fn, reps=1500, seed=3):
    """share of games with fn(g) true, resampling accounts: 90% interval"""
    import random
    rng = random.Random(seed)
    by = collections.defaultdict(list)
    for g in games:
        by[g['name']].append(1 if fn(g) else 0)
    names = list(by)
    out = []
    for _ in range(reps):
        k = n = 0
        for nm in (rng.choice(names) for _ in names):
            k += sum(by[nm]); n += len(by[nm])
        out.append(k / n)
    out.sort()
    return out[int(.05 * reps)], out[int(.95 * reps)]


def ev(g, *kinds):
    return [e for e in g['events'] if e['k'] in kinds]


def rc_reads(g):
    """remove curse reads: unconfused ok, confused, disintegrated (cursed).  A read is a scroll when 'As you read the scroll' is within 1 turn before."""
    reads = []
    E = g['events']
    for i, e in enumerate(E):
        if e['k'] not in ('rc_ok', 'rc_conf', 'rc_disint'):
            continue
        scroll = any(f['k'] == 'read_scroll' and 0 <= e['t'] - f['t'] <= 1 for f in E[max(0, i - 6):i])
        r = dict(e); r['i'] = i; r['scroll_msg'] = scroll
        reads.append(r)
    # a cursed read prints "You feel like ..." then "disintegrates": count the pair once (keep the disintegrate row, mark cursed)
    out = []
    for r in reads:
        if r['k'] == 'rc_disint':
            if out and out[-1]['k'] in ('rc_ok', 'rc_conf') and r['t'] - out[-1]['t'] <= 1:
                out[-1]['cursed'] = True
            continue
        r['cursed'] = False
        out.append(r)
    # a lone disintegrates (feel message dropped) is still a read
    return out


def armor_item(e):
    return e.get('slot') in ARMOR_SLOTS


def analyze_game(g):
    E = g['events']
    reads = rc_reads(g)
    a = dict(name=g['name'], kind=g['kind'], role=g.get('role'), turns=g['turns'], observed=g['observed'])
    a['reads'] = len(reads)
    a['reads_unconf'] = sum(1 for r in reads if r['k'] == 'rc_ok')
    a['reads_conf'] = sum(1 for r in reads if r['k'] == 'rc_conf')
    a['reads_cursed'] = sum(1 for r in reads if r['cursed'])
    a['reads_scrollmsg'] = sum(1 for r in reads if r['scroll_msg'])
    # blessed-first: aura_blue on a scroll named remove curse before the read (any time earlier in the game), or any scroll within 1500 turns
    blessed_named = blessed_any = 0
    worn_ac = stripped = stripall = after_stuck = unknown_ac = 0
    ac10 = 0
    for r in reads:
        before = [e for e in E[:r['i']] if e['k'] == 'aura_blue' and e.get('scroll')]
        named = [e for e in before if re.search(r'remove curse', e['scroll'])]
        anyb = [e for e in before if r['t'] - e['t'] <= 1500]
        r['blessed_named'] = bool(named); r['blessed_any'] = bool(anyb)
        blessed_named += r['blessed_named']; blessed_any += r['blessed_any']
        # worn armor proxy: AC at the read below 10 (naked = 10 for most roles; roles that start with armor are below)
        acs = [c for t, c in r['ac_before'] if c is not None]
        acr = acs[-1] if acs else (r['ac'] if r.get('ac') is not None else None)
        r['ac_read'] = acr
        if acr is None:
            unknown_ac += 1
        else:
            if acr < 10:
                worn_ac += 1
            else:
                ac10 += 1
        # take-off messages in the 20 turns before
        offs = [e for e in E[:r['i']] if e['k'] in ('off',) and 0 <= r['t'] - e['t'] <= 20 and e.get('slot') in ARMOR_SLOTS]
        r['off20'] = len(offs)
        # AC rise of 2+ inside the 40 turns before the read, followed by a fall after
        bef = [c for t, c in r['ac_before']]; aft = [c for t, c in r['ac_after']]
        rise = (len(bef) >= 2 and max(bef) - bef[0] >= 2 and bef[-1] >= max(bef) - 0)
        fall = (bool(aft) and bool(bef) and min(aft) <= bef[-1] - 2)
        r['ac_strip'] = bool(rise)
        r['ac_redress'] = bool(rise and fall)
        if offs or rise:
            stripped += 1
        if len(offs) >= 3 or (len(offs) >= 2 and acr is not None and acr >= 10):
            stripall += 1
        # known curse stuck before the read, within 1500 turns, and no other cure between
        stuck = [e for e in E[:r['i']] if e['k'] == 'is_cursed' and 0 <= r['t'] - e['t'] <= 1500]
        r['after_stuck'] = bool(stuck)
        after_stuck += bool(stuck)
    a.update(blessed_named=blessed_named, blessed_any=blessed_any, worn_ac=worn_ac, ac10=ac10, unknown_ac=unknown_ac,
             stripped=stripped, stripall=stripall, after_stuck=after_stuck)
    a['reads_detail'] = [dict(t=r['t'], k=r['k'], cursed=r['cursed'], ac=r.get('ac_read'), off20=r['off20'], ac_strip=r['ac_strip'],
                              ac_redress=r['ac_redress'], bn=r['blessed_named'], ba=r['blessed_any'], stuck=r['after_stuck'], conf=r['conf'],
                              scroll=r['scroll_msg'], x=r['x']) for r in reads]
    # holy water dips (glow messages that are not prayer fixes)
    prays = [e for e in E if e['k'] == 'pray']

    def after_prayer(e):
        return any(0 <= e['t'] - p['t'] <= 30 for p in prays)

    dips = []
    pfix = []
    for e in E:
        if e['k'] not in ('glow_amber', 'aura_blue'):
            continue
        sl = e.get('slot')
        is_arm = sl in ARMOR_SLOTS
        if e['k'] == 'glow_amber' and (e.get('soft') or after_prayer(e)) and after_prayer(e):
            pfix.append(e)
        else:
            dips.append(e)
    a['dip_armor_amber'] = sum(1 for e in dips if e['k'] == 'glow_amber' and armor_item(e))
    a['dip_armor_blue'] = sum(1 for e in dips if e['k'] == 'aura_blue' and armor_item(e))
    a['dip_other_amber'] = sum(1 for e in dips if e['k'] == 'glow_amber' and not armor_item(e))
    a['dip_other_blue'] = sum(1 for e in dips if e['k'] == 'aura_blue' and not armor_item(e))
    a['dip_amber_slots'] = collections.Counter(e.get('slot') or 'other' for e in dips if e['k'] == 'glow_amber')
    a['dip_blue_scroll_rc'] = sum(1 for e in dips if e['k'] == 'aura_blue' and e.get('scroll') and 'remove curse' in e['scroll'])
    a['dip_blue_scroll'] = sum(1 for e in dips if e['k'] == 'aura_blue' and e.get('scroll'))
    a['pray_fix_armor'] = sum(1 for e in pfix if armor_item(e))
    a['pray_fix_other'] = sum(1 for e in pfix if not armor_item(e))
    a['pray_fix_slots'] = collections.Counter(e.get('slot') or 'other' for e in pfix)
    a['enchant_armor_reads'] = sum(1 for e in ev(g, 'enchant') if armor_item(e) and not e.get('black'))
    a['prayers'] = len(prays)
    a['prayers_with_fix'] = sum(1 for p in prays if any(0 <= e['t'] - p['t'] <= 30 for e in pfix))
    a['stuck'] = len(ev(g, 'is_cursed'))
    a['stuck_plural'] = sum(1 for e in ev(g, 'is_cursed') if e.get('plural'))
    a['flash_black_armor'] = sum(1 for e in ev(g, 'flash') if e['color'] == 'black' and armor_item(e))
    a['flash_black_other'] = sum(1 for e in ev(g, 'flash') if e['color'] == 'black' and not armor_item(e) and e.get('slot') not in ('ring', 'amulet', 'eyes') and False)
    a['flash_black_any'] = sum(1 for e in ev(g, 'flash') if e['color'] == 'black')
    a['reluct'] = len(ev(g, 'reluct'))
    a['cancel_self'] = len(ev(g, 'cancel_self'))
    a['cursed_worn_msg'] = sum(1 for e in ev(g, 'cursed_worn') if armor_item(e))
    a['cursed_worn_msg_any'] = len(ev(g, 'cursed_worn'))
    a['cursed_inv_armor'] = sum(1 for e in ev(g, 'cursed_inv') if armor_item(e))
    a['wear_armor_msgs'] = sum(1 for e in ev(g, 'wear') if armor_item(e))
    a['off_armor_msgs'] = sum(1 for e in ev(g, 'off') if armor_item(e))
    # discovery of a cursed worn item, and its cure (first successful uncurse method after discovery)
    disc = []
    for e in E:
        if e['k'] == 'is_cursed':
            disc.append((e['t'], 'stuck', e.get('plural')))
        elif e['k'] == 'cursed_worn' and armor_item(e):
            disc.append((e['t'], 'cursed (being worn) line', None))
        elif e['k'] == 'glow_amber' and armor_item(e):
            disc.append((e['t'], 'amber glow on armor', None))
    a['discovered'] = bool(disc)
    a['discovered_armor_evidence'] = bool([d for d in disc if d[1] != 'stuck'] or [d for d in disc if d[1] == 'stuck' and d[2]])
    # cure: first uncurse method after first discovery: rc read (unconfused, not cursed), prayer fix, holy dip
    cure = None
    if disc:
        t0 = min(d[0] for d in disc)
        cands = []
        for r in reads:
            if r['k'] == 'rc_ok' and not r['cursed'] and r['t'] >= t0:
                cands.append((r['t'], 'remove curse scroll read' + (' (blessed first)' if r['blessed_named'] else '')))
        for e in dips:
            if e['k'] == 'glow_amber' and e['t'] >= t0:
                cands.append((e['t'], 'holy water dip on ' + ('armor' if armor_item(e) else 'non-armor')))
        for e in E:
            if e['k'] == 'enchant' and not e.get('black') and armor_item(e) and e['t'] >= t0:
                cands.append((e['t'], 'enchant armor read (side effect: uncurses)'))
        for e in pfix:
            if e['t'] >= t0:
                cands.append((e['t'], 'prayer fix on ' + ('armor' if armor_item(e) else 'non-armor')))
        cands.sort()
        # the amber glow is itself the cure when it is the discovery; count a cure only at a time at or after discovery
        cure = cands[0] if cands else None
        a['discovery_first'] = min(disc)[1]
        a['cure'] = cure[1] if cure else None
        a['cure_delay'] = (cure[0] - t0) if cure else None
        # cure seen within 3000 turns of discovery
        a['cure_in_3000'] = bool(cure and cure[0] - t0 <= 3000)
    # dump
    if g.get('dump') is not None:
        a['dump_cursed_worn'] = len(g['dump']['cursed_worn'])
        a['dump_cursed_worn_armor'] = sum(1 for s, n in g['dump']['cursed_worn'] if s in ARMOR_SLOTS)
        a['dump_cursed_worn_armor_nohoopa'] = sum(1 for s, n in g['dump']['cursed_worn'] if s in ARMOR_SLOTS and 'opposite alignment' not in n)
        a['dump_slots'] = [s for s, n in g['dump']['cursed_worn'] if s in ARMOR_SLOTS and 'opposite alignment' not in n]
        a['dump_cursed_carried_armor'] = len(g['dump']['cursed_carried_armor'])
        a['dump'] = True
    else:
        a['dump'] = False
    a['has_info'] = True
    return a


def cohort_stats(A, label):
    n = len(A)
    accts = len({a['name'] for a in A})
    out = dict(label=label, games=n, accounts=accts)

    def share(fn):
        k = sum(1 for a in A if fn(a))
        return dict(k=k, n=n, accounts=len({a['name'] for a in A if fn(a)}))

    def counts(field):
        v = [a[field] for a in A if a[field] > 0]
        return dict(games=len(v), median=med(v), q=quart(v), max=max(v) if v else None, total=sum(v))

    for f in ('reads', 'reads_unconf', 'reads_conf', 'reads_cursed', 'reads_scrollmsg', 'blessed_named', 'blessed_any', 'worn_ac', 'ac10',
              'stripped', 'stripall', 'after_stuck', 'dip_armor_amber', 'dip_armor_blue', 'dip_other_amber', 'dip_other_blue',
              'dip_blue_scroll_rc', 'dip_blue_scroll', 'pray_fix_armor', 'pray_fix_other', 'stuck', 'stuck_plural', 'flash_black_armor',
              'flash_black_any', 'reluct', 'cancel_self', 'cursed_worn_msg', 'cursed_inv_armor', 'prayers', 'prayers_with_fix',
              'wear_armor_msgs', 'enchant_armor_reads'):
        out[f] = dict(any=share(lambda a, f=f: a[f] > 0), **counts(f))
    out['discovered'] = share(lambda a: a['discovered'])
    out['discovered_armor'] = share(lambda a: a['discovered_armor_evidence'])
    cures = collections.Counter(a.get('cure') or 'no cure seen' for a in A if a['discovered'])
    out['cures'] = dict(cures)
    cur3 = collections.Counter((a.get('cure') if a.get('cure_in_3000') else 'no cure seen within 3000 turns') for a in A if a['discovered'])
    out['cures3000'] = dict(cur3)
    out['strip_games'] = [a['name'] + '-' + str(a['turns']) for a in A if a['stripall'] > 0][:10]
    return out


def gather_examples(games, kinds, pred, limit=6, key=lambda e: e['x']):
    out = []
    for g in games:
        for e in g['events']:
            if e['k'] in kinds and pred(e):
                out.append('%s-%s turn %s: %s' % (g['name'], g['start'], e['t'], key(e)))
                break
        if len(out) >= limit:
            break
    return out


def main_analyze():
    d = json.load(open(sys.argv[2]))
    G = d['games']
    for g in G:
        g['a'] = analyze_game(g)
    groups = collections.OrderedDict([
        ('ascended', [g for g in G if g['kind'] == 'ascended']),
        ('near-ascended', [g for g in G if g['kind'] == 'near']),
        ('strong', [g for g in G if g['kind'] in ('ascended', 'near')]),
        ('ordinary', [g for g in G if g['kind'] == 'ordinary']),
    ])
    S = collections.OrderedDict()
    for k, gs in groups.items():
        S[k] = cohort_stats([g['a'] for g in gs], k)
    # restricted to games with a remove curse read or dips etc
    # dump section (strong only)
    dump = {}
    for k in ('ascended', 'near-ascended', 'strong'):
        gs = [g['a'] for g in groups[k] if g['a']['dump']]
        dump[k] = dict(games=len(gs), cursed_worn_any=sum(1 for a in gs if a['dump_cursed_worn'] > 0),
                       cursed_worn_armor=sum(1 for a in gs if a['dump_cursed_worn_armor'] > 0),
                       cursed_worn_armor_nohoopa=sum(1 for a in gs if a['dump_cursed_worn_armor_nohoopa'] > 0),
                       slots=dict(collections.Counter(sl for a in gs for sl in a['dump_slots'])),
                       cursed_carried_armor=sum(1 for a in gs if a['dump_cursed_carried_armor'] > 0))
    # read detail aggregates over reads, by cohort
    R = {}
    for k, gs in groups.items():
        reads = [(g['name'], r) for g in gs for r in g['a']['reads_detail']]
        un = [r for _, r in reads if r['k'] == 'rc_ok' and not r['cursed']]
        R[k] = dict(
            reads=len(reads), unconf=len(un), conf=sum(1 for _, r in reads if r['k'] == 'rc_conf'), cursed=sum(1 for _, r in reads if r['cursed']),
            blessed_named=sum(1 for r in un if r['bn']), blessed_any=sum(1 for r in un if r['ba']),
            worn=sum(1 for r in un if r['ac'] is not None and r['ac'] < 10), ac_known=sum(1 for r in un if r['ac'] is not None),
            ac_naked=sum(1 for r in un if r['ac'] is not None and r['ac'] >= 10),
            off20=sum(1 for r in un if r['off20'] > 0), off3=sum(1 for r in un if r['off20'] >= 3), ac_strip=sum(1 for r in un if r['ac_strip']),
            ac_redress=sum(1 for r in un if r['ac_redress']), after_stuck=sum(1 for r in un if r['stuck']))
    ex = dict(
        rc=gather_examples(groups['strong'], ('rc_ok',), lambda e: True),
        conf=gather_examples(groups['strong'] + groups['ordinary'], ('rc_conf',), lambda e: True, 3),
        disint=gather_examples(groups['strong'] + groups['ordinary'], ('rc_disint',), lambda e: True, 3),
        stuck=gather_examples(groups['strong'], ('is_cursed',), lambda e: True),
        dip_armor=gather_examples(groups['strong'], ('glow_amber',), lambda e: not e.get('soft') and armor_item(e)),
        dip_blue_scroll=gather_examples(groups['strong'], ('aura_blue',), lambda e: bool(e.get('scroll') and 'remove curse' in e['scroll'])),
        pray_fix=gather_examples(groups['strong'], ('glow_amber',), lambda e: e.get('soft') and armor_item(e)),
        black_flash=gather_examples(groups['strong'], ('flash',), lambda e: e['color'] == 'black' and armor_item(e)),
        cursed_worn=gather_examples(groups['strong'], ('cursed_worn',), lambda e: armor_item(e)),
        pet=gather_examples(groups['strong'] + groups['ordinary'], ('reluct',), lambda e: True, 3),
    )
    # sequence example: stripped then read
    seq = []
    for g in groups['strong'] + groups['ordinary']:
        E = g['events']
        for i, e in enumerate(E):
            if e['k'] == 'rc_ok':
                offs = [f for f in E[:i] if f['k'] == 'off' and 0 <= e['t'] - f['t'] <= 20 and f.get('slot') in ARMOR_SLOTS]
                if len(offs) >= 2:
                    seq.append('%s-%s turn %s (%s): %s then %s' % (g['name'], g['start'], e['t'], g['kind'], ' | '.join(f['x'] for f in offs[:3]), e['x']))
                    break
        if len(seq) >= 4:
            break
    ex['strip_then_read'] = seq
    # per-account first-cure listing for the cure table, by cohort
    out = dict(cohorts=S, reads=R, dump=dump, examples=ex, excluded=d['excluded'], capped_accounts=d['capped_accounts'],
               sizes={k: dict(games=len(v), accounts=len({g['name'] for g in v}),
                              observed_median_share=med([g['observed'] / g['turns'] for g in v if g['turns']])) for k, v in groups.items()})
    # bootstrap by account for the headline shares
    boots = {}
    for k in ('strong', 'ordinary', 'ascended'):
        gs = [g['a'] for g in groups[k]]
        boots[k] = {f: account_boot(gs, lambda a, f=f: a[f] > 0) for f in
                    ('reads', 'dip_armor_amber', 'pray_fix_armor', 'stuck', 'reads_conf', 'stripall', 'blessed_named', 'flash_black_armor')}
        boots[k]['discovered'] = account_boot(gs, lambda a: a['discovered'])
    out['boots'] = boots
    json.dump(out, open(sys.argv[3], 'w'), indent=1, default=lambda o: dict(o) if isinstance(o, collections.Counter) else str(o))
    write_md(out, sys.argv[4])


def write_md(o, path):
    C = o['cohorts']; R = o['reads']; B = o['boots']
    L = []
    w = L.append
    S = o['sizes']
    w('# Uncursing armor: scrolls, holy water, prayer, altar, stripping')
    w('')
    w('Source: message tables of strong players (ascended and near-ascended games) and of ordinary games, scanned by `tools/uncurse_scan.py` (same cohort filters, de-duplication and readers as `tools/holywater_scan.py` and `tools/ybccheck_items_scan.py`). Numbers: `data/uncurse-summary.json`.')
    w('')
    w('## Cohort and method')
    w('')
    for k in ('ascended', 'near-ascended', 'strong', 'ordinary'):
        w('* %s: **%d games from %d accounts**' % (k, S[k]['games'], S[k]['accounts']))
    w('* Games of 1,000+ turns, accounts over the caps left out ({}; {} accounts capped). Strong = rawNs pieces (status-parsed, not legacy layouts); ordinary = rawOrd and rawOrdC pieces (games of 5,000+ turns that ended above Dlvl 20 without Gehennom, not ascended, not near-ascended).'.format(o['excluded'], o['capped_accounts']))
    w('* Recordings are partial (median share of turns observed: strong %.0f%%, ordinary %.0f%%): **every count is a lower bound** and the inventory (which item was cursed, what was worn) is mostly not visible. The scans see only top-line messages, not the inventory menu. A strong-vs-ordinary difference in the share of games with an event is partly a difference in recording length.' % (100 * (S['strong']['observed_median_share'] or 0), 100 * (S['ordinary']['observed_median_share'] or 0)))
    w('* Intervals are 90% Wilson intervals on games; the account-resampled interval is given for the headline shares. "NOT DIFFERENT" = the strong and ordinary intervals overlap.')
    w('')
    w('## What decides what (C rules)')
    w('')
    w('* Scroll of remove curse (read.c seffect_remove_curse): **uncursed or confused scroll uncurses only worn or wielded things (worn armor, rings, amulet, wielded weapon, a quivered stack of missiles, an in-use leash) and loadstones; a blessed scroll uncurses everything in the pack** (a cursed scroll does nothing: "The scroll disintegrates."). Confused: each of the same items is run through blessorcurse(obj, 2): an uncursed item becomes blessed or cursed with probability 1/2, and a cursed item is not uncursed. So **a player wearing the cursed armor does not need to strip for a plain scroll; stripping first makes the scroll skip the pieces taken off.** Take-off is impossible for the cursed piece itself.')
    w('* The message is the same for every BUC: "You feel like someone is helping you." (confused: "You feel like you need some help."). Blessed vs uncursed scroll is not visible in the messages; only a holy water dip on a scroll that is named remove curse, or a Priest, shows it.')
    w('* Holy water dip (potion.c H2Opotion_dip): "Your X glows amber." uncurses (cursed target); "Your X glows with a light blue aura." blesses a non-blessed target. The dip works on the item in the pack, worn or not; a cursed worn piece does not need to come off.')
    w('* Prayer (pray.c): cursed items are a minor trouble (TROUBLE_CURSED_ITEMS). It is fixed only when the prayer is otherwise safe and the god is pleased enough to fix minor trouble (Luck above 0 or alignment good: pat_on_head cases); worst_cursed_item picks ONE item: welded weapon first, then gloves, shield, cloak, suit, helmet, boots, shirt, amulet, rings. Message: "Your X softly glows amber." One item per prayer; the rest stay cursed. No scroll or potion is spent, but the prayer timeout restarts (about 50 to 1000).')
    w('* Altar: dropping a cursed item shows "There is a black flash as X hits the altar." (it only identifies; nothing is uncursed).')
    w('* Enchant armor (read.c seffect_enchant_armor): an uncursed or blessed scroll read with the piece worn uncurses it (a cursed scroll curses it); "Your X glows silver for a moment." Side effect, counted as a cure below.')
    w('* Cancellation (zap.c cancel_item, unbless and uncurse) removes the curse but also the enchantment and hits the whole pile; not measurable here beyond "You are covered in sparkling lights" (self-zap).')
    w('* Pet test: a pet steps onto a cursed object reluctantly: "Fido steps reluctantly onto a +0 plate mail." (the message is shown for any remembered object at the square).')
    w('')
    # sections
    def row(label, f, extra=''):
        s = C['strong'][f]; r = C['ordinary'][f]
        ov = overlap(s['any']['k'], s['any']['n'], r['any']['k'], r['any']['n'])
        return '| %s | %s | %s | %s | %s |' % (label, fmt_share(s['any']['k'], s['any']['n']), fmt_share(r['any']['k'], r['any']['n']),
                                               'NOT DIFFERENT' if ov else 'differs', extra)
    w('## 1. Games with each method (share of games with at least one, lower bounds)')
    w('')
    w('| method | strong | ordinary | strong vs ordinary | |')
    w('|---|---|---|---|---|')
    for lab, f in (('remove curse scroll read (any)', 'reads'), ('  read confused', 'reads_conf'), ('  scroll disintegrated (cursed)', 'reads_cursed'),
                   ('  scroll blessed first (named remove curse, dip)', 'blessed_named'),
                   ('  any scroll blessed by dip', 'dip_blue_scroll'),
                   ('holy water dip, amber glow on ARMOR (uncursed)', 'dip_armor_amber'),
                   ('holy water dip, light blue aura on armor (blessed)', 'dip_armor_blue'),
                   ('holy water dip, amber glow on non-armor', 'dip_other_amber'),
                   ('holy water dip, light blue aura on non-armor', 'dip_other_blue'),
                   ('prayer fix on armor ("softly glows amber")', 'pray_fix_armor'),
                   ('prayer fix on non-armor', 'pray_fix_other'),
                   ('"You can\'t. It is cursed." (stuck)', 'stuck'),
                   ('black flash of an armor piece on an altar', 'flash_black_armor'),
                   ('pet "steps reluctantly onto" an object', 'reluct'),
                   ('enchant armor read on armor (uncurses worn piece as a side effect)', 'enchant_armor_reads'),
                   ('self-cancellation', 'cancel_self')):
        w(row(lab, f))
    w('')
    w('Account-resampled 90% intervals for the share of games with: ' + '; '.join('%s strong %.0f%% to %.0f%% vs ordinary %.0f%% to %.0f%%' % (f, 100 * B['strong'][f][0], 100 * B['strong'][f][1], 100 * B['ordinary'][f][0], 100 * B['ordinary'][f][1])
                                                                                    for f in ('reads', 'dip_armor_amber', 'pray_fix_armor', 'stuck', 'reads_conf', 'stripall')) + '.')
    w('')
    w('## 2. Per game counts, among games with at least one (median, quartiles, max)')
    w('')
    w('| count | strong games | strong per game | ordinary games | ordinary per game |')
    w('|---|---|---|---|---|')
    for lab, f in (('remove curse reads', 'reads'), ('  unconfused', 'reads_unconf'), ('  confused', 'reads_conf'), ('  cursed scroll', 'reads_cursed'),
                   ('dips of armor into holy water: amber (uncurse)', 'dip_armor_amber'), ('dips of armor: light blue (bless)', 'dip_armor_blue'),
                   ('dips of non-armor: amber', 'dip_other_amber'), ('dips of non-armor: light blue', 'dip_other_blue'),
                   ('prayer fixes of cursed armor', 'pray_fix_armor'), ('prayer fixes of non-armor', 'pray_fix_other'),
                   ('"You can\'t. It is cursed." events', 'stuck'), ('prayers (all, begin praying)', 'prayers'), ('prayers with a fix glow', 'prayers_with_fix')):
        s = C['strong'][f]; r = C['ordinary'][f]
        w('| %s | %d | %s | %d | %s |' % (lab, s['games'], '%s (%s to %s, max %s)' % (s['median'], s['q'][0], s['q'][1], s['max']) if s['games'] else '-',
                                         r['games'], '%s (%s to %s, max %s)' % (r['median'], r['q'][0], r['q'][1], r['max']) if r['games'] else '-'))
    w('')
    w('## 3. The remove curse reads themselves')
    w('')
    w('Reads counted: unconfused "someone is helping you" lines (cursed scrolls: also "disintegrates"). A read is "scroll" when "As you read the scroll, it disappears." comes just before; the other reads could be the spell, but the message is not always captured.')
    w('')
    w('| | strong | ordinary |')
    w('|---|---|---|')
    for lab, f in (('reads', 'reads'), ('unconfused, scroll not cursed', 'unconf'), ('confused', 'conf'), ('cursed scroll', 'cursed')):
        w('| %s | %d | %d |' % (lab, R['strong'][f], R['ordinary'][f]))
    for lab, f in (('blessed first (a scroll named remove curse dipped into holy water earlier in the game)', 'blessed_named'),
                   ('worn armor, AC at the read below 10', 'worn'), ('AC at the read 10 or more (naked, or armor off)', 'ac_naked'),
                   ('take-off message within the 20 turns before', 'off20'), ('3+ take-off messages in the 20 turns before (stripped)', 'off3'),
                   ('AC rose by 2+ within 40 turns before the read', 'ac_strip'), ('...and fell again after', 'ac_redress'),
                   ('"You can\'t. It is cursed." within 1,500 turns before', 'after_stuck')):
        s = R['strong']; r = R['ordinary']
        w('| %s (of unconfused reads) | %d of %d (%.0f%%) | %d of %d (%.0f%%) |' % (lab, s[f], s['unconf'], pct(s[f], s['unconf']), r[f], r['unconf'], pct(r[f], r['unconf'])))
    w('')
    w('Games: remove curse read while armor is evidently worn (AC below 10 at the read): strong {}, ordinary {} (of games with a read).'.format(
        fmt_share(C['strong']['worn_ac']['any']['k'], C['strong']['reads']['any']['k']), fmt_share(C['ordinary']['worn_ac']['any']['k'], C['ordinary']['reads']['any']['k'])))
    w('Games with at least one read after a take-off within 20 turns: strong {}, ordinary {}; stripped to the skin (3+ take-offs, or 2 with AC 10+): strong {}, ordinary {} (of games with a read).'.format(
        fmt_share(C['strong']['stripped']['any']['k'], C['strong']['reads']['any']['k']), fmt_share(C['ordinary']['stripped']['any']['k'], C['ordinary']['reads']['any']['k']),
        fmt_share(C['strong']['stripall']['any']['k'], C['strong']['reads']['any']['k']), fmt_share(C['ordinary']['stripall']['any']['k'], C['ordinary']['reads']['any']['k'])))
    w('')
    w('## 4. Cursed armor discovered, and how it was cured')
    w('')
    w('Discovery = any of: "You can\'t. It is cursed." (a worn armor piece, ring or amulet; the text does not say which, "They are cursed" means boots, gloves, lenses or a stack); an inventory line "cursed ... (being worn)" for an armor piece; "Your <armor> glows amber" (dip or prayer). Cure = the first successful uncurse after the first discovery: an unconfused remove curse read, a dip glow, a prayer fix.')
    w('')
    for k in ('ascended', 'near-ascended', 'strong', 'ordinary'):
        c = C[k]
        w('* %s: any discovery in %s; with armor evidence (armor glow, cursed (being worn) line, or "They are cursed"): %s' % (k, fmt_share(c['discovered']['k'], c['discovered']['n']), fmt_share(c['discovered_armor']['k'], c['discovered_armor']['n'])))
    w('')
    w('First cure after the first discovery (games with a discovery):')
    w('')
    w('| cure | strong | ordinary |')
    w('|---|---|---|')
    keys = sorted(set(C['strong']['cures']) | set(C['ordinary']['cures']), key=lambda k: -(C['strong']['cures'].get(k, 0)))
    for k in keys:
        w('| %s | %d | %d |' % (k, C['strong']['cures'].get(k, 0), C['ordinary']['cures'].get(k, 0)))
    w('')
    w('Ascender dumplogs (end of game inventory, all BUC known): ' + '; '.join('%s: %d dumplogs, cursed item worn in %d, cursed armor worn in %d (%d not counting a helm of opposite alignment, which prayer will not fix and which is cursed when found; slots %s), cursed armor carried in %d' % (k, v['games'], v['cursed_worn_any'], v['cursed_worn_armor'], v['cursed_worn_armor_nohoopa'], v['slots'], v['cursed_carried_armor']) for k, v in o['dump'].items()) + '.')
    w('')
    w('## 5. Not answerable from the messages')
    w('')
    w('* Whether a cursed armor piece was worn by choice (the cursed state is invisible until it is noticed), and the share of games in which some armor piece ever was cursed: the recordings show only the cases the player found out about.')
    w('* Scroll BUC when read (blessed vs uncursed): decided by C only by the scroll\'s own BUC; the messages show it only after a holy dip on a scroll that is already named remove curse. The "blessed first" figures are lower bounds.')
    w('* Whether the player stripped to keep non-worn armor out of the way: under C rules an uncursed scroll skips what is not worn, so a stripped player has chosen to NOT uncurse those pieces (useful only with a confused read, where stripping avoids the random cursing of worn pieces), whereas a blessed scroll ignores it.')
    w('* The pet test and the altar are information, not cures: they show the item is cursed. What was done next appears only if a cure follows in the record.')
    w('')
    w('## Verbatim examples')
    w('')
    for k, v in o['examples'].items():
        w('* %s:' % k)
        for s in v:
            w('  * ' + s)
    w('')
    open(path, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        main_scan()
    else:
        main_analyze()
