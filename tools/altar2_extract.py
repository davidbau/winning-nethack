#!/usr/bin/env python3
"""Altar identity and conversion extraction from the per-message raw tables (~/nao/events/raw).

For every ascender / near-ascender recording piece it walks the message records and level-change ('L') records in order and writes
  OUT/offers.jsonl  one row per completed offering ('Your sacrifice is consumed ...'), with the altar cell (hero position on the
                    consume record: modal over the records of that turn, it sat on the modal cell in 91 of 99 multi-offering
                    groups), the visit it belongs to, conversion / result flags and the cues seen earlier in the visit
  OUT/visits.jsonl  one row per level visit (piece, visit index, loc, Dlvl, first/last turn, cues: altar looks with cell, temple
                    messages, shop greetings)
Strings checked in nethack-c/upstream/src: pray.c (consume_offering, offer_different_alignment_altar: 'You sense a conflict between
X and Y.', 'You feel the power of X increase.' + 'The altar glows white|black|gray.' = altar converted; 'Unluckily, you feel the
power of X decrease.' = failed conversion; 'You have a strong feeling that X is angry...' + 'accepts your allegiance' = the HERO
changed alignment, not the altar; 'rejects your sacrifice!' / 'Suffer, infidel!'), priest.c intemple ('Pilgrim, you enter a sacred|
desecrated place!', 'You have a [strange] forbidding feeling...', 'You experience a[n unusual] sense of peace.', '<priest> intones:'),
invent.c ('There is an altar to X (lawful) here'), shknam.c (Izchak).
usage: altar2_extract.py RAWDIR XLOG OUTDIR"""
import os, sys, json, re, glob, collections

