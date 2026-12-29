# For every game where a temple priest greeted the hero: was the priest ever looked at, what did the
# disposition belief hold, and did the donation code ever walk to or chat with the priest? (#4180)
import re, sys, glob, json, collections, bisect
RUN = '/var/tmp/davidbau-ybc/run'
tot = collections.Counter()
for key in ('val', 'wiz', 'arc', 'mon'):
    name = f'ybc-unicorn-rh-ctl-{key}-5835e265a0'
    G = {json.loads(l)['seed']: json.loads(l) for l in open(f'{RUN}/{name}.jsonl')}
    C = collections.Counter()
    for seed, g in G.items():
        intone = []; look = collections.Counter(); disp = collections.Counter(); c = collections.Counter(); forb = 0; belief = collections.Counter()
        for line in open(f'{RUN}/{name}/{seed}.log', errors='replace'):
            if 'riest' not in line and 'forbidding' not in line and not line.startswith('prot-trip'): continue
            p = line.split()
            if p[0] == 'n' and len(p) > 2:
                if 'intones' in line: intone.append(int(p[1]))
                elif 'forbidding feeling' in line: forb += 1
                elif p[2] == 'message' and re.search(r'\((?:peaceful|hostile|tame)?[^)]*priest', line):
                    look['peaceful' if 'peaceful' in line else 'other'] += 1
                elif p[2] == 'disp-near' and 'priest' in p[-1]: disp['unknown'] += 1
                elif p[2] == 'belief' and p[3] == 'disposition' and 'riest' in line:
                    belief[' '.join(p[5:9])[:60]] += 1
            elif p[0].startswith('priest-') or p[0].startswith('prot-trip'): c[p[0]] += 1
        if not intone: continue
        C['heroes greeted by a temple priest'] += 1
        tr = g['heroTrajectory']; fi = {f: i for i, f in enumerate(tr['fields'])}
        peak = 0; funded = False
        for s in tr['samples']:
            peak = max(peak, s[fi['xpLevel']])
            if s[fi['turn']] >= intone[0] and s[fi['gold']] >= 400 * peak: funded = True
        C['.. with a forbidding feeling (cross-aligned temple)'] += forb > 0
        C['.. priest looked at, answer says peaceful'] += look['peaceful'] > 0
        C['.. priest looked at, other answer'] += (look['other'] > 0 and not look['peaceful'])
        C['.. priest never looked at'] += not look
        C['.. priest near with disposition unknown (disp-near), any turn'] += disp['unknown'] > 0
        C['.. loose gold >= 400 x peak XL at a sample after the greeting'] += funded
        if funded:
            C['.... funded: priest looked at, peaceful'] += look['peaceful'] > 0
            C['.... funded: waited at the altar for a priest (priest-altar-wait)'] += c['priest-altar-wait'] > 0
            C['.... funded: walked to the priest (priest-walk)'] += c['priest-walk'] > 0
            C['.... funded: chat started (priest-donate)'] += c['priest-donate'] > 0
            C['.... funded: a protection trip was active at some time'] += c['prot-trip-start'] > 0
            print(key, seed, 'intones', len(intone), 'first T', intone[0], 'forbidding', forb, 'looks', dict(look), 'disp-near unknown', disp['unknown'], dict(c), dict(belief))
        C['.. walked to the priest (priest-walk), any funding'] += c['priest-walk'] > 0
        C['.. chat started (priest-donate), any funding'] += c['priest-donate'] > 0
    tot.update(C)
    print(key, json.dumps(C, indent=1))
print('all', json.dumps(tot, indent=1))
