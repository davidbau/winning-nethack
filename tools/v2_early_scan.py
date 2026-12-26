#!/usr/bin/env python3
"""Early-game scan (first 15,000 turns) of ttyrec pieces. usage: early_scan.py OUT.jsonl file.ttyrec ...
One json line per piece: observed turns per window x Dlvl band, event counts per window x band, first-event turns,
checkpoints (XL, Dlvl, HP, AC) at 2k/5k/10k/15k, prayer records.  Keystrokes are not recorded; all inferred from screens."""
import re, sys, json, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from v2_cmds_scan import read, SIG
W = [(0, 2000), (2000, 5000), (5000, 10000), (10000, 15000)]
CK = [2000, 5000, 10000, 15000]
EXTRA = collections.OrderedDict([
 ('engrave_dust', rb'What do you want to write in the dust here\?'),
 ('engrave_elb', rb'(?:write in the dust|engrave) [^|]*\|*[^|]{0,30}Elbereth'),
 ('elb_read', rb'You read: "Elbereth"'),
 ('pray_begin', rb'You begin praying to'),
 ('shop_enter', rb'Welcome to [^|"]{2,40}\'s [a-z ]+!'),
 ('bought', rb'You bought [^|]{3,60} for \d+ gold piece'),
 ('sold', rb'You sold [^|]{3,60} for \d+ gold piece'),
 ('petdeath', rb'You have a sad feeling for a moment|You hear the shrieks of anguish|You murderer!'),
 ('gray_see', rb'(?:a|an|\d+) gray stones?\b'),
 ('gray_pick', rb'[a-zA-Z] - (?:a|an|\d+) (?:uncursed |blessed |cursed )?gray stones?\b'),
 ('gray_stuck', rb'For some reason, you cannot (?:drop|release)'),
 ('temple', rb'You have a (?:strange )?forbidding feeling|You experience a strange sense of peace|You have a (?:strange )?forbidding|Pilgrim, you enter a sacred place|You have a sense of peace'),
 ('izchak', rb"Izchak"),
 ('altar_look', rb'There is an altar to [^|]{2,40}here'),
 ('offer', rb'Your sacrifice (?:is consumed in a flash of light|is rejected)|You have a hopeful feeling|You have a feeling of reconciliation|You glimpse a four-leaf clover|You have a feeling of hopefulness'),
 ('gift', rb'Thou hast pleased me with thy devotion|From the murky depths, a hand reaches up'),
 ('holy_altar', rb'potions? on the altar glows? light blue for a moment'),
 ('hw_dip', rb'potions? of (?:water )?glows? with a light blue aura'),
 ('marker_write', rb'What type of scroll do you want to write\?'),
 ('fountain_quaff', rb'Drink from the fountain\? \[yn\]'),
 ('fountain_dip', rb'Dip [^|]{0,40} into the fountain\?'),
 ('corpse_eat', rb'This (?P<corp>[a-z][a-z -]{1,30}?) corpse tastes'),
 ('hungry_msg', rb'You are beginning to feel hungry'),
 ('weak_msg', rb'You are beginning to feel weak'),
 ('faint_msg', rb'You faint from lack of food'),
 ('find_hidden', rb'You find a hidden (?:door|passage)'),
 ('dig', rb'You (?:dig a pit|dig a hole|start digging|loosen a rock)'),
 ('kill', rb'You (?:kill|destroy) (?:the|it)'),
 ('eat_done', rb'You finish eating|hits the spot|You finish your'),
 ('pray_good', rb'You feel that [A-Z][a-z]+ is (?:well-pleased|satisfied|pleased)|You feel a hopeful feeling|You feel much better|You feel a feeling of hopefulness|You are surrounded by a shimmering light'),
 ('pray_bad', rb'You feel that [A-Z][a-z]+ is displeased|Thou must relearn|Thou hast angered me|You feel guilty|You feel that [A-Z][a-z]+ is angry'),
])
ALL = collections.OrderedDict(list(SIG.items()) + list(EXTRA.items()))
RX = re.compile(b'|'.join(b'(?P<%s>%s)' % (k.encode(), v) for k, v in ALL.items()) +
                rb'|(?P<T> T:(?P<Tn>\d+))|(?P<D>Dlvl:(?P<Dn>\d+))|(?P<X>Xp:(?P<Xn>\d+))|(?P<A>AC:(?P<An>-?\d+))|(?P<H>HP:(?P<Hn>\d+))|(?P<M>\((?P<Mn>\d+)\) Pw)')
def band(d):
    if d is None: return 'x'
    return '1-4' if d < 5 else '5-9' if d < 10 else '10-14' if d < 15 else '15+'
def widx(T):
    for i, (a, b) in enumerate(W):
        if a <= T < b: return i
    return None
def scan(path):
    t = read(path)
    T = D = Xp = AC = HP = MHP = None; firstT = None; maxD = 0
    cnt = collections.defaultdict(lambda: collections.defaultdict(int))   # key -> 'w|band' -> n
    turns = collections.defaultdict(int); first = {}; ck = {}; ckd = {}
    pr = []; corp = collections.Counter(); weak_since = None
    for m in RX.finditer(t):
        k = m.lastgroup
        if m.group('T'):
            n = int(m.group('Tn'))
            if T is None or (T <= n <= T + 3000):
                if T is not None and n > T:
                    # attribute elapsed turns to windows (split at boundaries)
                    a, b = T, n
                    for i, (lo, hi) in enumerate(W):
                        s, e = max(a, lo), min(b, hi)
                        if e > s: turns['%d|%s' % (i, band(D))] += e - s
                T = n
                if firstT is None: firstT = n
                for c in CK:
                    if T >= c and c not in ck and T < c + 150:
                        ck[c] = [Xp, D, HP, MHP, AC]; ckd[c] = maxD
            if firstT is not None and firstT > 15000: return None
            continue
        if m.group('D'):
            n = int(m.group('Dn'))
            if 1 <= n <= 60: D = n; maxD = max(maxD, n)
            continue
        if m.group('X'): Xp = int(m.group('Xn')); continue
        if m.group('A'): AC = int(m.group('An')); continue
        if m.group('H'): HP = int(m.group('Hn')); continue
        if m.group('M'): MHP = int(m.group('Mn')); continue
        if T is None: continue
        w = widx(T)
        if w is None: continue
        key = '%d|%s' % (w, band(D))
        cnt[k][key] += 1
        if k not in first: first[k] = [T, D]
        if k == 'corpse_eat': corp[m.group('corp').decode('latin1')] += 1
        if k == 'weak_msg': weak_since = T
        if k == 'eat_done': weak_since = None
        if k == 'pray_begin':
            pr.append([T, D, HP, MHP, 1 if (weak_since is not None and T - weak_since < 1500) else 0])
    return {'file': path.split('/')[-1].replace('.jsonl', ''), 'firstT': firstT, 'lastT': T, 'cnt': cnt, 'turns': turns, 'first': first,
            'ck': ck, 'ckd': ckd, 'pray': pr[:12], 'corp': corp}
if __name__ == '__main__':
    with open(sys.argv[1], 'a') as o:
        for p in sys.argv[2:]:
            try:
                r = scan(p)
                if r: o.write(json.dumps(r) + '\n'); o.flush()
            except Exception as e: sys.stderr.write('ERR %s %r\n' % (p, e))
