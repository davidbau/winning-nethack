#!/usr/bin/env python3
"""Capture the files of NAO 5.0 games that are still in progress, by simple rules.  Dry-run by default.

What NAO exposes for a live game: per-account ttyrec directory listings (file name = start time, listed size
and modification time) and the files themselves (HTTP range reads work).  There is no whereis file.  Turn,
Dlvl, HP, max HP, AC and XL therefore come from the status line at the end of the account's newest file
(one 40 KB range read).  The branch is not on the status line.

Rule order (each run):
  1. HOLD    games we already hold from their start (WATCH-STATE.json): fetch every new or grown file.
  2. EXPIRE  files 4 days old or more (they leave NAO after about 6 days) of live games that are on a simple
             top list (below), plus files of held games: fetch the oldest first.
  3. TOP     live games on a simple top list: all listed files of the game.
Top lists over live games (a game is live when its newest file was written within --live-hours):
  turns, max HP, Dlvl, XL: the --top best of each, union shown with overlaps.  Tiebreaker: the account's
  ascensions in the xlog.  Account cap per run: --max-accounts.  Budget: --max-gb.

Files are saved as <cache>/<name>-<gamekey>-<stamp>.ttyrec like nao_grab2.py; gamekey = start time of the
game's first file.  A game is "held from start" when its first listed-or-cached file starts the game (the
"welcome to NetHack" line or T <= 50 in its first 16 KB) and every later file is in the cache.
Sidecar: <cache>/GRAB-MANIFEST.jsonl (kind=watch), <cache>/WATCH-STATE.json.

    nao_watch.py [--apply] [--cache DIR] [--top 20] [--max-gb 6] [--max-accounts 30] [--live-hours 6]
                 [--xlog FILE] [--live-json FILE] [--report FILE]

Polite: one request at a time, 1 s apart, user agent 'nethack-briefing-research'.
"""
import argparse, collections, datetime, glob, json, os, re, subprocess, sys, time, urllib.parse, urllib.request

UA = 'nethack-briefing-research'
B = 'https://www.alt.org/nethack/userdata/'
ANSI = re.compile(r'\x1b\[[0-9;?]*[A-Za-z]|\x1b[()][0-9A-Za-z]|\x1b[=>]|[\x00-\x08\x0b-\x1f]')
_last = [0.0]


def req(url, rng=None, out=None):
    d = 1.0 - (time.time() - _last[0])
    if d > 0: time.sleep(d)
    _last[0] = time.time()
    h = {'User-Agent': UA}
    if rng: h['Range'] = rng
    data = urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=300).read()
    if out:
        with open(out, 'wb') as f: f.write(data)
    return data


def epoch(stamp):
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)[.](\d\d)[:_](\d\d)[:_](\d\d)', stamp)
    return datetime.datetime(*map(int, m.groups()), tzinfo=datetime.timezone.utc).timestamp() if m else None


def listing(name):
    h = req(B + name[0] + '/' + urllib.parse.quote(name) + '/ttyrec/').decode('utf8', 'replace')
    out = []
    for m in re.finditer(r'<a href="([^"]+\.ttyrec)">[^<]*</a>\s+(\d\d-\w{3}-\d{4} \d\d:\d\d)\s+(\d+)', h):
        mt = datetime.datetime.strptime(m.group(2), '%d-%b-%Y %H:%M').replace(tzinfo=datetime.timezone.utc).timestamp()
        out.append(dict(file=urllib.parse.unquote(m.group(1)), mtime=mt, size=int(m.group(3))))
    out.sort(key=lambda f: f['file'])
    return out


def status_of(raw):
    t = ANSI.sub('', raw.decode('latin1'))
    g = lambda p: (re.findall(p, t) or [None])[-1]
    hp = (re.findall(r'HP:(\d+)\((\d+)\)', t) or [(None, None)])[-1]
    xp = g(r'Xp:(\d+)') or g(r'Exp:(\d+)')
    return dict(T=int(g(r'T:(\d+)') or 0) or None, dlvl=int(g(r'Dlvl:(\d+)') or 0) or None,
                hp=int(hp[0]) if hp[0] else None, maxhp=int(hp[1]) if hp[1] else None,
                ac=int(g(r'AC:(-?\d+)')) if g(r'AC:(-?\d+)') else None, xl=int(xp) if xp else None,
                ended=('Do you want your possessions identified' in t or 'DYWYPI' in t))


def starts_game(raw):
    t = ANSI.sub('', raw.decode('latin1'))
    if 'welcome to NetHack' in t: return True
    ts = [int(x) for x in re.findall(r'T:(\d+)', t)]
    return bool(ts) and min(ts) <= 50


