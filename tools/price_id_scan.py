#!/usr/bin/env python3
"""Find shop price quotes for unidentified object types that the player later identified, in rawN pieces.
Runs on quadro.  Reads ~/nao/events/rawN (MANIFEST.json), ~/nao/events/price-id-data.json (from price_id_build.py),
~/nao/dumplogs for final Charisma.  Writes ~/nao/events/price_id_scan.json.

A quote is a line 'L - <object> (unpaid, N zorkmids).'.  The object is read as the appearance of an unidentified type
(scroll labeled X, a potion, wand, ring, amulet, spellbook, or an armor appearance).  The link to the true type is the
same inventory letter L in a later line of the same game that names a type (e.g. 'L - 2 scrolls of teleportation'),
within MAXGAP observed turns, with no other pickup quote of the same letter in between.  A purchase is a quote that
a later 'You bought ... for N gold pieces' line within 300 turns confirms (N divided by the count equals the quote).
"""
import json, os, re, glob, collections, sys
RAWN = os.path.expanduser('~/nao/events/rawN'); DL = os.path.expanduser('~/nao/dumplogs')
D = json.load(open(os.path.expanduser('~/nao/events/price-id-data.json')))
MAXGAP = 5000
CLS = ['scroll', 'potion', 'wand', 'ring', 'amulet', 'spellbook', 'armor', 'tool']
# type table: name -> (class, cost, desc)
TYPES = {}
for ck in CLS:
    for it in D['classes'][ck]['items']:
        n, desc, prob, cost, i, m = it[:6]
        TYPES[n] = (ck, cost, desc, it[6] if len(it) > 6 else '')
SLOT = {it[1]: it[6] for it in D['classes']['armor']['items']}
ALL = json.load(open(os.path.expanduser('~/nao/events/price-id-all.json')))
NAMES = sorted(TYPES, key=len, reverse=True)
BUC = r'(?:uncursed |cursed |blessed )?'
def norm(p):
    p = re.sub(r'\s*\(unpaid.*$', '', p)
    p = re.sub(r'^(?:an?|the|\d+) ', '', p)
    p = re.sub(r'^(?:uncursed|cursed|blessed) ', '', p)
    p = re.sub(r'^(?:[+-]\d+ )', '', p)
    return p
def appearance(p):
    """-> (class, appearance key) for an unidentified type, else None"""
    q = norm(p)
    m = re.match(r'(scroll|scrolls) labeled (.+)$', q)
    if m: return ('scroll', 'labeled ' + m.group(2).split(' named ')[0].split(' called ')[0])
    if q.startswith('unlabeled scroll'): return ('scroll', 'unlabeled')
    for ck, noun in [('potion', 'potion'), ('wand', 'wand'), ('ring', 'ring'), ('amulet', 'amulet'), ('spellbook', 'spellbook')]:
        m = re.match(r'(.+?) %ss?(?: |$)' % noun, q)
        if m and ' of ' not in q.split(noun)[0] and ' called ' not in q and ' named ' not in q:
            d = m.group(1)
            if any(it[1] == d for it in D['classes'][ck]['items']):
                return (ck, d)
    q2 = re.sub(r'^pair of ', '', q); q2 = re.sub(r'^(?:\+|-)\d+ ', '', q2).split(' named ')[0]
    for ck in ('armor',):
        for it in D['classes'][ck]['items']:
            if it[1] and (q2 == it[1] or q2 == it[1] + 's'):
                return (ck, it[1])
    return None
def truetype(p, ck):
    q = norm(p).replace('scrolls of', 'scroll of').replace('potions of', 'potion of').replace('wands of', 'wand of') \
        .replace('rings of', 'ring of').replace('amulets of', 'amulet of').replace('spellbooks of', 'spellbook of')
    q = re.sub(r'^pair of ', '', q)
    if ck in ('armor', 'tool'):
        for n in NAMES:
            if TYPES[n][0] == ck and (q == n or q.startswith(n + ' ') or q == n + 's'):
                return n
        return None
    for n in NAMES:
        if TYPES[n][0] == ck and q.startswith(n):
            return n
    return None
manifest = json.load(open(RAWN + '/MANIFEST.json'))
games = collections.defaultdict(list)
for e in manifest:
    if e['layout_class'] in ('legacy-80x24',): continue
    games[tuple(e['game'])].append(e)
