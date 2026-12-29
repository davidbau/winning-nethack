#!/usr/bin/env python3
"""YBC check, items group, scan step: leprechaun gold theft, gold put into containers, were-creatures, prayers.

Run on minisforum:   python3 ybccheck_items_scan.py rawn-MANIFEST.json OUT.json
  (MANIFEST = data/v2/rawn-MANIFEST.json copied beside the script; reads /share/u/davidbau/nao/events/v2/{rawNs,rawOrd,rawOrdC}, ~/nao/xlog500.txt, ~/nao/dumplogs)
then locally:        python3 tools/ybccheck_items.py OUT.json data/ybccheck-items.json data/ybccheck-items.md

Cohorts: ascended and near-ascended ('strong': rawNs pieces, games of 1,000+ turns, accounts over the caps left out: more than 100 games of
1,000+ turns or more than 500 of 100+ turns), and ordinary (rawOrd tty and rawOrdC curses pieces, same caps).  One game = (account, start time).
Sentences are split on runs of two spaces; a message already seen in an earlier piece of the game (same turn, same text) is dropped; curses pieces drop a
sentence repeated within 30 turns (the message window shows old lines again).  Each event keeps the status-line gold `g` of the record before the
message, of the record itself and of the first record a turn or more later (within 13 records), so a theft can be measured as gold before minus gold after.
"""
import os, re, sys, json, glob, collections, multiprocessing

V2 = '/share/u/davidbau/nao/events/v2/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')
DUMP = '/share/u/davidbau/nao/dumplogs/'
SPLIT = re.compile(r'  +')

PAT = [
    ('lep_hit', re.compile(r'^The leprechaun hits!')),
    ('lep_miss', re.compile(r'^The leprechaun (?:misses|swings wildly|strikes at thin air)')),
    ('lep_hall', re.compile(r'^You enter a leprechaun hall')),
    ('lep_pick', re.compile(r'^The leprechaun picks up [\d,]+ gold')),
    ('purse', re.compile(r'^Your purse feels lighter')),
    ('snatch', re.compile(r'quickly snatches some gold from')),
    ('lep_msg', re.compile(r'\bleprechaun', re.I)),
    ('put_gold', re.compile(r'^You put ([\d,]+) gold pieces? into (.+?)\.?$')),
    ('drop_gold', re.compile(r'^You drop ([\d,]+) gold pieces?')),
    ('stuck', re.compile(r"^(?:It is|They are) cursed\.?$")),   # follows "You can't." (take-off of a cursed armor, ring or amulet)
    ('fever', re.compile(r'^You feel feverish')),
    ('purified', re.compile(r'^You feel purified')),
    ('awe', re.compile(r'^You feel full of awe')),
    ('burns', re.compile(r'^This burns like')),
    ('wolfsbane', re.compile(r'sprig of wolfsbane', re.I)),
    ('wereform', re.compile(r'^(?:You turn into a were|You feel a change coming over you|You return to (?:human|your normal) form|You are no longer a were)')),
    ('were_msg', re.compile(r'\bwere(?:wolf|rat|jackal)\b', re.I)),
    ('pray', re.compile(r'^You begin praying to')),
    ('pray_good', re.compile(r'^(?:You feel a hopeful feeling|You feel that .+ is (?:well-pleased|satisfied|pleased)|You feel much better|You are surrounded by a shimmering light|You feel that .+ is well-pleased)')),
    ('pray_displeased', re.compile(r'^You feel that .+ is (?:displeased|bummed)')),
    ('pray_arrogant', re.compile(r'^"?Thou art arrogant')),
    ('pray_strayed', re.compile(r'^"?Thou hast strayed')),
    ('pray_relearn', re.compile(r'^"?Thou must relearn')),
    ('pray_durst', re.compile(r'^"?Thou durst')),
    ('pray_smite', re.compile(r'^(?:Suddenly, a bolt of lightning|"Thou hast angered me|You feel guilty|Thou shalt)')),
    ('pray_fix', re.compile(r'^You feel (?:purified|much better|more confident|in touch)')),
]


def read_game(pieces):
    out = []
    seen_prior = set()
    last_seen = {}
    for pi, m in enumerate(pieces):
        cls = m['layout_class']
        this = set()
        recs = []
        for l in open(m['full']):
            try:
                e = json.loads(l)
            except Exception:
                continue
            if e.get('k') != 'm' or e.get('t') is None:
                continue
            recs.append(e)
        for ri, e in enumerate(recs):
            key = (e['t'], e['x'])
            if key in seen_prior or key in this:
                continue
            this.add(key)
            gprev = None
            for j in range(ri - 1, max(-1, ri - 4), -1):
                if recs[j].get('g') is not None:
                    gprev = recs[j]['g']; break
            gnext = None
            for j in range(ri + 1, min(len(recs), ri + 14)):
                if recs[j].get('g') is not None and recs[j]['t'] >= e['t'] + 1:
                    gnext = recs[j]['g']; break
            for s in SPLIT.split(e['x'].replace('│', '  ')):
                s = s.strip()
                if not s:
                    continue
                if cls == 'curses':
                    lt = last_seen.get(s)
                    if lt is not None and 0 <= e['t'] - lt <= 30:
                        continue
                    last_seen[s] = e['t']
                out.append(dict(t=e['t'], d=e.get('d'), xl=e.get('xl'), hp=e.get('hp'), mhp=e.get('mhp'), g=e.get('g'), gp=gprev, gn=gnext, x=s))
        seen_prior |= this
    return out


