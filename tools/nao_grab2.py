#!/usr/bin/env python3
"""Download the ttyrecs of recent NAO 5.0 ascensions and near-ascenders, including split sessions.

Drop-in replacement for nao_grab.py (same options, same cache file names).  Fixes:

 1. COVERING FILE.  nao_grab.py kept only files whose START lies in [starttime-120, endtime+60].  A game that
    begins in the middle of a recording (the player connected earlier, played menus or an earlier game, then
    started this game in the same file) lives in a file that started BEFORE starttime-120 and was never
    fetched.  Now every file whose [start, end] overlaps [starttime-120, endtime+60] is taken, where end is
    the listed modification time (when the listing's clock agrees with the file names) or else the start
    of the next file, so the LAST file that starts at or before starttime-120 is always included.
 2. SIZE MISMATCH.  A file still growing when listed downloads larger than listed and used to be discarded
    ("FAILED (200)").  A download at least as large as the listed size is now accepted and marked growing;
    a cached file smaller than the current listed size is fetched again (the listing grew).  A game stays a
    candidate for --days days, so anything that failed is retried on every run until it leaves retention.
 3. DEDUPE ACROSS GAME KEYS.  A file already in the cache under another game's key (same player, same file
    stamp) is not fetched again.
 4. SIDECAR MANIFEST.  Per game: files, spans, covers-start flag, gaps > 120 s between consecutive files:
       <cache>/GRAB-MANIFEST.jsonl   (one record per run per game, append-only)
       <cache>/index/<player>-<starttime>.json   (latest state of the game)
    Spans before download are estimates (est=true); run tools/nao_cachemap.py spans/map for exact spans.

    nao_grab2.py [--days 8] [--cache DIR] [--dry-run] [--max-gb 8] [--xlog FILE] [--groups asc,near]
                 [--max-files-per-game 400] [--report FILE]

Polite to alt.org: one request at a time, at least 0.5 s apart, user agent 'nethack-briefing-research'.
--dry-run downloads nothing and writes nothing into the cache (the plan goes to --report or stdout).
"""
import argparse, calendar, glob, json, os, re, subprocess, sys, time

UA = 'nethack-briefing-research'
PAUSE = 0.5
BASE = 'https://www.alt.org/nethack/userdata'
FILE_RE = re.compile(r'href="[^"]+">([^<]+\.ttyrec)</a>\s+(\d{2}-\w{3}-\d{4}) (\d{2}:\d{2})\s+(\d+)')
MONTHS = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
_last = [0.0]


def polite():
    d = PAUSE - (time.time() - _last[0])
    if d > 0:
        time.sleep(d)
    _last[0] = time.time()


def curl(url, out=None, timeout=300):
    polite()
    cmd = ['curl', '-s', '-L', '-m', str(timeout), '-A', UA]
    if out:
        cmd += ['-o', out, '-w', '%{http_code}']
    else:
        cmd += ['-w', '\n%{http_code}']
    r = subprocess.run(cmd + [url], capture_output=True, text=True)
    if out:
        return r.stdout.strip(), None
    body, _, code = r.stdout.rpartition('\n')
    return code.strip(), body


def parse_rows(text):
    for line in text.split('\n'):
        d = dict(f.split('=', 1) for f in line.split('\t') if '=' in f)
        if 'role' in d and 'turns' in d:
            yield d


def group_of(r):
    a = r.get('achieveX', '')
    if r['death'] == 'ascended':
        return 'asc'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20:
        return 'near'
    return 'other'


def epoch(name):
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)\.(\d\d):(\d\d):(\d\d)', name)
    return calendar.timegm(tuple(map(int, m.groups()))) if m else None


def listing(player):
    """[(file, size, mtime_epoch_or_None)] sorted by start; None if the directory cannot be listed."""
    code, body = curl(f'{BASE}/{player[0]}/{player}/ttyrec/', timeout=60)
    if code != '200':
        return None
    rows = []
    for m in FILE_RE.finditer(body):
        f, d, t, size = m.group(1), m.group(2), m.group(3), int(m.group(4))
        dd, mon, yy = d.split('-')
        hh, mm = t.split(':')
        mt = calendar.timegm((int(yy), MONTHS[mon], int(dd), int(hh), int(mm), 0))
        rows.append((f, size, mt))
    rows.sort(key=lambda r: (epoch(r[0]) or 0, r[0]))
    # Is the listing clock the same as the file-name clock?  (mtime >= start for every file.)
    use_mtime = bool(rows) and all(r[2] + 60 >= (epoch(r[0]) or 0) for r in rows if epoch(r[0]))
    return [(f, s, mt if use_mtime else None) for f, s, mt in rows]


def plan_files(fl, st, en, max_files):
    """Files of one player's listing that overlap [st-120, en+60]; returns list of dicts."""
    ents = [(f, s, mt, epoch(f)) for f, s, mt in fl if epoch(f) is not None]
    out = []
    for i, (f, s, mt, e0) in enumerate(ents):
        if e0 > en + 60:
            continue
        nxt = ents[i + 1][3] if i + 1 < len(ents) else None
        end_est = mt if mt is not None else (nxt if nxt is not None else en + 60)
        if mt is not None and nxt is not None:
            end_est = max(mt, e0)      # trust the modification time
        if end_est < st - 120:
            continue
        out.append(dict(file=f, size=s, start=e0, end=end_est, est=True))
    if len(out) > max_files:
        out = out[:max_files]
    return out


