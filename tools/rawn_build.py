#!/usr/bin/env python3
"""Build rawN: one merged raw directory, one jsonl per cohort recording piece (the 1,192 files of raw/).

usage: rawn_build.py OUTDIR            (run on quadro; reads ~/nao/events/{raw,raw2,raw3,v2/raw3fixed})
Rule per piece (layout label from data/sizeaudit-layouts.json):
  tty, tty3, small  -> symlink to raw2/<id>.jsonl          layout_class 'tty'
  curses            -> symlink to raw3/<id>.jsonl, or v2/raw3fixed/<id>.jsonl when the re-extraction is the
                       clean one, if the reader found a layout and parsed T on >= 95% of messages
                       (curses_report 'clean')            layout_class 'curses'
  none (no status)  -> copy of raw/<id>.jsonl              layout_class 'legacy-80x24'
  anything else (curses piece the reader could not handle) -> copy of raw/<id>.jsonl, 'legacy-80x24'
Writes MANIFEST.json, MANIFEST-old.json (message counts of the old raw/ file, for the old/new ratio) and checks
that all pieces of raw/ appear exactly once.
"""
import json, multiprocessing as mp, os, re, shutil, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn

H = os.path.expanduser('~/nao')
EV = H + '/events'
SRC = {'raw2': EV + '/raw2', 'raw3': EV + '/raw3', 'raw3fixed': EV + '/v2/raw3fixed', 'raw': EV + '/raw'}


def scan(path):
    """(header, n_msgs, T-parse rate, backward steps, robust observed turns).  Robust turns = sum of the forward
    steps of T between consecutive message records, ignoring steps over 1000 (a misread status digit gives a
    bogus first_T or last_T in the header: Airwolf-1782708291 reads last_T 824015 in a game of 87,093 turns)."""
    with open(path) as fh:
        h = json.loads(fh.readline())
        n = nT = 0; back = 0; prev = None; rt = 0
        for l in fh:
            if '"k":"m"' not in l[:12] and '"k": "m"' not in l[:12]:
                continue
            r = json.loads(l); n += 1
            if r['t'] is not None:
                nT += 1
                if prev is not None and r['t'] < prev - 2: back += 1
                if prev is not None and 0 < r['t'] - prev <= 1000: rt += r['t'] - prev
                prev = r['t']
    return h, n, (nT / n if n else 0.0), back, rt


def work(args):
    pid, src_new, src_old = args
    hn, nn, rate, back, rt = scan(src_new)
    ho, no, orate, _, ort = scan(src_old) if src_old != src_new else (hn, nn, rate, 0, rt)
    return pid, {'new': [nn, round(rate, 4), back, hn.get('first_T'), hn.get('last_T'), bool(hn.get('layout')), rt],
                 'old': [no, round(orate, 4), ho.get('first_T'), ho.get('last_T'), ort]}


def main(out):
    L = json.load(open(H + '/tools/sizeaudit-layouts.json'))
    rep = json.load(open(EV + '/v2/curses-report-final.json'))['pieces_detail']   # curses_report on v2/raw3final
    ep = {}
    for g in json.load(open(H + '/tools/events-pieces.json')):
        for p in g['pieces']:
            ep[p['file'][:-6]] = (p['first_T'], p['last_T'])
    xrows = rawn.load_xlog(H + '/xlog500.txt')
    by = {rawn.game_key(r): r for r in xrows}
    old = sorted(f[:-6] for f in os.listdir(SRC['raw']) if f.endswith('.jsonl'))
    assert len(old) == 1192, len(old)
    os.makedirs(out, exist_ok=True)
    plan = {}
    for pid in old:
        lab = L[pid][0]
        if lab in ('tty', 'tty3', 'small') and os.path.exists('%s/%s.jsonl' % (SRC['raw2'], pid)):
            plan[pid] = ('raw2', 'tty', lab)
        elif lab == 'curses':
            d = rep.get(pid)
            src = None
            if d and d['clean']:
                src = 'raw3fixed' if os.path.exists('%s/%s.jsonl' % (SRC['raw3fixed'], pid)) else 'raw3'
            plan[pid] = (src, 'curses', lab) if src else ('raw', 'legacy-80x24', lab)
        else:
            plan[pid] = ('raw', 'legacy-80x24', lab)
    jobs = [(pid, '%s/%s.jsonl' % (SRC[s], pid), '%s/%s.jsonl' % (SRC['raw'], pid)) for pid, (s, c, l) in plan.items()]
    with mp.Pool(16) as pool:
        stats = dict(pool.map(work, jobs, chunksize=4))
    man = []; old_counts = {pid: st['old'] for pid, st in stats.items()}; old_counts_tmp = old_counts
    for pid, (s, cls, lab) in sorted(plan.items()):
        m = re.match(r'(.+?)-(\d{9,10})', pid)
        key = (m.group(1), m.group(2)); r = by[key]
        st = stats[pid]; nn, rate, back, f, l, haslay, rt = st['new']
        dst = '%s/%s.jsonl' % (out, pid)
        if os.path.lexists(dst): os.remove(dst)
        if s == 'raw':
            shutil.copyfile('%s/%s.jsonl' % (SRC['raw'], pid), dst)
        else:
            os.symlink('%s/%s.jsonl' % (SRC[s], pid), dst)
        turns = min(rt, int(r['turns']))
        if cls == 'legacy-80x24':
            # no usable T in these pieces: the cohort builder's cleaned turn values (data/events-pieces.json)
            f, l = ep.get(pid, (f, l))
            turns = max(0, (l or 0) - (f or 0)) if f is not None and l is not None else 0
        man.append({'id': pid, 'path': pid + '.jsonl', 'source': s, 'layout_class': cls, 'layout_label': lab,
                    'group': rawn.group_of(r), 'game': [key[0], key[1]], 'role': r.get('role'), 'first_T': f, 'last_T': l,
                    'turns': turns, 'turns_old_raw': min(old_counts_tmp[pid][4], int(r['turns'])), 'status_ok': bool(rate >= 0.95 and back <= 5 and nn > 0 and cls != 'legacy-80x24'),
                    'n_msgs': nn, 'T_rate': rate, 'game_turns': int(r['turns']), 'death': r['death']})
    json.dump(man, open(out + '/MANIFEST.json', 'w'), indent=1)
    json.dump(old_counts, open(out + '/MANIFEST-old.json', 'w'))
    ids = [e['id'] for e in man]
    assert len(ids) == len(set(ids)) == 1192 and set(ids) == set(old)
    files = set(f[:-6] for f in os.listdir(out) if f.endswith('.jsonl'))
    assert files == set(old), 'directory differs from raw/'
    print('rawN built:', len(man), 'pieces')


if __name__ == '__main__':
    main(sys.argv[1])
