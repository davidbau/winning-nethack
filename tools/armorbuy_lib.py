"""Shared helpers for the armorbuy_* scripts: armor vocabulary, slots, item stems, special types."""
import re, json, os
VOC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'armorbuy-vocab.json'))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'armorbuy-vocab.json')) else json.load(open('armorbuy-vocab.json'))
NAMES = sorted({o['name'] for o in VOC} | {o['desc'] for o in VOC if o['desc']}, key=len, reverse=True)
GEN = r'boots|shoes|gloves|gauntlets|cloak|helmet|helm|shield|\bmail\b|armor|shirt|\brobe\b|wrapping|\bcape\b|\bcope\b|\bhat\b|\bcap\b|dragon scale|mithril|piece of cloth|\bpall\b|mantelet|\bapron\b|smock|jacket|dented pot|fedora|coat\b'
ARM = re.compile('|'.join(re.escape(n) for n in NAMES) + '|' + GEN, re.I)
NOTARM = re.compile(r'scroll|spellbook|potion|wand\b|\bring\b|amulet|corpse|\btin\b|stethoscope|figurine|\bbag\b|sack|lamp|candle|\bkey\b|blindfold|towel|lenses|egg', re.I)
SLOTMAP = {}
for o in VOC:
    SLOTMAP[o['name'].lower()] = o['slot']
    if o['desc']: SLOTMAP[o['desc'].lower()] = o['slot']
SLOTKEYS = sorted(SLOTMAP, key=len, reverse=True)
GENSLOT = [('boots', r'boots|shoes'), ('gloves', r'gloves|gauntlets'), ('cloak', r'cloak|\brobe\b|wrapping|\bcape\b|\bcope\b|piece of cloth|\bpall\b|mantelet|\bapron\b|smock'),
           ('helm', r'helmet|\bhelm\b|\bhat\b|\bcap\b|dented pot|fedora'), ('shield', r'shield'), ('shirt', r'shirt'),
           ('body', r'dragon scale|mithril|\bmail\b|armor|jacket|coat\b')]
def clean(item):
    return item.split('.  ')[0].strip().rstrip('.')
def is_armor(item):
    c = clean(item)
    return bool(ARM.search(c)) and not NOTARM.search(c)
def slot_of(item):
    t = item.lower()
    for n in SLOTKEYS:
        if n in t: return SLOTMAP[n]
    for s, p in GENSLOT:
        if re.search(p, t): return s
    return None
def stem(item):
    s = clean(item).lower()
    s = re.sub(r'\([^)]*\)', ' ', s); s = re.sub(r'\{[^}]*\}', ' ', s)
    s = re.sub(r'\s+(?:called|named)\s+.*$', '', s)
    s = re.sub(r'^(?:an?|the|\d+)\s+', '', s.strip())
    s = re.sub(r'\b(?:blessed|uncursed|cursed)\b', ' ', s)
    s = re.sub(r'(?<![\w])[+-]\d+\b', ' ', s)
    s = re.sub(r'\b(?:very |thoroughly )?(?:rusty|corroded|burnt|rotted|rustproof|fireproof|corrodeproof|rotproof|erodeproof|fixed|greased|partly worn)\b', ' ', s)
    s = re.sub(r'\b(?:pair of|set of)\b', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()
# identified true types
DESC_TO_NAME = {o['desc'].lower(): o['name'].lower() for o in VOC if o['desc']}
NAME_SET = {o['name'].lower() for o in VOC}
GOOD = {'speed boots', 'water walking boots', 'jumping boots', 'elven boots', 'kicking boots',
        'cloak of protection', 'cloak of invisibility', 'cloak of magic resistance', 'cloak of displacement', 'elven cloak', 'oilskin cloak',
        'gauntlets of power', 'gauntlets of dexterity', 'helm of brilliance', 'helm of telepathy', 'helm of caution', 'shield of reflection',
        'elven mithril-coat', 'dwarvish mithril-coat', 'mithril-coat', 'crystal plate mail', 'levitation boots'}
BAD = {'fumble boots', 'gauntlets of fumbling', 'helm of opposite alignment', 'dunce cap'}
def special_kind(st):
    if 'dragon scale' in st: return 'dragon'
    if st in GOOD: return 'good'
    if st in BAD: return 'bad'
    return None
def is_identified_type(st):
    return st in NAME_SET or 'dragon scale' in st or st == 'mithril-coat'
