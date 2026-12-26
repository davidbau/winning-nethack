"""Share of ascenders (and near-ascenders) who ever do each thing, from end-of-game evidence in the dumplogs and the xlog.
Writes data/shares-summary.json. Floors count games with positive evidence; conduct rows count games that did NOT keep the conduct."""
import os, re, glob, json, collections

TMP = os.environ.get('TMPDIR', '/tmp').rstrip('/')
DL = TMP + '/dl/dumplogs'
X = {}
for l in open('data/xlogfile.nh500'):
    d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
    X[f"{d['name']}.{d['starttime']}"] = d
def grp(d):
    if d['death'] == 'ascended': return 'asc'
    ach = set(d.get('achieveX', '').split(','))
    if 'defeated_medusa' in ach or 'entered_gehennom' in ach or int(d['maxlvl']) >= 20: return 'near'
    return None

rows = collections.defaultdict(lambda: collections.Counter())
N = collections.Counter()
for f in sorted(glob.glob(DL + '/*.txt')):
    k = os.path.basename(f)[:-4]
    d = X.get(k)
    if not d: continue
    g = grp(d)
    if not g: continue
    t = open(f, errors='replace').read()
    N[g] += 1
    conducts = set(d.get('conductX', '').split(','))
    inv = t.split('Inventory:')[1].split('Spells:')[0] if 'Inventory:' in t else ''
    inv = inv.split('Final Characteristics')[0] if 'Final Characteristics' in inv else inv
    # everything carried, including containers
    carried = t.split('Inventory:')[1].split('Basics:')[0] if 'Inventory:' in t else ''
    ev = t.split('Major events:')[1].split('Spells:')[0] if 'Major events:' in t else ''
    ach = t.split('Achievements:')[1] if 'Achievements:' in t else ''
    attrs = t.split('Final Attributes:')[1].split('Miscellaneous:')[0] if 'Final Attributes:' in t else ''
    c = rows[g]
    c['shop_entered'] += 'You entered a shop.' in ach
    c['temple_entered'] += 'You entered a temple.' in ach
    c['prayed'] += not ('atheist' in conducts or 'You were an atheist' in t)
    c['gift'] += 'was bestowed with' in ev
    c['crowned'] += bool(re.search(r'was crowned|Hand of (Elbereth|Vecna)|crowned', ev))
    c['offering_floor'] += ('was bestowed with' in ev) or bool(re.search(r'crowned', ev))
    c['converted'] += d.get('align') != d.get('align0') and bool(d.get('align0'))
    c['holy_water'] += bool(re.search(r'potions? of holy water', carried))
    c['blessed_water'] += bool(re.search(r'blessed (diluted )?potions? of water', carried))
    c['marker'] += 'magic marker' in carried
    worn_prot = bool(re.search(r'cloak of protection[^\n]*being worn|ring of protection[^\n]*being worn|amulet of guarding[^\n]*being worn', carried))
    c['protected_any'] += 'You were protected.' in attrs
    c['protected_clean'] += ('You were protected.' in attrs) and not worn_prot
    c['polyless'] += 'polyless' in conducts
    c['genocideless'] += 'genocideless' in conducts
    c['wishless'] += 'wishless' in conducts
    c['polyselfless'] += 'polyselfless' in conducts
    c['wish_event'] += bool(re.search(r'made (her|his|their) first wish|wished for', ev))
    c['genocide_event'] += bool(re.search(r'first genocide|genocided', ev))
    c['vault_gold_rich'] += 0
out = {'n': dict(N), 'counts': {g: dict(c) for g, c in rows.items()}}
for g in rows:
    out.setdefault('pct', {})[g] = {k: round(100 * v / N[g], 1) for k, v in rows[g].items()}
json.dump(out, open('data/shares-dumplogs.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
