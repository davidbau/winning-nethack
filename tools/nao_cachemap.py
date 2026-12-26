#!/usr/bin/env python3
"""Map the ttyrec cache to games by TIME OVERLAP instead of by filename key.

The grab names a file  <player>-<gamestart>-<FILESTAMP>.ttyrec  after the game it was fetched for
(the harvest pipeline names it  <player>-<gamestart>.ttyrec ).  A file fetched for one game can
also cover the start of another game by the same player (a session that spans several games, a
reconnect, a restored game).  This tool measures each file's real span from its records and then
asks, for every game in the xlog, which cached files overlap [starttime, endtime].

  nao_cachemap.py spans [--cache DIR] [--out spans.jsonl]      build/update the span table (resumable)
  nao_cachemap.py map   [--spans spans.jsonl] [--xlog F] [--out DIR] [--cohort asc,near,all]
                                                               join games to files, write manifest + stats

Span table row: {file, account, size, start, end, nrec, key_start, style, tail_ok}
  start = first record's timestamp, end = last record's timestamp (found by walking the record chain
  back from the end of the file, so no full read).
Manifest row (one per game): {name, starttime, endtime, group, files:[{file, start, end, keyed, covers_start}],
  covers_start, keyed_covers_start, gaps:[[from,to,secs]...], coverage}
"""
import argparse, glob, json, os, re, struct, sys, calendar, time, collections

CACHE = os.path.expanduser('~/nao/ttyrec-cache')
XLOG = os.path.expanduser('~/nao/xlog500.txt')
GRAB_RE = re.compile(r'^(?P<name>.+)-(?P<gs>\d{9,10})-(?P<stamp>\d{4}-\d\d-\d\d\.\d\d_\d\d_\d\d\.\d+)\.ttyrec$')
HARV_RE = re.compile(r'^(?P<name>.+)-(?P<gs>\d{9,10})\.ttyrec$')
TAIL = 1 << 18          # bytes read from the end to find the last record
SLACK = 180             # a file starting this much after the game start still "starts" the game


def first_record(fh):
    b = fh.read(12)
    if len(b) < 12:
        return None
    s, u, l = struct.unpack('<III', b)
    return s + u / 1e6, l


def last_record_time(fh, size, t0):
    """Walk the record chain back from EOF: find an offset in the last TAIL bytes whose header looks
    like a record (sec in [t0-1d, t0+60d], usec < 1e6) and whose chain lands exactly on EOF."""
    lo = max(12, size - TAIL)
    fh.seek(lo)
    buf = fh.read(size - lo)
    n = len(buf)
    best = None
    for i in range(0, n - 12):
        s, u, l = struct.unpack_from('<III', buf, i)
        if u >= 1000000 or s < t0 - 86400 or s > t0 + 60 * 86400:
            continue
        j = i
        last = None
        ok = False
        while j + 12 <= n:
            s2, u2, l2 = struct.unpack_from('<III', buf, j)
            if u2 >= 1000000 or s2 < t0 - 86400 or s2 > t0 + 60 * 86400 or j + 12 + l2 > n:
                break
            last = s2 + u2 / 1e6
            j += 12 + l2
            if j == n:
                ok = True
                break
        if ok:
            best = last
            break
    return best


def full_scan(path, t0):
    last = t0
    nrec = 0
    with open(path, 'rb') as fh:
        while True:
            b = fh.read(12)
            if len(b) < 12:
                break
            s, u, l = struct.unpack('<III', b)
            last = s + u / 1e6
            nrec += 1
            fh.seek(l, 1)
    return last, nrec


def span_of(path):
    size = os.path.getsize(path)
    with open(path, 'rb') as fh:
        fr = first_record(fh)
        if fr is None:
            return None
        t0, _ = fr
        end = last_record_time(fh, size, t0) if size > 24 else t0
        tail_ok = end is not None
        nrec = None
    if end is None:                  # a very large final record: walk the whole chain
        end, nrec = full_scan(path, t0)
    return t0, end, nrec, tail_ok


def cmd_spans(a):
    done = {}
    if os.path.exists(a.out):
        for line in open(a.out):
            r = json.loads(line)
            done[r['file']] = r
    files = sorted(f for f in os.listdir(a.cache) if f.endswith('.ttyrec'))
    new = 0
    with open(a.out, 'a') as out:
        for f in files:
            p = os.path.join(a.cache, f)
            size = os.path.getsize(p)
            if f in done and done[f]['size'] == size:
                continue
            m = GRAB_RE.match(f); style = 'grab'
            if not m:
                m = HARV_RE.match(f); style = 'harvest'
            if not m:
                continue
            sp = span_of(p)
            if sp is None:
                continue
            t0, end, nrec, tail_ok = sp
            row = dict(file=f, account=m.group('name'), size=size, start=t0, end=end, nrec=nrec,
                       key_start=int(m.group('gs')), style=style, tail_ok=tail_ok)
            out.write(json.dumps(row) + '\n'); new += 1
            if new % 500 == 0:
                out.flush(); print(f'{new} spans', file=sys.stderr)
    print(f'spans: {len(files)} files, {new} new', file=sys.stderr)


