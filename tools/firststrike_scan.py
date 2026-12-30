#!/usr/bin/env python3
"""First strike: who hits first when a hero meets a monster, and does waiting for it give the hero the first blow?

    python3 firststrike_scan.py monsters MONSTERS_H data/firststrike-monsters.json    (any machine: speeds and attack types from include/monsters.h)
    python3 firststrike_scan.py scan SCANDIR OUT.json.gz                              (quadro: SCANDIR = tools/crowds_rescan.py output, scan3)
    python3 firststrike_scan.py ybc SCANDIR TRDIR OUT.json                            (quadro: validation on the ybc panel's exact keys and messages)
    python3 firststrike_scan.py analyze OUT.json.gz data/firststrike-summary.json data/firststrike-summary.md [OUT_ybc.json]

Input is the per-piece records of tools/combat_scan.py (messages "m", command-wait samples "P", level changes "L"); tools/combat_lib.py
makes the episodes and tools/crowds_scan.py the crowds.  Strong = ascended and near-ascended pieces of the rawN manifest, ordinary =
the ordinary manifest; tty pieces only.  Recordings hold output only, so every hero action is inferred from the screens.

Definitions.
  Episode: one hostile species engaging the hero (combat_lib).  First strike = the first of: a hero melee message ("You hit/miss/kill the
  X"), a hero missile or ray on X, a monster attack message ("The X bites!", "The X misses!") in the episode, in the order the messages
  were printed.  A miss counts as a strike.  Messages printed after one command and before the next command wait belong to the interval
  after the sample taken at that wait.
  Arrival: the first interval after which a letter of the species is next to the hero (Chebyshev 1) and was not before.  The approach is
  what the hero did in that interval, read from the samples on either side: 'wait' (same square, time passed, no attack, no item prompt),
  'step_to_adjacent' (moved, ended next to where the letter stood), 'step_toward' (moved closer, still not next to it: the monster closed
  the rest), 'sidestep', 'step_away', 'ranged' (throw, fire, zap or cast prompt), 'item' (read, quaff, apply, eat, wield, pray, Elbereth),
  'attack_other' (hero melee on something else), or 'appeared' (no sample with the letter in view before: it came round a corner, out of
  the dark or from beyond 7 squares, or the previous screen was not recorded).  Contact at range (first strike with no letter next to the
  hero before or after) is 'ranged_contact'.
  Speed class: the species' speed in NetHack's monster table against the hero's speed (12, or 15 / 20 when the hero's own samples show
  free moves in a block of 300 turns: the share of consecutive moving samples in one turn is about 0 at speed 12, 1/4 at intrinsic Fast,
  2/5 at Very Fast).
  Stationary: the letter stood on the same square in 3 or more successive samples spanning 2 or more turns before first contact (asleep,
  unaware, waiting, stuck, or a statue drawn as a monster).
"""
import bisect, collections, gzip, json, math, multiprocessing as mp, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

STAGES = [(1, 4, 'Dlvl 1-4'), (5, 9, 'Dlvl 5-9'), (10, 99, 'Dlvl 10+')]
XLB = [(1, 5, 'XL 1-5'), (6, 9, 'XL 6-9'), (10, 13, 'XL 10-13'), (14, 99, 'XL 14+')]
HPB = [(0, 14, 'HP <15'), (15, 29, 'HP 15-29'), (30, 59, 'HP 30-59'), (60, 9999, 'HP 60+')]
ITEM = ('read', 'quaff', 'apply', 'eat', 'wield', 'xswap', 'pray', 'elbereth')
RANGED_ACT = ('throw', 'fire', 'zap', 'cast')
MON_RANGED_VERB = re.compile(r'breathes|spits|gazes|casts')
WAITBACK = 25            # longest gap in turns between two samples still read as one wait
SIGHT_BACK = 14          # samples looked back for the first sighting


def band(v, bands):
    if v is None: return None
    for lo, hi, name in bands:
        if lo <= v <= hi: return name
    return None


# ------------------------------------------------------------------------------------------------ monster table

def parse_monsters(path):
    """species -> {speed, lvl, letter class, attack types} from include/monsters.h"""
    txt = open(path).read()
    out = {}
    for chunk in txt.split('MON(NAM(')[1:]:
        m = re.match(r'"([^"]+)"\),\s*(S_\w+),\s*LVL\((-?\d+),\s*(-?\d+)', chunk)
        if not m: continue
        out[m.group(1).lower()] = {'speed': int(m.group(4)), 'lvl': int(m.group(3)), 'cls': m.group(2),
                                   'at': re.findall(r'ATTK\((AT_\w+)', chunk.split('SIZ(')[0])}
    return out


def mon_flags(info):
    at = set(info['at'])
    return {'ranged': bool(at & {'AT_BREA', 'AT_SPIT', 'AT_GAZE', 'AT_MAGC'}), 'weapon': 'AT_WEAP' in at}


# ------------------------------------------------------------------------------------------------ one piece

def cheb(a, b): return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


def lpos(s, L):
    hx, hy = s['h']
    return [(hx + m[3], hy + m[4]) for m in s['mon'] if m[0] == L and 'u' not in m[2] and 'r' not in m[2]]


def mind(s, L):
    ps = lpos(s, L)
    return min(cheb(s['h'], p) for p in ps) if ps else None


FAST_ROLES = ('Arc', 'Mon', 'Sam')
SPEED_UP = re.compile(r'^You (?:feel yourself speed up|are suddenly moving)')
SPEED_DOWN = re.compile(r'^You feel yourself slow(?:ing)? down|^You slow down')
SPEED_GAIN = re.compile(r'^You speed up\.')


def hero_speed_timeline(recs, role):
    """[(turn, speed)] steps: 12, or 15 with intrinsic Fast (Archeologists, Monks and Samurai start with it; "You speed up." gains it),
    20 while Very Fast (speed boots, potion of speed: "You feel yourself speed up", "You are suddenly moving faster"; ends at
    "You feel yourself slow down").  Speed boots worn before a piece starts are not seen."""
    base = 15 if role in FAST_ROLES else 12
    vf = False
    out = [(-1, base)]
    for r in recs:
        if r['k'] != 'm' or r.get('t') is None: continue
        x = r['x']
        if SPEED_UP.search(x): vf = True
        elif SPEED_DOWN.search(x): vf = False
        elif SPEED_GAIN.search(x): base = max(base, 15)
        else: continue
        out.append((r['t'], 20 if vf else base))
    return out


def speed_at(tl, t):
    sp = tl[0][1]
    for tt, v in tl:
        if tt <= t: sp = v
        else: break
    return sp


def prep(recs):
    S = []; ev = []
    for r in recs:
        k = r['k']
        if k == 'P' and r.get('t') is not None and r.get('h'):
            S.append(r)
        elif k == 'm' and r.get('t') is not None:
            kind, g = cl_classify(r['x'])
            ev.append((len(S) - 1, r['t'], kind, g, r))
    return S, ev


def cl_classify(x):
    import combat_lib as cl
    return cl.classify(x)


