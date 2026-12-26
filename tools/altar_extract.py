#!/usr/bin/env python3
"""Extract sacrifice (offering) events from the per-message raw tables of ascender / near-ascender recording pieces.
Verified strings (pray.c, eat.c): prompt 'There is <thing> here; sacrifice it?' (eat.c floorfood), accepted offering
'Your sacrifice is consumed in a flash of light|plume of smoke|burst of flame!' or 'Your sacrifice disappears!' (pray.c consume_offering),
results 'You have a hopeful feeling' / 'feeling of reconciliation' / 'glimpse a four-leaf clover' / 'partially absolved' / 'feeling of inadequacy' /
'seems (slightly) mollified', gift 'Use my gift wisely!', conversion 'You sense a conflict between' + 'feel the power of X increase|decrease',
'rejects your sacrifice', too-old/value 0 -> 'Nothing happens.'; altar 'There is an altar to X (lawful) here' (invent.c).
usage: altar_extract.py RAWDIR XLOG OUTDIR"""
import os, sys, json, re, glob, collections
RAW, XLOG, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
BOX = re.compile(r'[\u2500-\u257f\u2580-\u259f]')
x = {}
for line in open(XLOG, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: x[(r['name'], r['starttime'])] = r
def kind_of(r):
    a = r.get('achieveX', '')
    if r['death'] == 'ascended': return 'ascended'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20: return 'near'
    return None
CONSUME = re.compile(r'Your sacrifice (?:is consumed in an? |disappears)')
PROMPT = re.compile(r'There (?:is|are) (.{3,70}?) here; sacrifice (?:it|them)\?')
INVPROMPT = re.compile(r'What do you want to sacrifice\?')
ALTAR = re.compile(r'There is an altar to (.+?) \((lawful|neutral|chaotic|unaligned)\) here')
KILL = re.compile(r"You (?:kill|destroy|slay) (?:the |an? )?([\w' -]+?)[!.]")
RES = [('hopeful', re.compile(r'You have a hopeful feeling')), ('reconcile', re.compile(r'feeling of reconciliation')),
       ('clover', re.compile(r'four-leaf clover|brushed your')), ('absolved', re.compile(r'partially absolved')),
       ('inadequate', re.compile(r'feeling of inadequacy')), ('mollified', re.compile(r'seems (?:slightly )?mollified')),
       ('gift', re.compile(r'Use my gift wisely')),
       ('conflict', re.compile(r'sense a conflict between')), ('conv_up', re.compile(r'feel the power of .{3,30} increase')),
       ('conv_down', re.compile(r'feel the power of .{3,30} decrease')), ('rejected', re.compile(r'rejects your sacrifice')),
       ('nothing', re.compile(r'Nothing happens')), ('angered', re.compile(r'Thou hast angered me|Suffer, infidel')),
       ('repay', re.compile(r'how you repay loyalty')), ('rider', re.compile(r'You have a feeling of (?:ease|joy)|rises from the dead'))]
games = collections.defaultdict(list)
for f in glob.glob(RAW + '/*.jsonl'):
    m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
    if m: games[(m.group(1), m.group(2))].append(f)
out = open(os.path.join(OUT, 'events.jsonl'), 'w'); pieces = open(os.path.join(OUT, 'pieces.jsonl'), 'w')
for (name, start), fs in games.items():
    r = x.get((name, start)); k = r and kind_of(r)
    if not k: continue
    for f in fs:
        M = []; H = None
        for l in open(f):
            try: e = json.loads(l)
            except Exception: continue
            if e.get('k') == 'H': H = e
            elif e.get('k') == 'm' and e.get('t') is not None: M.append(e)
        if not H: continue
        M.sort(key=lambda e: e['t'])
        pieces.write(json.dumps(dict(game=name, start=start, kind=k, role=r['role'], race=r['race'], align0=r['align0'], turns=int(r['turns']),
                                    file=os.path.basename(f), first_T=H['first_T'], last_T=H['last_T'])) + '\n')
        altar = {}; prompt = None; seen = set(); kills = []
        for i, e in enumerate(M):
            t = BOX.sub(' ', e.get('x', ''))
            key = (e.get('loc'), e.get('d'))
            ma = ALTAR.search(t)
            if ma: altar[key] = (ma.group(1), ma.group(2), e['t'])
            mk = KILL.search(t)
            if mk: kills.append((e['t'], key, mk.group(1)))
            mp = PROMPT.search(t)
            if mp: prompt = (mp.group(1), e['t'], key)
            elif INVPROMPT.search(t): prompt = ('(from inventory)', e['t'], key)
            if CONSUME.search(t):
                sig = ('c', e['t'])
                if sig in seen: continue
                seen.add(sig)
                res = set()
                for z in M[i:i + 12]:
                    if z['t'] - e['t'] > 3: break
                    tz = BOX.sub(' ', z.get('x', ''))
                    for nm, rx in RES:
                        if rx.search(tz): res.add(nm)
                al = altar.get(key)
                kl = [(e['t'] - kt, kn) for kt, kk, kn in kills if kk == key and 0 <= e['t'] - kt <= 60]
                rec = dict(ev='offer', kill_lag=(min(kl)[0] if kl else None), kill_name=(min(kl)[1] if kl else None), game=name, start=start, kind=k, role=r['role'], align0=r['align0'], file=os.path.basename(f),
                           t=e['t'], d=e.get('d'), loc=e.get('loc'), xl=e.get('xl'), hp=e.get('hp'), mhp=e.get('mhp'),
                           corpse=prompt[0] if prompt and 0 <= e['t'] - prompt[1] <= 4 else None,
                           altar=al[1] if al else None, god=al[0] if al else None, res=sorted(res), ctx=t[:160])
                out.write(json.dumps(rec) + '\n')
            elif mp or INVPROMPT.search(t):
                # attempt: see what follows within 3 turns
                sig = ('p', e['t'], key)
                if sig in seen: continue
                seen.add(sig)
                follow = ' '.join(BOX.sub(' ', z.get('x', '')) for z in M[i + 1:i + 12] if z['t'] - e['t'] <= 3)
                done = bool(CONSUME.search(follow)) or bool(CONSUME.search(t))
                res = [nm for nm, rx in RES if rx.search(follow)]
                if not done:
                    al = altar.get(key)
                    out.write(json.dumps(dict(ev='attempt', amulet=bool(re.search(r'offer the Amulet', follow + t)), game=name, start=start, kind=k, role=r['role'], align0=r['align0'], file=os.path.basename(f),
                                              t=e['t'], d=e.get('d'), loc=e.get('loc'), xl=e.get('xl'), corpse=prompt[0],
                                              altar=al[1] if al else None, res=res, ctx=t[:140], follow=follow[:140])) + '\n')
print('done')
