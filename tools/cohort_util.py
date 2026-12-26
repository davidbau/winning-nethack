"""Load the book's cohort (games of min_turns+ turns, default 1,000, from accounts with at most 100 games of 1,000+ turns)."""
import collections

def load(path='data/xlogfile.nh500', min_turns=1000):
    rows = []
    for line in open(path, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'role' in r and 'turns' in r and int(r['turns']) >= min_turns:
            rows.append(r)
    # accounts are screened by their count of 1,000+ turn games, whatever min_turns is
    per = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    # an account with more than 500 games of 100+ turns is a bot or a mass experiment (one account has 1,935 short games,
    # 1,475 of them 'slipped while mounting a saddled pony'), not a player: leave it out
    per100 = collections.Counter(r['name'] for r in rows)
    cohort = [r for r in rows if per[r['name']] <= 100 and per100[r['name']] <= 500]
    for r in cohort:
        r['ach'] = set(a for a in r.get('achieveX', '').split(',') if a)
        r['dead'] = r['death'] not in ('quit', 'ascended', 'escaped')
    return cohort
