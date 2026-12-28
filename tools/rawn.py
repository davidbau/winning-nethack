#!/usr/bin/env python3
"""Shared access to the merged raw directory rawN (quadro ~/nao/events/rawN) and the cohort statistics every
analysis should share.  Pure standard library.

Path convention: the directory comes from the environment variable RAWN (default ~/nao/events/rawN).
It holds one <piece id>.jsonl per cohort recording piece (a symlink into raw2 for tty pieces, raw3 or
v2/raw3fixed or a curses_reextract.py directory ('reex', every curses piece at canvas margin 80,40) for curses pieces, or a copy of the old raw/ file for pieces neither reader handles) and
MANIFEST.json.  Piece id = the ttyrec file name without '.jsonl', e.g. 'Booker-1786868270.ttyrec'.

Record schema (same as raw/): first line {"k":"H",...}; then {"k":"m"} message records (t, x, d, loc, xl, hp,
mhp, ac, hg, cd, pw, g, hero, nb[, win, hx]) and {"k":"L"} level changes.  Use only pieces with
layout_class 'tty' or 'curses' for anything per turn or per status field; 'legacy-80x24' pieces have an
unreliable turn counter and top-line-only messages (see data/sizeaudit-summary.md).

MANIFEST.json entry per piece:
  id, source ('raw2' | 'raw3' | 'raw3fixed' | 'reex' | 'raw'; the screen replays use canvas margin 80,40 for raw3fixed and reex pieces), layout_class ('tty' | 'curses' | 'legacy-80x24'),
  layout_label (the size audit label: tty, tty3, small, curses, none), group ('ascended' | 'near' | 'ordinary'),
  game [name, starttime], role, turns (last_T - first_T, observed turns in the piece), first_T, last_T,
  status_ok (T parsed on >= 95% of message records), n_msgs, path.
  turns_old_raw is null for pieces added after the first build (asc_manifest_append.py): they have no old raw/ file.
"""
import bisect, collections, json, math, os, random, re, statistics

RAWN = os.path.expanduser(os.environ.get('RAWN', '~/nao/events/rawN'))
XLOG = os.path.expanduser(os.environ.get('XLOG', '~/nao/xlog500.txt'))
GROUPS = ('ascended', 'near', 'ordinary')
BOOT_SEED = 20261226
BOOT_N = 2000

_manifest = None


def manifest(rawn=None):
    """The MANIFEST.json list (cached for the default directory)."""
    global _manifest
    if rawn is None and _manifest is not None:
        return _manifest
    d = os.path.expanduser(rawn) if rawn else RAWN
    m = json.load(open(os.path.join(d, 'MANIFEST.json')))
    if rawn is None:
        _manifest = m
    return m


def iter_pieces(group=None, layouts=('tty', 'curses'), rawn=None, status_ok=None):
    """Manifest entries, filtered.  group: None, a name or a tuple of names from GROUPS.  layouts: which
    layout_class values to keep ('tty', 'curses', 'legacy-80x24').  status_ok: None, True or False.
    Each entry gets 'full_path' added."""
    d = os.path.expanduser(rawn) if rawn else RAWN
    if isinstance(group, str):
        group = (group,)
    for e in manifest(rawn):
        if group is not None and e['group'] not in group:
            continue
        if e['layout_class'] not in layouts:
            continue
        if status_ok is not None and bool(e['status_ok']) != status_ok:
            continue
        e = dict(e); e['full_path'] = os.path.join(d, e['path'])
        yield e


def load_piece(piece_id, rawn=None):
    """(header, records) of one piece: the 'H' header dict and the list of 'm' and 'L' records."""
    d = os.path.expanduser(rawn) if rawn else RAWN
    path = os.path.join(d, piece_id if piece_id.endswith('.jsonl') else piece_id + '.jsonl')
    with open(path) as fh:
        header = json.loads(fh.readline())
        recs = [json.loads(l) for l in fh]
    return header, recs


def iter_messages(piece_id, rawn=None):
    """Message records ('m') of a piece, in order."""
    _, recs = load_piece(piece_id, rawn)
    return (r for r in recs if r['k'] == 'm')


# ---- cohort definitions --------------------------------------------------------------------------------------

