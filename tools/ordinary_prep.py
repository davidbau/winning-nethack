#!/usr/bin/env python3
"""Prepare the ordinary-game pieces for the ordinary-play comparison (run on quadro).
usage: ordinary_prep.py OUTDIR
       ordinary_prep.py --check N     (self-test on N strong pieces per layout class, see below)
Reads ~/nao/events/v2/ord_pieces.json (the ordinary cohort: games of 5,000+ turns that ended above Dlvl 20 without
entering Gehennom, not ascended, not near-ascended; 700 pieces from 244 accounts) and the native-size extractions
~/nao/events/v2/rawOrd (tty, tty3, small) and ~/nao/events/v2/rawOrdC (curses).
Applies exactly what tools/v2_prep.py does to rawN for the headline variant "dd": curses pieces go through
v2_dedupe.dedupe, then every message record is split on runs of two or more spaces (rx2_messages rule).
A piece is kept when it passes the rawN status test (T parsed on >= 95% of message records, at most 5 backward
steps, at least one message); layout 'none' pieces (no status line, 12 of them) are left out, as legacy pieces are for rawN.
Writes OUTDIR/raw/<piece>.jsonl, OUTDIR/MANIFEST.json (one entry per kept piece, rawN manifest fields, group 'ordinary')
OUTDIR/dropped.json and OUTDIR/games/<name>-<start>.json (kind 'ordinary')."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rx2_messages as rm
from v2_dedupe import dedupe

def transform(recs, cls):
    """The v2_prep.py rule for variant dd: curses records through dedupe, then one record per message.  Returns the output lines."""
    ms = [r for r in recs if r['k'] == 'm']
    drop = dedupe([(r['t'], r['x']) for r in ms]) if cls == 'curses' else set()
    out = []; mi = 0
    for r in recs:
        if r['k'] != 'm':
            out.append(json.dumps(r, separators=(',', ':'))); continue
        keep = mi not in drop; mi += 1
        if not keep: continue
        parts = [p for p in rm.SPLIT.split(rm.MORE.sub('  ', r['x'])) if p.strip()]
        if len(parts) <= 1:
            r['x'] = parts[0] if parts else r['x']; out.append(json.dumps(r, separators=(',', ':'))); continue
        for p in parts:
            q = dict(r); q['x'] = p
            if not rm.MAPTAG.search(p): q.pop('win', None); q.pop('hx', None)
            out.append(json.dumps(q, separators=(',', ':')))
    return out


if sys.argv[1] == '--check':
    # reproduce the strong-player inputs: transform N rawN pieces (the first N of each layout class) and compare them byte for byte
    # with ~/nao/events/v2/ev_dd/raw, which v2_prep.py made from the same pieces
    mf = json.load(open(os.path.expanduser('~/nao/events/rawN/MANIFEST.json')))
    n = int(sys.argv[2]); same = tot = 0
    for cls in ('tty', 'curses'):
        for e in [e for e in mf if e['layout_class'] == cls][:n]:
            recs = [json.loads(l) for l in open(os.path.expanduser('~/nao/events/rawN/' + e['path'])).read().splitlines()]
            mine = '\n'.join(transform(recs, cls)) + '\n'
            ref = open(os.path.expanduser('~/nao/events/v2/ev_dd/raw/' + e['path'])).read()
            tot += 1; same += mine == ref
            print(cls, e['id'], 'identical' if mine == ref else 'DIFFERENT')
    print(same, 'of', tot, 'identical'); sys.exit(0)
OUT = sys.argv[1]
EV = os.path.expanduser('~/nao/events/v2')
os.makedirs(OUT + '/raw', exist_ok=True)
xlog = {}
for l in open(os.path.expanduser('~/nao/xlog500.txt'), errors='replace'):
    d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
    if 'name' in d: xlog[(d['name'], d['starttime'])] = d
op = json.load(open(EV + '/ord_pieces.json'))
man = []; dropped = []
for lab, lst in op.items():
    cls = 'curses' if lab == 'curses' else 'tty'
    src = EV + ('/rawOrdC' if cls == 'curses' else '/rawOrd')
    if lab == 'none':
        for pid in lst: dropped.append([pid, lab, 'no status line'])
        continue
    for pid in lst:
        path = '%s/%s.jsonl' % (src, pid)
        if not os.path.exists(path):
            dropped.append([pid, lab, 'no extraction']); continue
        lines = open(path).read().splitlines()
        recs = [json.loads(l) for l in lines]
        hdr = recs[0]; ms = [r for r in recs if r['k'] == 'm']
        nT = back = rt = 0; prev = None
        for r in ms:
            if r['t'] is not None:
                nT += 1
                if prev is not None and r['t'] < prev - 2: back += 1
                if prev is not None and 0 < r['t'] - prev <= 1000: rt += r['t'] - prev
                prev = r['t']
        rate = nT / len(ms) if ms else 0.0
        if not (rate >= 0.95 and back <= 5 and ms):
            dropped.append([pid, lab, 'status test: T rate %.3f, backward steps %d' % (rate, back)]); continue
        out_lines = transform(recs, cls)
        nout = len(out_lines) - (len(recs) - len(ms))
        with open('%s/raw/%s.jsonl' % (OUT, pid), 'w') as fo:
            fo.write('\n'.join(out_lines) + '\n')
        m = re.match(r'(.+?)-(\d{9,10})', pid); key = (m.group(1), m.group(2)); x = xlog[key]
        man.append({'id': pid, 'path': pid + '.jsonl', 'layout_class': cls, 'layout_label': lab, 'group': 'ordinary', 'game': list(key),
                    'role': x.get('role'), 'first_T': hdr.get('first_T'), 'last_T': hdr.get('last_T'), 'turns': min(rt, int(x['turns'])),
                    'n_msgs': len(ms), 'n_msgs_out': nout, 'T_rate': round(rate, 4), 'game_turns': int(x['turns']), 'death': x['death'], 'maxlvl': x.get('maxlvl')})
json.dump(man, open(OUT + '/MANIFEST.json', 'w'), indent=1)
json.dump(dropped, open(OUT + '/dropped.json', 'w'), indent=1)
# the ledger-style game records that optional_fs.py and the shop extractor read for kind, name, start, role
os.makedirs(OUT + '/games', exist_ok=True)
for e in man:
    json.dump({'name': e['game'][0], 'start': e['game'][1], 'kind': 'ordinary', 'role': e['role'], 'turns': e['game_turns'], 'death': e['death']},
              open('%s/games/%s-%s.json' % (OUT, e['game'][0], e['game'][1]), 'w'))
games = {tuple(e['game']) for e in man}
print(len(man), 'pieces kept,', len(dropped), 'dropped;', len(games), 'games,', len({g[0] for g in games}), 'accounts')
