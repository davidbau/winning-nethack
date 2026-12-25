"""Load the book's cohort (games of 1,000+ turns from accounts with at most 100 such games)."""
import collections

def load(path='data/xlogfile.nh500'):
    rows = []
    for line in open(path, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'role' in r and 'turns' in r and int(r['turns']) >= 1000:
            rows.append(r)
    per = collections.Counter(r['name'] for r in rows)
    cohort = [r for r in rows if per[r['name']] <= 100]
    for r in cohort:
        r['ach'] = set(a for a in r.get('achieveX', '').split(',') if a)
        r['dead'] = r['death'] not in ('quit', 'ascended', 'escaped')
    return cohort