def parse_xlog(path):
    for line in open(path, errors='replace'):
        d = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in d and 'starttime' in d and 'endtime' in d:
            yield d


def group_of(r):
    a = r.get('achieveX', '')
    if r.get('death') == 'ascended':
        return 'asc'
    try:
        if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r.get('maxlvl', 0)) >= 20:
            return 'near'
    except ValueError:
        pass
    return 'other'


def cmd_map(a):
    spans = collections.defaultdict(list)
    for line in open(a.spans):
        r = json.loads(line)
        spans[r['account']].append(r)
    for v in spans.values():
        v.sort(key=lambda r: r['start'])
    want = set(a.cohort.split(','))
    os.makedirs(a.out, exist_ok=True)
    rows = []
    for g in parse_xlog(a.xlog):
        if not g.get('version', '').startswith('5.0'):
            continue
        grp = group_of(g)
        if 'all' not in want and grp not in want:
            continue
        st, en = int(g['starttime']), int(g['endtime'])
        files = []
        for r in spans.get(g['name'], []):
            if r['end'] >= st - 1 and r['start'] <= en + 60:
                files.append(dict(file=r['file'], start=r['start'], end=r['end'],
                                  keyed=(r['key_start'] == st), size=r['size']))
        files.sort(key=lambda f: f['start'])
        covers = any(f['start'] <= st + SLACK and f['end'] >= st for f in files)
        covers_early = any(f['start'] <= st + SLACK and f['end'] >= st and f['start'] < st - 120 for f in files)
        keyed = [f for f in files if f['keyed']]
        keyed_covers = any(f['start'] <= st + SLACK and f['end'] >= st for f in keyed)
        gaps = []
        cur = max(st, files[0]['start']) if files else None
        covered = 0.0
        for f in files:
            s, e = max(f['start'], st), min(f['end'], en)
            if e <= s:
                continue
            if cur is not None and s - cur > 120:
                gaps.append([round(cur), round(s), round(s - cur)])
            covered += e - max(s, cur if cur is not None else s)
            cur = max(cur or e, e)
        dur = max(1, en - st)
        rows.append(dict(name=g['name'], starttime=st, endtime=en, group=grp, role=g.get('role'),
                         death=g.get('death'), turns=int(g.get('turns', 0)),
                         files=files, covers_start=covers, covers_early=covers_early,
                         keyed_covers_start=keyed_covers, n_keyed=len(keyed), gaps=gaps,
                         coverage=round(min(1.0, covered / dur), 3)))
    with open(os.path.join(a.out, 'GAME-MAP.jsonl'), 'w') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')
    stats = collections.OrderedDict()
    for grp in ('asc', 'near', 'other'):
        rs = [r for r in rows if r['group'] == grp]
        if not rs:
            continue
        have = [r for r in rs if r['files']]
        stats[grp] = dict(games=len(rs), with_any_file=len(have),
                          keyed_covers_start=sum(r['keyed_covers_start'] for r in rs),
                          overlap_covers_start=sum(r['covers_start'] for r in rs),
                          gained=sum(r['covers_start'] and not r['keyed_covers_start'] for r in rs),
                          covers_from_earlier_file=sum(r['covers_early'] for r in rs),
                          with_gap=sum(bool(r['gaps']) for r in have),
                          median_coverage=sorted(r['coverage'] for r in have)[len(have) // 2] if have else None)
    json.dump(stats, open(os.path.join(a.out, 'GAME-MAP-STATS.json'), 'w'), indent=1)
    print(json.dumps(stats, indent=1))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('spans'); s.add_argument('--cache', default=CACHE)
    s.add_argument('--out', default=os.path.expanduser('~/nao/events/grab/spans.jsonl'))
    m = sub.add_parser('map'); m.add_argument('--spans', default=os.path.expanduser('~/nao/events/grab/spans.jsonl'))
    m.add_argument('--xlog', default=XLOG); m.add_argument('--out', default=os.path.expanduser('~/nao/events/grab'))
    m.add_argument('--cohort', default='asc,near')
    a = ap.parse_args()
    os.makedirs(os.path.dirname(getattr(a, 'out')) if a.cmd == 'spans' else a.out, exist_ok=True)
    {'spans': cmd_spans, 'map': cmd_map}[a.cmd](a)


if __name__ == '__main__':
    main()
