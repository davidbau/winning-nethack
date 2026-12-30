#!/usr/bin/env python3
"""Where do strong players get their digging tool?  Per-game first digging-tool episode, first dig down, vault guards.

Run on minisforum (reads /share/u/davidbau/nao/events/rawN, /share/u/davidbau/scratch-ordinary/ord, ~/nao/xlog500.txt, ~/nao/dumplogs; read-only;
needs tools/foodsource_scan.py beside it):
    python3 digtool_scan.py OUT.json           (a few minutes on 12 workers)
then, on any machine (repository root):
    python3 tools/digtool_analyze.py OUT.json data/digtool-summary.json data/digtool-summary.md

Cohorts, de-duplication and message reading are those of tools/foodsource_scan.py (= tools/ordering_scan.py's: strong = rawN groups 'ascended' and
'near', ordinary = the ordinary cohort, games of 1,000+ turns, capped accounts out for strong, curses re-displays dropped, pieces merged).
Recordings are partial: every first-seen turn is a LATE bound, and the scan keeps the message context around each first mention so that the
analysis can say what the source was.  Per game it stores:
  digtool   first mention of a pick-axe / dwarvish mattock / broad pick in ANY message form (a dwarf wielding one, a floor line, an inventory
            line), with 40 messages of context before and 15 after; and the first inventory-letter line ('x - a pick-axe') with its context.
  wdig      the same for 'wand of digging' (inventory line) and the engrave-test message ('gravel flies up').
  dig_down  the first 'You dig a pit in the floor' / 'You dig a hole through the floor' at or after the first digging-tool mention, all later ones
            counted by Dlvl.
  visits    per Dlvl visit (consecutive messages on one Dlvl): turns, gnome-family mentions (Mines cue), town cues.
  dump      dumplog facts for strong games: Gnomish Mines entry / Mine Town / luckstone turns, branch level, Minetown level, final inventory digging tools.
Message strings checked against nethack-c/upstream: dig.c dig() ('You dig a pit in the %s', 'you dig a hole through the %s'), apply.c use_pick_axe,
engrave.c ('gravel flies up from the floor' for a wand of digging), makemon.c m_initweap (dwarf: pick-axe, mattock).
Vault entries are NOT read here: the recordings carry no vault-guard messages; the analysis joins data/vaultheist-rows.json (tools/vaultheist_scan.py).
"""
import os, re, sys, json, collections, multiprocessing

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import foodsource_scan as F
from foodsource_scan import RAW, ORD, XLOG, DUMP

TOOLRX = re.compile(r'\b(pick-axes?|dwarvish mattocks?|broad picks?)\b')
LETRX = re.compile(r"(?<![A-Za-z0-9'])[a-zA-Z] - (?:[A-Za-z0-9+\-]+ ){0,6}?(?:pick-axes?|dwarvish mattocks?|broad picks?)\b")
WLET = re.compile(r"(?<![A-Za-z0-9'])[a-zA-Z] - (?:[A-Za-z0-9+\-\(\)\[\]:]+ ){0,6}?wands? of digging\b")
GRAVEL = re.compile(r'[Gg]ravel flies up from the floor')
WIELD = re.compile(r'^The ([A-Za-z\' -]+?) (?:wields?|swings?) (?:a|an|his|her|its) (?:[a-z]+ )?(pick-axe|dwarvish mattock|broad pick)')
PICKCUE = re.compile(r'Pick up what\?|trouble lifting|You see here .*(?:pick-axe|dwarvish mattock|broad pick|wand)|There (?:is|are) .*(?:pick-axe|mattock|broad pick) here')
DIGDOWN = re.compile(r'You dig a (?:pit in the|hole through the) (?:floor|ground)|You dig a hole through')
GNOME = re.compile(r'\b(?:gnomes?|gnomish wizards?|gnome lords?|gnome kings?|hill orcs?)\b')
TOWN = re.compile(r'\bwatch(?:man|men| captain)\b|Izchak|[Mm]inetown')
BOUGHT = re.compile(r'You bought .*(?:pick-axe|dwarvish mattock|broad pick|wand of digging)')
CTX_B, CTX_A = 40, 15


def cut(S, i):
    return [[s['t'], s['d'], s['x'][:170]] for s in S[max(0, i - CTX_B):i + CTX_A + 1]]


