#!/usr/bin/env python3
# v2 copy of credclone_analyze.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Prevalence of pet credit cloning over ascender / near-ascender recording pieces.

usage: credclone_analyze.py REPLAY2_DIR OUT.json
Reads REPLAY2_DIR/*.jsonl (credclone_replay.py output, pieces with any credit message), runs credclone_detect.analyse on each,
joins xlog role/race and gold-ledger metadata, pet-in-shop visits from the old petshop analysis, protection purchases from
the event tables, and writes per-game rows and group summaries with account-resampled intervals.
"""
import collections, glob, json, os, random, re, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.expanduser('~/nao/v2tools'))
import v2_credclone_detect as D

RD, OUT = sys.argv[1:3]
random.seed(7)
G = os.path.expanduser('~/nao/events/v2/gold/games'); TAB = os.path.expanduser('~/nao/events/tab')
PS = os.path.expanduser('~/nao/events/v2/petshop/analysis.json')
NOVERBOSE = {'Jamiro', 'rsa', 'recuerdo', 'Hamfist'}
meta = {}
for f in glob.glob(G + '/*.json'):
    d = json.load(open(f)); meta[(d['name'], str(d['start']))] = d
xlog = {}
for line in open(os.path.expanduser('~/nao/xlog500.txt'), errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: xlog[(r['name'], r['starttime'])] = r


def band(d): return '1-4' if d <= 4 else '5-9' if d <= 9 else '10-14' if d <= 14 else '15+'


def kind_of(g): return 'ascended' if meta[g]['kind'] in ('asc', 'ascended') else 'near'


def prot(g):
    out = []
    for f in glob.glob(TAB + '/%s-%s*.jsonl' % g):
        for l in open(f):
            if 'priest_protection' in l:
                try: e = json.loads(l)
                except Exception: continue
                if e.get('trick') == 'priest_protection' and e.get('t') is not None: out.append(e['t'])
    return sorted(set(out))


def piece_key(fn):
    m = re.match(r'(.+?)-(\d{9,10})', fn); return (m.group(1), m.group(2)) if m else None


games = collections.defaultdict(lambda: {'rounds': [], 'ev': [], 'pieces': []})
for f in sorted(glob.glob(RD + '/*.jsonl')):
    k = piece_key(os.path.basename(f))
    if k not in meta: continue
    a = D.analyse(f)
    games[k]['rounds'] += a['rounds']; games[k]['ev'] += a['ev']; games[k]['pieces'].append(a['file'])
    games[k]['petc'] = games[k].get('petc', 0) + len(a['pet_container_events'])

# denominators from the original petshop analysis: games where the pet was seen inside a shop, and games with any shop visit
pet_in_shop = set(); shop_visit = set()
if os.path.exists(PS):
    for p in json.load(open(PS)):
        k = tuple(p['game'].split('|'))
        if any(v['pet_seen_in'] for v in p['visits']): pet_in_shop.add(k)
        if p['visits']: shop_visit.add(k)

rows = []
for k, gm in games.items():
    rs = sorted(gm['rounds'], key=lambda r: r['t'])
    clone = [r for r in rs if r['outcome'] == 'CLONE']; inferred = [r for r in rs if r['outcome'] in ('CLONE_INFERRED', 'CLONE_UNRESOLVED')]
    # bursts: rounds of one shop on one level with gaps <= 60 turns
    bursts = []; cur = None
    for r in rs:
        if cur and r['d'] == cur['d'] and r['loc'] == cur['loc'] and r['t'] - cur['t1'] <= 60: cur['n'] += 1; cur['t1'] = r['t']; cur['rs'].append(r)
        else:
            cur = {'d': r['d'], 'loc': r['loc'], 'shop': r['shop'], 't0': r['t'], 't1': r['t'], 'n': 1, 'rs': [r]}; bursts.append(cur)
    ev = gm['ev']; drained = 0; sold_n = 0
    for b in bursts:
        seen = set()
        for e in ev:
            if e['ev'] == 'sold' and e['d'] == b['d'] and e['loc'] == b['loc'] and b['t0'] <= e['t'] <= b['t1'] + 12 and (e['t'], e['A']) not in seen:
                seen.add((e['t'], e['A']))
                if re.search(r'contents|bag|sack|box|chest', e['what']): drained += e['A']; sold_n += 1
        b['drained'] = sum(e['A'] for e in ev if e['ev'] == 'sold' and e['d'] == b['d'] and e['loc'] == b['loc'] and b['t0'] <= e['t'] <= b['t1'] + 12)
    minted = sum(r['A'] for r in clone)
    pets = [r for r in clone]
    name = k[0]
    x = xlog.get(k, {})
    first = clone[0]['t'] if clone else None
    pr = prot(k)
    gold_after = max([e['g'] for e in ev if e.get('g') is not None and (first is None or e['t'] >= first)] or [None], default=None) if first else None
    rows.append(dict(game='%s|%s' % k, name=name, kind=kind_of(k), role=x.get('role'), race=x.get('race'), align=x.get('align0') or x.get('align'),
                     pieces=gm['pieces'], rounds=len(rs), clone=len(clone), inferred=len(inferred), minted=minted,
                     outcomes=dict(collections.Counter(r['outcome'] for r in rs)), cont_with_gold_drops=len(rs),
                     bursts=len(bursts), burst_rounds=[b['n'] for b in bursts], drained=drained, drained_sales=sold_n,
                     t_first=first, t_last=clone[-1]['t'] if clone else None, d_first=clone[0]['d'] if clone else None, xl_first=clone[0]['xl'] if clone else None,
                     shops=sorted({r['shop'] for r in clone if r['shop']}), clone_t=[r['t'] for r in clone][:200], clone_d=[r['d'] for r in clone],
                     pet_in_shop=k in pet_in_shop, shop_visit=k in shop_visit, noverbose=name in NOVERBOSE,
                     protection_t=pr, protection_after=[t for t in pr if first is not None and t >= first], gold_max_after=gold_after,
                     pet_container_events=gm.get('petc', 0), round_list=rs,
                     put_gold_rounds=sum(1 for r in rs if r['via'] == 'put_gold'), drop_gold_rounds=sum(1 for r in rs if r['via'] == 'drop_gold'),
                     bursts_detail=[{k: v for k, v in b.items() if k != 'rs'} for b in bursts]))
json.dump(rows, open(OUT, 'w'), indent=1, default=str)
print(len(rows), 'games with credit pieces;', sum(1 for r in rows if r['clone']), 'with a CLONE round;', sum(1 for r in rows if r['inferred']), 'with CLONE_INFERRED')