def piece_episode_records(recs, letters, mi, meta):
    import combat_lib as cl
    letters = {k.lower(): v for k, v in letters.items()}
    eps, tot = cl.piece_episodes(recs, letters)
    pets = set(tot['pets'])
    S, ev = prep(recs)
    nS = len(S)
    act_by_t = collections.defaultdict(list)
    for a in tot['actions']: act_by_t[a[0]].append(a[1])
    ev_by_iv = collections.defaultdict(list)
    for idx, (iv, t, kind, g, r) in enumerate(ev): ev_by_iv[iv].append((idx, t, kind, g, r))
    spd_tl = hero_speed_timeline(recs, meta.get('role'))

    def ranged_near(t):
        for tt in (t, t - 1):
            for k in act_by_t.get(tt, ()):
                if k in RANGED_ACT: return k
        return None

    # attributable first-strike events per species
    by_sp = collections.defaultdict(list)
    for idx, (iv, t, kind, g, r) in enumerate(ev):
        if kind in ('hero_hit', 'hero_miss', 'hero_kill'):
            sp = cl.norm(g['m'])
            if sp not in letters or (sp in pets and kind != 'hero_kill'): continue
            who = 'h_melee'
            if kind == 'hero_kill' and ranged_near(t) and not any(e2[2] == 'hero_hit' and cl.norm(e2[3]['m']) == sp and e2[1] == t for e2 in ev if e2[1] == t):
                who = 'h_ranged'
            by_sp[sp].append((idx, t, who, kind))
        elif kind == 'missile':
            sp = cl.norm(g['m']); rk = ranged_near(t)
            if sp not in letters or rk is None or sp in pets: continue
            by_sp[sp].append((idx, t, 'h_ranged', kind))
        elif kind == 'mon_attack':
            a = cl.norm(g['a'])
            if a == 'it' or a in pets or a not in letters: continue
            by_sp[a].append((idx, t, 'm', r['x']))

    # S index by time for hp readings
    readings = sorted([(s['t'], s['hp'], s.get('d')) for s in S if s.get('hp') is not None]
                      + [(r['t'], r['hp'], r.get('d')) for (_, _, _, _, r) in ev if r.get('hp') is not None], key=lambda x: x[0])
    rt = [x[0] for x in readings]

    def hp_min(t0, t1, d):
        i = bisect.bisect_left(rt, t0); j = bisect.bisect_right(rt, t1)
        v = [h for (_, h, dd) in readings[i:j] if dd == d]
        return min(v) if v else None

    def act_class(i, L, ref):
        """what the hero did in the interval after sample i (needs sample i+1); ref = letter positions at sample i"""
        if i + 1 >= nS: return None
        a, b = S[i], S[i + 1]
        if a.get('d') != b.get('d') or b['t'] - a['t'] > WAITBACK: return None
        evs = ev_by_iv.get(i, [])
        att = [e for e in evs if e[2] in ('hero_hit', 'hero_miss', 'hero_kill', 'missile')]
        kinds = [k for tt in range(a['t'], max(b['t'], a['t'] + 1)) for k in act_by_t.get(tt, ())]
        if any(k in RANGED_ACT for k in kinds) or any(e[2] == 'missile' for e in att): return 'ranged'
        if any(k in ITEM for k in kinds): return 'item'
        if att: return 'attack_other'
        if a['h'] == b['h']: return 'wait'
        if not ref: return 'step_unref'
        d0 = min(cheb(a['h'], p) for p in ref); d1 = min(cheb(b['h'], p) for p in ref)
        if d1 <= 1: return 'step_to_adjacent'
        return 'step_toward' if d1 < d0 else 'step_away' if d1 > d0 else 'sidestep'

    recs_out = []
    eps_by_sp = collections.defaultdict(list)
    for e in eps: eps_by_sp[e['sp']].append(e)
    first_of = {}
    for sp, es in eps_by_sp.items():
        es.sort(key=lambda e: e['start_t'])
        floor = -1
        for e in es:
            cand = [c for c in by_sp.get(sp, ()) if c[1] == e['start_t'] and c[0] > floor]
            if cand: first_of[id(e)] = min(cand)
            if e['end'] == 'killed' and e['kill'] == 'hero':
                ks = [c[0] for c in by_sp.get(sp, ()) if c[3] == 'hero_kill' and c[1] == e['end_t']]
                floor = min(ks) if ks else floor
            else:
                floor = max([c[0] for c in by_sp.get(sp, ()) if c[1] <= e['end_t']] + [floor])
    # overlap count
    ivs = sorted((e['start_t'] - 8, e['end_t'] + 2, id(e)) for e in eps)
    starts = [x[0] for x in ivs]
    maxlen = max([x[1] - x[0] for x in ivs] + [0])

    def overlaps(e):
        lo = bisect.bisect_left(starts, e['start_t'] - 8 - maxlen - 1)
        hi = bisect.bisect_right(starts, e['end_t'] + 2)
        return sum(1 for a, b, i in ivs[lo:hi] if i != id(e) and a <= e['end_t'] + 2 and b >= e['start_t'] - 8)

    for e in eps:
        f = first_of.get(id(e))
        if f is None: continue
        idx, t_first, who, kd = f
        iv = ev[idx][0]
        L = letters.get(e['sp'])
        if L is None: continue
        rec = {'sp': e['sp'], 'd': e['d'], 'xl': e['xl'], 't0': e['start_t'], 'tf': t_first, 'fi': idx, 'end': e['end'], 'end_t': e['end_t'],
               'kill': e['kill'], 'kill_by': e['kill_by'], 'ov': overlaps(e), 'who': who, 'mhp': e['mhp'],
               'hits': e['hits'], 'misses': e['misses'], 'matk': e['mon_atk']}
        rec['hs'] = speed_at(spd_tl, t_first)
        if iv >= 0:
            s0 = S[iv]; rec['hp0'] = s0.get('hp'); rec['xl'] = s0.get('xl') or rec['xl']; rec['mhp'] = s0.get('mhp') or rec['mhp']
        else:
            rec['hp0'] = e['hp0']
        # adjacency
        def adj(i): return 0 <= i < nS and (mind(S[i], L) is not None and mind(S[i], L) <= 1)
        k = None
        if iv + 1 < nS and S[iv + 1]['t'] - t_first <= 3 and adj(iv + 1) and S[iv + 1].get('d') == S[max(iv, 0)].get('d'): k = iv + 1
        elif adj(iv): k = iv
        # monster strike at range?
        if who == 'm':
            who = 'm_ranged' if (k is None or MON_RANGED_VERB.search(kd or '')) else 'm_melee'
        rec['who'] = who
        appr = None; dist_a = None; seq = {}; run_len = None; dsight = None
        if k is None:
            appr = 'ranged_contact'
            # what the hero did in the interval of the strike
            c = act_class(iv, L, lpos(S[iv], L)) if iv >= 0 else None
            rec['act_at'] = c
            if iv >= 0: rec['ta'] = S[iv]['t']
        else:
            j = k
            while j - 1 >= 0 and adj(j - 1) and S[j - 1].get('d') == S[j].get('d') and S[j]['t'] - S[j - 1]['t'] <= 5: j -= 1
            run_len = k - j + 1
            a = j - 1
            if a < 0 or S[a].get('d') != S[j].get('d') or S[j]['t'] - S[a]['t'] > WAITBACK or mind(S[a], L) is None:
                appr = 'appeared'
            else:
                ref = lpos(S[a], L)
                dist_a = min(cheb(S[a]['h'], p) for p in ref)
                appr = act_class(a, L, ref) or 'appeared'
                rec['ta'] = S[a]['t']
                # decisions from the first sighting to the arrival
                i = a; n = 0
                while i >= 0 and n < SIGHT_BACK and S[i].get('d') == S[a].get('d') and mind(S[i], L) is not None and mind(S[i], L) >= 2 and (i == a or S[i + 1]['t'] - S[i]['t'] <= WAITBACK):
                    c = act_class(i, L, lpos(S[i], L))
                    if c: seq[c] = seq.get(c, 0) + 1
                    dsight = mind(S[i], L)
                    i -= 1; n += 1
        rec['ap'] = appr; rec['da'] = dist_a; rec['seq'] = seq; rec['run'] = run_len; rec['ds'] = dsight
        # stationary letter before contact
        ref_i = k if k is not None else iv
        stat = 0; span = 0
        if ref_i is not None and ref_i >= 0:
            ps = lpos(S[ref_i], L)
            if ps:
                hx = S[ref_i]['h']
                p0 = min(ps, key=lambda p: cheb(hx, p))
                i = min(ref_i, iv) if who.startswith('h') else min(ref_i, iv)
                stat = 0; tlast = S[i]['t'] if i >= 0 else None; tfirst = tlast
                while i >= 0 and S[i].get('d') == S[min(ref_i, nS - 1)].get('d') and p0 in lpos(S[i], L):
                    stat += 1; tfirst = S[i]['t']
                    if i - 1 >= 0 and S[i]['t'] - S[i - 1]['t'] > WAITBACK: break
                    i -= 1
                span = (tlast - tfirst) if tlast is not None else 0
        rec['stat'] = stat; rec['sspan'] = span
        # hp
        hp0 = rec['hp0']
        if hp0 is not None:
            m5 = hp_min(t_first, t_first + 5, e['d']); mt = hp_min(t_first, e['end_t'] + 1, e['d'])
            rec['lost5'] = max(0, hp0 - m5) if m5 is not None else None
            rec['lostt'] = max(0, hp0 - mt) if mt is not None else None
            rec['hpmin'] = mt
        rec['k5'] = bool(e['kill'] and e['end_t'] - t_first <= 5)
        rec['died'] = e['end'] == 'hero_died'
        rec['dur'] = e['end_t'] - t_first
        # hostile letters within 2 at the contact sample
        rc = S[ref_i] if ref_i is not None and ref_i >= 0 else None
        rec['n2'] = sum(1 for m in rc['mon'] if max(abs(m[3]), abs(m[4])) <= 2 and (m[0].isalpha() or m[0] in '@&') and 'u' not in m[2] and 'r' not in m[2] and m[0] != 'F') if rc else None
        recs_out.append(rec)
    # candidate stationary letters the hero came close to (walk-past analysis)
    cands = stationary_candidates(S, letters, eps, ev)
    return recs_out, cands, {'n_samples': nS}


def stationary_candidates(S, letters, eps, ev):
    """letters that stood on one square in 3+ successive samples spanning 2+ turns and that the hero came within 1 square of; whether an
    episode of that letter began near them"""
    import combat_lib as cl
    cand = {}; done = []
    for i, s in enumerate(S):
        cur = set()
        hx, hy = s['h']
        for m in s['mon']:
            ch = m[0]
            if not ch.isalpha() or ch in 'F' or 'u' in m[2] or 'r' in m[2]: continue
            key = (ch, hx + m[3], hy + m[4], s.get('d'))
            cur.add(key)
            c = cand.get(key)
            dist = max(abs(m[3]), abs(m[4]))
            if c is None or s['t'] - c['last'] > WAITBACK:
                if c is not None: done.append(c)
                cand[key] = {'k': key, 'first': s['t'], 'last': s['t'], 'n': 1, 'mind': dist, 'dist0': dist}
            else:
                c['n'] += 1; c['last'] = s['t']; c['mind'] = min(c['mind'], dist)
        for key in list(cand):
            if key not in cur and key[3] == s.get('d'):
                # square in view no longer shows the letter (only when within the 15x15 window)
                done.append(cand.pop(key))
    done.extend(cand.values())
    letter_eps = collections.defaultdict(list)
    for e in eps:
        letter_eps[letters.get(e['sp'])].append(e)
    out = []
    for c in done:
        if c['n'] < 3 or c['last'] - c['first'] < 2 or c['mind'] > 1 or c['dist0'] < 2: continue
        L = c['k'][0]
        hit = [e for e in letter_eps.get(L, ()) if c['first'] - 2 <= e['start_t'] <= c['last'] + 10]
        out.append({'L': L, 'd': c['k'][3], 'first': c['first'], 'last': c['last'], 'n': c['n'], 'engaged': bool(hit),
                    'sp': hit[0]['sp'] if hit else None})
    return out


def crowd_records(recs, letters, meta, ep_recs):
    import crowds_scan as cs
    res = cs.piece_records(recs, letters, meta)
    out = []
    S, ev = prep(recs)
    readings = sorted([(s['t'], s['hp'], s.get('d')) for s in S if s.get('hp') is not None]
                      + [(r['t'], r['hp'], r.get('d')) for (_, _, _, _, r) in ev if r.get('hp') is not None], key=lambda x: x[0])
    rt = [x[0] for x in readings]
    for c in res['crowds']:
        t0, t1 = c['t0'], c['t1']
        mine = [r for r in ep_recs if r['sp'] in c['species'] and r['d'] == c['d'] and t0 - 8 <= r['t0'] <= t1]
        prior = [r for r in ep_recs if r['sp'] in c['species'] and r['d'] == c['d'] and r['t0'] < t0 - 8 and r['end_t'] >= t0 - 8]
        rec = {k: c[k] for k in ('t0', 't1', 'd', 'stage', 'xl', 'hp0', 'hpmin', 'hp0abs', 'mhp', 'group', 'died50', 'outcome', 'n0', 'npeak', 'cave', 'pet2')}
        rec['species'] = c['species']; rec['fresh'] = not prior
        if mine:
            f = min(mine, key=lambda r: r['fi'])
            rec.update({'who': f['who'], 'ap': f['ap'], 'sp1': f['sp'], 'tf': f['tf'], 'hs': f['hs'], 'hpc': f.get('hp0'), 'da': f['da'], 'seq': f['seq'], 'stat': f['stat'], 'sspan': f['sspan']})
            if f.get('hp0') is not None:
                i = bisect.bisect_left(rt, f['tf']); j = bisect.bisect_right(rt, f['tf'] + 5)
                v = [h for (_, h, dd) in readings[i:j] if dd == c['d']]
                rec['lost5'] = max(0, f['hp0'] - min(v)) if v else None
                j2 = bisect.bisect_right(rt, t1 + 1)
                v2 = [h for (_, h, dd) in readings[i:j2] if dd == c['d']]
                rec['lostw'] = max(0, f['hp0'] - min(v2)) if v2 else None
        out.append(rec)
    return out


def _one(a):
    import combat_lib as cl
    path, letters, mi, meta = a
    try:
        recs = cl.load(path)
        eps, cands, info = piece_episode_records(recs, letters, mi, meta)
        crowds = crowd_records(recs, letters, meta, eps)
        for L in (eps, crowds):
            for r in L:
                r['pc'] = meta['id']; r['ac'] = meta['account']; r['co'] = meta['group']; r['st'] = meta['group'] in ('ascended', 'near')
        for c in cands:
            c['pc'] = meta['id']; c['ac'] = meta['account']; c['st'] = meta['group'] in ('ascended', 'near')
        return {'id': meta['id'], 'eps': eps, 'crowds': crowds, 'cands': cands, 'info': info, 'acct': meta['account'], 'st': meta['group'] in ('ascended', 'near'), 'co': meta['group']}
    except Exception:
        import traceback
        return {'err': traceback.format_exc()[-800:], 'id': meta['id']}


def scan(scandir, outp):
    letters = json.load(open(os.path.join(HERE, 'monster_letters.json')))
    mi = {}
    H = os.path.expanduser('~/nao')
    m = json.load(open(H + '/events/rawN/MANIFEST.json'))
    om = json.load(open(os.path.expanduser('~/scratch-ordinary/ord/MANIFEST.json')))
    jobs = []
    for e in m + om:
        if e['layout_class'] != 'tty': continue
        pid = e['id'].removesuffix('.bz2')
        p = os.path.join(scandir, pid + '.jsonl')
        if os.path.exists(p):
            jobs.append((p, letters, mi, {'id': pid, 'group': e['group'], 'account': e['game'][0], 'role': e.get('role')}))
    if os.environ.get('LIMIT'): jobs = jobs[:int(os.environ['LIMIT'])]
    with mp.Pool(int(os.environ.get('JOBS', '24'))) as pool:
        res = pool.map(_one, jobs, chunksize=2)
    errs = [r for r in res if 'err' in r]
    with gzip.open(outp, 'wt') as fh:
        json.dump({'pieces': [r for r in res if 'err' not in r], 'errors': errs}, fh, separators=(',', ':'))
    print(len(res), 'pieces', len(errs), 'errors', sum(len(r['eps']) for r in res if 'err' not in r), 'episodes',
          sum(len(r['crowds']) for r in res if 'err' not in r), 'crowds')
    for e in errs[:3]: print(e)


# ------------------------------------------------------------------------------------------------ ybc validation

