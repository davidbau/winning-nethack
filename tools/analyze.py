"""Summaries of the NAO NetHack 5.0 xlogfile used by the book's charts.

    curl -O https://alt.org/nethack/xlogfile.nh500   (into data/)
    python3 -I tools/analyze.py data/xlogfile.nh500 > data/analysis.json

A "committed" game is one that lasted at least 1,000 turns. Shorter games are
mostly quits and experiments and would swamp every rate.
"""
import collections, json, math, re, sys

ROLES = dict(Arc='Archeologist', Bar='Barbarian', Cav='Caveman', Hea='Healer', Kni='Knight', Mon='Monk',
             Pri='Priest', Rog='Rogue', Ran='Ranger', Sam='Samurai', Tou='Tourist', Val='Valkyrie', Wiz='Wizard')
MIN_TURNS = 1000

def parse(path):
    for line in open(path, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'role' in r and 'turns' in r:
            yield r

def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(100 * (c - h), 2), round(100 * (c + h), 2))

def killer(death):
    m = re.match(r'(?:killed by|poisoned by|choked on|died of|drowned in|burned by|dissolved in|crushed to death by|petrified by|turned to slime by) (?:an? |the )?(.*?)(?:,.*)?$', death)
    if not m: return death.split(',')[0]
    k = m.group(1)
    k = re.sub(r'^(?:invisible|poor|peaceful)\s+', '', k)
    return k

def band(d):
    return 'D1-4' if d <= 4 else 'D5-8' if d <= 8 else 'D9-12' if d <= 12 else 'D13-24' if d <= 24 else 'D25+'

rows = list(parse(sys.argv[1]))
ALL_C = [r for r in rows if int(r['turns']) >= MIN_TURNS]
# Accounts with more than MAX_GAMES committed games are mostly one-role grinders and
# bots (one account has 772 Tourists); they would swamp every rate.
per_account = collections.Counter(r['name'] for r in ALL_C)
MAX_GAMES = 100
C = [r for r in ALL_C if per_account[r['name']] <= MAX_GAMES]
out = dict(games=len(rows), committed_all=len(ALL_C), committed=len(C), accounts=len({r['name'] for r in C}),
           excluded_accounts=sum(1 for n, c in per_account.items() if c > MAX_GAMES),
           versions=collections.Counter(r['version'] for r in rows))

def ach(r): return set(a for a in r.get('achieveX', '').split(',') if a)
FUNNEL = [('entered_the_gnomish_mines', 'Enter the Mines'), ('entered_mine_town', 'Reach Minetown'),
          ('obtained_the_luckstone_from_the_mines', "Mines' End luckstone"), ('entered_sokoban', 'Enter Sokoban'),
          ('obtained_the_sokoban_prize', 'Sokoban prize'), ('entered_bigroom', 'Bigroom (where it exists)'),
          ('defeated_medusa', 'Kill Medusa'), ('entered_gehennom', 'Enter Gehennom'),
          ('obtained_the_bell_of_opening', 'Bell of Opening'), ('obtained_the_candelabrum_of_invocation', 'Candelabrum'),
          ('obtained_the_book_of_the_dead', 'Book of the Dead'), ('performed_the_invocation_ritual', 'Invocation'),
          ('obtained_the_amulet_of_yendor', 'The Amulet'), ('ascended', 'Ascend')]
out['funnel'] = []
for key, label in FUNNEL:
    k = sum(key in ach(r) for r in C); out['funnel'].append(dict(key=key, label=label, n=k, pct=round(100 * k / len(C), 2)))

out['roles'] = {}
for code, name in ROLES.items():
    g = [r for r in C if r['role'] == code]; n = len(g)
    if not n: continue
    def rate(key): return sum(key in ach(r) for r in g)
    asc = sum(r['death'] == 'ascended' for r in g)
    med = rate('defeated_medusa'); mines = rate('entered_the_gnomish_mines'); soko = rate('obtained_the_sokoban_prize')
    depths = sorted(int(r['maxlvl']) for r in g)
    out['roles'][name] = dict(code=code, all_games=sum(r['role'] == code for r in rows), committed=n, ascended=asc,
        ascend_ci=wilson(asc, n), medusa=med, medusa_pct=round(100 * med / n, 2), medusa_ci=wilson(med, n),
        sokoban_prize_pct=round(100 * soko / n, 2), mines_pct=round(100 * mines / n, 2),
        median_depth=depths[n // 2], p90_depth=depths[int(n * .9)],
        median_turns=sorted(int(r['turns']) for r in g)[n // 2])

for field in ('race', 'align', 'gender'):
    out[field] = {}
    for v in sorted(set(r[field] for r in C)):
        g = [r for r in C if r[field] == v]; n = len(g)
        med = sum('defeated_medusa' in ach(r) for r in g); asc = sum(r['death'] == 'ascended' for r in g)
        out[field][v] = dict(committed=n, ascended=asc, medusa=med, medusa_pct=round(100 * med / n, 2), medusa_ci=wilson(med, n))

# what kills you, by depth band (deepest level reached), committed games that ended in death
out['killers'] = {}
for b in ('D1-4', 'D5-8', 'D9-12', 'D13-24', 'D25+'):
    g = [r for r in C if band(int(r['deathlev'])) == b and r['death'] not in ('quit', 'ascended', 'escaped')]
    cnt = collections.Counter(killer(r['death']) for r in g)
    out['killers'][b] = dict(deaths=len(g), top=cnt.most_common(12))

# how far do committed games get
mx = collections.Counter(int(r['maxlvl']) for r in C)
out['maxlvl_hist'] = sorted(mx.items())

# ascensions
A = [r for r in C if r['death'] == 'ascended']
out['ascensions'] = dict(n=len(A),
    turns=sorted(int(r['turns']) for r in A),
    by_role=collections.Counter(ROLES[r['role']] for r in A),
    wishes=collections.Counter(int(r.get('wish_cnt', 0)) for r in A),
    realtime_hours=sorted(round(int(r['realtime']) / 3600, 1) for r in A),
    wishless=sum(int(r.get('wish_cnt', 0)) == 0 for r in A),
    conducts=collections.Counter(c for r in A for c in r.get('conductX', '').split(',') if c))

# players: do experienced players do better? games per account, ascension rate by that
byname = per_account
out['experience'] = {}
for lo, hi, label in ((1, 1, '1'), (2, 5, '2-5'), (6, 20, '6-20'), (21, 100, '21-100'), (101, 10**9, '101+')):
    g = [r for r in ALL_C if lo <= byname[r['name']] <= hi]
    med = sum('defeated_medusa' in ach(r) for r in g); asc = sum(r['death'] == 'ascended' for r in g)
    out['experience'][label] = dict(games=len(g), players=len({r['name'] for r in g}), medusa_pct=round(100 * med / max(1, len(g)), 2), ascended=asc, asc_pct=round(100 * asc / max(1, len(g)), 3))
json.dump(out, sys.stdout, indent=1, default=list)