def mark_coverage(files, st, en):
    covers = any(f['start'] <= st + 180 and f['end'] >= st for f in files)
    gaps = []
    cur = None
    for f in files:
        s = max(f['start'], st)
        if cur is not None and s - cur > 120 and f['start'] <= en:
            gaps.append([cur, s, s - cur])
        cur = max(cur or 0, min(f['end'], en)) if f['end'] > st else cur
    return covers, gaps


def cached_path(cache, name, gs, stamp_file):
    """Existing cache file for this player's file under ANY game key, else the compat path for this game."""
    stamp = stamp_file.replace(':', '_').replace('.ttyrec', '')
    hits = glob.glob(os.path.join(cache, f'{name}-*-{stamp}.ttyrec'))
    if hits:
        return hits[0], True
    return os.path.join(cache, f'{name}-{gs}-{stamp}.ttyrec'), False


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--days', type=float, default=8)
    ap.add_argument('--cache', default=os.path.expanduser('~/nao/ttyrec-cache'))
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--max-gb', type=float, default=8)
    ap.add_argument('--xlog', default=None, help='use this xlogfile instead of fetching')
    ap.add_argument('--groups', default='asc,near')
    ap.add_argument('--max-files-per-game', type=int, default=400)
    ap.add_argument('--report', default=None)
    a = ap.parse_args()
    groups = set(a.groups.split(','))

    if a.xlog:
        text = open(a.xlog, errors='replace').read()
    else:
        tmp = '/tmp/nao-xlog.tmp'
        curl('https://alt.org/nethack/xlogfile.nh500', out=tmp, timeout=600)
        text = open(tmp, errors='replace').read()
    rows = list(parse_rows(text))
    now = max(int(r['endtime']) for r in rows)
    cand = [r for r in rows if int(r['endtime']) >= now - a.days * 86400
            and r.get('version', '').startswith('5.0') and group_of(r) in groups]
    print(f'{len(cand)} candidate games ({sum(r["death"] == "ascended" for r in cand)} ascensions)', flush=True)

    listings = {}
    plan, total_new, n_new, n_have, n_grow = [], 0, 0, 0, 0
    games = []
    for r in sorted(cand, key=lambda r: r['endtime']):
        name, st, en = r['name'], int(r['starttime']), int(r['endtime'])
        if name not in listings:
            listings[name] = listing(name)
        fl = listings[name]
        if fl is None:
            print(f'  {name}-{st}: no public listing', flush=True)
            games.append(dict(name=name, starttime=st, endtime=en, listing=False))
            continue
        files = plan_files(fl, st, en, a.max_files_per_game)
        covers, gaps = mark_coverage(files, st, en)
        new_here = 0
        for f in files:
            path, other_key = cached_path(a.cache, name, st, f['file'])
            have = os.path.getsize(path) if os.path.exists(path) else None
            if have is not None and have >= f['size']:
                f['status'] = 'cached'; n_have += 1
            else:
                f['status'] = 'refetch' if have is not None else 'new'
                new_here += f['size']; total_new += f['size']; n_new += 1; n_grow += have is not None
                plan.append((r, f, path))
        old_style = [f for f in files if f['start'] >= st - 120]
        extra = [f for f in files if f['start'] < st - 120 or f['status'] == 'refetch']
        print(f'  {name}-{st} {r["role"]} {r["death"][:20]:20} {len(files):3} files, new {new_here / 1e6:7.1f} MB'
              f'{"" if covers else "  (no file covers the start)"}'
              f'{"  +covering file" if any(f["start"] < st - 120 for f in files) else ""}', flush=True)
        games.append(dict(name=name, starttime=st, endtime=en, group=group_of(r), role=r['role'], listing=True,
                          files=files, covers_start=covers, gaps=gaps, old_rule_files=len(old_style), new_bytes=new_here))
    print(f'to fetch: {n_new} files ({n_grow} re-fetches of grown files), {total_new / 1e9:.2f} GB; already cached: {n_have}')
    covering = sum(1 for g in games if g.get('listing') and any(f['start'] < g['starttime'] - 120 for f in g['files']))
    print(f'games whose covering file started before starttime-120: {covering} of {len(games)}')
    if a.report:
        with open(a.report, 'w') as fh:
            json.dump(dict(games=games, new_files=n_new, new_bytes=total_new, cached=n_have), fh)
    if a.dry_run:
        return
    if total_new > a.max_gb * 1e9:
        sys.exit(f'over the {a.max_gb} GB budget; raise --max-gb')
    os.makedirs(a.cache, exist_ok=True)
    os.makedirs(os.path.join(a.cache, 'index'), exist_ok=True)
    got = failed = 0
    for r, f, path in plan:
        name = r['name']
        code, _ = curl(f'{BASE}/{name[0]}/{name}/ttyrec/{f["file"]}', out=path + '.part')
        size = os.path.getsize(path + '.part') if os.path.exists(path + '.part') else -1
        if code == '200' and size >= f['size']:
            os.rename(path + '.part', path); got += 1
            f['status'] = 'got' if size == f['size'] else 'got-growing'
            f['got_size'] = size
        else:
            failed += 1
            f['status'] = f'failed-{code}-{size}'
            print(f'  FAILED {f["file"]} (http {code}, got {size}, listed {f["size"]}); retried on the next run', flush=True)
            if os.path.exists(path + '.part'):
                os.remove(path + '.part')
    print(f'downloaded {got} files, {failed} failed')
    stamp = int(time.time())
    with open(os.path.join(a.cache, 'GRAB-MANIFEST.jsonl'), 'a') as mf:
        for g in games:
            g['run'] = stamp
            mf.write(json.dumps(g) + '\n')
            json.dump(g, open(os.path.join(a.cache, 'index', f'{g["name"]}-{g["starttime"]}.json'), 'w'))


if __name__ == '__main__':
    main()