RAW, XLOG, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
BOX = re.compile(r'[\u2500-\u257f\u2580-\u259f]')
x = {}
for line in open(XLOG, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r:
        x[(r['name'], r['starttime'])] = r


def kind_of(r):
    a = r.get('achieveX', '')
    if r['death'] == 'ascended':
        return 'ascended'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20:
        return 'near'
    return 'ordinary' if os.environ.get('ALTAR2_ORDINARY') else None   # ordinary_altars.sh: the raw directory holds only the ordinary pieces


CONSUME = re.compile(r'Your sacrifice (?:is consumed in an? |disappears)')
PROMPT = re.compile(r'There (?:is|are) (.{3,70}?) here; sacrifice (?:it|them)\?')
INVPROMPT = re.compile(r'What do you want to sacrifice\?')
LOOK = re.compile(r'There is an? ((?:high )?altar) to (.+?) \((lawful|neutral|chaotic|unaligned)\)')
KILL = re.compile(r"You (?:kill|destroy|slay) (?:the |an? )?([\w' -]+?)[!.]")
SHOP = re.compile(r"Welcome (?:again )?to (.{3,40}?)'s? ([\w -]{3,30}?)!")
TEMPLE = [('intones', re.compile(r'intones:')), ('sacred', re.compile(r'Pilgrim, you enter a sacred place')),
          ('desecrated', re.compile(r'Pilgrim, you enter a desecrated place')),
          ('forbidding', re.compile(r'You have a forbidding feeling')),
          ('strange_forbidding', re.compile(r'You have a strange forbidding feeling')),
          ('peace', re.compile(r'You experience (?:a|an unusual) sense of peace'))]
RES = [('hopeful', re.compile(r'You have a hopeful feeling')), ('reconcile', re.compile(r'feeling of reconciliation')),
       ('clover', re.compile(r'four-leaf clover|brushed your')), ('absolved', re.compile(r'partially absolved')),
       ('inadequate', re.compile(r'feeling of inadequacy')), ('mollified', re.compile(r'seems (?:slightly )?mollified')),
       ('gift', re.compile(r'Use my gift wisely')),
       ('conflict', re.compile(r'sense a conflict between (.{3,30}?) and (.{3,30}?)\.')),
       ('conv_up', re.compile(r'feel the power of (.{3,30}?) increase')),
       ('conv_down', re.compile(r'Unluckily, you feel the power of (.{3,30}?) decrease')),
       ('glows', re.compile(r'altar glows (white|black|gray)')),
       ('strong_feeling', re.compile(r'You have a strong feeling that (.{3,30}?) is angry')),
       ('allegiance', re.compile(r'accepts your allegiance')), ('rejected', re.compile(r'rejects your sacrifice')),
       ('suffer', re.compile(r'Suffer, infidel')),
       ('nothing', re.compile(r'Nothing happens')), ('angered', re.compile(r'Thou hast angered me')),
       ('repay', re.compile(r'how you repay loyalty')), ('race', re.compile(r"You'll regret this infamous offense")),
       ('fakeamulet', re.compile(r'thunderclap'))]
PRIEST_HIT = re.compile(r'(?:aligned priest|priest(?:ess)? of [\w ]+|high priest(?:ess)?) (?:hits|misses|kicks|casts|thrusts|bites|touches)')

games = collections.defaultdict(list)
for f in glob.glob(RAW + '/*.jsonl'):
    m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
    if m:
        games[(m.group(1), m.group(2))].append(f)

fo = open(os.path.join(OUT, 'offers.jsonl'), 'w')
fv = open(os.path.join(OUT, 'visits.jsonl'), 'w')
npieces = 0
for (name, start), fs in sorted(games.items()):
    r = x.get((name, start))
    k = r and kind_of(r)
    if not k:
        continue
    for f in sorted(fs):
        M = []
        for l in open(f):
            try:
                e = json.loads(l)
            except Exception:
                continue
            if e.get('k') in ('m', 'L') and (e.get('k') == 'L' or e.get('t') is not None):
                M.append(e)
        if not M:
            continue
        npieces += 1
        base = os.path.basename(f)
        vi = 0
        V = dict(game=name, start=start, kind=k, role=r['role'], race=r['race'], align0=r['align0'], align=r['align'], gender=r['gender0'],
                 file=base, vi=0, loc=None, d=None, t0=None, t1=None, looks=[], temple=[], shops=[], nrec=0)
        visits = [V]
        seen = set(); prompt = None; kills = []
        for i, e in enumerate(M):
            if e['k'] == 'L':
                vi += 1
                V = dict(game=name, start=start, kind=k, role=r['role'], race=r['race'], align0=r['align0'], align=r['align'], gender=r['gender0'],
                         file=base, vi=vi, loc=(e.get('to') or [None, None])[0], d=(e.get('to') or [None, None])[1], t0=e.get('t'), t1=e.get('t'),
                         looks=[], temple=[], shops=[], nrec=0)
                visits.append(V)
                continue
            t = BOX.sub(' ', e.get('x', ''))
            V['nrec'] += 1
            if V['loc'] is None and e.get('loc'):
                V['loc'] = e['loc']; V['d'] = e.get('d')
            if V['t0'] is None:
                V['t0'] = e['t']
            V['t1'] = e['t']
            ml = LOOK.search(t)
            if ml and e.get('hero'):
                V['looks'].append((e['t'], tuple(e['hero']), ml.group(2), ml.group(3), ml.group(1)))
            for nm, rx in TEMPLE:
                if rx.search(t):
                    V['temple'].append((e['t'], nm))
            ms = SHOP.search(t)
            if ms:
                V['shops'].append((e['t'], ms.group(1) + "'s " + ms.group(2)))
            mk = KILL.search(t)
            if mk:
                kills.append((e['t'], vi, mk.group(1)))
            mp = PROMPT.search(t)
            if mp:
                prompt = (mp.group(1), e['t'])
            elif INVPROMPT.search(t):
                prompt = ('(from inventory)', e['t'])
            if CONSUME.search(t):
                sig = e['t']
                if sig in seen:
                    continue
                seen.add(sig)
                # altar cell: modal hero over the consume records of this turn
                hs = []
                j = i
                while j < len(M) and j < i + 6:
                    z = M[j]
                    if z['k'] == 'm' and z['t'] == e['t'] and CONSUME.search(BOX.sub(' ', z.get('x', ''))) and z.get('hero'):
                        hs.append(tuple(z['hero']))
                    j += 1
                pos = collections.Counter(hs).most_common(1)[0][0] if hs else (tuple(e['hero']) if e.get('hero') else None)
                res = {}
                for z in M[i:i + 14]:
                    if z['k'] != 'm' or z['t'] - e['t'] > 3:
                        continue
                    tz = BOX.sub(' ', z.get('x', ''))
                    for nm, rx in RES:
                        mm = rx.search(tz)
                        if mm and nm not in res:
                            res[nm] = mm.groups() if mm.groups() else True
                # priest hostile after a conversion?
                hit = None
                if 'conv_up' in res:
                    for z in M[i:i + 400]:
                        if z['k'] != 'm' or z['t'] - e['t'] > 80:
                            continue
                        if PRIEST_HIT.search(BOX.sub(' ', z.get('x', ''))):
                            hit = z['t'] - e['t']; break
                kl = [(e['t'] - kt, kn) for kt, kv, kn in kills if kv == vi and 0 <= e['t'] - kt <= 60]
                fo.write(json.dumps(dict(game=name, start=start, kind=k, role=r['role'], race=r['race'], align0=r['align0'], align=r['align'],
                                         file=base, vi=vi, t=e['t'], d=e.get('d'), loc=e.get('loc'), xl=e.get('xl'), hp=e.get('hp'), mhp=e.get('mhp'),
                                         pos=pos, corpse=prompt[0] if prompt and 0 <= e['t'] - prompt[1] <= 4 else None,
                                         kill_lag=(min(kl)[0] if kl else None), kill_name=(min(kl)[1] if kl else None),
                                         res={a: b for a, b in res.items()}, priest_hit=hit, ctx=t[:120])) + '\n')
        for V in visits:
            if V['nrec'] == 0 and not V['looks']:
                continue
            fv.write(json.dumps(V) + '\n')
print('pieces', npieces)
