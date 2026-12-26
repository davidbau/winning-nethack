#!/usr/bin/env python3
"""Build per-game kept-armor timelines from screen snapshots (armor_screens.py output).

usage: armor_ledger.py LEDGER.jsonl SNAPDIR OUT.json
A snapshot lists every inventory line on screen with its worn/wielded marker. An item is
tracked by (slot, inventory letter). It is KEPT if it is seen worn across at least 300 turns,
or still worn in the last snapshot of the game. Put-ons seen only in snapshots less than 300
turns apart, and then gone while the earlier item is back, are TRY-ONS.
Put-on times are refined with the nearest 'You finish your dressing maneuver' /
'You are now wearing' marker between the previous and the first snapshot that shows the item.
"""
import json, os, re, sys, glob, collections
sys.path.insert(0, os.path.dirname(__file__))
from armor_lib import slot_of, base, enchant, buc
ledger, snapdir, outf = sys.argv[1:4]
KEEP = 300
ARM = ('body', 'cloak', 'shirt', 'helm', 'gloves', 'boots', 'shield')
SPECIAL = [
 ('silver dragon scale mail', r'silver dragon scale'), ('gray dragon scale mail', r'gray dragon scale'),
 ('other dragon scale mail', r'(?:black|blue|green|orange|red|white|yellow|gold|yellow) dragon scale'),
 ('speed boots', r'speed boots'), ('water walking boots', r'water walking boots'), ('jumping boots', r'jumping boots'),
 ('levitation boots', r'levitation boots'), ('elven boots', r'elven boots'), ('kicking boots', r'kicking boots'), ('fumbling boots', r'fumbling boots'),
 ('cloak of magic resistance', r'cloak of magic resistance'), ('cloak of protection', r'cloak of protection'),
 ('cloak of displacement', r'cloak of displacement'), ('cloak of invisibility', r'cloak of invisibility'),
 ('oilskin cloak', r'oilskin'), ('elven cloak', r'elven cloak'), ('dwarvish cloak', r'dwarvish cloak|hooded cloak'),
 ('robe', r'\brobe\b'), ('alchemy smock', r'alchemy smock'), ('mummy wrapping', r'mummy wrapping'),
 ('gauntlets of power', r'gauntlets of power'), ('gauntlets of dexterity', r'gauntlets of dexterity'),
 ('gauntlets of fumbling', r'gauntlets of fumbling'), ('leather gloves', r'leather gloves'),
 ('helm of brilliance', r'helm of brilliance'), ('helm of telepathy', r'helm of telepathy'),
 ('helm of opposite alignment', r'opposite alignment'), ('dwarvish iron helm', r'dwarvish iron helm|hard hat'),
 ('elven leather helm', r'elven leather helm'), ('helmet', r'\bhelmet\b|plumed|etched|crested|visored'),
 ('dented pot', r'dented pot'),
 ('shield of reflection', r'shield of reflection'), ('small shield', r'small shield'),
 ('Hawaiian shirt', r'Hawaiian shirt'), ('T-shirt', r'T-shirt'),
 ('crystal plate mail', r'crystal plate mail'), ('plate mail', r'(?<!crystal )plate mail'),
 ('mithril-coat', r'mithril'),
]
SPRE = [(n, re.compile(p)) for n, p in SPECIAL]
def special(name):
    for n, p in SPRE:
        if p.search(name): return n
    return name

def wname(txt):
    m = re.search(r'named ([A-Z][A-Za-z\' -]+?)(?: \(|$)', txt)
    if m: return m.group(1).strip()
    m = re.search(r'\b(Excalibur|Mjollnir|Stormbringer|Frost Brand|Fire Brand|Snickersnee|Grayswandir|Magicbane|Cleaver|Vorpal Blade|Sting|Orcrist|Dragonbane|Werebane|Demonbane|Giantslayer|Trollsbane|Ogresmasher|Sunsword|Staff of Aesculapius|Sceptre of Might|Longbow of Diana)\b', txt)
    return m.group(1) if m else base(txt)