def truth_commands(dlog):
    """{turn: command label} from the typed keys of one game (first command typed in the decision at that turn)"""
    turn_of = {}; keys = collections.defaultdict(list)
    for line in open(dlog):
        r = json.loads(line)
        if 'site' in r: turn_of[r['step']] = r['turn']
        elif 'in' in r:
            s, o, c, k = r['in']; keys[s].append((c, k))
    out = {}
    for s, ks in keys.items():
        t = turn_of.get(s)
        if t is None or t in out: continue
        text = ''.join(chr(k) if 32 <= k < 127 else ('\n' if k in (10, 13) else '\x1b' if k == 27 else '\x00') for c, k in ks)
        while True:         # farlook (; then a cursor path then . , : or ;), escapes and newlines cost no time: the command that does follows
            t2 = re.sub(r'^(?:;[hjklyubnHJKLYUBN]*[.,:;]|[\x1b\n\x00 ])', '', text)
            if t2 == text: break
            text = t2
        text = re.sub(r'^[0-9n]+', '', text)
        if not text: continue
        ch = text[0]
        if ch in 's.': lab = 'wait'
        elif ch == 'm' or ch == 'F' or ch in 'hjklyubnHJKLYUBN': lab = 'move_or_fight'
        elif ch in 'tfzZ': lab = 'ranged'
        elif ch in 'rqaeEw#xP': lab = 'item'
        else: lab = 'other:' + ch
        out[t] = (lab, text[:12])
    return out


def ybc(scandir, trdir, outp):
    """Run the scan on the ybc panel and put the game's own truth next to each episode: who struck first (engine messages in print
    order) and the key typed at the decision before arrival"""
    import combat_lib as cl
    letters = json.load(open(os.path.join(HERE, 'monster_letters.json')))
    res = {'eps': [], 'crowds': [], 'cands': []}
    for fn in sorted(os.listdir(scandir)):
        if not fn.endswith('.jsonl'): continue
        seed = fn.split('.')[0]
        recs = cl.load(os.path.join(scandir, fn))
        meta = {'id': seed, 'group': 'ybc', 'account': seed}
        eps, cands, info = piece_episode_records(recs, letters, {}, meta)
        crowds = crowd_records(recs, letters, meta, eps)
        hind = [json.loads(l) for l in open(os.path.join(trdir, seed + '.hind'))]
        cmds = truth_commands(os.path.join(trdir, seed + '.dlog'))
        tmsgs = []
        for r in hind:
            if 'msg' in r:
                for p in re.split(r'\s{2,}', re.sub(r'\s*--More--\s*', '  ', r['msg'])):
                    if p.strip(): tmsgs.append((r['t'], p))
        for e in eps:
            e['seed'] = seed
            tw = None
            for t, p in tmsgs:
                if t < e['t0'] or t > e['t0'] + 1: continue
                k, g = cl.classify(p)
                if k in ('hero_hit', 'hero_miss', 'hero_kill', 'missile') and cl.norm(g['m']) == e['sp']: tw = 'hero'; break
                if k == 'mon_attack' and cl.norm(g['a']) == e['sp']: tw = 'mon'; break
            e['truth_who'] = tw
            c = cmds.get(e.get('ta'))
            e['truth_cmd'] = c[0] if c else None
            e['truth_keys'] = c[1] if c else None
            e['pc'] = seed; e['ac'] = seed; e['st'] = False; e['co'] = 'ybc'
        for c in crowds: c['pc'] = seed; c['ac'] = seed; c['st'] = False; c['co'] = 'ybc'
        res['eps'] += eps; res['crowds'] += crowds; res['cands'] += cands
    json.dump(res, open(outp, 'w'), separators=(',', ':'))
    print(len(res['eps']), 'episodes')


# ------------------------------------------------------------------------------------------------ analysis

B_BOOT = 2000
SEED = 20261230
SEEN = ('wait', 'step_to_adjacent', 'step_toward', 'sidestep', 'step_away', 'ranged', 'item', 'attack_other')
APPR_GROUP = {'wait': 'wait', 'step_to_adjacent': 'step to adjacent', 'step_toward': 'step toward (monster closes)',
              'sidestep': 'sidestep or step away', 'step_away': 'sidestep or step away', 'ranged': 'throw, zap or cast',
              'item': 'item or prayer', 'attack_other': 'fighting something else', 'appeared': 'appeared (not seen before)',
              'ranged_contact': 'contact at range'}
APPR_ORDER = ['wait', 'step to adjacent', 'step toward (monster closes)', 'sidestep or step away', 'throw, zap or cast', 'item or prayer',
              'fighting something else', 'appeared (not seen before)', 'contact at range']


def pct(x, nd=0):
    return ('%.' + str(nd) + 'f%%') % (100 * x)


class BS:
    """Account resampling: a fixed multinomial count matrix over one set of accounts (same draws for every statistic)"""
    def __init__(self, keys, B=B_BOOT, seed=SEED):
        import numpy as np
        self.np = np
        self.keys = sorted(set(keys)); self.ix = {k: i for i, k in enumerate(self.keys)}
        rng = np.random.default_rng(seed)
        A = len(self.keys)
        self.C = rng.multinomial(A, [1.0 / A] * A, size=B).astype(float)
        self.B = B

    def zeros(self, *shape): return self.np.zeros((len(self.keys),) + tuple(shape))

    def rep(self, arr):
        """(A, ...) per-account sums -> (B, ...) resampled totals"""
        a2 = arr.reshape(arr.shape[0], -1)
        return (self.C @ a2).reshape((self.B,) + arr.shape[1:])


def acct_key(r): return r['ac']


def share_cell(bs, recs, num, den):
    np = bs.np
    A = bs.zeros(2)
    for r in recs:
        if den(r):
            row = A[bs.ix[r['ac']]]; row[1] += 1
            if num(r): row[0] += 1
    n = A[:, 1].sum()
    if n == 0: return {'p': None, 'lo': None, 'hi': None, 'n': 0}
    T = bs.rep(A); ok = T[:, 1] > 0
    v = T[ok, 0] / T[ok, 1]
    return {'p': float(A[:, 0].sum() / n), 'lo': float(np.percentile(v, 5)), 'hi': float(np.percentile(v, 95)), 'n': int(n), 'k': int(A[:, 0].sum())}


def verdict(a, b):
    """a, b: cells of strong and ordinary"""
    if a['p'] is None or b['p'] is None: return 'no data'
    if a['hi'] >= b['lo'] and b['hi'] >= a['lo']: return 'NOT DIFFERENT'
    return 'strong higher' if a['p'] > b['p'] else 'strong lower'


def fmt_cell(c, nd=0):
    if c['p'] is None: return 'n/a'
    return '%s [%s-%s]' % (pct(c['p'], nd), pct(c['lo'], nd), pct(c['hi'], nd))


class Ctx:
    def __init__(self, D, mon):
        self.mon = mon
        P = D['pieces']
        # the scan's status parse reads the elemental planes and the Astral Plane as Dlvl 1-4: drop Dlvl 1-4 at XL 14+ and plane monsters
        # (the crowds analysis's rule, tools/crowds_analysis.py)
        PLANE = {'water elemental', 'air elemental', 'fire elemental', 'earth elemental', 'energy vortex', 'steam vortex', 'electric eel', 'giant eel'}
        def endgame(d, xl, sp): return (d is not None and d <= 4 and (xl or 0) >= 14) or bool(PLANE & set(sp))
        self.eps_all = [e for p in P for e in p['eps']]
        self.eps = [e for e in self.eps_all if not endgame(e['d'], e['xl'], [e['sp']])]
        self.crowds = [c for p in P for c in p['crowds'] if not endgame(c['d'], c['xl'], c['species'])]
        self.cands = [c for p in P for c in p['cands'] if not (c['d'] is not None and c['d'] <= 4 and c['L'] in 'Ev;')]
        self.n_dropped = (len(self.eps_all) - len(self.eps), sum(len(p['crowds']) for p in P) - len(self.crowds))
        self.pieces = P
        self.bs = {True: BS([p['acct'] for p in P if p['st']], seed=SEED), False: BS([p['acct'] for p in P if not p['st']], seed=SEED + 1)}
        self.bs_all = BS([(p['st'], p['acct']) for p in P], seed=SEED + 2)
        for e in self.eps:
            e['stg'] = band(e['d'], STAGES); e['xlb'] = band(e['xl'], XLB); e['hpb'] = band(e.get('hp0'), HPB)
            m = mon.get(e['sp'])
            e['ms'] = m['speed'] if m else None
            e['mlvl'] = m['lvl'] if m else None
            e['mrng'] = bool(m and (set(m['at']) & {'AT_BREA', 'AT_SPIT', 'AT_GAZE', 'AT_MAGC'}))
            e['mwep'] = bool(m and 'AT_WEAP' in m['at'])
            e['sc'] = None if e['ms'] is None else ('slower' if e['ms'] < e['hs'] else 'equal' if e['ms'] == e['hs'] else 'faster')
            e['hf'] = e['who'].startswith('h')
            e['apg'] = APPR_GROUP[e['ap']]
            e['stat3'] = e['stat'] >= 3 and e['sspan'] >= 2
        for c in self.crowds:
            c['stg'] = c['stage']; c['hf'] = c.get('who', '').startswith('h') if c.get('who') else None
            c['hpb'] = band(c.get('hp0abs'), HPB)
            c['apg'] = APPR_GROUP.get(c.get('ap'))
            c['solo_x'] = False

    def pair(self, recs, num, den):
        """strong and ordinary cells of a share"""
        s = share_cell(self.bs[True], [r for r in recs if r['st']], num, den)
        o = share_cell(self.bs[False], [r for r in recs if not r['st']], num, den)
        return {'strong': s, 'ordinary': o, 'verdict': verdict(s, o)}


def table_rows(ctx, recs, groups, num, den, minn=30):
    """rows: one per group value -> pair"""
    out = []
    for name, pred in groups:
        sub = [r for r in recs if pred(r)]
        p = ctx.pair(sub, num, den)
        out.append((name, p))
    return out


def md_pair_table(title_col, rows, nd=0, extra=None):
    lines = ['| %s | strong | ordinary | n strong / ordinary | verdict |' % title_col, '|---|---|---|---|---|']
    for name, p in rows:
        lines.append('| %s | %s | %s | %s / %s | %s |' % (name, fmt_cell(p['strong'], nd), fmt_cell(p['ordinary'], nd), format(p['strong']['n'], ','), format(p['ordinary']['n'], ','), p['verdict']))
    return '\n'.join(lines)


def decision_cell(bs, recs, cls):
    """share of pre-arrival decisions that are class cls (decision level, account resampled)"""
    A = bs.zeros(2)
    for r in recs:
        seq = r['seq']
        if seq:
            row = A[bs.ix[r['ac']]]; row[0] += seq.get(cls, 0); row[1] += sum(seq.values())
    n = A[:, 1].sum()
    if n == 0: return {'p': None, 'lo': None, 'hi': None, 'n': 0}
    T = bs.rep(A); ok = T[:, 1] > 0; v = T[ok, 0] / T[ok, 1]
    np = bs.np
    return {'p': float(A[:, 0].sum() / n), 'lo': float(np.percentile(v, 5)), 'hi': float(np.percentile(v, 95)), 'n': int(n)}


