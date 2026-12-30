#!/usr/bin/env python3
"""Theft by nymphs, monkeys, leprechauns and foocubi: what strong players do about it, strong against ordinary.

Run on minisforum (reads /share/u/davidbau/nao/events/rawN, /share/u/davidbau/scratch-ordinary/ord, ~/nao/xlog500.txt, ~/nao/dumplogs):
    python3 theft_scan.py scan OUT.json            (read-only; keeps a 400-turn message window after every theft)
then, on any machine (repository root):
    python3 tools/theft_scan.py analyze OUT.json data/theft-summary.json data/theft-summary.md

Cohorts, de-duplication and message reading are those of tools/luckevents_scan.py (strong = ascenders and near-ascenders, ordinary = the
ordinary cohort, games of 1,000+ turns, capped accounts left out, pieces merged in time order, a message seen in an earlier piece dropped,
curses re-displays within 30 turns dropped).  Recordings are partial, so every count is a lower bound; shares are given per game and per
1,000 recorded turns.  A message window may show a line a few turns late.

Messages checked against nethack-c/src (steal.c: 'stole', 'steals', 'seduces you and', 'charms you.  You gladly', 'Your purse feels lighter',
'quickly snatches some gold'; uhitm.c mhitm_ad_sedu: monkeys 'tries to run away with'; mhitu.c doseduce: foocubi).
"""
import os, re, json, sys, collections, multiprocessing, random, statistics

RAW = '/share/u/davidbau/nao/events/rawN/'
ORD = '/share/u/davidbau/scratch-ordinary/ord/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')
DUMP = os.path.expanduser('~/nao/dumplogs/')
WINDOW = 400          # turns of messages kept after each theft
THIEF = r'(?:water nymph|wood nymph|mountain nymph|monkey|ape|leprechaun|succubus|incubus|nymph)'
STOLE = re.compile(r'^(.*?) stole (.+?)\.?$')
STEALS = re.compile(r'^(.*?) steals (.+?)!$')
MENTION = re.compile(r'nymph|leprechaun|monkey|\bape\b|incubus|succubus|very attracted|Time stands still|services rendered|and takes it|purse feels|snatches some gold|murmurs in your ear')
WIELD = re.compile(r'\(weapon in hand\)|\(wielded\)|You are empty.handed|You begin bashing|You are now wielding|You now wield|You are wielding|You are bare|You wield|wielding nothing|Your .* (?:welds|slips)')
TECH = [('blindfold_on', re.compile(r'^You are now wearing (?:a|an|the) (?:blindfold|towel)')),
        ('elbereth', re.compile(r'^What do you want to (?:write|engrave|burn|scribble|scratch|add to the (?:writing|engraving)).*Elbereth')),
        ('throw', re.compile(r'^You (?:throw|toss|shoot|fire) ')),
        ('zap', re.compile(r'^What do you want to zap\?')),
        ('read', re.compile(r'^What do you want to read\?')),
        ('spell', re.compile(r'^Choose which spell to cast')),
        ('detect_mon', re.compile(r'^You sense the presence of monsters')),
        ('detect_obj', re.compile(r'^You detect the presence of objects|^You sense the presence of objects')),
        ('dig', re.compile(r'^You (?:start|continue) digging|^You dig a (?:hole|pit)'))]


def read_game(pieces, base):
    """as luckevents_scan.read_game, but keeps the Blind flag of the status line"""
    out = []
    seen_prior = set()
    last_seen = {}
    for pi, m in enumerate(pieces):
        cls = m['layout_class']
        this = set()
        for l in open(base + m['path']):
            try:
                e = json.loads(l)
            except Exception:
                continue
            if e.get('k') != 'm' or e.get('t') is None:
                continue
            key = (e['t'], e['x'])
            if key in seen_prior or key in this:
                continue
            this.add(key)
            for s in re.split(r'  +', e['x'].replace('\u2502', ' ')):
                s = re.sub(r'>>$', '', s.strip())
                if not s:
                    continue
                if cls == 'curses':
                    lt = last_seen.get(s)
                    if lt is not None and 0 <= e['t'] - lt <= 30:
                        continue
                    last_seen[s] = e['t']
                d = e.get('d')
                out.append(dict(t=e['t'], d=(d[0] if isinstance(d, list) else d), xl=e.get('xl'), x=s, p=pi,
                                b=1 if 'Blind' in (e.get('cd') or []) else 0, hp=e.get('hp'), mhp=e.get('mhp'), g=e.get('g'), nb=[n[0] for n in (e.get('nb') or [])][:4]))
        seen_prior |= this
    return out


