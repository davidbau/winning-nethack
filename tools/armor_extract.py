#!/usr/bin/env python3
"""Build per-game armor/weapon/enchant ledgers from ~/nao/events/raw message logs.

usage: armor_extract.py RAWDIR XLOG OUTFILE
Writes one JSON line per game: pieces, wear/off/wield events, enchant events, dips.
Messages verified against do_wear.c (off_msg, on_msg prinv), wield.c (prinv), read.c.
"""
import glob, json, os, re, sys, collections
raw, xlog, outf = sys.argv[1:4]

# game classes from xlog
cls = {}
for line in open(xlog, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' not in r or 'starttime' not in r: continue
    ach = set(a for a in r.get('achieveX', '').split(',') if a)
    asc = r.get('death') == 'ascended'
    near = (not asc) and ('defeated_medusa' in ach or 'entered_gehennom' in ach or int(r.get('maxlvl', 0)) >= 20)
    cls[(r['name'], r['starttime'])] = ('asc' if asc else 'near' if near else 'other', int(r['turns']), r)

FN = re.compile(r'^(.*)-(\d{9,10})(?:-(\d{4}-\d\d-\d\d\.[\d_.]+))?\.ttyrec')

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
def slot_of(name):
    for s, p in SLOTRE:
        if p.search(name): return s
    return None

BUC = re.compile(r'^(?:an?|the|\d+)\s+')
def base(name):
    n = re.sub(r'\s*\((?:being worn|weapon in hand|wielded|on (?:left|right) hand|alternate weapon[^)]*|\d+:\d+)\)', '', name)
    n = re.sub(r'\bnamed .*$', '', n)
    n = BUC.sub('', n.strip().rstrip('.'))
    n = re.sub(r'^(?:blessed|uncursed|cursed)\s+', '', n)
    n = re.sub(r'^(?:(?:rustproof|fireproof|corrodeproof|rotproof|greased|poisoned|very |thoroughly |rusty|burnt|corroded|rotted|fixed|erodeproof|partly eaten|lit)\s*)+', '', n)
    n = re.sub(r'^[+-]\d+\s+', '', n)
    n = re.sub(r'^pair of ', '', n)
    return n.strip()
def enchant(name):
    m = re.search(r'\s([+-]\d+)\s', ' ' + name + ' ')
    return int(m.group(1)) if m else None
def buc(name):
    m = re.match(r'^(?:an?|the|\d+)\s+(blessed|uncursed|cursed)', name)
    return m.group(1) if m else None

WEARP = re.compile(r'^([A-Za-z]) - (.*) \(being worn\)\.$')
HANDP = re.compile(r'^([A-Za-z]) - (.*) \(weapon in hand\)\.$')
HANDP2 = re.compile(r'^([A-Za-z]) - (.*) \(wielded\)\.$')
NOWIELD = re.compile(r'^You now wield (.*?)\.(?:\s|$)')
OFFP = re.compile(r'^You finish taking off your (.*?)\.')
WASP = re.compile(r'^You were wearing (.*?)\.(?:\s|$)')
EMPTY = re.compile(r'^You are (?:empty handed|bare handed)')
TRYP = re.compile(r'^(?:Your|The) (.*?) (?:glows|vibrates|flashes|evaporates|violently)')
# read.c enchant armor results, enchant weapon, dips
ENCH_ARM = re.compile(r'^Your (.*?) (?:glows|flashes) (silver|black)(?: (?:for a (?:moment|while)))?')
ENCH_ARM2 = re.compile(r'^Your (.*?) (?:violently )?(glows|flashes) (silver|black) (?:for a while|for a moment|brilliantly)|^Your (.*?) glows (silver|black)')
ENCH_WEP = re.compile(r'^Your (.*?) (glows|flashes) (blue|black)')
VIBR = re.compile(r'^Your (.*?) (vibrates|violently glows|evaporates)|(vibrates|evaporates)')
DIP_BLESS = re.compile(r'^Your (.*?) glows light blue')
DIP_UNC = re.compile(r'^Your (.*?) glows amber')
SHIMMER = re.compile(r'covered by a (shimmering|mottled) (golden|black) shield|(?:shimmering|mottled)')
SCROLL = re.compile(r'^You read the scroll|^As you read the scroll|^This is an? .*scroll')

games = collections.defaultdict(list)
for f in glob.glob(os.path.join(raw, '*.jsonl')):
    b = os.path.basename(f)
    m = FN.match(b)
    if not m: continue
    games[(m.group(1), m.group(2))].append((m.group(3) or '', f))

out = open(outf, 'w')
for key, pcs in games.items():
    if key not in cls: continue
    gc, turns, xr = cls[key]
    if gc == 'other': continue
    pcs.sort()
    rec = {'name': key[0], 'start': key[1], 'cls': gc, 'turns': turns, 'role': xr.get('role'), 'pieces': [], 'ev': []}
    for date, f in pcs:
        first = last = None; seen = set(); pidx = len(rec['pieces'])
        lastx = {}
        prevtext = None
        for l in open(f):
            try: e = json.loads(l)
            except: continue
            if e.get('k') == 'H':
                first, last = e.get('first_T'), e.get('last_T'); continue
            if e.get('k') != 'm' or e.get('t') is None or e['t'] > 300000: continue
            x = e['x']; t = e['t']
            for sub in re.split(r'  +', x):
                sub = sub.strip()
                if not sub: continue
                k = (t, sub[:60])
                if k in seen: continue
                seen.add(k)
                base_ev = {'t': t, 'd': e.get('d'), 'xl': e.get('xl'), 'p': pidx}
                mm = WEARP.match(sub)
                if mm:
                    nm = mm.group(2); s = slot_of(nm)
                    if s: rec['ev'].append(dict(base_ev, k='on', L=mm.group(1), s=s, n=base(nm), e=enchant(nm), b=buc(nm), raw=nm[:90]))
                    continue
                mm = HANDP.match(sub) or HANDP2.match(sub)
                if mm:
                    rec['ev'].append(dict(base_ev, k='wield', L=mm.group(1), n=base(mm.group(2)), e=enchant(mm.group(2)), b=buc(mm.group(2)), raw=mm.group(2)[:90])); continue
                mm = NOWIELD.match(sub)
                if mm:
                    rec['ev'].append(dict(base_ev, k='wield', L='', n=base(mm.group(1)), e=enchant(mm.group(1)), b=buc(mm.group(1)), raw=mm.group(1)[:90])); continue
                if EMPTY.match(sub):
                    rec['ev'].append(dict(base_ev, k='unwield')); continue
                mm = OFFP.match(sub)
                if mm:
                    s = slot_of(mm.group(1))
                    rec['ev'].append(dict(base_ev, k='off', s=s, gen=mm.group(1)[:40])); continue
                mm = WASP.match(sub)
                if mm:
                    s = slot_of(mm.group(1))
                    if s: rec['ev'].append(dict(base_ev, k='off', s=s, n=base(mm.group(1)), gen=mm.group(1)[:60]))
                    continue
                if re.match(r'^Your .* (?:glows|flashes|vibrates|evaporates|violently glows)|^You feel .*(?:protected|armor)|^Your .* is covered by|^Your .* (?:softly )?glows', sub):
                    rec['ev'].append(dict(base_ev, k='fx', x=sub[:120])); continue
                if re.search(r'You (?:cannot|can.t) (?:remove|take off)|welds itself to your|You can.t.*cursed|You have no (?:free|room)|already (?:wearing|wielding)', sub):
                    rec['ev'].append(dict(base_ev, k='fx', x=sub[:120])); continue
                if re.match(r'^(?:You read|As you read|This is a scroll|You have a strange feeling|Your (?:.*) (?:is|are) covered|The scroll)', sub) or re.search(r'scroll (?:of|labeled)', sub[:60]) and ('read' in sub[:20]):
                    rec['ev'].append(dict(base_ev, k='fx', x=sub[:120])); continue
                if re.search(r'dip|potion|holy water|diluted|You are (?:now )?(?:surrounded|wearing)|boots|speed|very fast|gauntlets', sub, re.I) and re.match(r'^(?:You dip|Your .* (?:boots|gloves|gauntlets)|You feel|Suddenly)', sub):
                    rec['ev'].append(dict(base_ev, k='fx', x=sub[:120]))
        rec['pieces'].append({'f': os.path.basename(f), 'first': first, 'last': last})
    rec['ev'].sort(key=lambda r: (r['t'], r['p']))
    out.write(json.dumps(rec, separators=(',', ':')) + '\n')
