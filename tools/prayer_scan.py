#!/usr/bin/env python3
"""Prayer and Luck scan over ttyrec pieces.  usage: prayer_scan.py OUT.jsonl labels.json SHARD NSHARD
(runs on quadro; labels.json = [path, group, account, game, role] as in ~/nao/events/cmds/labels.json)

One record per piece: observed turns per window x Dlvl band, prayer events with the state at the prompt
(T, Dlvl, XL, HP, max HP, hunger state inferred from messages) and the outcome parsed from the text that
follows 'You begin praying to X.', plus counts of Luck-related messages.  A ttyrec has no keystrokes, so
everything is read from the screen text; end-of-game disclosure is cut (cmds_scan.read)."""
import re, sys, json, collections
sys.path.insert(0, '/share/u/davidbau/nao/events/early')
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from cmds_scan import read

W = [(0, 5000), (5000, 10000), (10000, 15000), (15000, 30000), (30000, 10 ** 9)]

def band(d):
    if d is None: return 'x'
    return '1-4' if d < 5 else '5-9' if d < 10 else '10-14' if d < 15 else '15-19' if d < 20 else '20-25' if d < 26 else '26+'

# hunger state machine from messages (status-line token position is not reliable in a raw stream)
HUNG = [(re.compile(rb'You are beginning to feel hungry'), 'H'), (re.compile(rb'You are beginning to feel weak'), 'W'),
        (re.compile(rb'You faint from lack of food'), 'F'), (re.compile(rb'You are getting extremely hungry'), 'H')]
CLEAR = re.compile(rb'You finish eating|hits the spot|You finish your|stomach feels content|You feel less hungry|This satisfies|You are no longer (?:hungry|weak)|You have a feeling of (?:satiety)')

OUTS = collections.OrderedDict([
 ('shimmer', rb'You are surrounded by a shimmering light'),
 ('well_pleased', rb'You feel that [A-Z][a-z]+ is well-pleased'),
 ('pleased', rb'You feel that [A-Z][a-z]+ is pleased'),
 ('satisfied', rb'You feel that [A-Z][a-z]+ is satisfied'),
 ('displeased', rb'You feel that [A-Z][a-z]+ is displeased'),
 ('relearn', rb'Thou must relearn thy lessons'),
 ('angered', rb'Thou hast angered me'),
 ('black_glow', rb'[Aa] black glow surrounds you'),
 ('minion', rb'Then die, (?:mortal|creature)'),
 ('fry', rb'You (?:fry to a crisp|disintegrate into a pile of dust)'),
 ('gehennom', rb"Since you are in Gehennom, [A-Z][a-z]+ can't help you"),
 ('fix_hp', rb'You feel much better'),
 ('fix_hunger', rb'stomach feels content'),
 ('fix_sick', rb'You feel better\.'),
 ('fix_stone', rb'You feel more limber'),
 ('fix_slime', rb'The slime disappears'),
 ('fix_strangle', rb'Your amulet vanishes'),
 ('fix_poison', rb'You feel in good health again|There\'s a tiger in your tank'),
 ('fix_blind', rb'Your eyes? feels? better|can hear again'),
 ('fix_minor', rb'Your chain disappears|Looks like you are back in Kansas|You feel (?:a bit )?less (?:stunned|confused)|legs feel (?:somewhat )?better|You can breathe again'),
 ('fix_cursed', rb'softly glows? (?:amber|with an amber)|softly glow[a-z]* amber'),
 ('fix_str', rb'You feel stronger|Your strength returns'),
 ('golden', rb'You are surrounded by a golden glow'),
 ('blue_aura', rb'You are surrounded by a light blue aura|You feel the power of'),
 ('weapon_glow', rb'(?:weapon|sword|blade|axe|dagger|katana|saber|spear|mace|hammer|lance|bow|club)[^|]{0,30}softly glows?'),
 ('gift', rb'and thus I grant thee the gift of ([A-Za-z ]+)'),
 ('tune_hint', rb'To enter the castle, thou must play the right tune'),
 ('tune_music', rb'You hear a divine music'),
 ('crown', rb'I crown thee|Envoy of Balance|Thou art chosen to'),
 ('spell_gift', rb'spellbook appears? (?:at|beneath) your|A spellbook'),
 ('altar_pot', rb'potions? on the altar glows? (?:light blue|black)'),
 ('finish', rb'You finish your prayer'),
])
LUCK = collections.OrderedDict([
 ('full_moon', rb'You are lucky!  Full moon tonight'), ('new_moon', rb'Be careful!  New moon tonight'),
 ('friday13', rb'Watch out!  Bad things can happen on Friday the 13th'),
 ('murderer', rb'You murderer!'), ('hear_shrieks', rb'You hear the shrieks of anguish'),
 ('clover', rb'You glimpse a four-leaf clover'), ('hopeful', rb'You have a hopeful feeling'),
 ('reconcile', rb'You have a feeling of reconciliation'),
 ('sac_flash', rb'Your sacrifice (?:is consumed in a (?:flash of light|plume of smoke|burst of flame))'),
 ('sac_reject', rb'Your sacrifice is rejected'),
 ('gift_art', rb'Thou hast pleased me with thy devotion'),
 ('pray_confirm', rb'Are you sure you want to pray\?'),
])
RX = re.compile(
    rb'(?P<BEGIN>You begin praying to (?P<god>[A-Z][A-Za-z ]+?)\.)'
    + b''.join(rb'|(?P<L_%s>%s)' % (k.encode(), v) for k, v in LUCK.items())
    + b''.join(rb'|(?P<H_%d>%s)' % (i, h.pattern) for i, (h, _) in enumerate(HUNG))
    + rb'|(?P<CLR>%s)' % CLEAR.pattern
    + rb'|(?P<T> T:(?P<Tn>\d+))|(?P<D>Dlvl:(?P<Dn>\d+))|(?P<X>Xp:(?P<Xn>\d+))|(?P<A>AC:(?P<An>-?\d+))|(?P<HP>HP:(?P<Hn>\d+)(?:[ |]*\((?P<Mn>\d+)\))?)|(?P<ST>T:\d+[ |]*(?P<sttok>Hungry|Weak|Fainting|Fainted|Satiated))')