def flag_of(txt):
    if '(being worn)' in txt: return 'w'
    if re.search(r'\((?:weapon in|wielded in|wielded)[^)]*\)', txt) and 'alternate' not in txt: return 'h'
    if 'alternate weapon' in txt: return 'a'
    if re.search(r'\(on (?:left|right) hand\)', txt): return 'r'
    return ''

def read_game(g, snapdir):
    snaps = []; marks = []
    for pi, p in enumerate(g['pieces']):
        stem = p['f'].replace('.jsonl', '')
        fs = glob.glob(os.path.join(snapdir, stem + '*.snap.json'))
        if not fs: continue
        try: d = json.load(open(fs[0]))
        except Exception: continue
        for x in d:
            if x[0] == 'm': marks.append((x[1], x[5], pi, x[2], x[3]))
            elif x[0] <= 300000: snaps.append((x[0], x[1], x[2], x[3], x[4], pi))
    snaps.sort(key=lambda s: (s[0], s[5])); marks.sort(key=lambda m: (m[0], m[2]))
    return snaps, marks

def worn_state(items):
    """slot -> (letter, text) for worn armor; plus weapon, amulet, rings."""
    st = {}; wep = None; alt = None
    for L, txt, _ in items:
        f = flag_of(txt)
        if f == 'w':
            s = slot_of(txt)
            if s: st[s] = (L, txt)
        elif f == 'h': wep = (L, txt)
        elif f == 'a' and 'alternate' in txt: alt = (L, txt)
        elif f == 'r': st.setdefault('rings', []) if False else None
    return st, wep, alt

