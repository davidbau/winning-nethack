#!/usr/bin/env python3
"""Enabler -> activity ordering: per-game first events from the dumplog Major events (exact) and the message tables (late bounds).

Run on minisforum (Python 3 stdlib only; reads /share/u/davidbau/nao):
    python3 ordering_scan.py OUT.json        (about a minute)
then  python3 tools/ordering_analyze.py OUT.json data/ordering-summary.json data/ordering-summary.md   (any machine, repository root)

Sources per game (name, starttime):
  dumplog  'Major events' list (strong players only: ascenders and near-ascenders; complete for what it lists) and the dungeon
           overview (branch level, Oracle, Minetown, Castle level).  Events are EXACT first turns.
  rawN     message tables of the recording pieces (strong), and v2/rawOrd, v2/rawOrdC (ordinary).  Recordings are partial, so a
           message-derived first turn is a LATE bound, and absence means 'not seen in the recorded stretch'.  Each game carries its
           recorded intervals ('cov') so the analysis can say when an event cannot have happened earlier unseen.
Cohort: games of 1,000+ turns, accounts over the book caps left out (tools/cohort_util.py rule).
Message strings (checked against nethack-c/upstream/src): priest.c priest_talk 'Thou hast been rewarded for thy devotion' (protection
bought; 'Thy selfless generosity is deeply appreciated' is a donation that gave nothing); pray.c 'You begin praying to'; pray.c
dosacrifice 'Your sacrifice is consumed in a flash of light', 'You have a hopeful feeling', 'You have a feeling of reconciliation',
'You glimpse a four-leaf clover', 'You are surrounded by a shimmering light'; apply.c use_pick_axe 'In what direction do you want to dig?';
dig.c 'You dig a pit in the floor', 'You dig a hole through the floor'; eat.c 'Ulch - that meat was tainted'.
"""
import os, re, sys, json, glob, collections

NAO = '/share/u/davidbau/nao'
OUT = sys.argv[1]
LET = r"(?<![A-Za-z0-9'])[a-zA-Z] - (?:[A-Za-z0-9+\-]+ ){0,6}?"


def pack(names):
    return re.compile(LET + '(?:' + names + r')\b(?! of tricks)')


RX = {
    'digtool': pack(r'pick-axes?|dwarvish mattocks?|broad picks?'),
    'wdig': pack(r'wands? of digging'),
    'dig_apply': re.compile(r'In what direction do you want to dig\?'),
    'dig_hole': re.compile(r'You dig a (?:hole through|pit in)'),
    'bag': pack(r'sacks?|bags? of holding|oilskin sacks?|bags?'),
    'bag_use': re.compile(r'Do what with the (?:bag|sack|oilskin sack|bag of holding)|You (?:put|take) .* (?:into|out of) the (?:bag|sack|oilskin sack|bag of holding)'),
    'uhorn': pack(r'unicorn horns?'),
    'tainted': re.compile(r'Ulch - (?:that|this) (?:meat|food) was tainted|You feel deathly sick'),
    'marker': pack(r'magic markers?'),
    'write': re.compile(r'What do you want to write on\?|You write in your best handwriting'),
    'blank': pack(r'unlabeled scrolls?|scrolls? of blank paper'),
    'holy': pack(r'potions? of holy water|blessed potions? of water'),
    'refl': pack(r'amulets? of reflection|shields? of reflection|silver dragon scale mail|silver dragon scales'),
    'blindfold': pack(r'blindfolds?|towels?'),
    'blind_on': re.compile(r"You can't see any more|You are now wearing (?:a |an |the )?(?:\w+ )?(?:blindfold|towel)"),
    'lev': pack(r'rings? of levitation|potions? of levitation|boots of levitation|levitation boots?'),
    'speedb': pack(r'speed boots'),
    'fireres': re.compile(r'You feel a momentary chill'),
    'coldres': re.compile(r'You feel full of hot air'),
    'telepathy': re.compile(r'You feel a strange mental acuity'),
    'sacrifice': re.compile(r'Your sacrifice is consumed in a|You have a (?:hopeful feeling|feeling of reconciliation)|You glimpse a four-leaf clover|You are surrounded by a shimmering light|You have a feeling of hopefulness'),
    'altar_seen': re.compile(r'There is an altar to [A-Za-z\' ]+ \((?:lawful|neutral|chaotic)\) here'),
    'altar_drop': re.compile(r'^(?:A|An|\d+) .+ (?:lands?|land) on the altar|There is an? (?:black|amber) flash as'),
    'pray': re.compile(r'You begin praying to'),
    'prot': re.compile(r'Thou hast been rewarded for thy devotion'),
    'offer': re.compile(r'How much will you offer'),
    'pet_reluct': re.compile(r'moves only reluctantly'),
}
KEEP = {'prot': 40, 'offer': 40}
CARRY = ('digtool', 'wdig', 'bag', 'uhorn', 'marker', 'blank', 'holy', 'refl', 'blindfold', 'lev', 'speedb')