def scan(S):
    ev = []
    for s in S:
        x = s['x']
        for k, rx in PAT:
            m = rx.search(x)
            if not m:
                continue
            if k == 'lep_msg' and any(rx2.search(x) for kk, rx2 in PAT[:6] if kk != 'lep_msg'):
                continue
            ev.append(dict(k=k, t=s['t'], d=s['d'], xl=s['xl'], hp=s['hp'], mhp=s['mhp'], g=s['g'], gp=s['gp'], gn=s['gn'], x=x[:140]))
            if k in ('lep_hit', 'lep_miss', 'lep_hall', 'lep_pick', 'purse', 'snatch', 'put_gold', 'drop_gold', 'purified', 'awe', 'burns', 'pray', 'stuck', 'fever', 'wolfsbane', 'wereform'):
                break
    return ev


def do(args):
    key, kind, pieces = args
    pieces.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
    S = read_game(pieces)
    iv = sorted((m.get('first_T') or 0, m.get('last_T') or 0) for m in pieces)
    cov = 0; cur = None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: cov += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur: cov += cur[1] - cur[0]
    return dict(name=key[0], start=key[1], kind=kind, observed=cov, first_T=min(a for a, b in iv), events=scan(S))


def dump_gold(name, start):
    f = DUMP + '%s.%s.txt' % (name, start)
    if not os.path.exists(f):
        return None
    carried = 0; cont = {}; cur = None
    inv = False
    for l in open(f, errors='replace'):
        l = l.rstrip('\n')
        m = re.match(r'^Contents of (.+):$', l)
        if m:
            cur = m.group(1); cont.setdefault(cur, 0); continue
        if cur is not None:
            m = re.match(r'^\s+([\d,]+) gold pieces?\s*$', l)
            if m:
                cont[cur] += int(m.group(1).replace(',', '')); continue
            if l.strip() == '' and False:
                cur = None
        m = re.match(r'^\s*\$ - ([\d,]+) gold pieces?', l)
        if m:
            carried = int(m.group(1).replace(',', ''))
    return dict(carried=carried, containers=cont)


def main():
    man = json.load(open(sys.argv[1]))
    outf = sys.argv[2]
    rows = []
    for l in open(XLOG, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' in d and 'starttime' in d and 'turns' in d:
            rows.append(d)
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    games = collections.OrderedDict()
    drop = collections.Counter()
    seen = set()
    for m in man:
        name, start = m['game']
        r = X.get((name, start))
        if r is None: drop['no xlog row'] += 1; continue
        if name in skip: drop['capped account'] += 1; continue
        if int(r['turns']) < 1000: drop['under 1000 turns'] += 1; continue
        if m['id'] in seen: continue
        seen.add(m['id'])
        if not m.get('status_ok') or m['layout_class'].startswith('legacy'):
            drop['legacy or failed status piece'] += 1; continue
        m = dict(m); m['full'] = V2 + 'rawNs/' + m['path']
        if not os.path.exists(m['full']):
            drop['missing piece file'] += 1; continue
        games.setdefault(((name, start), m['group']), []).append(m)
    nstrong = len(games)
    for sub, cls in (('rawOrd', 'tty'), ('rawOrdC', 'curses')):
        for f in sorted(glob.glob(V2 + sub + '/*.jsonl')):
            b = os.path.basename(f)
            mm = re.match(r'^(.+?)-(\d{9,10})(?:[-.])', b)
            if not mm: continue
            name, start = mm.group(1), mm.group(2)
            r = X.get((name, start))
            if r is None: drop['ord no xlog row'] += 1; continue
            if name in skip: drop['ord capped account'] += 1; continue
            if int(r['turns']) < 1000: drop['ord under 1000 turns'] += 1; continue
            hdr = json.loads(open(f).readline())
            m = dict(id=b, path=b, full=f, layout_class=cls, first_T=hdr.get('first_T'), last_T=hdr.get('last_T'), group='ordinary', game=[name, start])
            games.setdefault(((name, start), 'ordinary'), []).append(m)
    jobs = [(k[0], k[1], v) for k, v in games.items()]
    print(len(jobs), 'games', nstrong, 'strong', dict(drop), flush=True)
    res = []
    with multiprocessing.Pool(8) as p:
        for i, g in enumerate(p.imap_unordered(do, jobs, chunksize=2)):
            r = X[(g['name'], g['start'])]
            g['role'] = r.get('role'); g['turns'] = int(r['turns']); g['death'] = r.get('death')
            g['dump'] = dump_gold(g['name'], g['start']) if g['kind'] != 'ordinary' else None
            res.append(g)
            if i % 100 == 0: print(i, flush=True)
    json.dump(dict(games=res, excluded=dict(drop), capped_accounts=len(skip)), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res))


if __name__ == '__main__':
    main()
