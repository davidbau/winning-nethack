#!/usr/bin/env python3
"""Blindness episodes, ybc against people (teleport #4179): source, length, outcome, and what the hero did while
blind, from the screen.  An episode starts at a blinding message and ends at "You can see again", death, or 500
turns.
usage: tactics_blindness.py NAO_SCANDIR OUT.json ROLE=YBC_PANEL..."""
import collections, json, multiprocessing as mp, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combat_lib as cl
import combat_analyze as ca

SRC = [('yellow light', r'blinded by a blast of light'), ('raven', r'raven blinds you'),
       ('cream pie', r'creamed|Yecch'), ('camera', r'blinded by the flash'), ('magic trap flash', r'momentarily blinded by a flash of light'),
       ('engulfed', r"You can't see in here"),
       ('potion or vapour', r'suddenly gets dark|Everything suddenly goes dark'),
       ('venom', r'^You are blinded by .*venom'), ('cloud of darkness', r'cloud of darkness falls')]
END = re.compile(r'You can see again|vision quickly clears|You can see\.$')
ACT = {'Elbereth': re.compile(r'write in the dust here\? Elbereth'), 'pray': re.compile(r'^# pray$|You begin praying'),
       'melee': re.compile(r'^You (hit|miss|lash|kill|smite|bite|kick) (it|the)'),
       'apply': re.compile(r'What do you want to use or apply'), 'quaff': re.compile(r'What do you want to drink'),
       'eat': re.compile(r'What do you want to eat'), 'fire or throw': re.compile(r'What do you want to (fire|throw)|^It is (hit|missed)'),
       'attacked': re.compile(r'^It (hits|bites|kicks|stings|butts|touches|claws)')}


def piece(a):
    path, = a
    recs = cl.load(path)
    msgs = [m for m in recs if m['k'] == 'm' and m.get('t') is not None]
    died = next((m['t'] for m in msgs if m['x'].startswith('You die')), None)
    out = []; i = 0
    while i < len(msgs):
        m = msgs[i]
        src = next((n for n, p in SRC if re.search(p, m['x'])), None)
        if not src: i += 1; continue
        t0 = m['t']; t1 = None; acts = collections.Counter(); j = i + 1
        while j < len(msgs) and msgs[j]['t'] <= t0 + 500:
            x = msgs[j]['x']
            if END.search(x): t1 = msgs[j]['t']; break
            if x.startswith('You die'): break
            for k, p in ACT.items():
                if p.search(x): acts[k] += 1
            j += 1
        end = t1 if t1 is not None else (died if died is not None and died <= t0 + 500 else None)
        out.append({'src': src, 'd': m.get('d'), 'hp0': m.get('hp'), 'mhp': m.get('mhp'), 't0': t0,
                    'len': (end - t0) if end is not None else None, 'cleared': t1 is not None,
                    'died_blind': t1 is None and died is not None and died <= t0 + 500,
                    'acts': dict(acts)})
        i = j if j > i else i + 1
    return out


def main(nao, outp, *panels):
    todo = []
    for p in ca.cohort_pieces():
        if p['group'] == 'ascended': continue
        f = os.path.join(nao, p['id'] + '.jsonl')
        if os.path.exists(f): todo.append(('people', (p['role'] or '')[:3], f))
    for spec in panels:
        role, d = spec.split('=')
        for g in map(json.loads, open(os.path.join(d, 'games.jsonl'))):
            f = os.path.join(d, 'scan', '%s.ttyrec.jsonl' % g['seed'])
            if os.path.exists(f): todo.append(('ybc', role, f))
    with mp.Pool(8) as pool:
        res = pool.map(piece, [(t[2],) for t in todo], chunksize=4)
    eps = [dict(e, side=s, role=r, file=os.path.basename(f)) for (s, r, f), es in zip(todo, res) for e in es]
    json.dump(eps, open(outp, 'w'))
    for side in ('ybc', 'people'):
        for src in sorted({e['src'] for e in eps}):
            es = [e for e in eps if e['side'] == side and e['src'] == src]
            if not es: continue
            lens = sorted(e['len'] for e in es if e['len'] is not None)
            a = collections.Counter(); 
            for e in es:
                for k in e['acts']: a[k] += 1
            print(side, src, 'n', len(es), 'died blind', sum(e['died_blind'] for e in es), 'cleared', sum(e['cleared'] for e in es),
                  'median len', lens[len(lens) // 2] if lens else None, 'episodes with:', dict(a.most_common()))


if __name__ == '__main__':
    main(*sys.argv[1:])
