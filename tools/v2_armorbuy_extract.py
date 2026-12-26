#!/usr/bin/env python3
# v2 copy of armorbuy_extract.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Per-game armor-related message events from the raw message tables.
usage: armorbuy_extract.py VOCAB.json OUTDIR NPROC
Reads ~/nao/events/raw/*.jsonl (pieces) and the cohort in ~/nao/events/gold/games/*.json (kind asc/near).
Writes OUTDIR/<name>-<start>.json: {'name','start','kind','events':[...]} sorted by turn.
Event: {ev, t, d, xl, loc, hero, pets:[[dx,dy],...], ...fields}
"""
import os, sys, re, json, glob, collections, multiprocessing
VOC = json.load(open(sys.argv[1])); OUT = sys.argv[2]; NP = int(sys.argv[3])
RAW = os.path.expanduser('~/nao/events/v2/rawNs'); GAMES = os.path.expanduser('~/nao/events/v2/gold/games')
names = sorted({o['name'] for o in VOC} | {o['desc'] for o in VOC if o['desc']}, key=len, reverse=True)
GEN = r'boots|shoes|gloves|gauntlets|cloak|helmet|helm|shield|\bmail\b|armor|shirt|\brobe\b|wrapping|\bcape\b|\bcope\b|\bhat\b|\bcap\b|dragon scale|mithril|piece of cloth|\bpall\b|mantelet|\bapron\b|smock|jacket|dented pot|fedora|coat\b'
ARM = re.compile('|'.join(re.escape(n) for n in names) + '|' + GEN, re.I)
SLOT = {}
for o in VOC:
    SLOT[o['name'].lower()] = o['slot']
    if o['desc']: SLOT[o['desc'].lower()] = o['slot']
GENSLOT = [('boots', r'boots|shoes'), ('gloves', r'gloves|gauntlets'), ('cloak', r'cloak|\brobe\b|wrapping|\bcape\b|\bcope\b|piece of cloth|\bpall\b|mantelet|\bapron\b|smock'),
           ('helm', r'helmet|\bhelm\b|\bhat\b|\bcap\b|dented pot|fedora'), ('shield', r'shield'), ('shirt', r'shirt'),
           ('body', r'dragon scale|mithril|\bmail\b|armor|jacket|coat\b')]
def slot_of(txt):
    t = txt.lower()
    for n in sorted(SLOT, key=len, reverse=True):
        if n in t: return SLOT[n]
    for s, p in GENSLOT:
        if re.search(p, t): return s
    return None
R_PICK = re.compile(r'^([a-zA-Z]) - (.+?)\.?$')
R_QUOTE = re.compile(r'(?:You see here|You feel here|There is|There are) (.+?) \((?:for sale|unpaid), (\d+) zorkmids?\)')
R_BOUGHT = re.compile(r'You bought (.+?) for (\d+) gold pieces?')
R_SOLD = re.compile(r'You sold (.+?) for (\d+) gold pieces?')
R_OFFER = re.compile(r'offers? (\d+) gold pieces? for your (.+?)\.(?:\s*Sell|$)')
R_WEAR = re.compile(r'You are now wearing (.+?)\.')
R_OFF = re.compile(r'You (?:finish taking off your|were wearing) (.+?)\.')
R_STUCK = re.compile(r"You can't\.\s+(They are|It is) cursed")
R_STUCK2 = re.compile(r"(They are|It is) cursed")
R_DROP = re.compile(r'^You drop (.+?)\.?$')
R_PETV = re.compile(r'^(.+?) (picks up|drops) (.+?)\.$')
R_RELUCT = re.compile(r'^(.+?) (?:steps|moves|walks|flies|swims) reluctantly (onto|over) (.+?)\.$')
R_FLASH = re.compile(r'There is an? (amber|black) flash as (.+?) hits? the altar')
R_GREET = re.compile(r'Welcome( again)? to ([\w\' .-]+?)!')
R_STOLE = re.compile(r'You stole|You owe|Please pay|angry|robbed|Be careful')
R_CALL = re.compile(r'^(?:Call|Name) ')
R_ALTAROK = re.compile(r'^(.+?) lands? on the altar')
def petcells(nb):
    return [[c[3], c[4]] for c in (nb or []) if c[0] in 'dfu' and c[2] == 'r' and abs(c[3]) <= 6 and abs(c[4]) <= 6]
def game_files():
    G = {}
    for f in glob.glob(GAMES + '/*.json'):
        d = json.load(open(f)); G[(d['name'], str(d['start']))] = 'ascended' if d['kind'] in ('asc', 'ascended') else 'near'
    files = collections.defaultdict(list)
    for f in glob.glob(RAW + '/*.jsonl'):
        m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
        if m and (m.group(1), m.group(2)) in G: files[(m.group(1), m.group(2))].append(f)
    return G, files
def do(args):
    g, fs, kind = args
    outp = os.path.join(OUT, '%s-%s.json' % g)
    if os.path.exists(outp): return 0
    evs = []; seen = set(); anyhi = False; prevx = ''
    base_n = base_adj = base_near = 0; dany = dany_adj = dany_near = 0; hlseen = False
    for f in sorted(fs):
        for l in open(f):
            try: r = json.loads(l)
            except Exception: continue
            k = r.get('k')
            if k == 'L':
                if r.get('t') is not None: evs.append({'ev': 'level', 't': r['t'], 'to': r.get('to')})
                continue
            if k != 'm' or r.get('t') is None: continue
            x = re.sub(r'^\W+', '', r['x']).strip(); t = r['t']
            px = prevx; prevx = x   # records are single messages now: "You can't." and "It is cursed." arrive as two records
            key = (t, x)
            if key in seen: continue
            seen.add(key)
            pets = petcells(r.get('nb'))
            if pets: hlseen = True
            base_n += 1
            if any(abs(a) <= 1 and abs(b) <= 1 for a, b in pets): base_adj += 1
            if any(abs(a) <= 3 and abs(b) <= 3 for a, b in pets): base_near += 1
            base = {'t': t, 'd': r.get('d'), 'xl': r.get('xl'), 'loc': r.get('loc'), 'hero': r.get('hero'), 'pets': pets}
            m = R_GREET.search(x)
            if m: evs.append(dict(base, ev='greet', shop=m.group(2))); continue
            m = R_RELUCT.match(x)
            if m: evs.append(dict(base, ev='reluct', subj=m.group(1), item=m.group(3), arm=bool(ARM.search(m.group(3))))); continue
            m = R_FLASH.search(x)
            if m: evs.append(dict(base, ev='flash', color=m.group(1), item=m.group(2), arm=bool(ARM.search(m.group(2))))); continue
            m = R_PETV.match(x)
            if m and ARM.search(m.group(3)) and not m.group(1).startswith('You'):
                evs.append(dict(base, ev='petpick' if m.group(2) == 'picks up' else 'petdrop', subj=m.group(1), item=m.group(3))); continue
            m = R_ALTAROK.match(x)
            if m and ARM.search(m.group(1)): evs.append(dict(base, ev='altarok', item=m.group(1))); continue
            m = R_BOUGHT.search(x)
            if m and ARM.search(m.group(1)): evs.append(dict(base, ev='bought', item=m.group(1), amt=int(m.group(2)))); continue
            m = R_SOLD.search(x)
            if m and ARM.search(m.group(1)): evs.append(dict(base, ev='sold', item=m.group(1), amt=int(m.group(2)))); continue
            m = R_OFFER.search(x)
            if m and ARM.search(m.group(2)): evs.append(dict(base, ev='offer', item=m.group(2), amt=int(m.group(1)))); continue
            m = R_WEAR.search(x)
            if m: evs.append(dict(base, ev='wear', item=m.group(1))); continue
            m = R_OFF.search(x)
            if m: evs.append(dict(base, ev='off', item=m.group(1))); continue
            if R_STUCK.search(x) or (R_STUCK2.match(x) and px.startswith("You can't")): evs.append(dict(base, ev='stuck')); continue
            m = R_DROP.match(x)
            if m:
                dany += 1
                if any(abs(a) <= 1 and abs(b) <= 1 for a, b in pets): dany_adj += 1
                if any(abs(a) <= 3 and abs(b) <= 3 for a, b in pets): dany_near += 1
            if m and ARM.search(m.group(1)): evs.append(dict(base, ev='drop', item=m.group(1))); continue
            m = R_QUOTE.search(x)
            if m and ARM.search(m.group(1)): evs.append(dict(base, ev='quote', item=m.group(1), amt=int(m.group(2)), unpaid='unpaid' in x)); continue
            m = R_PICK.match(x)
            if m and ARM.search(m.group(2)) and len(x) < 160:
                it = m.group(2)
                evs.append(dict(base, ev='pick', letter=m.group(1), item=it, unpaid='unpaid' in it, worn='being worn' in it)); continue
            if R_STOLE.search(x): evs.append(dict(base, ev='shk', x=x[:100]))
    evs.sort(key=lambda e: e['t'])
    json.dump({'name': g[0], 'start': g[1], 'kind': kind, 'hl': hlseen, 'base': [base_n, base_adj, base_near, dany, dany_adj, dany_near], 'events': evs}, open(outp, 'w'), separators=(',', ':'))
    return len(evs)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    G, files = game_files()
    jobs = [(g, fs, G[g]) for g, fs in files.items()]
    print(len(jobs), 'games', flush=True)
    with multiprocessing.Pool(NP) as p:
        n = 0
        for i, c in enumerate(p.imap_unordered(do, jobs)):
            n += c
            if i % 100 == 0: print(i, n, flush=True)
    print('done', n)