def dumplog(path):
    t = open(path, errors='replace').read()
    ev, soko, wishes, gifts = {}, [], [], []
    for ln in t.split('\n'):
        mm = re.match(r'\s*(\d+): (.*)$', ln)
        if not mm:
            continue
        tu, s = int(mm.group(1)), mm.group(2)
        def first(k):
            if k not in ev: ev[k] = tu
        if s == 'entered the Gnomish Mines': first('M')
        elif s == 'reached Mine Town': first('T')
        elif s == "acquired the Mines' End luckstone": first('E')
        elif s == 'entered Sokoban': first('S')
        elif re.match(r'completed \d+(st|nd|rd|th) Sokoban level', s): soko.append(tu)
        elif s.startswith('acquired the Sokoban'):
            first('P'); ev.setdefault('Pkind', 'bag' if 'bag' in s else 'amulet')
        elif s == 'entered the Bigroom': first('B')
        elif re.match(r'entered Home 1, the Quest', s): first('Q')
        elif 'has granted access to proceed deeper into the quest' in s: first('QL')
        elif s == 'killed Medusa': first('Med')
        elif s == 'entered Gehennom': first('Gom')
        elif s == 'killed Croesus': first('Croesus')
        elif s == 'acquired the Bell of Opening': first('Bell')
        elif s == 'consulted the Oracle': first('Oracle')
        elif s.startswith('was given Excalibur'): first('Excalibur')
        elif s.startswith('was bestowed with'): gifts.append(tu)
        elif re.match(r'(?:made (?:his|her|their) first (?:artifact )?wish|wished for)', s): wishes.append((tu, s[:90]))
        elif 'was crowned' in s: first('Crown')
    ev['soko_done'] = soko
    ev['wishes'] = wishes
    ev['gifts'] = gifts
    d = {}
    lvl = None
    sect = None
    for ln in t.split('\n'):
        ms = re.match(r" (The Dungeons of Doom|Gehennom|The Gnomish Mines|The Quest|Fort Ludios|Vlad's Tower|Sokoban|The Elemental Planes)[^:]*:", ln)
        if ms: sect = ms.group(1)
        mm = re.match(r'\s+Level (\d+):', ln)
        if mm: lvl = int(mm.group(1))
        if sect == 'The Dungeons of Doom':
            if 'Stairs down to The Gnomish Mines' in ln: d['branch'] = lvl
            if re.match(r'\s+Oracle of Delphi', ln): d['oracle'] = lvl
            if 'The castle' in ln: d['castle'] = lvl
            if 'Portal to Fort Ludios' in ln: d['ludios_portal'] = lvl
            if 'temple' in ln: d.setdefault('main_temples', []).append(lvl)
        if sect == 'The Gnomish Mines' and 'temple' in ln: d['minetown'] = lvl
        if sect == 'Fort Ludios': d['ludios_section'] = True
    mo = re.search(r'The Gnomish Mines: levels (\d+) to (\d+)', t)
    if mo: d['mines_top'], d['mines_max'] = int(mo.group(1)), int(mo.group(2))
    return ev, d


