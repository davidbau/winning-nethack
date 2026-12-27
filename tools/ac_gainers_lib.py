"""Shared helpers for the ac_gainers_* scripts: the armor table (data/ac-gainers-armor.json, built from objects.h by
ac_gainers_table.py), item-text parsing, and the cohort game selection used by the pace scan."""
import collections, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE_PATH = os.environ.get('ACG_TABLE', os.path.join(HERE, '..', 'data', 'ac-gainers-armor.json'))
SLOTS = ('body', 'cloak', 'helm', 'gloves', 'boots', 'shield', 'shirt')
# the four shuffled magic-cloak appearances: the cloak of protection (AC 3) hides among them; an unidentified one
# is counted as AC 1 and flagged ambiguous
MAGIC_CLOAK_DESC = {'tattered cape', 'opera cloak', 'ornamental cope', 'piece of cloth'}

# fallbacks for pieces whose text names no known object or appearance (called/named by the player)
GENERIC = [(r'\bamulet of guarding\b', 'amulet', 2, 'amulet of guarding'),
           (r'\bboots\b|\bshoes\b', 'boots', 1, 'boots (unnamed kind)'),
           (r'\bgloves\b|\bgauntlets\b', 'gloves', 1, 'gloves (unnamed kind)'),
           (r'\bhelm\b|\bhelmet\b|\bhat\b|\bcap\b', 'helm', 1, 'helm (unnamed kind)'),
           (r'\bshield\b', 'shield', 1, 'shield (unnamed kind)'),
           (r'\bcloak\b|\bcape\b|\bcope\b|\bpall\b', 'cloak', 1, 'cloak (unnamed kind)')]
_table = None
_names = None
EROSION = {'rusty': 1, 'corroded': 1, 'burnt': 1, 'rotted': 1, 'very rusty': 2, 'very corroded': 2, 'very burnt': 2,
           'very rotted': 2, 'thoroughly rusty': 3, 'thoroughly corroded': 3, 'thoroughly burnt': 3, 'thoroughly rotted': 3}


def table():
    global _table, _names
    if _table is None:
        _table = json.load(open(TABLE_PATH))
        _names = []
        for r in _table:
            _names.append((r['name'].lower(), r, False))
            if r['desc']:
                _names.append((r['desc'].lower(), r, True))
        _names.sort(key=lambda x: -len(x[0]))
    return _table


def find_armor(text):
    """(record, via_appearance) for the armor named in an item text, or (None, False)."""
    table()
    t = text.lower()
    for n, r, isdesc in _names:
        if re.search(r'(?<![a-z-])' + re.escape(n) + r'(?![a-z])', t):
            return r, isdesc
    # a user-named unidentified piece ("boots called jumping", "shield called shock/drain"): slot by noun, AC 1 or 2
    for pat, slot, ac, nm in GENERIC:
        if re.search(pat, t):
            return {'name': nm, 'desc': None, 'slot': slot, 'ac': ac, 'generic': True}, True
    return None, False


def parse_item(text):
    """Parse a worn-armor row: slot, name, ac base, enchantment (None unknown), erosion, ambiguity flag."""
    r, isdesc = find_armor(text)
    if r is None:
        return None
    m = re.search(r'(?<![\w])([+-]\d+)(?![\d:])', text)
    ench = int(m.group(1)) if m else None
    ero = 0
    for k, v in EROSION.items():
        if re.search(r'\b' + k + r'\b', text):
            ero = max(ero, v)
    amb = bool(isdesc and r['desc'] in MAGIC_CLOAK_DESC) or bool(r.get('generic') and r['slot'] == 'cloak')
    ac = 1 if amb else r['ac']
    bm = re.match(r'^(?:an?|the|\d+)\s+(blessed|uncursed|cursed)', text)
    return {'slot': r['slot'], 'name': r['name'], 'ac': ac, 'ench': ench, 'ero': ero, 'amb': amb,
            'buc': bm.group(1) if bm else None, 'appearance': isdesc}


def piece_ac(it):
    """AC contribution of a worn piece: base + enchantment - min(erosion, base)."""
    return it['ac'] + (it['ench'] or 0) - min(it['ero'], it['ac'])


def ring_prot(text):
    """Enchantment of a worn ring of protection (the AC it gives), else None."""
    if 'ring of protection' in text and 'shape changers' not in text:
        m = re.search(r'([+-]\d+)', text)
        return int(m.group(1)) if m else 0
    return None


def build_games(xlog, scan_glob):
    """The pace scan's game selection.  Returns a list of dicts for the piece recorded from the start of each game
    that passes the account caps ('ordinary' or 'ascended', tty-readable pieces only), plus counts."""
    import glob, sys
    sys.path.insert(0, HERE)
    import rawn
    xl = rawn.load_xlog(xlog)
    n1000 = collections.Counter(r['name'] for r in xl if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in xl if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    recs = {}
    for f in sorted(glob.glob(os.path.expanduser(scan_glob))):
        for l in open(f):
            r = json.loads(l); recs[r['id']] = r
    bykey = collections.defaultdict(list)
    for r in recs.values():
        bykey[r['key']].append(r)
    out = []; skipped = collections.Counter()
    for key, ps in bykey.items():
        ps.sort(key=lambda r: r['date'])
        first = [r for r in ps if r['first_T'] is not None and r['first_T'] <= 300]
        if not first:
            skipped['no piece recorded from the start'] += 1; continue
        r0 = first[0]
        if r0['name'] in skip:
            skipped['account over the cohort caps'] += 1; continue
        out.append({k: r0[k] for k in ('id', 'key', 'name', 'group', 'role', 'turns', 'reader', 'iface')})
    return out, skipped, skip