def scan_game(S):
    out = {}
    first_tool = first_let = first_w = first_gravel = None
    for i, s in enumerate(S):
        x = s['x']
        if first_tool is None and TOOLRX.search(x):
            first_tool = i
        if first_let is None and LETRX.search(x) and not re.search(r'\((?:for sale|unpaid)', x):
            first_let = i
        if first_w is None and WLET.search(x):
            first_w = i
        if first_gravel is None and GRAVEL.search(x):
            first_gravel = i
    def pickup(rx):
        for i, s in enumerate(S):
            if rx.search(s['x']) and not re.search(r'\((?:for sale|unpaid)', s['x']):
                if any(PICKCUE.search(q['x']) and abs(q['t'] - s['t']) <= 2 for q in S[max(0, i - 8):i + 1]):
                    return i
        return None
    pk, pw = pickup(LETRX), pickup(WLET)
    out['pickup'] = dict(t=S[pk]['t'], d=S[pk]['d'], ctx=cut(S, pk)) if pk is not None else None
    out['wpickup'] = dict(t=S[pw]['t'], d=S[pw]['d'], ctx=cut(S, pw)) if pw is not None else None
    wl = []
    for s in S:
        m = WIELD.search(s['x'])
        if m and not s['hallu']:
            wl.append([s['t'], s['d'], m.group(1), m.group(2)])
            if len(wl) >= 5: break
    out['wields'] = wl
    bi = next((i for i, s in enumerate(S) if BOUGHT.search(s['x'])), None)
    out['bought'] = dict(t=S[bi]['t'], d=S[bi]['d'], x=S[bi]['x'][:120]) if bi is not None else None
    out['digtool'] = dict(t=S[first_tool]['t'], d=S[first_tool]['d'], ctx=cut(S, first_tool)) if first_tool is not None else None
    out['letline'] = dict(t=S[first_let]['t'], d=S[first_let]['d'], ctx=cut(S, first_let)) if first_let is not None else None
    out['wdig'] = dict(t=S[first_w]['t'], d=S[first_w]['d'], ctx=cut(S, first_w)) if first_w is not None else None
    out['gravel'] = dict(t=S[first_gravel]['t'], d=S[first_gravel]['d'], ctx=cut(S, first_gravel)) if first_gravel is not None else None
    # first dig down after the earliest digging mention of any kind
    starts = [S[i]['t'] for i in (first_tool, first_let, first_w, first_gravel) if i is not None]
    t_tool = min(starts) if starts else None
    dd = []
    for i, s in enumerate(S):
        if DIGDOWN.search(s['x']):
            dd.append([s['t'], s['d'], s['x'][:80], i])
    out['dig_down'] = [[a, b, c] for a, b, c, _ in dd[:40]]
    out['n_dig_down'] = len(dd)
    # context for the first dig-down at or after the tool: was it a zap? (a zap prompt within 3 messages before)
    first_dd = next((x for x in dd if t_tool is not None and x[0] >= t_tool), None)
    if first_dd:
        i = first_dd[3]
        out['first_dig_down'] = dict(t=first_dd[0], d=first_dd[1], ctx=[[s['t'], s['d'], s['x'][:120]] for s in S[max(0, i - 6):i + 2]])
    # visits
    vis = []
    cur = None
    for s in S:
        if s['d'] is None:
            continue
        if cur is None or cur['d'] != s['d']:
            cur = dict(d=s['d'], t0=s['t'], t1=s['t'], gn=0, gt=set(), town=0)
            vis.append(cur)
        cur['t1'] = s['t']
        if GNOME.search(s['x']):
            cur['gt'].add(s['t'])
        if TOWN.search(s['x']):
            cur['town'] += 1
    out['visits'] = [dict(d=c['d'], t0=c['t0'], t1=c['t1'], gn=len(c['gt']), town=c['town']) for c in vis]
    return out


