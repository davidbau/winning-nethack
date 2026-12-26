#!/usr/bin/env python3
"""Elbereth engraving scan over ttyrec pieces, using the 'Elb' prefix of the typed text.
usage: elb2_scan.py OUT.jsonl file.ttyrec ...      (runs on quadro)

A ttyrec has no keystrokes.  The engrave text prompt ('What do you want to write in the dust here?')
is followed on screen by the typed letters, each echoed with cursor moves, so the raw text reads
'E|||l|||b|||e|||r|||e|||t|||h'.  Remove the '|' separators and the text starts with 'Elb' when the hero
typed Elbereth (or a misspelling).  One record per piece: observed turns per window x Dlvl band,
engrave events with the state at the prompt, plus corroboration (reads of the engraving, 'turns to flee',
prayers)."""
import re, sys, json, collections
sys.path.insert(0, '/share/u/davidbau/nao/events/early')
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from cmds_scan import read

W = [(0, 5000), (5000, 10000), (10000, 15000), (15000, 30000), (30000, 10 ** 9)]
WN = ['0-5k', '5-10k', '10-15k', '15-30k', '30k+']

def band(d):
    if d is None: return 'x'
    return '1-4' if d < 5 else '5-9' if d < 10 else '10-14' if d < 15 else '15-19' if d < 20 else '20-25' if d < 26 else '26+'

def widx(T):
    for i, (a, b) in enumerate(W):
        if a <= T < b: return i

RX = re.compile(
    rb'(?P<P>What do you want to (?P<pverb>(?:write|engrave|burn|melt|scribble|scrawl|add)[a-z ]*?) the (?P<ploc>[a-z ]{3,12}?) here\?)'
    rb'|(?P<MED>You (?P<mverb>(?:write|engrave|burn|melt|scribble|scrawl|add to)[a-z ]*?) the (?P<mloc>[a-z ]{3,12}?) with (?P<tool>[^.|]{3,70}?)\.)'
    rb'|(?P<READ>You read: "Elbereth")'
    rb'|(?P<FLEE> turns? to flee\.)'
    rb'|(?P<ADDQ>Do you want to add to the current engraving\?)'
    rb'|(?P<WIPE>You wipe out the message that was (?:written|engraved|burned|scrawled)[^.|]{0,20} here)'
    rb'|(?P<PRAY>You begin praying to)'
    rb'|(?P<T> T:(?P<Tn>\d+))|(?P<D>Dlvl:(?P<Dn>\d+))|(?P<X>Xp:(?P<Xn>\d+))|(?P<A>AC:(?P<An>-?\d+))|(?P<H>HP:(?P<Hn>\d+))|(?P<M>\((?P<Mn>\d+)\) Pw)')
STRIP = re.compile(rb'[|\r\n\x00-\x1f]')

def medium(pverb):
    v = pverb.decode('latin1')
    if v.startswith('add'):
        return ('dust' if 'writing' in v else 'engrave' if 'engraving' in v else 'burn' if ('burned' in v or 'melted' in v) else
                'marker' if 'graffiti' in v else 'blood' if 'scrawl' in v else 'other')
    return ('dust' if v.startswith('write in') else 'engrave' if v.startswith('engrave') else 'burn' if v.startswith(('burn', 'melt'))
            else 'marker' if v.startswith('scribble') else 'blood' if v.startswith('scrawl') else 'other')

def scan(path):
    t = read(path)
    T = D = Xp = AC = HP = MHP = None; firstT = None
    turns = collections.defaultdict(int); ev = []; flee = []; rd = []; pray = []; nprompt = 0; addq = 0; wipe = 0
    tool = None; toolpos = -10 ** 9
    for m in RX.finditer(t):
        k = m.lastgroup
        if m.group('T'):
            n = int(m.group('Tn'))
            if T is None or (T <= n <= T + 3000):
                if T is not None and n > T:
                    a, b = T, n
                    for i, (lo, hi) in enumerate(W):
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
        if m.group('A'): AC = int(m.group('An')); continue
        if m.group('H'): HP = int(m.group('Hn')); continue
        if m.group('M'): MHP = int(m.group('Mn')); continue
        if T is None: continue
        if m.group('MED'):
            tool = m.group('tool').decode('latin1'); toolpos = m.start(); continue
        if m.group('P'):
            nprompt += 1
            raw = t[m.end():m.end() + 200]
            typed = STRIP.sub(b'', raw).lstrip()
            mm = re.match(rb'elb', typed, re.I)
            if not mm: continue
            full = typed[:8].lower() == b'elbereth'
            canc = b'Never mind' in typed[:40]
            ev.append([T, D, Xp, HP, MHP, AC, medium(m.group('pverb')), tool if m.start() - toolpos < 600 else None,
                       1 if full else 0, 1 if canc else 0, typed[:24].decode('latin1')])
        elif m.group('READ'): rd.append(T)
        elif m.group('FLEE'): flee.append(T)
        elif m.group('ADDQ'): addq += 1
        elif m.group('WIPE'): wipe += 1
        elif m.group('PRAY'): pray.append([T, D, HP, MHP])
    return {'file': path.split('/')[-1], 'firstT': firstT, 'lastT': T, 'turns': turns, 'ev': ev, 'flee': flee, 'read': rd,
            'pray': pray, 'nprompt': nprompt, 'addq': addq, 'wipe': wipe}

if __name__ == '__main__':
    with open(sys.argv[1], 'a') as o:
        for p in sys.argv[2:]:
            try:
                r = scan(p)
                if r: o.write(json.dumps(r) + '\n'); o.flush()
            except Exception as e: sys.stderr.write('ERR %s %r\n' % (p, e))