def scan_game(S):
    """theft windows, mention list, level-change points"""
    thefts = []
    mentions = []
    dseq = []
    tech = collections.defaultdict(list)
    binn = collections.Counter()                  # sentences per 300-turn bin: control windows for the technique rates
    tbins = collections.defaultdict(set)
    lastb = 0
    nyl = []                                      # nymph lines with the two sentences before them (attack types, section 8)
    wield = []                                    # sentences that show what the hero wields
    lastd = None
    last_nymph = None       # sentence index of the most recent sentence naming a nymph
    for i, s in enumerate(S):
        x = s['x']
        if s['d'] != lastd:
            dseq.append([s['t'], s['d']]); lastd = s['d']
        binn[s['t'] // 300] += 1
        if s['b'] and not lastb:
            tech['blind_on'].append(s['t']); tbins['blind_on'].add(s['t'] // 300)
        lastb = s['b']
        for k, rx in TECH:
            if rx.search(x):
                tech[k].append(s['t']); tbins[k].add(s['t'] // 300)
        if 'nymph' in x and not re.search(r'corpse|statue|figurine|egg|tin of|for sale', x):
            nyl.append([s['t'], s['d'], x[:120], s['xl']] + [S[j]['x'][:110] for j in (i - 2, i - 1) if j >= 0 and s['t'] - S[j]['t'] <= 1])
        if WIELD.search(x):
            if not wield or wield[-1][1] != x[:100]:
                wield.append([s['t'], x[:100]])
        if MENTION.search(x):
            mentions.append([s['t'], s['d'], s['b'], x[:120]])
        if 'nymph' in x:
            last_nymph = i
        kind = None
        m = STOLE.match(x)
        if m and ' from ' not in x:
            kind = 'stole'
        else:
            m = STEALS.match(x)
            if m and ' from ' not in x and re.search(THIEF, m.group(1)):
                kind = 'steals'
        if not m or not kind:
            if 'Your purse feels lighter' in x:
                kind = 'purse'; m = None
            elif 'quickly snatches some gold' in x:
                kind = 'snatch'; m = None
            else:
                continue
        subj = m.group(1).strip() if m else ''
        item = m.group(2).strip() if m else ''
        if kind in ('stole', 'steals'):
            if subj in ('She', 'It', 'Something') or not re.search(THIEF, subj):
                # shortened or unseen thief: take the nymph named in the sentences just before, if any
                nm = None
                for j in range(i - 1, max(-1, i - 5), -1):
                    mm = re.search(r'(water nymph|wood nymph|mountain nymph|nymph|monkey|ape|incubus|succubus)', S[j]['x'])
                    if mm and S[j]['t'] >= s['t'] - 3:
                        nm = mm.group(1); break
                if nm is None:
                    if subj in ('She', 'It', 'Something'):
                        nm = 'unknown'
                    else:
                        continue          # some other thief (a pet?): not ours
                subj_name = nm
            else:
                subj_name = re.search(THIEF, subj).group(0)
        else:
            subj_name = 'leprechaun'
        # window: three sentences before, then everything within WINDOW turns
        w = []
        for j in range(max(0, i - 3), len(S)):
            if S[j]['t'] - s['t'] > WINDOW:
                break
            if j < i and s['t'] - S[j]['t'] > 3:
                continue
            w.append([S[j]['t'], S[j]['d'], S[j]['xl'], S[j]['b'], S[j]['x'][:140], ''.join(S[j]['nb']), S[j]['hp'], S[j]['mhp'], S[j]['g']])
            if len(w) > 700:
                break
        thefts.append(dict(t=s['t'], d=s['d'], xl=s['xl'], kind=kind, thief=subj_name, item=item, subj=subj[:60], x=x[:160], i=i, w=w, blind0=s['b']))
    return thefts, mentions, dseq, dict(tech), dict(nyl=nyl, wield=wield[:3000], bins=sum(1 for v in binn.values() if v >= 40), tbins={k: sum(1 for b in v if binn[b] >= 40) for k, v in tbins.items()})


def cov(ps):
    iv = sorted((m.get('first_T') or 0, m.get('last_T') or 0) for m in ps)
    c = 0; cur = None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: c += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur: c += cur[1] - cur[0]
    return c


def dump_inv(name, start):
    f = DUMP + '%s.%s.txt' % (name, start)
    if not os.path.exists(f):
        return None
    txt = open(f, errors='replace').read()
    inv = re.search(r'\nInventory:\n(.*?)\n\n', txt, re.S)
    if not inv:
        return None
    return [l.strip() for l in inv.group(1).split('\n') if l.strip()]


def do(job):
    kind, name, start, base, ps, r = job
    ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
    S = read_game(ps, base)
    thefts, mentions, dseq, tech, ctrl = scan_game(S)
    return dict(kind=kind, group=ps[0]['group'], name=name, start=start, role=r.get('role'), race=r.get('race'), align0=r.get('align0') or r.get('align'),
                turns=int(r['turns']), capped=bool(r.get('capped')), death=r.get('death'), maxlvl=r.get('maxlvl'), observed=cov(ps), n_pieces=len(ps),
                thefts=thefts, mentions=mentions, dseq=dseq, tech=tech, ctrl=ctrl, nsent=len(S))


def scan(outf):
    rows = []
    for l in open(XLOG, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' in d and 'starttime' in d and 'turns' in d:
            rows.append(d)
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    drop = collections.Counter()
    games = collections.OrderedDict()
    seen = set()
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
    nstrong = len(games)
    for m in json.load(open(ORD + 'MANIFEST.json')):
        name, start = m['game']
        r = X.get((name, start))
        if r is None: drop['ord no xlog row'] += 1; continue
        if int(r['turns']) < 1000: drop['ord under 1000 turns'] += 1; continue
        if name in skip: r = dict(r, capped='1')
        games.setdefault(('ordinary', name, start), (ORD + 'raw/', r, []))[2].append(m)
    jobs = [(k[0], k[1], k[2], v[0], v[2], v[1]) for k, v in games.items()]
    print(len(jobs), 'games', nstrong, 'strong', dict(drop), flush=True)
    with multiprocessing.Pool(16) as p:
        res = p.map(do, jobs, chunksize=2)
    for g in res:
        if g['kind'] == 'strong':
            g['inv'] = dump_inv(g['name'], g['start'])
    json.dump(dict(games=res, excluded=dict(drop), capped_accounts=len(skip)), open(outf, 'w'), separators=(',', ':'))
    print('done', len(res), 'games', sum(len(g['thefts']) for g in res), 'theft lines')


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        scan(sys.argv[2])
    else:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from theft_analysis import analyze      # analysis lives in its own file; the scan above is self-contained
        analyze(*sys.argv[2:5])