def cache_file(cache, name, key, f):
    stamp = f['file'].replace(':', '_').replace('.ttyrec', '')
    hit = glob.glob(os.path.join(cache, f'{name}-*-{stamp}.ttyrec'))
    return (hit[0], True) if hit else (os.path.join(cache, f'{name}-{key}-{stamp}.ttyrec'), False)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--cache', default=os.path.expanduser('~/nao/ttyrec-cache'))
    ap.add_argument('--top', type=int, default=20)
    ap.add_argument('--max-gb', type=float, default=6)
    ap.add_argument('--max-accounts', type=int, default=30)
    ap.add_argument('--live-hours', type=float, default=6)
    ap.add_argument('--expire-days', type=float, default=4)
    ap.add_argument('--xlog', default=None)
    ap.add_argument('--live-json', default=None, help='reuse a candidate crawl (tools/watch_live.py output)')
    ap.add_argument('--report', default=None)
    a = ap.parse_args()
    now = time.time()
    sp = os.path.join(a.cache, 'WATCH-STATE.json')
    state = json.load(open(sp)) if os.path.exists(sp) else {}

    # xlog: finished games (to drop games that ended) and ascension counts (tiebreaker)
    if a.xlog: text = open(a.xlog, errors='replace').read()
    else: text = req('https://www.alt.org/nethack/xlogfile.nh500').decode('utf8', 'replace')
    last_end, asc = {}, collections.Counter()
    for l in text.split('\n'):
        d = dict(kv.split('=', 1) for kv in l.split('\t') if '=' in kv)
        if 'endtime' not in d: continue
        n = d['name']; last_end[n] = max(last_end.get(n, 0), int(d['endtime']))
        if d.get('death') == 'ascended' and d.get('version', '').startswith('5.0'): asc[n] += 1
    mx = max(last_end.values())

    # candidate accounts: finished a game in the last 60 days, or held in the state file
    cand = sorted({n for n, e in last_end.items() if e > mx - 60 * 86400} | set(state))
    cr = json.load(open(a.live_json)) if a.live_json else {}
    live = []
    for n in cand:
        if n in cr and not cr[n].get('files'):
            continue
        if n in cr:
            fl = [dict(file=f[0], mtime=datetime.datetime.fromisoformat(f[1]).replace(tzinfo=datetime.timezone.utc).timestamp(), size=f[2]) for f in cr[n]['files']]
        else:
            try: fl = listing(n)
            except Exception: continue
        if not fl: continue
        newest = fl[-1]
        if now - newest['mtime'] > a.live_hours * 3600: continue
        if last_end.get(n, 0) >= epoch(newest['file']) and last_end[n] >= newest['mtime'] - 120: continue  # game already ended
        live.append(dict(name=n, files=fl, asc=asc[n]))
    print(f'{len(cand)} candidate accounts, {len(live)} with a game in progress', flush=True)

    # status line of each live game's newest file (40 KB range read)
    for g in live:
        f = g['files'][-1]
        try:
            raw = req(B + g['name'][0] + '/' + urllib.parse.quote(g['name']) + '/ttyrec/' + urllib.parse.quote(f['file']), 'bytes=-40000')
            g['st'] = status_of(raw)
        except Exception:
            g['st'] = dict(T=None, ended=False)
    live = [g for g in live if g['st']['T'] and not g['st']['ended']]
    bands = collections.Counter()
    for g in live:
        T = g['st']['T']
        g['band'] = '0-8k' if T < 8000 else '8-15k' if T < 15000 else '15-30k' if T < 30000 else '30k+'
        bands[g['band']] += 1
    print('live by turn band:', dict(bands))

    keyf = {'turns': lambda g: g['st']['T'], 'maxhp': lambda g: g['st']['maxhp'] or 0,
            'dlvl': lambda g: g['st']['dlvl'] or 0, 'xl': lambda g: g['st']['xl'] or 0}
    tops = {}
    for k, fn in keyf.items():
        tops[k] = [g['name'] for g in sorted(live, key=lambda g: (fn(g), g['asc']), reverse=True)[:a.top]]
    on_top = collections.defaultdict(list)
    for k, names in tops.items():
        for n in names: on_top[n].append(k)
    byname = {g['name']: g for g in live}

    # game files: walk back from the newest file until a file that starts the game
    plan = []   # (priority, name, key, file dict)
    def gamefiles(g):
        n, fl = g['name'], g['files']
        key = state.get(n, {}).get('key')
        if key:
            return key, [f for f in fl if f['file'] >= state[n]['first_file']], state[n].get('held', False)
        start_i = None
        for i in range(len(fl) - 1, -1, -1):
            f = fl[i]
            path, have = cache_file(a.cache, n, '0', f)
            if have: raw = open(path, 'rb').read(16000)
            else:
                try: raw = req(B + n[0] + '/' + urllib.parse.quote(n) + '/ttyrec/' + urllib.parse.quote(f['file']), 'bytes=0-15999')
                except Exception: break
            if starts_game(raw): start_i = i; break
            if len(fl) - i >= 14: break
        if start_i is None: return None, fl, False
        return str(int(epoch(fl[start_i]['file']))), fl[start_i:], True

    chosen = [n for n in state if n in byname and state[n].get('held')]                                  # 1 HOLD
    chosen += [n for n in sorted(on_top, key=lambda n: (-len(on_top[n]), -byname[n]['asc'])) if n in byname and n not in chosen]
    chosen = chosen[:a.max_accounts]
    info = {}
    for n in chosen:
        g = byname[n]
        key, files, held = gamefiles(g)
        info[n] = dict(key=key, first_file=files[0]['file'], held=held, n_files=len(files))
        for f in files:
            if key is None: key = str(int(epoch(files[0]['file'])))
            path, have = cache_file(a.cache, n, key, f)
            cur = os.path.getsize(path) if os.path.exists(path) else None
            if cur is not None and cur >= f['size']: continue
            age = (now - epoch(f['file'])) / 86400
            pri = 1 if state.get(n, {}).get('held') else (2 if age >= a.expire_days else 3)
            plan.append((pri, f['file'], n, key, f, path))
    plan.sort(key=lambda p: (p[0], p[1]))
    tot = sum(p[4]['size'] for p in plan)
    budget = a.max_gb * 1e9
    kept, run = [], 0
    for p in plan:
        if run + p[4]['size'] > budget: continue
        kept.append(p); run += p[4]['size']

    print(f'\ntop lists over {len(live)} live games (max HP, XL and Dlvl from the newest file\'s status line):')
    for k in keyf:
        print(f'  by {k}: ' + ', '.join(f'{n}({keyf[k](byname[n])})' for n in tops[k][:10]) + (' ...' if len(tops[k]) > 10 else ''))
    uni = set(on_top)
    print(f'union {len(uni)} games; on 2+ lists: {sum(len(v) > 1 for v in on_top.values())}; on all 4: {sum(len(v) == 4 for v in on_top.values())}')
    print(f'\nplan: {len(kept)} files, {run / 1e9:.2f} GB (unbudgeted {tot / 1e9:.2f} GB) over {len({p[2] for p in kept})} accounts')
    for pri in (1, 2, 3):
        ps = [p for p in kept if p[0] == pri]
        print(f'  rule {pri} ({"HOLD EXPIRE TOP".split()[pri - 1]}): {len(ps)} files, {sum(p[4]["size"] for p in ps) / 1e6:.0f} MB')
    for band in ('0-8k', '8-15k', '15-30k', '30k+'):
        ps = [p for p in kept if byname[p[2]]['band'] == band]
        print(f'  band {band}: {len({p[2] for p in ps})} accounts, {len(ps)} files, {sum(p[4]["size"] for p in ps) / 1e6:.0f} MB')
    if a.report:
        json.dump(dict(bands=bands, tops=tops, live=[{k: v for k, v in g.items() if k != 'files'} | {'n_files': len(g['files']), 'bytes': sum(f['size'] for f in g['files'])} for g in live],
                       plan=[dict(rule=p[0], file=p[1], name=p[2], size=p[4]['size']) for p in kept], info=info), open(a.report, 'w'), indent=1)
    if not a.apply:
        print('\ndry run: nothing written')
        return
    os.makedirs(a.cache, exist_ok=True)
    got = failed = 0
    for pri, fname, n, key, f, path in kept:
        try:
            req(B + n[0] + '/' + urllib.parse.quote(n) + '/ttyrec/' + urllib.parse.quote(f['file']), out=path + '.part')
            if os.path.getsize(path + '.part') >= f['size']: os.rename(path + '.part', path); got += 1
            else: os.remove(path + '.part'); failed += 1
        except Exception as e:
            failed += 1; print('FAILED', fname, e)
    for n, i in info.items():
        g = byname[n]
        state[n] = dict(key=i['key'], first_file=i['first_file'], held=bool(i['held']), last_file=g['files'][-1]['file'], last_T=g['st']['T'], seen=int(now))
    # drop ended games from the state
    state = {n: s for n, s in state.items() if n in byname}
    json.dump(state, open(sp, 'w'), indent=1)
    with open(os.path.join(a.cache, 'GRAB-MANIFEST.jsonl'), 'a') as mf:
        for n, i in info.items():
            mf.write(json.dumps(dict(kind='watch', name=n, run=int(now), **i, T=byname[n]['st']['T'])) + '\n')
    print(f'downloaded {got} files, {failed} failed')


if __name__ == '__main__':
    main()