def load_xlog(path=None):
    """All xlog rows as dicts, with 'ach' and 'con' as sets (from achieveX / conductX)."""
    rows = []
    for l in open(os.path.expanduser(path) if path else XLOG, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' not in d or 'starttime' not in d:
            continue
        d['ach'] = set(d.get('achieveX', '').split(',')) - {''}
        d['con'] = set(d.get('conductX', '').split(',')) - {''}
        rows.append(d)
    return rows


def game_key(r):
    return (r['name'], r['starttime'])


def is_ascended(r):
    return r['death'] == 'ascended'


def is_near_ascender(r):
    """Not ascended, and Medusa was killed ('defeated_medusa' in the achievement flags; tools/brief_xlog.py
    tested 'killed_medusa', a name that never occurs) or Gehennom was entered or maxlvl >= 20."""
    return (not is_ascended(r)) and bool({'defeated_medusa', 'entered_gehennom'} & r['ach'] or int(r['maxlvl']) >= 20)


def group_of(r):
    if is_ascended(r):
        return 'ascended'
    return 'near' if is_near_ascender(r) else 'ordinary'


def cohort_games(rows=None, min_turns=1000, max_games_per_account=100):
    """The brief's cohort: games of >= min_turns turns by accounts with at most max_games_per_account such
    games (same filter as brief_xlog.load).  Returns the list of xlog rows."""
    rows = rows if rows is not None else load_xlog()
    n = collections.Counter(r['name'] for r in rows if int(r['turns']) >= min_turns)
    return [r for r in rows if int(r['turns']) >= min_turns and n[r['name']] <= max_games_per_account]


def account_of(entry):
    """Account name of a manifest entry."""
    return entry['game'][0]


# ---- statistics ----------------------------------------------------------------------------------------------

def wilson(k, n, z=1.96):
    """Wilson score interval (lo, hi) for k successes in n trials."""
    if n == 0:
        return (0.0, 1.0)
    p = k / n; z2 = z * z
    c = (p + z2 / (2 * n)) / (1 + z2 / n)
    h = z * math.sqrt(p * (1 - p) / n + z2 / (4 * n * n)) / (1 + z2 / n)
    return (max(0.0, c - h), min(1.0, c + h))


def account_bootstrap(rows, stat, B=BOOT_N, seed=BOOT_SEED, alpha=0.05):
    """Account-resampled bootstrap.  rows = [(account, payload), ...] (one row per game or per piece);
    accounts are resampled with replacement, every row of a drawn account is kept, and stat(list of payloads)
    is computed on each replicate.  Fixed seed, so repeated runs agree.  Returns (point, lo, hi)."""
    by = collections.defaultdict(list)
    for a, p in rows:
        by[a].append(p)
    accts = sorted(by)
    point = stat([p for a in accts for p in by[a]])
    if len(accts) < 2:
        return point, point, point
    rng = random.Random(seed)
    vals = []
    for _ in range(B):
        draw = [accts[rng.randrange(len(accts))] for _ in accts]
        try:
            vals.append(stat([p for a in draw for p in by[a]]))
        except (ZeroDivisionError, statistics.StatisticsError):
            continue
    vals.sort()
    lo = vals[int(len(vals) * alpha / 2)]; hi = vals[min(len(vals) - 1, int(len(vals) * (1 - alpha / 2)))]
    return point, lo, hi


def rate_bootstrap(rows, per=1000.0, **kw):
    """rows = [(account, (count, turns)), ...]: events per `per` observed turns, account-resampled."""
    return account_bootstrap(rows, lambda ps: per * sum(c for c, t in ps) / sum(t for c, t in ps), **kw)


def per_account_medians(rows):
    """rows = [(account, value), ...] -> ({account: median of its values}, median of those medians)."""
    by = collections.defaultdict(list)
    for a, v in rows:
        by[a].append(v)
    med = {a: statistics.median(v) for a, v in by.items()}
    return med, (statistics.median(med.values()) if med else None)


def turn_share(entries=None, rawn=None):
    """Share of observed turns by (group, layout_class), as {group: {layout_class: share}}."""
    entries = list(entries) if entries is not None else list(iter_pieces(layouts=('tty', 'curses', 'legacy-80x24'), rawn=rawn))
    tot = collections.defaultdict(lambda: collections.Counter())
    for e in entries:
        tot[e['group']][e['layout_class']] += e['turns']
    return {g: {k: round(v / sum(c.values()), 4) for k, v in c.items()} for g, c in tot.items()}


if __name__ == '__main__':
    # self-test on three pieces: one tty, one curses, one legacy (whatever the manifest holds first of each)
    import sys
    seen = {}
    for e in iter_pieces(layouts=('tty', 'curses', 'legacy-80x24')):
        seen.setdefault(e['layout_class'], e)
    for cls, e in seen.items():
        h, recs = load_piece(e['id'])
        ms = [r for r in recs if r['k'] == 'm']
        print(cls, e['id'], 'group', e['group'], 'turns', e['turns'], 'msgs', len(ms), 'first_T', h.get('first_T'), 'last_T', h.get('last_T'))
    rows = [(e['game'][0], (len(list(iter_messages(e['id']))), max(1, e['turns']))) for e in list(seen.values())]
    print('rate_bootstrap', rate_bootstrap(rows))
    print('wilson(15,30)', wilson(15, 30))
    print('per_account_medians', per_account_medians([('a', 1), ('a', 5), ('b', 3)]))
