#!/usr/bin/env python3
"""Count command/prompt signatures in raw ttyrec text, per piece, per Dlvl band.
usage: cmds_scan.py OUT.jsonl file.ttyrec ...   (one json line per file)
Keystrokes are not in a ttyrec; every key is inferred from the prompt or message it causes."""
import re, struct, sys, json, collections
ESC = re.compile(rb'\x1b\[[0-9;?]*[A-Za-z]|\x1b[()][A-Z0-9]|\x1b[=>78]|[\x0e\x0f\x08]')
SIG = collections.OrderedDict([
 ('farlook', rb'Pick a monster, object or location'),
 ('travel', rb'Where do you want to travel to\?'),
 ('overview', rb'The Dungeons of Doom: levels? \d|Dungeon Overview'),
 ('attributes', rb'Basics:'),
 ('conduct', rb'Voluntary challenges'),
 ('vanquished', rb'Vanquished creatures'),
 ('msghist', rb'Message History'),
 ('chronicle', rb'Major events'),
 ('spellmenu', rb'Currently known spells'),
 ('count', rb'Count: \d+'),
 ('annotate', rb'What do you want to call this dungeon level\?'),
 ('callmon', rb'What do you want to (?:call|name) '),
 ('whatis_slash', rb'(?:What do you want to identify|Specify unknown object by cursor|something on the map)'),
 ('autopickup_toggle', rb'Autopickup: (?:ON|OFF)'),
 ('multishot', rb'You (?:throw|shoot|fire) (?:\d+|two|three|four|five|six) [a-z]'),
 ('no_ammo', rb'You have no ammunition readied'),
 ('swap', rb'\(alternate weapon; not wielded\)\.'),
 ('swap_none', rb'You have no secondary weapon readied'),
 ('twoweap_on', rb'You begin two-weapon combat'),
 ('twoweap_off', rb'You are no longer (?:fighting with two weapons|two-weapon)|You return to single combat'),
 ('twohand_wield', rb'\(weapon in hands\)\.'),
 ('onehand_wield', rb'\(weapon in hand\)\.'),
 ('shield_twohand_block', rb'You cannot wield a two-handed [a-z -]+ while wearing a shield'),
 ('loot', rb', loot it\?'),
 ('pray', rb'Are you sure you want to pray\?'),
 ('apply_prompt', rb'What do you want to use or apply\?'),
 ('pickup_menu', rb'Pick up what\?'),
 ('kick', rb'In what direction\? '),
])
BIG = re.compile(b'|'.join(b'(?P<%s>%s)' % (k.encode(), v) for k, v in SIG.items()) +
                 rb'|(?P<T> T:(?P<Tn>\d+))|(?P<D>Dlvl:(?P<Dn>\d+))')
FL = {  # farlook window flags, looked for in text after the prompt
 'tame': rb'\btame [a-z]', 'peaceful': rb'\bpeaceful [a-z]', 'shk': rb'shopkeeper', 'priest': rb'\bpriest',
 'forsale': rb'for sale, \d+', 'watch': rb'watch(?:man|captain)|guard',
 'floor_obj': rb'(?:a|an|\d+) [a-z+0-9 -]*(?:corpse|potion|scroll|wand|ring|amulet|sword|armor|boots|cloak|gloves|helm|spellbook)',
 'trap': rb'\btrap\b|\bsquare\b|\bpit\b|\bhole\b', 'stairs': rb'staircase|ladder', 'altar': rb'\baltar\b|fountain|sink',
 'door': rb'\bdoor|doorway', 'unexplored': rb'unexplored|dark part|stone',
 'mon_class': rb'\((?:[a-z]+ [a-z]+)\)',
}
FLC = {k: re.compile(v) for k, v in FL.items()}
def band(d):
    if d is None: return 'x'
    return '1-4' if d < 5 else '5-9' if d < 10 else '10-14' if d < 15 else '15-19' if d < 20 else '20+'
def read(path):
    d = open(path, 'rb').read(); i = 0; out = []
    while i + 12 <= len(d):
        s, u, l = struct.unpack_from('<III', d, i); i += 12
        out.append(d[i:i + l]); i += l
    t = ESC.sub(b'|', b''.join(out))
    # drop the end-of-game disclosure (attributes, conduct, overview, vanquished are replayed there)
    cut = [t.find(x) for x in (b'You die...', b'Do you want your possessions identified', b'You ascend to the status', b'You escaped the dungeon')]
    cut = [c for c in cut if c >= 0]
    return t[:min(cut)] if cut else t
def scan(path):
    t = read(path)
    T = None; D = None; firstT = None
    cnt = collections.defaultdict(lambda: collections.defaultdict(int))
    first = {}; turns = collections.defaultdict(int); flags = collections.defaultdict(lambda: collections.defaultdict(int))
    for m in BIG.finditer(t):
        k = m.lastgroup
        if k in ('Tn', 'Dn'): k = 'T' if k == 'Tn' else 'D'
        if m.group('T'):
            n = int(m.group('Tn'))
            if T is None or (T <= n <= T + 3000):
                if T is not None and n > T: turns[band(D)] += n - T
                T = n
                if firstT is None: firstT = n
            continue
        if m.group('D'):
            n = int(m.group('Dn'))
            if 1 <= n <= 60: D = n
            continue
        b = band(D)
        cnt[k][b] += 1
        if k not in first and T is not None: first[k] = [T, D]
        if k == 'farlook':
            w = t[m.end():m.end() + 1500]
            nx = w.find(b'Pick a monster')
            if nx > 0: w = w[:nx]
            for fk, rx in FLC.items():
                if rx.search(w): flags[fk][b] += 1
    return {'file': path.split('/')[-1], 'firstT': firstT, 'lastT': T, 'cnt': cnt, 'turns': turns, 'first': first, 'fl': flags}
if __name__ == '__main__':
    with open(sys.argv[1], 'a') as o:
        for p in sys.argv[2:]:
            try: o.write(json.dumps(scan(p)) + '\n'); o.flush()
            except Exception as e: sys.stderr.write('ERR %s %r\n' % (p, e))