class Strat:
    """Stratified difference between two arms of a metric, account resampled.
    recs: records; group(r) -> BS key (which resample set) ; arm(r) -> 0, 1 or None; strat(r) -> hashable or None; vals(r) -> list of metric values or None.
    The estimate is the mean over strata (weighted by the stratum's total count, strata with at least nmin in each arm) of arm1 mean minus arm0 mean;
    'raw' pools the same records without strata."""
    def __init__(self, ctx, recs, bsmap, group, arm, strat, vals, nmin=5, M=1):
        np = ctx.bs_all.np
        self.np = np
        sid = {}
        rows = []
        for r in recs:
            a = arm(r)
            if a is None: continue
            s = strat(r); v = vals(r)
            if s is None or v is None: continue
            rows.append((group(r), r['ac'], a, sid.setdefault(s, len(sid)), v))
        S = len(sid); self.S = S; self.M = M
        self.n_rec = len(rows)
        arrs = {}
        for g, bs in bsmap.items():
            arrs[g] = bs.zeros(S, 2, 1 + M)
        for g, ac, a, s, v in rows:
            bs = bsmap[g]
            cell = arrs[g][bs.ix[ac], s, a]
            cell[0] += 1
            for m in range(M): cell[1 + m] += v[m]
        tot = sum(arr.sum(axis=0) for arr in arrs.values())
        reps = sum(bsmap[g].rep(arr) for g, arr in arrs.items())        # (B, S, 2, 1+M)
        self.tot = tot; self.reps = reps
        n0 = tot[:, 0, 0]; n1 = tot[:, 1, 0]
        self.valid = (n0 >= nmin) & (n1 >= nmin)
        self.w = (n0 + n1) * self.valid
        self.cover = float(self.w.sum() / max(1, (n0 + n1).sum()))
        self.n1 = int(n1.sum()); self.n0 = int(n0.sum())

    def _est(self, N, w):
        np = self.np
        with np.errstate(invalid='ignore', divide='ignore'):
            m1 = N[..., 1, 1:] / N[..., 1, :1]; m0 = N[..., 0, 1:] / N[..., 0, :1]
        ok = (N[..., 0, 0] > 0) & (N[..., 1, 0] > 0) & (w > 0)
        ww = np.where(ok, w, 0.0)
        sw = ww.sum(axis=-1)
        d = np.nansum(np.where(ok[..., None], (m1 - m0) * ww[..., None], 0.0), axis=-2) / sw[..., None]
        a1 = np.nansum(np.where(ok[..., None], m1 * ww[..., None], 0.0), axis=-2) / sw[..., None]
        a0 = np.nansum(np.where(ok[..., None], m0 * ww[..., None], 0.0), axis=-2) / sw[..., None]
        return d, a1, a0

    def adjusted(self):
        np = self.np
        d, a1, a0 = self._est(self.tot, self.w)
        db, a1b, a0b = self._est(self.reps, np.broadcast_to(self.w, self.reps.shape[:2]))
        self.rep_adj = db
        return {'diff': d.tolist(), 'lo': np.percentile(db, 5, axis=0).tolist(), 'hi': np.percentile(db, 95, axis=0).tolist(),
                'arm1': a1.tolist(), 'arm0': a0.tolist(), 'cover': self.cover, 'n1': self.n1, 'n0': self.n0}

    def raw(self):
        """difference of the pooled means over all strata (same records, no stratification)"""
        np = self.np
        T = self.tot.sum(axis=0, keepdims=True); R = self.reps.sum(axis=1, keepdims=True)
        w = np.ones((1,)); d, a1, a0 = self._est(T, w)
        db, _, _ = self._est(R, np.broadcast_to(np.ones((1,)), (R.shape[0], 1)))
        self.rep_raw = db
        return {'diff': d.tolist(), 'lo': np.percentile(db, 5, axis=0).tolist(), 'hi': np.percentile(db, 95, axis=0).tolist(), 'arm1': a1.tolist(), 'arm0': a0.tolist()}


def removed(raw_rep, adj_rep, m=0):
    """share of the raw gap that goes away, with the 5th-95th percentile over the same resamples"""
    np = raw_rep.__class__
    import numpy as np
    r = 1.0 - adj_rep[:, m] / raw_rep[:, m]
    return r


def fmt_d(est, m=0, nd=3, scale=1.0, suffix=''):
    return '%+.*f [%+.*f, %+.*f]%s' % (nd, est['diff'][m] * scale, nd, est['lo'][m] * scale, nd, est['hi'][m] * scale, suffix)


def md_table(header, rows):
    out = ['| ' + ' | '.join(header) + ' |', '|' + '---|' * len(header)]
    for r in rows: out.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    return '\n'.join(out)