def build(g, snaps, marks):
    out = {'name': g['name'], 'start': g['start'], 'cls': g['cls'], 'role': g['role'], 'turns': g['turns'], 'n_snap': len(snaps)}
    if not snaps: return out
    out['first_T'] = snaps[0][0]; out['last_T'] = snaps[-1][0]
    out['snapT'] = sorted(set(x[0] for x in snaps))
    slots = {}   # slot -> list of intervals
    # track (slot, letter) intervals
    open_iv = {}
    prevT = None; first_snap = snaps[0]
    for si, (T, d, xl, ac, items, pi) in enumerate(snaps):
        st, wep, alt = worn_state(items)
        present = {L: txt for L, txt, _ in items}
        for s in ARM:
            cur = st.get(s)
            key = open_iv.get(s)
            if key and (not cur or cur[0] != key['L']):
                # close if the letter is present but not worn, or another letter worn in this slot
                if key['L'] in present and not (flag_of(present[key['L']]) == 'w') or cur:
                    key['t_end'] = T; key['closed'] = True; slots.setdefault(s, []).append(key); open_iv[s] = None
                # else: letter simply not on this screen page; keep open
            if cur and not open_iv.get(s):
                open_iv[s] = {'L': cur[0], 'name': base(cur[1]), 'raw': cur[1][:80], 't_first': T, 'd': d, 'xl': xl, 'ac': ac,
                              't_prev': prevT, 'left_cens': si == 0, 'last': T, 'n_seen': 1, 'ench0': enchant(cur[1]), 'si0': si}
            elif cur and open_iv.get(s):
                iv = open_iv[s]; iv['last'] = T; iv['n_seen'] += 1; iv['name'] = base(cur[1]); iv['raw_last'] = cur[1][:80]; iv['ench1'] = enchant(cur[1])
        prevT = T
    for s, iv in open_iv.items():
        if iv: iv['closed'] = False; slots.setdefault(s, []).append(iv)
    stints_by_slot = {}
    for s, ivs in slots.items():
        ivs.sort(key=lambda v: v['t_first'])
        for iv in ivs:
            iv['name'] = special(iv['name'])
        # a stint is consecutive intervals of the same inventory letter: temporary removals do not end it
        st = []
        for iv in ivs:
            if st and st[-1]['L'] == iv['L']:
                c = st[-1]; c['last'] = max(c['last'], iv['last']); c['n_iv'] += 1; c['name'] = iv['name']; c['raw_last'] = iv.get('raw_last', iv['raw'])
                c['ench1'] = iv.get('ench1', iv.get('ench0')); c['closed'] = iv.get('closed'); c['t_end'] = iv.get('t_end'); c['worn_sum'] += (iv['last'] - iv['t_first'])
            else:
                st.append({'L': iv['L'], 'name': iv['name'], 'raw': iv['raw'], 't_first': iv['t_first'], 'd': iv['d'], 'xl': iv['xl'], 'ac': iv['ac'],
                           'last': iv['last'], 'n_iv': 1, 'left_cens': iv['left_cens'], 't_prev': iv['t_prev'], 'ench0': iv['ench0'], 'ench1': iv.get('ench1', iv['ench0']),
                           'closed': iv.get('closed'), 't_end': iv.get('t_end'), 'worn_sum': iv['last'] - iv['t_first'], 'si0': iv['si0']})
        for c in st:
            if c['t_prev'] is not None and not c['left_cens']:
                mk = [m for m in marks if c['t_prev'] <= m[0] <= c['t_first'] and ('dressing' in m[1] or 'now wearing' in m[1])]
                c['t_on'] = mk[-1][0] if mk else c['t_first']
            else:
                c['t_on'] = c['t_first']
            c['tenure'] = (out['last_T'] if not c['closed'] else c['last']) - c['t_first']
            if not c['closed']:
                c['kept'] = True if c['tenure'] >= KEEP else None
            elif c['tenure'] >= KEEP: c['kept'] = True
            elif c['t_end'] is not None and c['t_end'] - c['t_first'] < KEEP: c['kept'] = False
            else: c['kept'] = None
        for i, c in enumerate(st):
            c['tryon'] = False
            if c['kept'] is False:
                c['tryon'] = True
                nxt = st[i + 1] if i + 1 < len(st) else None
                prv = st[i - 1] if i else None
                c['back_to'] = nxt['name'] if (nxt and prv and nxt['L'] == prv['L']) else None
        stints_by_slot[s] = st
    # exchanges: sequence of kept stints per slot, with what each replaced
    for s, st in stints_by_slot.items():
        prevk = None
        for c in st:
            if c['kept']:
                c['replaced'] = prevk['name'] if prevk else None
                prevk = c
    keys = ('L', 'name', 'raw', 't_on', 't_first', 'd', 'xl', 'ac', 'tenure', 'kept', 'tryon', 'back_to', 'left_cens', 'ench0', 'ench1', 'replaced', 'n_iv', 'worn_sum')
    out['slots'] = {s: [{k: v for k, v in c.items() if k in keys} for c in st] for s, st in stints_by_slot.items()}
    # weapon track
    wivs = []; cur = None
    for (T, d, xl, ac, items, pi) in snaps:
        st, wep, alt = worn_state(items)
        w = wep
        if w and (not cur or cur['L'] != w[0] or wname(w[1]) != cur['nm']):
            if cur: cur['t_end'] = T; wivs.append(cur)
            cur = {'L': w[0], 'nm': wname(w[1]), 'raw': w[1][:80], 't_first': T, 'd': d, 'xl': xl, 'last': T, 'e0': enchant(w[1]), 'e1': enchant(w[1])}
        elif w and cur:
            cur['last'] = T; cur['e1'] = enchant(w[1])
    if cur: wivs.append(cur)
    out['weapons'] = wivs
    out['marks'] = collections.Counter(re.sub(r'\W+', ' ', m[1])[:30] for m in marks if 'dressing' in m[1] or 'now wearing' in m[1] or 'taking off' in m[1]).most_common(4)
    out['n_dress'] = sum(1 for m in marks if 'dressing maneuver' in m[1] or 'now wearing' in m[1])
    out['n_off'] = sum(1 for m in marks if 'taking off' in m[1] or 'were wearing' in m[1])
    return out

if __name__ == '__main__':
    res = []
    for l in open(ledger):
        g = json.loads(l)
        snaps, marks = read_game(g, snapdir)
        res.append(build(g, snaps, marks))
    json.dump(res, open(outf, 'w'))
    print(len(res), sum(1 for r in res if r.get('n_snap')))
