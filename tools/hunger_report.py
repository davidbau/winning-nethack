#!/usr/bin/env python3
"""Tables from hunger_nao.py and hunger_ybc.py outputs.  usage: hunger_report.py NAO.json YBC.json OUT.json"""
import json, sys, collections
PHASES = ['pre5k', '5-15k', '15k+']
ST = ['satiated', 'not_hungry', 'hungry', 'weak', 'fainting']
ROLES = ['Arc', 'Val', 'Wiz', 'Mon', 'all']
nao = json.load(open(sys.argv[1])); ybc = json.load(open(sys.argv[2]))
units = [dict(p) for p in nao['pieces']] + ybc
COH = ['strong', 'ordinary', 'ybc']


def roles_of(r):
    return [r, 'all'] if r in ROLES else ['all']


time = collections.defaultdict(collections.Counter)
eat = collections.defaultdict(collections.Counter)
for u in units:
    for rl in roles_of(u['role']):
        for ph, s, v in u['time']:
            time[(u['cohort'], rl, ph)][s] += v; time[(u['cohort'], rl, 'all')][s] += v
        for t, s, k in u['eats']:
            for ph in (('pre5k' if t < 5000 else '5-15k' if t < 15000 else '15k+'), 'all'):
                eat[(u['cohort'], rl, ph)]['n'] += 1
                eat[(u['cohort'], rl, ph)]['s:' + s] += 1
                eat[(u['cohort'], rl, ph)]['k:' + k] += 1
prays = [dict(p, cohort=p['cohort']) for p in nao['prayers']]
for u in ybc:
    for p in u['prays']: prays.append(dict(p, cohort='ybc', role=u['role'], game=u['game']))


def gapbin(g):
    return 'first' if g is None else '<500' if g < 500 else '500-999' if g < 1000 else '1000-1999' if g < 2000 else '2000+'


pr = collections.defaultdict(collections.Counter)
for p in prays:
    hungry = p['status'] in ('weak', 'fainting') or p.get('trouble') in (9,)
    for rl in roles_of(p['role']):
        k = (p['cohort'], rl)
        pr[k]['prayers'] += 1
        if hungry:
            pr[k]['hunger'] += 1; pr[k]['gap:' + gapbin(p['gap'])] += 1
            pr[k]['games:' + str(p['game'])] = 1
            if p.get('p_type') == 0: pr[k]['too_soon'] += 1
        if p['status'] == 'hungry': pr[k]['while_hungry_only'] += 1
games = collections.defaultdict(set)
for u in units:
    for rl in roles_of(u['role']): games[(u['cohort'], rl)].add(u['game'])
out = {'time': {}, 'eat': {}, 'pray': {}}
for c in COH:
    for rl in ROLES:
        for ph in PHASES + ['all']:
            T = time[(c, rl, ph)]; tot = sum(T.values())
            if tot: out['time'][f'{c}|{rl}|{ph}'] = {'turns': tot, **{s: round(100 * T[s] / tot, 2) for s in ST}}
            E = eat[(c, rl, ph)]
            if E['n']: out['eat'][f'{c}|{rl}|{ph}'] = dict(E)
        P = pr[(c, rl)]
        if P['prayers']:
            out['pray'][f'{c}|{rl}'] = {'games': len(games[(c, rl)]), 'prayers': P['prayers'], 'hunger_prayers': P['hunger'],
                                       'games_with_hunger_prayer': sum(1 for k in P if k.startswith('games:')),
                                       'too_soon_engine': P['too_soon'],
                                       **{k: v for k, v in P.items() if k.startswith('gap:')}}
json.dump(out, open(sys.argv[3], 'w'), indent=1)
for sec in ('time', 'eat', 'pray'):
    print('==', sec)
    for k, v in out[sec].items(): print(k, v)
