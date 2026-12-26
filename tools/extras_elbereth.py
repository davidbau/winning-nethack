#!/usr/bin/env python3
"""Classify Elbereth engraving episodes from extras_extract output.

usage: extras_elbereth.py ELBDIR XLOG OUT.json
"""
import json, os, re, sys, glob, collections, random

ELB = re.compile(r'write in the dust here\?.*Elbereth')
HYP = re.compile(r'like a hypocrite|engraving beneath you fades')
FIGHT = re.compile(r'^You (?:hit|miss|kill|destroy|bite|smite|bash|strike|slash|stab|thrust|whip|kick|zap|fire|throw)\b')
WORK = re.compile(r'want to write\?|type of (?:scroll|spellbook) do you want to write|You cast|Cast which spell|As you read|What do you want to read|You feel charged up|apply\?')
PRAY = re.compile(r'You begin praying')
EAT = re.compile(r'You (?:begin|finish) eating|You eat|This .* (?:tastes|is delicious)')
PETL = set('dfu')
BANDS = [(1, 4), (5, 9), (10, 14), (15, 19), (20, 24), (25, 29), (30, 99)]
def band(d):
    for i, (a, b) in enumerate(BANDS):
        if a <= d <= b: return i
    return len(BANDS) - 1

def game_of(fname):
    m = re.match(r'(.+?)-(\d{9,10})', fname)
    return (m.group(1), m.group(2)) if m else None

def load_xlog(p):
    x = {}
    for line in open(p, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in r: x[(r['name'], r['starttime'])] = r
    return x

def group(r):
    if r['death'] == 'ascended': return 'ascended'
    a = r.get('achieveX', '')
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r.get('maxlvl', 0)) >= 20: return 'near'
    return None

def episodes_of(piece, game_turns):
    msgs, ser = piece['msgs'], piece['series']
    if not ser: return []
    # engraving events: prompt rows containing the full word, dedup within the same turn
    ev = []
    for t, x in [(m[0], m[1]) for m in msgs]:
        if ELB.search(x):
            if not ev or ev[-1] != t: ev.append(t)
    if not ev: return []
    T = [r[0] for r in ser]
    import bisect
    def row_at(t):
        i = bisect.bisect_right(T, t) - 1
        return ser[max(i, 0)]
    eps = []; cur = None
    for t in ev:
        r = row_at(t); pos = (r[5], r[6]); d = r[1]
        if cur and cur['d'] == d and pos == cur['pos'] and t - cur['t1'] <= 150:
            cur['t1'] = t; cur['n'] += 1
        else:
            if cur: eps.append(cur)
            cur = dict(t0=t, t1=t, n=1, d=d, pos=pos)
    if cur: eps.append(cur)
    out = []
    for e in eps:
        t0, t1 = e['t0'], e['t1']
        # leave time: first row after t1 where position differs for 3 consecutive rows or dlvl changes
        i = bisect.bisect_left(T, t1); leave = None; bad = 0
        for r in ser[i:]:
            if r[1] != e['d'] or (r[5], r[6]) != e['pos']:
                bad += 1
                if bad >= 3 or r[1] != e['d']: leave = r[0]; break
            else: bad = 0
        end_of_piece = ser[-1][0]
        stayed_to_end = leave is None
        leave = leave if leave is not None else end_of_piece
        rows = [r for r in ser if t0 <= r[0] <= leave]
        first = row_at(t0)
        if not first[3] or first[2] is None: continue
        hpf = first[2] / first[3] if first[3] else None
        early = [r for r in ser if t0 <= r[0] <= t0 + 10]
        def nopet(letters): return sum(1 for c in letters if c not in PETL)
        n1_early = max((nopet(r[9]) if r[7] else 0 for r in early), default=0)  # coarse; n1 counted incl. pets
        n3_early = max((nopet(r[9]) for r in early), default=0)
        adj_early = max((r[7] for r in early), default=0)
        hostile_frac = (sum(1 for r in rows if nopet(r[9]) > 0) / len(rows)) if rows else 0
        def hp_at(dt):
            r = row_at(t1 + dt)
            return (r[2] / r[3]) if r[3] and r[2] is not None else None
        ms = [m for m in msgs if t0 <= m[0] <= leave + 1]
        cnt = collections.Counter()
        for _, x in ms:
            if HYP.search(x): cnt['hypocrite'] += 1
            if FIGHT.search(x): cnt['fight'] += 1
            if WORK.search(x) and not ELB.search(x): cnt['work'] += 1
            if PRAY.search(x): cnt['pray'] += 1
            if EAT.search(x): cnt['eat'] += 1
        prayed_after = any(PRAY.search(m[1]) for m in msgs if leave <= m[0] <= leave + 30)
        died = bool(game_turns) and (game_turns - leave <= 50) and stayed_to_end is False and False
        out.append(dict(t0=t0, t1=t1, n=e['n'], d=e['d'], xl=first[4], hpf=hpf, mhp=first[3], hp0=first[2],
                        adj_early=adj_early, n3_early=n3_early, hostile_frac=round(hostile_frac, 2),
                        stay=leave - t0, hp50=hp_at(50), hp200=hp_at(200),
                        hpmax=max((r[2] / r[3] for r in rows if r[3] and r[2] is not None), default=None),
                        acts=dict(cnt), prayed_after=prayed_after, stayed_to_end=stayed_to_end,
                        last_turn=end_of_piece, game_turns=game_turns))
    return out

def classify(e):
    a = e['acts']
    if a.get('hypocrite') or a.get('fight', 0) >= 3: return 'fight-from'
    if a.get('work', 0) >= 2: return 'work-camp'
    hostile_start = e['n3_early'] > 0
    low = e['hpf'] is not None and e['hpf'] < 0.5
    if hostile_start and (low or e['adj_early'] > 0): return 'escape'
    gain = (e['hpmax'] - e['hpf']) if e['hpmax'] is not None and e['hpf'] is not None else 0
    if (e['hpf'] is not None and e['hpf'] < 0.7) and gain >= 0.15 and e['hostile_frac'] < 0.5: return 'heal'
    if not hostile_start and e['stay'] >= 15:
        return 'rest/wait (prayer follows)' if e['prayed_after'] else 'rest/wait'
    return 'unknown'

def main():
    elbdir, xlogp, outp = sys.argv[1:4]
    x = load_xlog(xlogp); rows = []
    for f in sorted(glob.glob(os.path.join(elbdir, '*.json'))):
        g = game_of(os.path.basename(f)); r = x.get(g) if g else None
        if not r: continue
        grp = group(r)
        if not grp: continue
        piece = json.load(open(f))
        for e in episodes_of(piece, int(r['turns'])):
            e.update(group=grp, name=g[0], game=g[0] + '-' + g[1], cls=classify(e), piece=os.path.basename(f)); rows.append(e)
    json.dump(rows, open(outp, 'w'))
    print(len(rows), 'episodes', collections.Counter((e['group'], e['cls']) for e in rows))

if __name__ == '__main__': main()