def dumplog(name, start):
    f = DUMP + '%s.%s.txt' % (name, start)
    if not os.path.exists(f):
        return None
    t = open(f, errors='replace').read()
    ev = {}
    for ln in t.split('\n'):
        mm = re.match(r'\s*(\d+): (.*)$', ln)
        if not mm:
            continue
        tu, s = int(mm.group(1)), mm.group(2)
        k = {'entered the Gnomish Mines': 'M', 'reached Mine Town': 'T', "acquired the Mines' End luckstone": 'E', 'entered Sokoban': 'S'}.get(s)
        if k and k not in ev:
            ev[k] = tu
    d = {}
    lvl = sect = None
    for ln in t.split('\n'):
        ms = re.match(r" (The Dungeons of Doom|Gehennom|The Gnomish Mines|The Quest|Fort Ludios|Vlad's Tower|Sokoban|The Elemental Planes)[^:]*:", ln)
        if ms:
            sect = ms.group(1)
        mm = re.match(r'\s+Level (\d+):', ln)
        if mm:
            lvl = int(mm.group(1))
        if sect == 'The Dungeons of Doom' and 'Stairs down to The Gnomish Mines' in ln:
            d['branch'] = lvl
        if sect == 'The Gnomish Mines' and 'temple' in ln:
            d['minetown'] = lvl
    mo = re.search(r'The Gnomish Mines: levels (\d+) to (\d+)', t)
    if mo:
        d['mines_top'], d['mines_max'] = int(mo.group(1)), int(mo.group(2))
    inv = re.search(r'\nInventory:\n(.*?)\n\n(?=[A-Z])', t, re.S)
    body = inv.group(1) if inv else ''
    conts = re.findall(r'\nContents of [^\n]*:\n(.*?)\n\n', t, re.S)
    blob = '\n'.join([body] + conts)
    d['has_inv'] = bool(inv)
    d['end_pick'] = bool(re.search(r'pick-axe', blob))
    d['end_mattock'] = bool(re.search(r'dwarvish mattock|broad pick', blob))
    d['end_wdig'] = bool(re.search(r'wand of digging', blob))
    return dict(ev=ev, ov=d)


def do(job):
    kind, name, start, base, ps, r = job
    ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
    S = F.read_game(ps, base)
    g = scan_game(S)
    merged = F.cov_intervals(ps)
    g.update(kind=kind, group=ps[0]['group'], name=name, start=start, role=r.get('role'), race=r.get('race'), align=r.get('align'),
             capped=bool(r.get('capped')), turns=int(r['turns']), death=r.get('death'), maxlvl=r.get('maxlvl'), cov=merged, first_T=merged[0][0] if merged else None,
             observed=sum(b - a for a, b in merged), n_msgs=len(S))
    g['dump'] = dumplog(name, start) if kind == 'strong' else None
    return g


def main():
    outf = sys.argv[1]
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
    seen = set()
    drop = collections.Counter()
    for m in json.load(open(RAW + 'MANIFEST.json')):
        name, start = m['game']
        r = X.get((name, start))
        if r is None: drop['no xlog row'] += 1; continue
        if name in skip: drop['capped account'] += 1; continue
        if int(r['turns']) < 1000: drop['under 1000 turns'] += 1; continue
        if m['id'] in seen: continue
        seen.add(m['id'])
        if not m.get('status_ok') or m['layout_class'].startswith('legacy'):
            drop['legacy or failed status piece'] += 1; continue
        games.setdefault(('strong', name, start), (RAW, r, []))[2].append(m)
    for m in json.load(open(ORD + 'MANIFEST.json')):
        name, start = m['game']
        r = X.get((name, start))
        if r is None: continue
        if int(r['turns']) < 1000: continue
        if name in skip: r = dict(r, capped='1')
        games.setdefault(('ordinary', name, start), (ORD + 'raw/', r, []))[2].append(m)
    jobs = [(k[0], k[1], k[2], v[0], v[2], v[1]) for k, v in games.items()]
    print(len(jobs), 'games', dict(drop), flush=True)
    with multiprocessing.Pool(12) as p:
        res = p.map(do, jobs, chunksize=4)
    have = {(g['name'], g['start']) for g in res}
    dumponly = []
    for (name, start), r in X.items():
        if (name, start) in have or name in skip or int(r['turns']) < 1000:
            continue
        ach = set(r.get('achieveX', '').split(','))
        if r['death'] == 'ascended': grp = 'ascended'
        elif {'defeated_medusa', 'entered_gehennom'} & ach or int(r['maxlvl']) >= 20: grp = 'near'
        else: continue
        dl = dumplog(name, start)
        if dl:
            dumponly.append(dict(kind='dumponly', group=grp, name=name, start=start, role=r.get('role'), race=r.get('race'), turns=int(r['turns']), dump=dl))
    res += dumponly
    json.dump(dict(games=res, excluded=dict(drop)), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res), collections.Counter((g['kind'], g['group']) for g in res))


if __name__ == '__main__':
    main()
