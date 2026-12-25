#!/usr/bin/env python3
"""Download the ttyrecs of recent NAO 5.0 ascensions and near-ascenders.

NAO keeps public ttyrecs for about six days, so run this at least weekly.

    nao_grab.py [--days 8] [--cache DIR] [--dry-run] [--max-gb 8]

Selects games that ended in the last --days days and are either ascensions or
"near-ascenders" (killed Medusa, entered Gehennom, or reached Dlvl 20+; not ascended),
lists each player's public ttyrec directory, and downloads every file that falls in
the game's [starttime, endtime] window. Files are saved as
    <player>-<starttime>-<YYYY-MM-DD.HH_MM_SS.mmm>.ttyrec
which sorts in play order and matches the "<player>-<starttime>*.ttyrec" glob that
session_extract.py uses. Existing files are skipped, so reruns are cheap.
"""
import argparse, os, re, subprocess, sys, time, calendar, json

UA = 'nethack-briefing-research'


def curl(url, out=None, timeout=300):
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


def is_near(r):
    a = r.get('achieveX', '')
    return r['death'] != 'ascended' and ('defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20)


def listing(player):
    first = player[0]
    url = f'https://www.alt.org/nethack/userdata/{first}/{player}/ttyrec/'
    code, body = curl(url, timeout=60)
    if code != '200':
        return None
    files = []
    for m in re.finditer(r'href="([^"]+)">([^<]+\.ttyrec)</a>\s+\S+ \S+\s+(\d+)', body):
        files.append((m.group(2), int(m.group(3))))
    return files


def epoch(name):
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)\.(\d\d):(\d\d):(\d\d)', name)
    return calendar.timegm(tuple(map(int, m.groups()))) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--days', type=float, default=8)
    ap.add_argument('--cache', default=os.path.expanduser('~/nao/ttyrec-cache'))
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--max-gb', type=float, default=8)
    ap.add_argument('--xlog', default=None, help='use this xlogfile instead of fetching')
    a = ap.parse_args()

    if a.xlog:
        text = open(a.xlog, errors='replace').read()
    else:
        _, _ = curl('https://alt.org/nethack/xlogfile.nh500', out='/tmp/nao-xlog.tmp', timeout=600)
        text = open('/tmp/nao-xlog.tmp', errors='replace').read()
    rows = list(parse_rows(text))
    now = max(int(r['endtime']) for r in rows)
    cand = [r for r in rows if int(r['endtime']) >= now - a.days * 86400
            and r.get('version', '').startswith('5.0') and (r['death'] == 'ascended' or is_near(r))]
    print(f'{len(cand)} candidate games ({sum(r["death"] == "ascended" for r in cand)} ascensions)', flush=True)

    total = 0; plan = []
    for r in sorted(cand, key=lambda r: r['endtime']):
        name, st, en = r['name'], int(r['starttime']), int(r['endtime'])
        fl = listing(name); time.sleep(0.5)
        if fl is None:
            print(f'  {name}-{st}: no public listing'); continue
        win = [(f, s) for f, s in fl if (e := epoch(f)) is not None and st - 120 <= e <= en + 60]
        first = min((epoch(f) for f, s in win), default=None)
        note = '' if first is not None and first - st <= 180 else '  (does not start at game start)'
        size = sum(s for f, s in win); total += size
        print(f'  {name}-{st} {r["role"]} {r["death"][:20]:20} {len(win):3} files {size / 1e6:7.1f} MB{note}', flush=True)
        plan.append((r, win))
    print(f'total {total / 1e9:.2f} GB')
    if a.dry_run:
        return
    if total > a.max_gb * 1e9:
        sys.exit(f'over the {a.max_gb} GB budget; raise --max-gb')
    os.makedirs(a.cache, exist_ok=True)
    got = 0
    for r, win in plan:
        for f, s in win:
            fn = os.path.join(a.cache, f'{r["name"]}-{r["starttime"]}-' + f.replace(':', '_').replace('.ttyrec', '') + '.ttyrec')
            if os.path.exists(fn) and os.path.getsize(fn) == s:
                continue
            code, _ = curl(f'https://www.alt.org/nethack/userdata/{r["name"][0]}/{r["name"]}/ttyrec/{f}', out=fn + '.part')
            if code == '200' and os.path.getsize(fn + '.part') == s:
                os.rename(fn + '.part', fn); got += 1
            else:
                print(f'  FAILED {f} ({code})');
                if os.path.exists(fn + '.part'): os.remove(fn + '.part')
            time.sleep(0.3)
    print(f'downloaded {got} files')


if __name__ == '__main__':
    main()
