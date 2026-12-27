"""Deaths by stage and leading killers (xlog cohort). Writes data/killers-stage.json and prints a summary."""
import sys, os, json, re, collections, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
import cohort_util as cu

def near(r):
    return r['death'] != 'ascended' and (int(r['maxlvl']) >= 20 or 'defeated_medusa' in r['ach'] or 'entered_gehennom' in r['ach'])

def stage(r):
    d, l = r['deathdnum'], int(r['deathlev'])
    if d == '0':
        if l <= 4: return 'Dlvl 1-4'
        if l <= 9: return 'Dlvl 5-9'
        if l <= 14: return 'Dlvl 10-14'
        if l <= 20: return 'Dlvl 15-20'
        return 'Dlvl 21 and below'
    return {'2': 'Mines', '4': 'Sokoban', '1': 'Gehennom', '7': 'Planes'}.get(d, 'Quest and other')

ORDER = ['Dlvl 1-4', 'Mines', 'Sokoban', 'Dlvl 5-9', 'Dlvl 10-14', 'Dlvl 15-20', 'Dlvl 21 and below', 'Quest and other', 'Gehennom', 'Planes']

def killer(r):
    d = r['death']
    d = re.sub(r' \(with the Amulet\)', '', d)
    m = re.match(r'(?:killed by|poisoned by|petrified by|drowned in [a-z ]+ by|burned by|dissolved in|crushed to death by|choked on|touched|turned to stone by) ?(?:an? |the )?(.*)', d)
    if d.startswith('petrified') or 'cockatrice' in d or 'chickatrice' in d: return 'petrified (cockatrice)' if ('cockatrice' in d or 'chickatrice' in d) else 'petrified by ' + (m.group(1) if m else d)
    if d.startswith('drowned'): return 'drowned'
    if 'lava' in d: return 'lava'
    if d.startswith('choked'): return 'choked on food'
    if d.startswith('killed by') and m:
        k = m.group(1)
        k = re.sub(r"'s explosion", ' explosion', k)
        return k
    return d

if __name__ == '__main__':
    c = cu.load()
    dead = [r for r in c if r['dead'] and not r['death'].startswith('escaped')]
    out = {}
    for s in ORDER:
        rs = [r for r in dead if stage(r) == s]
        ns = [r for r in rs if near(r)]
        t = [int(r['turns']) for r in rs]
        out[s] = dict(n=len(rs), n_near=len(ns), median_turn=st.median(t) if t else None,
                      q=[st.quantiles(t, n=4)[0], st.quantiles(t, n=4)[2]] if len(t) > 4 else None,
                      top=collections.Counter(killer(r) for r in rs).most_common(8),
                      top_near=collections.Counter(killer(r) for r in ns).most_common(8),
                      top_ord=collections.Counter(killer(r) for r in rs if not near(r)).most_common(8))
    json.dump(out, open('data/killers-stage.json', 'w'), indent=1)
    tot = len(dead)
    for s in ORDER:
        o = out[s]; print(s, o['n'], f"{100*o['n']/tot:.1f}%", 'near', o['n_near'], 'med turn', o['median_turn'], o['q'])
        print('   all:', o['top'][:6]); print('   near:', o['top_near'][:6])
    print('dead', tot, 'near total', sum(1 for r in c if near(r)), 'near dead', sum(1 for r in dead if near(r)))