SEG = re.compile(r'^(?:[^:]{0,40}: )?([A-Za-z]) - (.*?)\.?$')
BOUGHT = re.compile(r'You bought (.+?) for (\d+) gold piece')
out = []
for gk, pcs in sorted(games.items()):
    pcs.sort(key=lambda e: e['first_T'] or 0)
    role = pcs[0]['role']
    quotes = []; later = collections.defaultdict(list); seen = set(); bought = []; known = []
    for e in pcs:
        for l in open(os.path.join(RAWN, e['path'])):
            if '"k":"m"' not in l or ' - ' not in l and 'You bought' not in l: continue
            try: r = json.loads(l)
            except Exception: continue
            t = r.get('t'); x = r['x']
            if t is None or (t, x) in seen: continue
            seen.add((t, x))
            for b in BOUGHT.finditer(x):
                bought.append((t, b.group(1), int(b.group(2))))
            for seg in x.split('  '):
                m = SEG.match(seg.strip())
                if not m: continue
                L, ph = m.group(1), m.group(2)
                mu = re.search(r'\(unpaid, (\d+) zorkmid', ph)
                if mu:
                    ap = appearance(ph)
                    if ap and not re.match(r'(?:an? |the )?(?:uncursed |cursed |blessed )?\d+ ', ph) and not re.match(r'\d+ ', ph):
                        quotes.append(dict(letter=L, cls=ap[0], app=ap[1], price=int(mu.group(1)), t=t, d=r.get('d'), xl=r.get('xl'), ph=ph))
                        continue
                if mu and not appearance(ph) and not re.match(r'(?:an? |the )?(?:uncursed |cursed |blessed )?\d+ ', ph) \
                        and not re.search(r'\bnamed\b|\bcalled\b|\(unpaid, \d+ zorkmids?\) \(', ph):
                    # a quote for a type the player already knows by name: no id surcharge, so it pins down Charisma
                    q0 = re.sub(r'^pair of ', '', re.sub(r'^\+0 ', '', norm(ph)))
                    ent = ALL.get(q0)
                    if ent and ent[0] != 'food' and q0 != 'water':
                        known.append([t, r.get('d'), ent[0], q0, int(mu.group(1)), ent[1]])
                later[L].append((t, ph))
    for q in quotes:
        tt = None
        for t2, ph in later[q['letter']]:
            if t2 < q['t'] or t2 > q['t'] + MAXGAP: continue
            n = truetype(ph, q['cls'])
            if n in ('novel', 'Book of the Dead'): n = None
            if n and q['cls'] == 'armor' and TYPES[n][3] != SLOT[q['app']]:
                n = None
            if not n and not re.search(re.escape(q['app'].replace('labeled ', '')), ph) and truetype(ph, q['cls']) is None \
                    and appearance(ph) is not None:
                break    # the letter now holds another unidentified object
            if n:
                # no other quote of this letter in between
                if any(o is not q and o['letter'] == q['letter'] and q['t'] < o['t'] <= t2 for o in quotes): break
                tt = (n, t2); break
        if not tt: continue
        buy = any(0 <= tb - q['t'] <= 300 and (q['app'] in pb) and pr in (q['price'], 2 * q['price'], 3 * q['price'], 4 * q['price'], 5 * q['price'])
                  for tb, pb, pr in bought)
        out.append(dict(game=list(gk), role=role, cls=q['cls'], app=q['app'], price=q['price'], t=q['t'], d=q['d'], xl=q['xl'],
                        type=tt[0], base=TYPES[tt[0]][1], gap=tt[1] - q['t'], bought=buy, ph=q['ph'],
                        calib=[k for k in known if abs(k[0] - q["t"]) <= 2000]))
# final Charisma from dumplogs
cha = {}
for f in glob.glob(DL + '/*.txt'):
    nm = os.path.basename(f)[:-4]
    m = re.search(r'Ch:(\d+)', open(f, errors='replace').read())
    if m: cha[nm] = int(m.group(1))
for o in out:
    o['cha_final'] = cha.get('%s.%s' % tuple(o['game']))
json.dump(out, open(os.path.expanduser('~/nao/events/price_id_scan.json'), 'w'))
print(len(out), 'linked quotes in', len({tuple(o['game']) for o in out}), 'games;', sum(o['bought'] for o in out), 'confirmed purchases;',
      sum(o['cha_final'] is not None for o in out), 'with final Charisma')
