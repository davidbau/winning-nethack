#!/usr/bin/env python3
"""Pets and food scan of ttyrec pieces.  usage: petsfood_scan.py OUT.jsonl file.ttyrec ...
One json line per piece: firstT, lastT, observed turns per stage x Dlvl band, event occurrences [T, Dlvl, XL] per event,
text counters (what the pet ate, what was killed, what corpse the hero ate).  Everything is inferred from screens (output only).
Identical (event, turn, text) hits are counted once (the tty redraws the top line)."""
import re, sys, json, collections, struct
ESC = re.compile(rb'\x1b\[[0-9;?]*[A-Za-z]|\x1b[()][A-Z0-9]|\x1b[=>78]|[\x0e\x0f\x08]')
def read(path):
    d = open(path, 'rb').read(); i = 0; out = []
    while i + 12 <= len(d):
        s, u, l = struct.unpack_from('<III', d, i); i += 12
        out.append(d[i:i + l]); i += l
    t = ESC.sub(b'|', b''.join(out))
    cut = [t.find(x) for x in (b'You die...', b'Do you want your possessions identified', b'You ascend to the status', b'You escaped the dungeon')]
    cut = [c for c in cut if c >= 0]
    return t[:min(cut)] if cut else t
PET = rb'(?:Your [a-z][a-z -]*?|[A-Z][a-z]{2,12})'
EV = collections.OrderedDict([
 ('mon_kill', rb'The (?P<mk>[a-z][a-z -]{1,30}?) is (?:killed|destroyed)!'),
 ('pet_dead_seen', rb'Your [a-z][a-z -]*? is (?:killed|destroyed)!'),
 ('sad', rb'You have a sad feeling for a moment'),
 ('shriek', rb'You hear the shrieks of anguish|You murderer!'),
 ('hero_kill', rb'You (?:kill|destroy) (?:the |it|an? )'),
 ('pet_eat', PET + rb' (?:devours|eats) (?:an? |the |\d+ )?(?P<pe>[^|.!]{2,40})\.'),
 ('pet_grow', rb'(?:Your [a-z][a-z -]*?|[A-Z][a-z]{2,12}|[a-z][a-z -]*?) grows up into an? (?P<pg>[a-z][a-z -]{2,30})\.'),
 ('swap', rb'You swap places with (?P<sw>your [a-z][a-z -]{2,30}|[A-Z][a-z]{2,12})'),
 ('mount', rb'You mount '),
 ('saddle', rb'You put the saddle on '),
 ('hungry', rb'You (?:are beginning to feel|feel) hungry'),
 ('weak', rb'You (?:are beginning to feel|feel) weak|(?:Wizard|Valkyrie|Elf) needs food, badly'),
 ('faint', rb'You faint from lack of food'),
 ('corpse', rb'This (?P<ce>[a-z][a-z -]{1,30}?) corpse (?:tastes|is) '),
 ('eat_finish', rb'You finish eating (?:the |an? |your )?(?P<fe>[a-z][a-z -]{2,40})\.'),
 ('eat_prompt', rb'What do you want to eat\? \['),
 ('eat_floor', rb'There (?:is|are) [^|]{3,60} here; eat (?:it|one)\?'),
 ('tin_open', rb'You succeed in opening the tin'),
 ('tainted', rb'Ulch - that [a-z -]{2,30} was tainted'),
 ('rotten', rb'Blecch!  Rotten food'),
 ('cannibal', rb'You cannibal'),
 ('dogfood', rb'Yak - dog food'),
 ('sick', rb'You feel deathly sick'),
 ('bought_food', rb'You bought (?P<bf>[^|]{3,60}?) for \d+ gold piece'),
])
RX = re.compile(b'|'.join(b'(?P<%s>%s)' % (k.encode(), v) for k, v in EV.items()) +
                rb'|(?P<T> T:(?P<Tn>\d+))|(?P<D>Dlvl:(?P<Dn>\d+))|(?P<X>Xp:(?P<Xn>\d+))|(?P<S>\|(?P<Sn>Hungry|Weak|Fainting|Satiated)(?![A-Za-z]))')
STAGES = [(0, 2000), (2000, 5000), (5000, 15000), (15000, 30000), (30000, 10 ** 9)]
def band(d):
    if d is None: return 'x'
    return '1-4' if d < 5 else '5-9' if d < 10 else '10-14' if d < 15 else '15+'
def sidx(T):
    for i, (a, b) in enumerate(STAGES):
        if a <= T < b: return i
GROUPS = {'mon_kill': 'mk', 'pet_eat': 'pe', 'pet_grow': 'pg', 'swap': 'sw', 'corpse': 'ce', 'eat_finish': 'fe', 'bought_food': 'bf'}
def scan(path):
    t = read(path)
    T = D = Xp = None; firstT = None
    occ = collections.defaultdict(list); txt = collections.defaultdict(collections.Counter)
    turns = collections.defaultdict(int); seen = set(); status = []
    for m in RX.finditer(t):
        k = m.lastgroup
        if m.group('T'):
            n = int(m.group('Tn'))
            if T is None or (T <= n <= T + 3000):
                if T is not None and n > T:
                    a, b = T, n
                    for i, (lo, hi) in enumerate(STAGES):
                        s, e = max(a, lo), min(b, hi)
                        if e > s: turns['%d|%s' % (i, band(D))] += e - s
                T = n
                if firstT is None: firstT = n
            continue
        if m.group('D'):
            n = int(m.group('Dn'))
            if 1 <= n <= 60: D = n
            continue
        if m.group('X'): Xp = int(m.group('Xn')); continue
        if m.group('S'):
            if T is not None and (not status or status[-1][1] != m.group('Sn').decode()): status.append([T, m.group('Sn').decode()])
            continue
        if T is None: continue
        s = m.group(0)
        key = (k, T, s)
        if key in seen: continue
        seen.add(key)
        g = GROUPS.get(k)
        tx = m.group(g).decode('latin1') if g and m.group(g) else None
        if len(occ[k]) < 400: occ[k].append([T, D, Xp, tx] if tx else [T, D, Xp])
        if tx: txt[k][tx] += 1
    return {'file': path.split('/')[-1], 'firstT': firstT, 'lastT': T, 'turns': dict(turns),
            'occ': {k: v for k, v in occ.items()}, 'txt': {k: dict(v) for k, v in txt.items()}, 'status': status[:60]}
if __name__ == '__main__':
    with open(sys.argv[1], 'a') as o:
        for p in sys.argv[2:]:
            try:
                r = scan(p)
                if r: o.write(json.dumps(r) + '\n'); o.flush()
            except Exception as e: sys.stderr.write('ERR %s %r\n' % (p, e))