def analyze(args):
    import numpy as np
    scanp, outj, outm = args[:3]
    ybcp = args[3] if len(args) > 3 else None
    D = json.load(gzip.open(scanp, 'rt'))
    mon = json.load(open(os.path.join(HERE, '..', 'data', 'firststrike-monsters.json')))
    ctx = Ctx(D, mon)
    R = {'meta': {'pieces': len(D['pieces']), 'episodes': len(ctx.eps), 'crowds': len(ctx.crowds)}}
    md = []
    E = ctx.eps
    single = [e for e in E if e['ov'] == 0]
    multi = [e for e in E if e['ov'] > 0]
    hero = lambda r: r['hf']
    allr = lambda r: True
    R['meta'].update({'single_strong': sum(1 for e in single if e['st']), 'single_ord': sum(1 for e in single if not e['st']),
                      'multi_strong': sum(1 for e in multi if e['st']), 'multi_ord': sum(1 for e in multi if not e['st']),
                      'accounts_strong': len(ctx.bs[True].keys), 'accounts_ord': len(ctx.bs[False].keys),
                      'pieces_strong': sum(1 for p in D['pieces'] if p['st']), 'pieces_ord': sum(1 for p in D['pieces'] if not p['st'])})
    fresh = [c for c in ctx.crowds if c.get('who') and c['fresh']]
    R['meta'].update({'crowds_strong': sum(1 for c in ctx.crowds if c['st']), 'crowds_ord': sum(1 for c in ctx.crowds if not c['st']),
                      'crowds_fresh_strong': sum(1 for c in fresh if c['st']), 'crowds_fresh_ord': sum(1 for c in fresh if not c['st'])})

    # ---------------------------------------------------------------- Q1
    q1 = {}
    sets = [('single-species episodes', single), ('episodes with other fights nearby', multi), ('all episodes', E)]
    q1['overall'] = {}
    rows = []
    for nm, recs in sets:
        p = ctx.pair(recs, hero, allr); q1['overall'][nm] = p; rows.append((nm, p))
    md_q1_overall = md_pair_table('hero strikes first', rows)
    # contact type
    rows = []
    for nm, recs in sets[:1]:
        for lab, pr in [('contact by melee (hero melee or monster melee)', lambda r: r['who'] in ('h_melee', 'm_melee')),
                        ('monster seen before contact (not "appeared")', lambda r: r['ap'] != 'appeared'),
                        ('monster seen and next to the hero by arrival', lambda r: r['ap'] in SEEN),
                        ('"appeared" (no sighting before contact)', lambda r: r['ap'] == 'appeared'),
                        ('contact at range', lambda r: r['ap'] == 'ranged_contact')]:
            sub = [r for r in recs if pr(r)]
            p = ctx.pair(sub, hero, allr); q1.setdefault('subsets', {})[lab] = p; rows.append((lab, p))
    md_q1_sub = md_pair_table('single-species episodes: hero strikes first', rows)
    # who strikes first by kind
    rows = []
    for lab, f in [('hero melee', lambda r: r['who'] == 'h_melee'), ('hero missile, ray or spell', lambda r: r['who'] == 'h_ranged'),
                   ('monster melee', lambda r: r['who'] == 'm_melee'), ('monster at range (breath, spit, gaze, spell, or no letter next to the hero)', lambda r: r['who'] == 'm_ranged')]:
        p = ctx.pair(single, f, allr); q1.setdefault('kind', {})[lab] = p; rows.append((lab, p))
    md_q1_kind = md_pair_table('single-species episodes: first strike is', rows)
    # by speed class
    def by(name, field, values, recs, den=allr, minn=0):
        rows = []
        for v in values:
            sub = [r for r in recs if r.get(field) == v]
            if not sub: continue
            p = ctx.pair(sub, hero, den); q1.setdefault(name, {})[str(v)] = p; rows.append((str(v), p))
        return rows
    hs12 = [e for e in single if e['hs'] == 12 and e['ms'] is not None]
    rows = by('speed_class', 'sc', ['slower', 'equal', 'faster'], hs12)
    md_q1_speed = md_pair_table('monster speed against a hero at speed 12 (single-species)', rows)
    # raw speed buckets
    buckets = [('speed 1-5', lambda r: r['ms'] <= 5), ('speed 6-9', lambda r: 6 <= r['ms'] <= 9), ('speed 10-11', lambda r: 10 <= r['ms'] <= 11), ('speed 12', lambda r: r['ms'] == 12),
               ('speed 13-16', lambda r: 13 <= r['ms'] <= 16), ('speed 18', lambda r: r['ms'] == 18), ('speed 20+', lambda r: r['ms'] >= 20)]
    rows = []
    for nm, f in buckets:
        sub = [r for r in hs12 if f(r)]
        p = ctx.pair(sub, hero, allr); q1.setdefault('speed_bucket', {})[nm] = p; rows.append((nm, p))
    md_q1_bucket = md_pair_table('monster speed (hero 12, single-species)', rows)
    rows = by('stage', 'stg', [s[2] for s in STAGES], single)
    md_q1_stage = md_pair_table('stage (Dlvl at start)', rows)
    rows = by('xl', 'xlb', [s[2] for s in XLB], single)
    md_q1_xl = md_pair_table('experience level', rows)
    # speed class by stage (hero 12)
    rows = []
    for st in [s[2] for s in STAGES]:
        for sc in ['slower', 'equal', 'faster']:
            sub = [r for r in hs12 if r['stg'] == st and r['sc'] == sc]
            if not sub: continue
            p = ctx.pair(sub, hero, allr); q1.setdefault('stage_speed', {})['%s / %s' % (st, sc)] = p; rows.append(('%s, %s' % (st, sc), p))
    md_q1_ss = md_pair_table('stage and speed class (hero 12)', rows)
    # hero speed share
    hsr = ctx.pair(single, lambda r: r['hs'] > 12, allr); q1['hero_fast_share'] = hsr
    # crowds
    cr = [c for c in ctx.crowds if c.get('who')]
    cfr = [c for c in cr if c['fresh']]
    rows = []
    for nm, recs in [('crowds, first contact seen (all)', cr), ('crowds starting fresh (no earlier fight with these species)', cfr)]:
        p = ctx.pair(recs, lambda c: c['hf'], allr); q1.setdefault('crowds', {})[nm] = p; rows.append((nm, p))
    for st in [s[2] for s in STAGES]:
        sub = [c for c in cfr if c['stg'] == st]
        p = ctx.pair(sub, lambda c: c['hf'], allr); q1['crowds']['fresh ' + st] = p; rows.append(('fresh crowds, ' + st, p))
    for lab, f in [('fresh crowds, hero at speed 12', lambda c: c.get('hs') == 12), ('fresh crowds, hero faster than 12', lambda c: (c.get('hs') or 0) > 12)]:
        sub = [c for c in cfr if f(c)]
        p = ctx.pair(sub, lambda c: c['hf'], allr); q1['crowds'][lab] = p; rows.append((lab, p))
    md_q1_crowd = md_pair_table('crowds: hero strikes first', rows)
    bsmap0 = {True: ctx.bs[True], False: ctx.bs[False]}
    sg = Strat(ctx, [c for c in cfr if c['stg']], bsmap0, lambda r: r['st'], lambda r: 1 if r['st'] else 0,
               lambda c: (c['stg'], c['group'], (c.get('hs') or 12) > 12), lambda c: [1.0 if c['hf'] else 0.0], nmin=3, M=1)
    q1['crowd_gap'] = {'held_fixed': sg.adjusted(), 'raw': sg.raw()}

    R['q1'] = q1

    # ---------------------------------------------------------------- Q2
    q2 = {}
    seen_recs = [e for e in single if e['ap'] in SEEN]
    rows = []
    for g in APPR_ORDER:
        p = ctx.pair(single, lambda r, g=g: r['apg'] == g, allr); q2.setdefault('share_all_first_contacts', {})[g] = p; rows.append((g, p))
    md_q2_share = md_pair_table('what the hero did just before the monster arrived next to it (share of single-species first contacts)', rows)
    rows = []
    for g in APPR_ORDER[:7]:
        p = ctx.pair(seen_recs, lambda r, g=g: r['apg'] == g, allr); q2.setdefault('share_seen', {})[g] = p; rows.append((g, p))
    md_q2_seen = md_pair_table('same, among monsters seen before arriving next to the hero', rows)
    # hero first by approach
    rows = []
    for g in APPR_ORDER:
        sub = [r for r in single if r['apg'] == g]
        p = ctx.pair(sub, hero, allr); q2.setdefault('hero_first_by_approach', {})[g] = p; rows.append((g, p))
    md_q2_hf = md_pair_table('hero strikes first, by approach', rows)
    # by approach x speed class (hero 12)
    rows = []
    for g in ['wait', 'step to adjacent', 'step toward (monster closes)']:
        for sc in ['slower', 'equal', 'faster']:
            sub = [r for r in hs12 if r['apg'] == g and r['sc'] == sc]
            p = ctx.pair(sub, hero, allr); q2.setdefault('hf_approach_speed', {})['%s / %s' % (g, sc)] = p; rows.append(('%s, monster %s' % (g, sc), p))
    md_q2_as = md_pair_table('hero strikes first, approach by monster speed', rows)
    rows = []
    for nm, f in buckets:
        sub = [r for r in hs12 if r['apg'] == 'wait' and f(r)]
        p = ctx.pair(sub, hero, allr); q2.setdefault('wait_speed_bucket', {})[nm] = p; rows.append((nm, p))
    md_q2_wb = md_pair_table('after a wait: hero strikes first, by monster speed (hero 12)', rows)
    rows = []
    for nm, f in [('no ranged attack or weapon', lambda r: not r['mrng'] and not r['mwep']), ('weapon user (may throw or fire)', lambda r: r['mwep'] and not r['mrng']), ('breath, spit, gaze or spell', lambda r: r['mrng'])]:
        sub = [r for r in hs12 if r['apg'] == 'wait' and r['sc'] in ('slower', 'equal') and f(r)]
        p = ctx.pair(sub, hero, allr); q2.setdefault('wait_ranged_attack', {})[nm] = p; rows.append((nm, p))
    md_q2_wr = md_pair_table('after a wait, monster speed 12 or less (hero 12): hero strikes first, by monster attack kind', rows)
    # decisions before arrival
    rows = []
    for cls in ('wait', 'step_toward', 'step_to_adjacent', 'sidestep', 'step_away', 'ranged', 'item', 'attack_other'):
        s = decision_cell(ctx.bs[True], [r for r in single if r['st']], cls); o = decision_cell(ctx.bs[False], [r for r in single if not r['st']], cls)
        p = {'strong': s, 'ordinary': o, 'verdict': verdict(s, o)}; q2.setdefault('decisions', {})[cls] = p; rows.append((cls.replace('_', ' '), p))
    md_q2_dec = md_pair_table('share of decisions from first sighting to arrival (single-species, monster seen at 2+ squares)', rows)
    # episodes with at least one wait before arrival
    p = ctx.pair([r for r in single if r['seq']], lambda r: r['seq'].get('wait', 0) > 0, allr); q2['any_wait'] = p
    p2 = ctx.pair([r for r in single if r['ds'] is not None], lambda r: r['ds'] >= 4, allr); q2['sighted_far'] = p2
    # hero first given arrival and adjacency run
    # all-episodes version for the approach table (multi included)
    rows = []
    for g in APPR_ORDER[:3]:
        sub = [r for r in E if r['apg'] == g]
        p = ctx.pair(sub, hero, allr); q2.setdefault('hf_by_approach_all', {})[g] = p; rows.append((g, p))
    md_q2_all = md_pair_table('all episodes (single and multi), hero strikes first', rows)
    # share of first contacts after wait vs step to adjacent among seen arrivals: strong/ord ratios
    R['q2'] = q2

    # ---------------------------------------------------------------- Q3
    q3 = {}
    cnt = collections.Counter(e['sp'] for e in single)
    top = {sp for sp, n in cnt.items() if n >= 400}
    def sp_stratum(r):
        if r['sp'] in top: return r['sp']
        l = r['mlvl']
        return 'lvl:' + ('?' if l is None else '0-1' if l <= 1 else '2-3' if l <= 3 else '4-6' if l <= 6 else '7+')
    def strat3(r):
        if r['stg'] is None or r['hpb'] is None: return None
        return (sp_stratum(r), r['stg'], r['hpb'])
    def vals3(r):
        if r.get('lost5') is None or r.get('lostt') is None: return None
        mh = r['mhp'] or 1
        return [r['lost5'], 1.0 if r['k5'] else 0.0, r['lostt'], 100.0 * r['lost5'] / mh]
    MET = ['HP lost in first 5 turns', 'monster dead within 5 turns', 'total HP lost in the episode', 'first-5-turn HP lost, % of max HP']
    def run_strat(recs, arm, nmin=5, bsmap=None, groupfn=None):
        bsmap = bsmap or {0: ctx.bs_all}
        s = Strat(ctx, recs, bsmap, groupfn or (lambda r: 0), arm, strat3, vals3, nmin=nmin, M=4)
        adj = s.adjusted(); raw = s.raw()
        return s, adj, raw
    def pool_key(r): return (r['st'], r['ac'])
    # patch account key for pooled BS
    for e in single: e['ack'] = (e['st'], e['ac'])
    def run_pool(recs, arm, nmin=5):
        # pooled accounts: BS over (strong, account)
        recs2 = [dict(r, ac=r['ack']) for r in recs]
        return run_strat(recs2, arm, nmin)
    def run_cohort(recs, arm, st, nmin=5):
        sub = [r for r in recs if r['st'] == st]
        return run_strat(sub, arm, nmin, bsmap={0: ctx.bs[st]})
    arms = {
        'hero first vs monster first (all single-species episodes)': (single, lambda r: 1 if r['hf'] else 0),
        'hero first vs monster first, melee contact only': ([r for r in single if r['who'] in ('h_melee', 'm_melee')], lambda r: 1 if r['hf'] else 0),
        'hero first vs monster first, monster seen before arriving': ([r for r in single if r['ap'] in SEEN], lambda r: 1 if r['hf'] else 0),
        'wait vs step to adjacent (seen arrivals)': ([r for r in single if r['ap'] in ('wait', 'step_to_adjacent')], lambda r: 1 if r['ap'] == 'wait' else 0),
    }
    q3['arms'] = {}
    q3_md = []
    for nm, (recs, arm) in arms.items():
        res = {}
        for lab, runner in [('pooled', lambda: run_pool(recs, arm)), ('strong', lambda: run_cohort(recs, arm, True)), ('ordinary', lambda: run_cohort(recs, arm, False))]:
            s, adj, raw = runner()
            res[lab] = {'adj': adj, 'raw': raw}
        q3['arms'][nm] = res
        # arm1 = hero first (or wait), arm0 = monster first (or step)
        for lab in ('pooled', 'strong', 'ordinary'):
            a, r_ = res[lab]['adj'], res[lab]['raw']
            q3_md.append((nm, lab, '%s / %s' % (format(a['n1'], ','), format(a['n0'], ',')), pct(a['cover']),
                          *[x for m in range(4) for x in ('%+.2f [%+.2f, %+.2f]' % (r_['diff'][m], r_['lo'][m], r_['hi'][m]),
                                                          '%+.2f [%+.2f, %+.2f]' % (a['diff'][m], a['lo'][m], a['hi'][m]))]))
    q3['metrics'] = MET
    # crowds cost by who
    def strat_cr(r):
        if r['stg'] is None or r.get('hpb') is None: return None
        return (r['stg'], r['hpb'], r['group'])
    def vals_cr(r):
        if r.get('lost5') is None: return None
        mh = r['mhp'] or 1
        return [r['lost5'], 100.0 * r['lost5'] / mh, 1.0 if r['died50'] else 0.0, r['hpmin']]
    crc = [dict(c, ack=(c['st'], c['ac'])) for c in cfr]
    for c in crc: c['ac'] = c['ack']
    sC = Strat(ctx, crc, {0: ctx.bs_all}, lambda r: 0, lambda r: 1 if r['hf'] else 0, strat_cr, vals_cr, nmin=3, M=4)
    q3['crowds'] = {'adj': sC.adjusted(), 'raw': sC.raw()}
    # ---------------------------------------------------------------- Q4
    q4 = {}
    def vals4(c): return [c['hpmin'], 1.0 if c['died50'] else 0.0]
    ccr = [c for c in ctx.crowds if c.get('hp0') is not None]
    ccf = [c for c in ccr if c.get('who') and c['fresh']]
    def ap4(r):
        a = r.get('ap')
        return 'wait' if a == 'wait' else 'step to adjacent' if a == 'step_to_adjacent' else 'appeared' if a == 'appeared' else 'other'
    bsmap = {True: ctx.bs[True], False: ctx.bs[False]}

    def keep_valid(recs, strat, nmin=3):
        cnt = collections.Counter((strat(r), r['st']) for r in recs if strat(r) is not None)
        return [r for r in recs if strat(r) is not None and cnt[(strat(r), True)] >= nmin and cnt[(strat(r), False)] >= nmin]

    def ladder(recs, base, name, vals, M=2, nmin=3, hf=lambda r: r['hf']):
        finest = lambda r: None if base(r) is None else (base(r), hf(r), ap4(r))
        sub = keep_valid(recs, finest, nmin)
        conds = [('no control', lambda r: 0), ('first strike only', hf), ('approach only', ap4), ('first strike and approach only', lambda r: (hf(r), ap4(r))), ('base', base), ('base + first strike', lambda r: None if base(r) is None else (base(r), hf(r))),
                 ('base + approach', lambda r: None if base(r) is None else (base(r), ap4(r))), ('base + first strike + approach', finest)]
        out = {'n_all': len(recs), 'n_kept': len(sub), 'kept_share': len(sub) / max(1, len(recs)),
               'n_strong': sum(1 for r in sub if r['st']), 'n_ord': sum(1 for r in sub if not r['st'])}
        reps = {}; ests = {}
        for nm, f in conds:
            st = Strat(ctx, sub, bsmap, lambda r: r['st'], lambda r: 1 if r['st'] else 0, f, vals, nmin=1, M=M)
            ests[nm] = st.adjusted(); reps[nm] = st.rep_adj
        out['est'] = ests
        out['removed'] = {}
        for nm in ('first strike only', 'approach only', 'first strike and approach only', 'base', 'base + first strike', 'base + approach', 'base + first strike + approach'):
            out['removed'][nm] = {}
            for m in range(M):
                v = 1.0 - reps[nm][:, m] / reps['no control'][:, m]
                out['removed'][nm][m] = (float(1.0 - ests[nm]['diff'][m] / ests['no control']['diff'][m]), float(np.percentile(v, 5)), float(np.percentile(v, 95)))
        out['removed_beyond_base'] = {}
        for nm in ('base + first strike', 'base + approach', 'base + first strike + approach'):
            out['removed_beyond_base'][nm] = {}
            for m in range(M):
                v = 1.0 - reps[nm][:, m] / reps['base'][:, m]
                out['removed_beyond_base'][nm][m] = (float(1.0 - ests[nm]['diff'][m] / ests['base']['diff'][m]), float(np.percentile(v, 5)), float(np.percentile(v, 95)))
        return out
    q4['headline_all_crowds'] = {('strong' if st else 'ordinary'): {'n': sum(1 for c in ccr if c['st'] == st), 'hpmin': sum(c['hpmin'] for c in ccr if c['st'] == st) / max(1, sum(1 for c in ccr if c['st'] == st)),
                                      'died50': sum(1 for c in ccr if c['st'] == st and c['died50']) / max(1, sum(1 for c in ccr if c['st'] == st))} for st in (True, False)}
    q4['crowds_stage_hp'] = ladder(ccf, lambda c: None if c['stg'] is None or c.get('hpb') is None else (c['stg'], c['hpb']), 'stage, HP band', vals4)
    q4['crowds_stage_hp_group'] = ladder(ccf, lambda c: None if c['stg'] is None or c.get('hpb') is None else (c['stg'], c['hpb'], c['group']), 'stage, HP band, group', vals4)
    q4['shares'] = {}
    for lab, f in [('hero strikes first', lambda c: c['hf']), ('first contact after a wait', lambda c: c.get('ap') == 'wait'), ('first contact after a step to adjacent', lambda c: c.get('ap') == 'step_to_adjacent'),
                   ('first contact: monster appeared', lambda c: c.get('ap') == 'appeared')]:
        q4['shares'][lab] = ctx.pair(ccf, f, allr)
    mean_rows = []
    for lab, f in [('hero struck first', lambda c: c['hf']), ('monster struck first', lambda c: not c['hf']),
                   ('after a wait', lambda c: c.get('ap') == 'wait'), ('after a step to adjacent', lambda c: c.get('ap') == 'step_to_adjacent'),
                   ('monster appeared', lambda c: c.get('ap') == 'appeared')]:
        for st in (True, False):
            sub = [c for c in ccf if f(c) and c['st'] == st]
            if not sub: continue
            mean_rows.append((lab, 'strong' if st else 'ordinary', len(sub), '%.2f' % (sum(c['hpmin'] for c in sub) / len(sub)), pct(sum(1 for c in sub if c['died50']) / len(sub), 1)))
    q4['mean_rows'] = mean_rows
    # single-species episodes: the same ladder on the episode's lowest HP (fraction of max) and death in the episode
    def vals4e(e):
        if e.get('hpmin') is None or not e['mhp']: return None
        return [e['hpmin'] / e['mhp'], 1.0 if e['died'] else 0.0]
    single_hp = [e for e in single if vals4e(e) is not None]
    q4['episodes'] = ladder(single_hp, lambda e: None if e['stg'] is None or e['hpb'] is None else (sp_stratum(e), e['stg'], e['hpb']), 'species, stage, HP band', vals4e, nmin=3)
    R['q3'] = q3; R['q4'] = q4

    # ---------------------------------------------------------------- Q5
    q5 = {}
    st3 = lambda r: r['stat3']
    rows = []
    for nm, recs in [('single-species', single), ('all episodes', E)]:
        p = ctx.pair(recs, st3, allr); q5.setdefault('stationary_share', {})[nm] = p; rows.append((nm + ': monster stationary before first contact', p))
    for nm, recs in [('single-species', single)]:
        for lab, f in [('hero melee', lambda r: r['who'] == 'h_melee'), ('hero missile or spell', lambda r: r['who'] == 'h_ranged'), ('monster melee', lambda r: r['who'] == 'm_melee')]:
            sub = [r for r in recs if f(r)]
            p = ctx.pair(sub, st3, allr); q5.setdefault('stationary_by_first', {})[lab] = p; rows.append(('first strike is %s: stationary before it' % lab, p))
    # among stationary monsters, who strikes first and how
    stat_single = [r for r in single if r['stat3']]
    for lab, f in [('hero melee', lambda r: r['who'] == 'h_melee'), ('hero missile or spell', lambda r: r['who'] == 'h_ranged'), ('monster first', lambda r: not r['hf'])]:
        p = ctx.pair(stat_single, f, allr); q5.setdefault('among_stationary', {})[lab] = p; rows.append(('among stationary monsters: first strike is ' + lab, p))
    # stationary and seen at distance 2+, hero ranged
    md_q5 = md_pair_table('stationary monsters (same square in 3+ samples spanning 2+ turns before contact)', rows)
    # candidates the hero came adjacent to
    cands = ctx.cands
    rows = []
    p = ctx.pair(cands, lambda c: c['engaged'], allr); q5['walk_past'] = p
    rows.append(('stationary letters the hero came next to: an episode with that letter began (hero attacked, or it woke and attacked)', p))
    p = ctx.pair(cands, lambda c: not c['engaged'], allr); rows.append(('same: no episode began (walked past or left alone)', p)); q5['walk_past_not'] = p
    md_q5b = md_pair_table('stationary letters the hero came next to (any letter except F)', rows)
    # approach for hero-first stationary: from distance? ds
    R['q5'] = q5

    # ---------------------------------------------------------------- Q6 / validation
    val = None
    if ybcp and os.path.exists(ybcp):
        Y = json.load(open(ybcp))
        ye = Y['eps']
        val = {}
        c = collections.Counter(((e['who'][0]), e.get('truth_who')) for e in ye)
        n = sum(v for k, v in c.items() if k[1])
        val['who_confusion'] = {'%s/%s' % k: v for k, v in c.items()}
        val['who_agree'] = sum(v for k, v in c.items() if (k[0] == 'h' and k[1] == 'hero') or (k[0] == 'm' and k[1] == 'mon')) / max(1, n)
        val['hero_first_inferred'] = sum(1 for e in ye if e['who'][0] == 'h') / len(ye)
        val['hero_first_truth'] = sum(1 for e in ye if e.get('truth_who') == 'hero') / max(1, sum(1 for e in ye if e.get('truth_who')))
        conf = collections.defaultdict(collections.Counter)
        for e in ye:
            if e['ap'] in SEEN and e.get('truth_cmd'): conf[e['ap']][e['truth_cmd']] += 1
        val['approach_confusion'] = {k: dict(v) for k, v in conf.items()}
        tw = sum(v for k in conf for kk, v in conf[k].items() if kk == 'wait')
        iw = sum(conf['wait'].values())
        val['wait_precision'] = conf['wait'].get('wait', 0) / max(1, iw)
        val['wait_recall'] = conf['wait'].get('wait', 0) / max(1, tw)
        steps = ('step_to_adjacent', 'step_toward', 'sidestep', 'step_away')
        val['step_precision'] = sum(conf[k].get('move_or_fight', 0) for k in steps) / max(1, sum(sum(conf[k].values()) for k in steps))
        tm = sum(conf[k].get('move_or_fight', 0) for k in conf)
        val['step_recall'] = sum(conf[k].get('move_or_fight', 0) for k in steps) / max(1, tm)
        # truth: after a typed wait, who strikes first
        byt = collections.defaultdict(lambda: [0, 0])
        for e in ye:
            if e['ap'] in SEEN and e.get('truth_cmd') and e.get('truth_who'):
                byt[e['truth_cmd']][1] += 1; byt[e['truth_cmd']][0] += (e['truth_who'] == 'hero')
        val['truth_hero_first_by_key'] = {k: [v[0], v[1]] for k, v in byt.items()}
        # inferred class shares in ybc
        val['ap_shares'] = {k: v / len(ye) for k, v in collections.Counter(e['apg'] if 'apg' in e else APPR_GROUP[e['ap']] for e in ye).items()}
        # hero-first by inferred approach in ybc
        h2 = collections.defaultdict(lambda: [0, 0])
        for e in ye:
            h2[APPR_GROUP[e['ap']]][1] += 1; h2[APPR_GROUP[e['ap']]][0] += e['who'][0] == 'h'
        val['hf_by_approach_ybc'] = {k: [v[0], v[1]] for k, v in h2.items()}
        # stationary check: truth hero-first stationary fraction (not validated: engine has no asleep flag in the hindsight log)
        R['validation'] = val
    json.dump(R, open(outj, 'w'), indent=1, default=lambda o: o.tolist() if hasattr(o, 'tolist') else str(o))
    ny = len(Y['eps']) if val else 0
    audit = ('Inference. Episodes come from `tools/combat_lib.py` (one hostile species engaging the hero); the first strike is the first hero melee, hero missile or monster attack message of the species at the episode\'s start turn, in the order the top line printed them, and a miss counts. '
             'The hero\'s action in the interval before arrival is read from the screens on either side (position unchanged and time passed = wait; moved and ended next to where the letter stood = step into contact; and so on); screens are recorded only when a monster letter is within 7 squares or was in the previous recorded screen, so a monster that comes from farther or out of the dark has no earlier screen and is classed "appeared". '
             'Hero speed: 12, 15 for Archeologists, Monks and Samurai and after "You speed up", 20 between "You feel yourself speed up" and "slow down" (speed boots, potion); speed tables use hero speed 12 only. Monster speeds and attack types are from `include/monsters.h` (`data/firststrike-monsters.json`, %d species). '
             'Episodes at Dlvl 1-4 with XL 14 or more and elemental plane monsters are dropped as in the crowds analysis (%s episodes, %s crowds). Single-species = no other episode within 8 turns before to 2 after (%s episodes); the rest are in the "other fights nearby" row. Crowds are the crowds of `tools/crowds_scan.py` (3 or more hostile letters within 2 squares), first contact = the earliest episode inside; "fresh" = no episode of those species already running 8 turns before. '
             'Statistics: shares are ratios of pooled counts with 2,000 account resamples (fixed seed); stratified differences average the arm difference over strata weighted by stratum size and drop strata with fewer than 5 episodes (3 crowds) in an arm; share-removed intervals come from the same resamples as the gaps. ' % (len(mon), format(ctx.n_dropped[0], ','), format(ctx.n_dropped[1], ','), format(len(single), ',')))
    if val:
        audit += ('Validation on the ybc Valkyrie panel (32 games, %s episodes, exact engine messages and typed keys): the inferred first striker agrees with the engine\'s message order in %s of episodes with a truth label (hero first %s inferred, %s truth); at the arrival decision, a labelled wait was a typed `s` or `.` (counts and farlook skipped) %s of the time (precision) and %s of typed waits were labelled waits (recall); a labelled step into contact or toward the monster was a typed move or fight key %s (precision, %s recall). '
                  'On the typed keys, after a wait the hero struck first in %s of arrivals and after a move or fight key in %s, against %s and %s on the inferred labels. Not validated: stationary (the hindsight log has no sleep flag), walked past, and hero speed (the panel is Valkyries at 12 mostly). The ybc panel is one role with intrinsic Stealth and a bot\'s play, so it validates the extractor, not the behaviour. ' % (
            format(ny, ','), pct(val['who_agree'], 1), pct(val['hero_first_inferred'], 1), pct(val['hero_first_truth'], 1), pct(val['wait_precision']), pct(val['wait_recall']), pct(val['step_precision']), pct(val['step_recall']),
            pct(val['truth_hero_first_by_key']['wait'][0] / val['truth_hero_first_by_key']['wait'][1]), pct(val['truth_hero_first_by_key']['move_or_fight'][0] / val['truth_hero_first_by_key']['move_or_fight'][1]),
            pct(val['hf_by_approach_ybc']['wait'][0] / val['hf_by_approach_ybc']['wait'][1]), pct(val['hf_by_approach_ybc']['step to adjacent'][0] / val['hf_by_approach_ybc']['step to adjacent'][1])))
    audit += ('Caveats. Recordings are partial and ascender pieces are weighted to later play, so stage and level splits carry different players in the two cohorts (ordinary has %s episodes at Dlvl 10+ and %s at XL 14+). Several episodes can share one account, and accounts are the resampling unit. Attack messages the extractor does not match (thrown objects, traps, "It hits!" with several unseen attackers) can make a monster-first episode look hero-first; pets that strike first are not counted. '
              'Strong players\' speed boots worn before a piece starts are unseen, which can move strong episodes into the hero-speed-12 tables and may explain why strong players do better than ordinary after stepping into contact with a speed-12 monster. The wait label has 80%% precision on ybc: the 20%% that are not waits are mostly fights and moves in place.' % (
        format(sum(1 for e in single if e['stg'] == 'Dlvl 10+' and not e['st']), ','), format(sum(1 for e in single if e['xlb'] == 'XL 14+' and not e['st']), ',')))
    locals_ = dict(locals()); locals_['audit'] = audit
    write_md(outm, R, ctx, locals_, val)


