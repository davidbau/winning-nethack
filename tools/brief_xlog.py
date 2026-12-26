"""Cohort loader for the brief: games of 1,000+ turns by accounts with at most 100 such games."""
import collections

def load(path='data/xlogfile.nh500'):
    rows = []
    for l in open(path):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        rows.append(d)
    n = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    coh = [r for r in rows if int(r['turns']) >= 1000 and n[r['name']] <= 100]
    for r in coh:
        r['ach'] = set(r.get('achieveX', '').split(','))
        r['con'] = set(r.get('conductX', '').split(','))
    asc = [r for r in coh if r['death'] == 'ascended']
    # near-ascender here: did not ascend; killed Medusa, entered Gehennom, or reached Dlvl 20+
    near = [r for r in coh if r['death'] != 'ascended'
            and ({'killed_medusa', 'entered_gehennom'} & r['ach'] or int(r['maxlvl']) >= 20)]
    return asc, near
