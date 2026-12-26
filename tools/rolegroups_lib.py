"""Shared helpers for the coarse role-group analysis: groups, cohort classes, account-resampled intervals."""
import os, sys, random, statistics, collections
sys.path.insert(0, os.path.dirname(__file__))
from cohort_util import load

BASE = collections.OrderedDict([
    ('Fighters', ['Val', 'Sam', 'Bar', 'Kni', 'Cav', 'Mon']),
    ('Casters', ['Wiz', 'Pri']),
    ('Skirmishers', ['Rog', 'Ran']),
    ('Weak starts', ['Tou', 'Arc', 'Hea']),
])
def _move(base, role, to):
    g = collections.OrderedDict((k, [r for r in v if r != role]) for k, v in base.items())
    if to not in g: g[to] = []
    g[to].append(role)
    return collections.OrderedDict((k, v) for k, v in g.items() if v)
VARIANTS = collections.OrderedDict([
    ('base', BASE),
    ('monk_casters', _move(BASE, 'Mon', 'Casters')),
    ('monk_alone', _move(BASE, 'Mon', 'Monk')),
    ('priest_fighters', _move(BASE, 'Pri', 'Fighters')),
    ('healer_casters', _move(BASE, 'Hea', 'Casters')),
    ('arc_skirmishers', _move(BASE, 'Arc', 'Skirmishers')),
    ('ranger_fighters', _move(BASE, 'Ran', 'Fighters')),
])
VARIANT = os.environ.get('RG_VARIANT', 'base')
GROUPS = VARIANTS[VARIANT]
ROLE2G = {r: g for g, rs in GROUPS.items() for r in rs}
MINACC = 10  # minimum accounts in a cell before an interval or a median is shown

def klass(r):
    a = r['ach']
    if r['death'] == 'ascended': return 'asc'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20: return 'near'
    return 'oth'

def cohort(path=None):
    path = path or os.path.join(os.path.dirname(__file__), '..', 'data', 'xlogfile.nh500')
    c = load(path)
    for r in c:
        r['cls'] = klass(r); r['grp'] = ROLE2G[r['role']]
    return c

def boot(units, stat, reps=400, seed=7):
    """units: list of per-account items; stat(list)->number or None. 90% interval over account resamples."""
    if len(units) < MINACC: return None
    rnd = random.Random(seed); out = []
    for _ in range(reps):
        v = stat([units[rnd.randrange(len(units))] for _ in units])
        if v is not None: out.append(v)
    if len(out) < 50: return None
    out.sort(); return (out[int(.05 * len(out))], out[int(.95 * len(out)) - 1])

def fmt_iv(iv, nd=1):
    return 'thin' if iv is None else f'{iv[0]:.{nd}f}-{iv[1]:.{nd}f}'