def C(c, nd=0): return fmt_cell(c, nd)


def P(c, nd=0): return pct(c['p'], nd)


def write_md(path, R, ctx, L, val):
    q1, q2, q3, q4, q5 = R['q1'], R['q2'], R['q3'], R['q4'], R['q5']
    M = R['meta']
    ov = q1['overall']['single-species episodes']
    sh = q2['share_all_first_contacts']
    seen = q2['share_seen']
    hfa = q2['hero_first_by_approach']
    hfs = q2['hf_approach_speed']
    dec = q2['decisions']
    sp = q1['speed_class']
    cr = q1['crowds']['crowds starting fresh (no earlier fight with these species)']
    arm1 = q3['arms']['hero first vs monster first (all single-species episodes)']['pooled']['adj']
    arm1r = q3['arms']['hero first vs monster first (all single-species episodes)']['pooled']['raw']
    armw = q3['arms']['wait vs step to adjacent (seen arrivals)']
    lad = q4['crowds_stage_hp']; lad2 = q4['crowds_stage_hp_group']
    rem = lambda L_, nm, m=0: L_['removed'][nm][m]
    stn = q5['stationary_share']['single-species']
    amg = q5['among_stationary']
    wp = q5['walk_past']
    hdr = q4['headline_all_crowds']
    def rng_(x): return '%s [%s to %s]' % (pct(x[0]), pct(x[1]), pct(x[2]))
    o = []
    o.append('# First strike: does waiting give strong players the first blow?\n')
    o.append('Made by `tools/firststrike_scan.py` (quadro scan of `~/nao/events/combat/scan3`, then `analyze`); validation on the 32-game ybc panel (exact keys and engine messages). Cohorts as in `data/combat-summary.md`: strong = ascended and near-ascended pieces (%d pieces, %d accounts), ordinary = the ordinary cohort (%d pieces, %d accounts); 1,000+ turn games, capped accounts excluded; intervals are 5th to 95th percentile over account resamples (2,000, fixed seed); "NOT DIFFERENT" means the strong and ordinary intervals overlap. Counts: %s single-species episodes (%s strong, %s ordinary), %s episodes with other fights nearby, %d crowds (%d fresh with a seen first contact).\n' % (
        M['pieces_strong'], M['accounts_strong'], M['pieces_ord'], M['accounts_ord'], format(M['single_strong'] + M['single_ord'], ','), format(M['single_strong'], ','), format(M['single_ord'], ','),
        format(M['multi_strong'] + M['multi_ord'], ','), M['crowds_strong'] + M['crowds_ord'], M['crowds_fresh_strong'] + M['crowds_fresh_ord']))
    o.append('## Findings\n')
    f = []
    cg = q1['crowd_gap']
    f.append('**The hypothesis is not supported as stated.** Strong players do not wait more and do not strike first more often against single monsters: the hero strikes first in %s of single-species episodes for strong players against %s for ordinary (%s), and the splits by monster speed, stage and experience level are NOT DIFFERENT. Only crowds show a difference: %s against %s (%s), a gap of %+.1f points [%+.1f, %+.1f] with stage, monster group and hero speed held fixed (raw %+.1f); that gap does not come from waiting (finding 2).' % (
        C(ov['strong']), C(ov['ordinary']), ov['verdict'], C(cr['strong']), C(cr['ordinary']), cr['verdict'],
        100 * cg['held_fixed']['diff'][0], 100 * cg['held_fixed']['lo'][0], 100 * cg['held_fixed']['hi'][0], 100 * cg['raw']['diff'][0]))
    f.append('**Waiting before the first contact is rare for both groups and no more common among strong players.** The last thing the hero did before the monster arrived next to it was a wait in %s of strong first contacts and %s of ordinary (%s); a step into the square next to the monster in %s and %s (%s); in %s and %s the monster appeared with no earlier sighting (%s). Across all decisions between first sighting and arrival, waits are %s against %s (%s) and steps toward the monster %s against %s (%s). In crowds the first contact follows a wait in %s of strong crowds against %s of ordinary (%s).' % (
        C(sh['wait']['strong']), C(sh['wait']['ordinary']), sh['wait']['verdict'], C(sh['step to adjacent']['strong']), C(sh['step to adjacent']['ordinary']), sh['step to adjacent']['verdict'],
        P(sh['appeared (not seen before)']['strong']), P(sh['appeared (not seen before)']['ordinary']), sh['appeared (not seen before)']['verdict'],
        C(dec['wait']['strong']), C(dec['wait']['ordinary']), dec['wait']['verdict'], C(dec['step_toward']['strong']), C(dec['step_toward']['ordinary']), dec['step_toward']['verdict'],
        C(q4['shares']['first contact after a wait']['strong']), C(q4['shares']['first contact after a wait']['ordinary']), q4['shares']['first contact after a wait']['verdict']))
    f.append('**The mechanism is real: a wait gives the hero the first blow far more often than a step into contact, for both groups.** After a wait the hero strikes first in %s (strong) and %s (ordinary); after a step into the adjacent square, %s and %s. Against monsters of speed 12 (hero at 12): after a wait %s and %s, after a step into contact %s and %s; against slower monsters %s and %s after a wait. On the ybc panel, where the typed key is known, the hero strikes first after a typed wait %s and after a move or fight key %s.' % (
        P(hfa['wait']['strong']), P(hfa['wait']['ordinary']), P(hfa['step to adjacent']['strong']), P(hfa['step to adjacent']['ordinary']),
        P(hfs['wait / equal']['strong']), P(hfs['wait / equal']['ordinary']), P(hfs['step to adjacent / equal']['strong']), P(hfs['step to adjacent / equal']['ordinary']),
        P(hfs['wait / slower']['strong']), P(hfs['wait / slower']['ordinary']),
        pct(val['truth_hero_first_by_key']['wait'][0] / val['truth_hero_first_by_key']['wait'][1]) if val else 'n/a', pct(val['truth_hero_first_by_key']['move_or_fight'][0] / val['truth_hero_first_by_key']['move_or_fight'][1]) if val else 'n/a'))
    wb = q2['wait_speed_bucket']
    f.append('**Waiting does not guarantee the first blow.** Against monsters faster than the hero a wait gives the first blow in %s (strong) and %s (ordinary); by monster speed: 13 to 16 %s and %s, 18 %s and %s, 20 and above %s and %s (a monster with 12 movement left after closing attacks in the same turn; see the mechanics section). Against slow monsters a wait gives %s and %s (speed 6 to 9) and %s and %s (speed 1 to 5), not 100%%: the hero must also attack on the next command, and monsters with weapons, breath, spit, gaze or spells strike from range. The labelled waits are also only 80%% precise.' % (
        P(hfs['wait / faster']['strong']), P(hfs['wait / faster']['ordinary']), P(wb['speed 13-16']['strong']), P(wb['speed 13-16']['ordinary']), P(wb['speed 18']['strong']), P(wb['speed 18']['ordinary']),
        P(wb['speed 20+']['strong']), P(wb['speed 20+']['ordinary']), P(wb['speed 6-9']['strong']), P(wb['speed 6-9']['ordinary']), P(wb['speed 1-5']['strong']), P(wb['speed 1-5']['ordinary'])))
    f.append('**Striking first lowers the cost, mostly by arithmetic.** Over the first 5 turns the hero loses %.1f HP when it strikes first and %.1f when the monster does (raw difference %+.2f HP [%+.2f, %+.2f]; held to monster species, stage and starting HP band %+.2f [%+.2f, %+.2f]); the monster is dead within 5 turns in %s against %s. The effect has the same size for strong and ordinary players. A hero that strikes first and kills in one blow takes no monster attack at all; a monster-first episode contains at least one monster attack by definition. This is selection plus mechanics, not a measure of what an extra blow is worth.' % (
        arm1['arm1'][0], arm1['arm0'][0], arm1r['diff'][0], arm1r['lo'][0], arm1r['hi'][0], arm1['diff'][0], arm1['lo'][0], arm1['hi'][0], pct(arm1['arm1'][1]), pct(arm1['arm0'][1])))
    wa = armw['pooled']['adj']
    f.append('**Waiting costs no less HP than stepping up; the data show the opposite, and that is selection.** Among seen arrivals, with species, stage and starting HP band held fixed, the first 5 turns after a wait cost %+.2f HP [%+.2f, %+.2f] more than after a step into contact (strong %+.2f [%+.2f, %+.2f], ordinary %+.2f [%+.2f, %+.2f]). Players wait for fast and dangerous monsters and when something else is going on; the labels are also 80%% precise (validation). The data cannot say what waiting would cost the same fight if the hero had stepped up.' % (
        wa['diff'][0], wa['lo'][0], wa['hi'][0], armw['strong']['adj']['diff'][0], armw['strong']['adj']['lo'][0], armw['strong']['adj']['hi'][0], armw['ordinary']['adj']['diff'][0], armw['ordinary']['adj']['lo'][0], armw['ordinary']['adj']['hi'][0]))
    rm_fs = rem(lad, 'first strike only'); rm_ap = rem(lad, 'approach only'); rm_both = rem(lad, 'first strike and approach only')
    rm_fs_d = rem(lad, 'first strike only', 1)
    E_ = lad['est']
    def g(nm, m=0): return '%+.3f [%+.3f, %+.3f]' % (E_[nm]['diff'][m], E_[nm]['lo'][m], E_[nm]['hi'][m])
    rb_both = lad['removed_beyond_base']['base + first strike + approach'][0]
    f.append('**First strike and approach explain almost none of the strong-versus-ordinary gap in crowds.** On all crowds strong players have a minimum HP fraction of %.2f against %.2f and death within 50 turns of %s against %s. On fresh crowds with a seen first contact the min-HP gap is %s; conditioning on who struck first leaves %s (%s of the gap goes away [%s to %s]), on the approach type %s (%s), on both %s (%s). For deaths within 50 turns (gap %s) first strike alone removes %s [%s to %s]. Holding stage and starting HP band fixed first makes the gap larger (%s: the strong meet harder crowds); adding first strike and approach then brings it to %s, which removes %s [%s to %s] of the controlled gap and %s of the raw gap.' % (
        hdr['strong']['hpmin'], hdr['ordinary']['hpmin'], pct(hdr['strong']['died50'], 1), pct(hdr['ordinary']['died50'], 1),
        g('no control'), g('first strike only'), pct(rm_fs[0]), pct(rm_fs[1]), pct(rm_fs[2]), g('approach only'), pct(rm_ap[0]), g('first strike and approach only'), pct(rm_both[0]),
        g('no control', 1), pct(rm_fs_d[0]), pct(rm_fs_d[1]), pct(rm_fs_d[2]), g('base'), g('base + first strike + approach'), pct(rb_both[0]), pct(rb_both[1]), pct(rb_both[2]), pct(lad['removed']['base + first strike + approach'][0][0])))
    f.append('**Strong players attack stationary (asleep, unaware, waiting or statue) monsters at the same rate and throw or zap at them less.** A monster stood still for 2 or more turns before first contact in %s of strong single-species episodes and %s of ordinary (%s). When it did, the hero struck first in melee %s against %s (%s), with a missile, wand or spell %s against %s (%s), and the monster struck first %s against %s (%s). How often a hero walks past a stationary monster without any fight cannot be read from the screens: pets drawn without highlight, statues drawn as monster letters and peacefuls dominate the stationary letters the hero comes next to (table Q5).' % (
        C(stn['strong']), C(stn['ordinary']), stn['verdict'], C(amg['hero melee']['strong']), C(amg['hero melee']['ordinary']), amg['hero melee']['verdict'],
        C(amg['hero missile or spell']['strong']), C(amg['hero missile or spell']['ordinary']), amg['hero missile or spell']['verdict'], C(amg['monster first']['strong']), C(amg['monster first']['ordinary']), amg['monster first']['verdict']))
    f.append('**Speed matters more than skill.** The hero strikes first in %s of episodes against slower monsters, %s against equal and %s against faster ones (strong, hero at 12; ordinary %s, %s, %s; every pair NOT DIFFERENT). Strong players are more often fast themselves (%s of their episodes at hero speed above 12 against %s), which the table by monster speed holds constant.' % (
        P(sp['slower']['strong']), P(sp['equal']['strong']), P(sp['faster']['strong']), P(sp['slower']['ordinary']), P(sp['equal']['ordinary']), P(sp['faster']['ordinary']), P(q1['hero_fast_share']['strong']), P(q1['hero_fast_share']['ordinary'])))
    f.append('**What the data cannot show:** keys, intent, and what a wait would have cost the same fight (section Q6 below). The expert habit the hypothesis describes may exist in a way the screens cannot see (waiting at a doorway, fighting from a corridor, letting the pet engage first); crowds already show that strong players choose their stand square differently (`data/crowds-summary.md`), and this analysis finds that choice is not the same thing as the first blow.')
    for i, t in enumerate(f, 1): o.append('%d. %s\n' % (i, t))
    o.append('Verdict: not supported. The first-blow mechanism works as the C source says (a wait gives the first blow where a step into contact gives it away), but strong and ordinary players wait equally rarely and strike first equally often against single monsters; their crowd advantage in first strikes is real but does not come from waiting, and it explains almost none of their lower crowd risk.\n')

    o.append('## Mechanics in the C source (nethack-c/upstream/src)\n')
    o.append('- Turn order (`allmain.c` moveloop_core): the hero acts, `u.umovement -= NORMAL_SPEED`, then `movemon()` runs every monster that has 12 or more movement, repeated while any monster can still move and the hero has less than 12. At each new turn (`mcalcmove` for monsters, `u_calc_moveamt` for the hero) everyone is given movement: the hero 12 (Fast: +12 on 1/3 of turns; Very Fast: +12 on 2/3), monsters their table speed. So within a turn the hero moves first and monsters answer.')
    o.append('- `mcalcmove` (mon.c): monster speed is randomly rounded to a multiple of 12 each turn: speed 6 moves on a random half of turns (12 or 0), speed 18 gets 12 or 24 (24 half the time), speed 24 always two moves; slowed and hasted monsters are scaled first. A hero at speed 12 cannot be outrun by a speed-12 monster and cannot predict a free turn against any monster whose speed is not a multiple of 12.')
    o.append('- `dochug` (monmove.c): a monster that moves (`m_move` returns MMOVE_MOVED) does not melee in that same move: after the move it returns 0 unless it is not next to the hero and has a ranged attack, a weapon attack or an offensive item ("Monsters can move and then shoot on same turn; our hero can\'t"). So a speed-12 monster that closes the distance spends its move arriving and the hero strikes first. A faster monster with a second move left in the same `movemon` pass arrives and attacks before the hero acts: the chance is (speed - 12)/12 per turn for speeds between 12 and 24, and 1 at speed 24.')
    o.append('- A monster that starts its move next to the hero attacks (`mattacku`) unless it is fleeing, confused, stunned, an invisible one that skips 1/3 of its moves, blind (1/4), a wanderer (1/4), a leprechaun without gold to take, peaceful or scared (`onscary`, Elbereth). So the hero who steps into the square next to an awake hostile of speed 12 or more gives it the first attack: it is adjacent at the start of its move.')
    o.append('- Ranged attackers (`ranged_attk_available`, AT_WEAP with a missile, breath, spit, gaze, spells, wands) attack from distance in the same move in which they close. Waiting does not give the first blow against them, and in a straight line they strike first.')
    o.append('- Sleeping monsters (`msleeping`) skip their whole move unless `disturb()` wakes them: hero in line of sight and within 10 squares, no Stealth (Valkyries, Elves in cloaks, and others have it), and the monster is a dog or human letter, or (1 in 7 and not mimicking). Waiting gives nothing against a sleeper; walking up wakes it 1 time in 7 per monster move when the hero is not stealthy, so walking up to and striking a sleeper first is almost always the hero\'s blow. Peacefuls never start an episode.')
    o.append('- Counted waits (`n20s`) are interrupted by `monster_nearby()` when a hostile comes next to the hero and by `dochugw` when one comes into view, so the hero regains the first command on arrival; a hero who waits adjacent to a monster that has not yet attacked loses the advantage on the next turn.')
    o.append('- When waiting guarantees the first blow: awake hostile, no ranged or weapon attack, speed at most the hero\'s (12 for most), closing from 2 or more squares with a clear path. It fails against speed above 12 (partly), against ranged attackers, against monsters that do not approach (fleeing, wandering, waiting for the hero: `STRAT_WAITFORU`), against monsters that cannot see the hero (they approach less) and in the hero\'s Fast turns only in the hero\'s favour.\n')

    o.append('## Tables\n')
    o.append('### Q1. Who strikes first\n')
    for nm in ('md_q1_overall', 'md_q1_sub', 'md_q1_kind', 'md_q1_speed', 'md_q1_bucket', 'md_q1_stage', 'md_q1_xl', 'md_q1_ss', 'md_q1_crowd'):
        o.append(L[nm] + '\n')
    o.append('### Q2. The approach\n')
    for nm in ('md_q2_share', 'md_q2_seen', 'md_q2_hf', 'md_q2_as', 'md_q2_wb', 'md_q2_wr', 'md_q2_dec', 'md_q2_all'):
        o.append(L[nm] + '\n')
    o.append('Share of single-species episodes with at least one wait between first sighting and arrival: strong %s, ordinary %s (%s). Share first sighted at 4 or more squares: strong %s, ordinary %s (%s).\n' % (
        C(q2['any_wait']['strong']), C(q2['any_wait']['ordinary']), q2['any_wait']['verdict'], C(q2['sighted_far']['strong']), C(q2['sighted_far']['ordinary']), q2['sighted_far']['verdict']))
    o.append('### Q3. Cost of the first blow\n')
    o.append('Arm 1 minus arm 0 (hero first minus monster first; for the last arm, wait minus step into contact). "raw" pools the arms; "held fixed" is the mean over strata of species (or monster level band), stage and starting HP band, weighted by stratum size, in strata with 5 or more episodes in each arm; "coverage" is the share of episodes in those strata. Intervals: 5th to 95th percentile over account resamples.\n')
    o.append(md_table(['comparison', 'accounts', 'n arm1 / arm0', 'coverage', 'HP lost 5 turns raw', 'held fixed', 'dead in 5 turns raw', 'held fixed', 'total HP lost raw', 'held fixed', '5-turn loss % max HP raw', 'held fixed'], L['q3_md']) + '\n')
    ca = q3['crowds']
    o.append('Crowds (fresh, first contact seen), hero first minus monster first, strata stage, starting HP band, monster group: first 5 turns HP lost raw %+.2f [%+.2f, %+.2f], held fixed %+.2f [%+.2f, %+.2f]; HP lost as %% of max HP %+.2f [%+.2f, %+.2f] raw, %+.2f [%+.2f, %+.2f] held fixed; death within 50 turns raw %+.3f [%+.3f, %+.3f], held fixed %+.3f [%+.3f, %+.3f]; coverage %s.\n' % (
        ca['raw']['diff'][0], ca['raw']['lo'][0], ca['raw']['hi'][0], ca['adj']['diff'][0], ca['adj']['lo'][0], ca['adj']['hi'][0],
        ca['raw']['diff'][1], ca['raw']['lo'][1], ca['raw']['hi'][1], ca['adj']['diff'][1], ca['adj']['lo'][1], ca['adj']['hi'][1],
        ca['raw']['diff'][2], ca['raw']['lo'][2], ca['raw']['hi'][2], ca['adj']['diff'][2], ca['adj']['lo'][2], ca['adj']['hi'][2], pct(ca['adj']['cover'])))
    o.append('Selection, stated plainly: (1) who strikes first is not assigned: heroes strike first at monsters they can kill quickly and are struck first by fast, ranged and hidden ones, so species, stage and HP band are held fixed but speed, ranged attacks, weapon, armour and the hero\'s intent are not; (2) a monster-first episode has a monster attack in it by definition, while a hero-first episode can end with no attack against the hero; (3) waiting is chosen for particular monsters and moments, so the wait-versus-step contrast carries that choice; (4) HP lost is the lowest HP reading from the first strike to 5 turns later (or to the episode end) and includes damage from other monsters and any healing; (5) episodes where the HP reading is missing are left out.\n')
    o.append('### Q4. Does the strong-versus-ordinary gap shrink?\n')
    o.append('Crowds, fresh with a seen first contact (stage and starting HP band "base"; the second block adds monster group, which leaves fewer comparable crowds). Gap = strong minus ordinary: minimum HP fraction in the first 30 turns (strong higher is better) and death within 50 turns of the crowd start. "Removed" = 1 - gap with the control / gap without any control; "beyond base" = 1 - gap with the extra control / gap with base. Same crowds in every row of one block (kept = crowds in strata with 3 or more of each cohort).\n')
    for key, lab in (('crowds_stage_hp', 'base = stage x starting HP band'), ('crowds_stage_hp_group', 'base = stage x starting HP band x monster group'), ('episodes', 'single-species episodes, base = species x stage x starting HP band; metrics: lowest HP fraction in the episode and death in the episode')):
        Lx = q4[key]
        o.append('%s: %s of %s crowds or episodes kept (%s strong, %s ordinary).\n' % (lab, format(Lx['n_kept'], ','), format(Lx['n_all'], ','), format(Lx['n_strong'], ','), format(Lx['n_ord'], ',')))
        rows = []
        for nm, e in Lx['est'].items():
            r0 = Lx['removed'].get(nm, {}); rb = Lx['removed_beyond_base'].get(nm, {})
            rows.append((nm, '%+.3f [%+.3f, %+.3f]' % (e['diff'][0], e['lo'][0], e['hi'][0]), rng_(r0[0]) if 0 in r0 else '', rng_(rb[0]) if 0 in rb else '',
                         '%+.3f [%+.3f, %+.3f]' % (e['diff'][1], e['lo'][1], e['hi'][1]), rng_(r0[1]) if 1 in r0 else '', rng_(rb[1]) if 1 in rb else ''))
        o.append(md_table(['control', 'min HP gap', 'removed', 'beyond base', 'death gap', 'removed', 'beyond base'], rows) + '\n')
    o.append('Crowds: first-contact shares (fresh):\n')
    rows = [(k, C(v['strong']), C(v['ordinary']), v['verdict']) for k, v in q4['shares'].items()]
    o.append(md_table(['', 'strong', 'ordinary', 'verdict'], rows) + '\n')
    o.append('Crowds: raw mean minimum HP fraction and death within 50 turns by first contact (fresh):\n')
    o.append(md_table(['first contact', 'cohort', 'crowds', 'mean min HP fraction', 'death within 50 turns'], q4['mean_rows']) + '\n')
    o.append('### Q5. Sleeping and unaware monsters\n')
    o.append(L['md_q5'] + '\n')
    o.append(L['md_q5b'] + '\n')
    o.append('## Q6. What the data cannot show\n')
    for t in [
        'Keys. The recordings have only output; every action is inferred. A wait is "same square, time passed, no attack or item prompt": it also covers picking something up, opening a door, a failed move and a farlook. The ybc panel measures this (below).',
        'Whether a monster was awake, asleep, peaceful or a statue. "Stationary" is a screen property: the same square for 2 or more turns. A statue drawn as a monster letter, a peaceful and a sleeper look alike; there is no engine truth for sleep in the ybc logs.',
        'Intent. A wait because the monster is slow, a wait for the pet, a wait at a door and a wait that is really a search look the same. Strong players may wait for reasons the screen does not distinguish.',
        'Counterfactuals. A hero that waited was not shown stepping up to the same monster. Every cost comparison is across different fights.',
        'Monsters never seen striking and never struck: a monster the hero walked past, or one it killed with a ranged attack that printed no message the scan matched, is not an episode. "Walked past" counts are therefore small and mixed with statues and peacefuls.',
        'The first blow before a recording starts (partial recordings are lower bounds) and attacks that print no matching message (arrow traps, "You are hit by a dagger", unseen attackers "It hits!" with several monsters, passive attacks).',
        'Hero speed from boots or potions worn before a piece started, and burden. Hero speed comes from the role (Archeologist, Monk, Samurai: Fast), "You speed up" and boots or potion messages.',
        'Pets and other allies: a pet that engages first (strong crowds have a pet within 2 squares in 8% of crowds against 21%, crowds summary) is not in these counts.',
    ]: o.append('- ' + t)
    o.append('')
    o.append('## Audit\n')
    o.append(L['audit'])
    open(path, 'w').write('\n'.join(o) + '\n')


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'monsters':
        t = parse_monsters(sys.argv[2])
        json.dump(t, open(sys.argv[3], 'w'), indent=0, sort_keys=True)
        print(len(t), 'species')
    elif cmd == 'scan': scan(sys.argv[2], sys.argv[3])
    elif cmd == 'ybc': ybc(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == 'analyze':
        analyze(sys.argv[2:])
