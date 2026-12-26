#!/usr/bin/env python3
"""Spot-check prayer detections against a pyte replay.  usage: prayer_spot.py 's0.jsonl,s1.jsonl,s2.jsonl' OUT.txt N
For N random prayers (spread over cohorts) replay the piece, find the frame where the top line shows
'You begin praying', and read the real status lines (HP, max HP, hunger token) and the top-line messages of the
following frames.  Compare with the scan record."""
import sys, re, json, struct, random, collections
import pyte
random.seed(11)
STAT = re.compile(r' T:(\d+)')
HPR = re.compile(r'HP:(\d+)\s*\((\d+)\)')
HUN = re.compile(r'T:\d+\s*(Hungry|Weak|Fainting|Fainted|Satiated)')
def replay(path, wantT):
    d = open(path, 'rb').read(); i = 0
    scr = pyte.Screen(80, 24); st = pyte.ByteStream(scr); T = None
    found = None; msgs = []; post = None
    while i + 12 <= len(d):
        s, u, l = struct.unpack_from('<III', d, i); i += 12
        st.feed(d[i:i + l]); i += l
        rows = [r.rstrip() for r in scr.display]
        for r in rows[20:]:
            m = STAT.search(r)
            if m: T = int(m.group(1))
        top = ' | '.join(r for r in rows[:3] if r)
        bot = ' '.join(rows[21:24])
        if found is None and 'You begin praying' in top and T is not None and abs(T - wantT) <= 3:
            hp = HPR.search(bot); hun = HUN.search(bot)
            found = {'T': T, 'HP': int(hp.group(1)) if hp else None, 'MHP': int(hp.group(2)) if hp else None, 'hunger': hun.group(1) if hun else '', 'bot': bot[:120]}
            msgs = []
        elif found is not None and len(msgs) < 14:
            if top and (not msgs or msgs[-1] != top): msgs.append(top[:140])
            hp = HPR.search(bot)
            if post is None and hp and T is not None and T >= found['T'] + 3: post = (int(hp.group(1)), int(hp.group(2)))
            if len(msgs) >= 14: break
        if found is not None and T is not None and T > found['T'] + 8: break
    return found, msgs, post

if __name__ == '__main__':
    S = [json.loads(l) for f in sys.argv[1].split(',') for l in open(f)]
    N = int(sys.argv[3]); cand = []
    for s in S:
        for p in s['prayers']:
            cand.append((s['group'], s['file'], p))
    random.shuffle(cand)
    pick = []; per = collections.Counter(); seen = set()
    for g, f, p in cand:
        if per[g] >= N // 3 + 1 or (f, p['T']) in seen: continue
        per[g] += 1; seen.add((f, p['T'])); pick.append((g, f, p))
    lines = []; tot = collections.Counter()
    for g, f, p in pick[:N]:
        try: found, msgs, post = replay('/share/u/davidbau/nao/ttyrec-cache/' + f, p['T'])
        except Exception as e: lines.append('ERR %s %r' % (f, e)); continue
        tot['n'] += 1
        if not found: tot['not_found'] += 1; lines.append('== %s %s T=%s: prayer frame NOT found in replay' % (g, f, p['T'])); continue
        okhp = found['HP'] == p['HP'] and (found['MHP'] == p['MHP'] or found['MHP'] is None or p['MHP'] is None)
        hs_real = {'Hungry': 'H', 'Weak': 'W', 'Fainting': 'F', 'Fainted': 'F', 'Satiated': ''}.get(found['hunger'], '')
        okhs = hs_real == p['hs']
        shimmer_real = any('shimmering light' in m for m in msgs)
        tot['hp_ok'] += okhp; tot['hs_ok'] += okhs; tot['shimmer_ok'] += (shimmer_real == bool(p['out'].get('shimmer')))
        lines.append('== %s %s T=%s Dlvl=%s XL=%s' % (g, f, p['T'], p['D'], p['XL']))
        lines.append('   scan   HP %s/%s hunger=%r out=%s post=%s/%s' % (p['HP'], p['MHP'], p['hs'], sorted(p['out']), p.get('HPa'), p.get('MHPa')))
        lines.append('   replay HP %s/%s hunger=%r post=%s shimmer=%s' % (found['HP'], found['MHP'], found['hunger'], post, shimmer_real))
        for m in msgs[:7]: lines.append('      top: ' + m)
    lines.insert(0, 'TOTAL %s' % dict(tot))
    open(sys.argv[2], 'w').write('\n'.join(lines) + '\n')
    print(dict(tot))