OX = {k: re.compile(v) for k, v in OUTS.items()}
GOD_TAIL = 3500

def scan(path):
    t = read(path)
    T = D = Xp = HP = MHP = AC = None; firstT = lastT = None
    hs = ''
    turns = collections.defaultdict(int); luck = collections.Counter(); prayers = []; luckseen = set()
    raw = []; lastbegin = None; lastgod = None; confirm = False
    for m in RX.finditer(t):
        k = m.lastgroup
        if m.group('T'):
            n = int(m.group('Tn'))
            if T is None or (T <= n <= T + 3000):
                if T is not None and n > T:
                    for i, (lo, hi) in enumerate(W):
                        s, e = max(T, lo), min(n, hi)
                        if e > s: turns['%d|%s' % (i, band(D))] += e - s
                T = n; lastT = n
                if firstT is None: firstT = n
            continue
        if m.group('D'):
            n = int(m.group('Dn'))
            if 1 <= n <= 60: D = n
            continue
        if m.group('X'): Xp = int(m.group('Xn')); continue
        if m.group('A'): AC = int(m.group('An')); continue
        if m.group('HP'):
            HP = int(m.group('Hn'))
            if m.group('Mn'): MHP = int(m.group('Mn'))
            if raw and 'HPa' not in raw[-1] and T >= raw[-1]['T'] + 3 and T <= raw[-1]['T'] + 40:
                raw[-1]['HPa'] = HP; raw[-1]['MHPa'] = MHP
            continue
        if m.group('ST'):
            tk = m.group('sttok').decode()
            hs = 'H' if tk == 'Hungry' else 'W' if tk == 'Weak' else 'F' if tk.startswith('Faint') else ''
            continue
        if T is None: continue
        if m.group('CLR'): hs = ''; continue
        hit = False
        for i, (_, st) in enumerate(HUNG):
            if m.group('H_%d' % i): hs = st; hit = True; break
        if hit: continue
        if m.group('BEGIN'):
            if lastbegin is not None and not confirm and T - lastbegin <= 40 and m.group('god').decode('latin1') == lastgod:
                continue     # the same message re-drawn on later frames (a real second prayer has its own 'Are you sure' prompt)
            lastbegin = T; lastgod = m.group('god').decode('latin1'); confirm = False
            raw.append({'pos': m.end(), 'T': T, 'D': D, 'XL': Xp, 'HP': HP, 'MHP': MHP, 'AC': AC, 'hs': hs, 'god': lastgod})
            continue
        for lk in LUCK:
            if m.group('L_' + lk):
                if lk == 'pray_confirm': confirm = True
                if (lk, T) not in luckseen:
                    luckseen.add((lk, T)); luck[lk] += 1
                break
    for i, b in enumerate(raw):
        end = min(b['pos'] + GOD_TAIL, raw[i + 1]['pos'] - 40 if i + 1 < len(raw) else 10 ** 12)
        fin = t.find(b'You finish your prayer', b['pos'], end)
        if fin >= 0: end = min(end, fin + 900)
        tail = t[b['pos']:end]
        outs = {}
        for ok, orx in OX.items():
            mm = orx.search(tail)
            if mm: outs[ok] = mm.group(1).decode('latin1') if ok == 'gift' else 1
        clean = re.sub(rb'\s+', b' ', re.sub(rb'\|+', b' ', tail))[:700].decode('latin1')
        prayers.append({k: v for k, v in b.items() if k != 'pos'} | {'out': outs, 'tail': clean})
    return {'turns': dict(turns), 'firstT': firstT, 'lastT': lastT, 'prayers': prayers, 'luck': dict(luck)}

if __name__ == '__main__':
    out, labf, shard, nsh = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    L = json.load(open(labf))
    with open(out, 'w') as f:
        for i, (p, g, acct, game, role) in enumerate(L):
            if i % nsh != shard: continue
            try:
                r = scan(p)
            except Exception as e:
                sys.stderr.write('ERR %s %s\n' % (p, e)); continue
            r.update({'file': p.split('/')[-1], 'group': g, 'acct': acct, 'game': game, 'role': role})
            f.write(json.dumps(r) + '\n'); f.flush()