def scan_piece(path):
    first = {}
    lists = collections.defaultdict(list)
    depth = {}
    t0 = t1 = None
    for line in open(path):
        try:
            r = json.loads(line)
        except Exception:
            continue
        if r.get('k') != 'm' or r.get('t') is None:
            continue
        t, x, dl = r['t'], r['x'], r.get('d')
        if t0 is None: t0 = t
        t1 = t
        if isinstance(dl, int) and (dl not in depth or t < depth[dl]): depth[dl] = t
        for k, rx in RX.items():
            if k in KEEP:
                if len(lists[k]) < KEEP[k] and rx.search(x):
                    lists[k].append([t, dl, r.get('xl'), r.get('g')])
                continue
            if k in first and first[k][0] <= t:
                continue
            m = rx.search(x)
            if not m: continue
            if k in CARRY and re.search(r'\((?:for sale|unpaid)', x[m.end():m.end() + 70]):
                continue
            first[k] = [t, dl, r.get('xl')]
    return dict(first=first, lists=dict(lists), depth=depth, t0=t0, t1=t1)


def merge(a, b):
    for k, v in b['first'].items():
        if k not in a['first'] or v[0] < a['first'][k][0]: a['first'][k] = v
    for k, v in b['lists'].items():
        a['lists'].setdefault(k, []).extend(v)
    for d, t in b['depth'].items():
        if d not in a['depth'] or t < a['depth'][d]: a['depth'][d] = t
    if b['t0'] is not None: a['cov'].append([b['t0'], b['t1']])


def xlog_rows():
    rows = {}
    per = collections.Counter(); per100 = collections.Counter()
    for l in open(NAO + '/xlog500.txt', errors='replace'):
        r = dict(f.split('=', 1) for f in l.rstrip('\n').split('\t') if '=' in f)
        if 'name' not in r or 'turns' not in r: continue
        rows[(r['name'], r['starttime'])] = r
        if int(r['turns']) >= 1000: per[r['name']] += 1
        per100[r['name']] += 1
    return {k: r for k, r in rows.items() if int(r['turns']) >= 1000 and per[k[0]] <= 100 and per100[k[0]] <= 500}


def group_of(r):
    if r['death'] == 'ascended': return 'ascended'
    ach = set(r.get('achieveX', '').split(','))
    return 'near' if ({'defeated_medusa', 'entered_gehennom'} & ach or int(r['maxlvl']) >= 20) else 'ordinary'


def main():
    X = xlog_rows()
    games = {}
    def G(key):
        r = X[key]
        return games.setdefault(key, dict(name=key[0], start=key[1], group=group_of(r), role=r['role'], race=r.get('race'), align=r.get('align'),
                                           turns=int(r['turns']), death=r['death'], first={}, lists={}, depth={}, cov=[], dump=None, ov=None))
    raw = NAO + '/events/rawN/'
    for e in json.load(open(raw + 'MANIFEST.json')):
        if e['layout_class'] not in ('tty', 'curses') or not e.get('status_ok'): continue
        key = tuple(e['game'])
        if key in X:
            merge(G(key), scan_piece(raw + e['path']))
    for sub in ('rawOrd', 'rawOrdC'):
        for p in glob.glob(NAO + '/events/v2/' + sub + '/*.jsonl'):
            m = re.match(r'(.+)-(\d{9,10})(?:-\d{4}-\d\d-\d\d\..*)?\.ttyrec', os.path.basename(p))
            if not m: continue
            key = (m.group(1), m.group(2))
            if key in X and group_of(X[key]) == 'ordinary':
                merge(G(key), scan_piece(p))
    for f in glob.glob(NAO + '/dumplogs/*.txt'):
        m = re.match(r'(.+)\.(\d{9,10})\.txt$', os.path.basename(f))
        if not m: continue
        key = (m.group(1), m.group(2))
        if key in X and group_of(X[key]) != 'ordinary':
            g = G(key)
            g['dump'], g['ov'] = dumplog(f)
    out = []
    for g in games.values():
        g['key'] = g['name'] + '|' + g['start']
        out.append(g)
    json.dump(out, open(OUT, 'w'))
    c = collections.Counter((g['group'], bool(g['dump']), bool(g['cov'])) for g in out)
    print(len(out), 'games', dict(c))


main()
