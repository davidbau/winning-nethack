#!/usr/bin/env python3
"""Late-game catalog detectors: Quest, Medusa, Castle (stage behaviours of ascenders and near-ascenders).

usage: late1_detect.py RAWDIR XLOG DUMPDIR QUEST_SIG.json OUTDIR

Reads the per-piece message tables written by events_extract.py (RAWDIR/*.jsonl: one record per message "m",
one per level change "L"), the NAO xlogfile, the dumplogs (livelog 'Major events' and the dungeon overview)
and a Quest text signature file made by late1_quest_sig.py.  For each ascender / near-ascender game it writes

  OUTDIR/events/<name>-<start>.jsonl   one JSON line per detection
  OUTDIR/games.json                    per game: xlog fields, resolved level roles, stage arrivals, coverage

Event fields: game, kind (ascended|near), name, t, d (Dlvl from the status line, None on Quest levels),
loc (status-line location string), level_name, xl, hp, mhp, ac, role, race, align, trick, x (evidence), n.

Level roles (Medusa, Castle, Valley) are resolved per game from the dumplog (dungeon overview 'The castle',
'Valley of the Dead', livelog 'killed Medusa' turn) and from messages; unresolved roles stay None.
Arrivals use the 'L' level-change records, which are real arrivals (not just 'first seen in a partial piece').
Coverage counts observed turns per location key (sum of turn gaps between consecutive messages in a piece).
"""
import collections, glob, json, os, re, sys

RAW, XLOG, DUMP, QSIG, OUT = sys.argv[1:6]
os.makedirs(os.path.join(OUT, 'events'), exist_ok=True)
SIG = json.load(open(QSIG))
GLOBAL_KEYS = {'quest_portal', 'quest_portal_again', 'quest_portal_demand'}
GLOBAL_RUNS = [(r, k) for k, v in SIG.items() if k in GLOBAL_KEYS for r in v]
HOME_RUNS = sorted([(r, k) for k, v in SIG.items() if k not in GLOBAL_KEYS for r in v], key=lambda z: -len(z[0]))

ARTIFACT = {'Arc': 'Orb of Detection', 'Bar': 'Heart of Ahriman', 'Cav': 'Sceptre of Might', 'Hea': 'Staff of Aesculapius',
            'Kni': 'Magic Mirror of Merlin', 'Mon': 'Eyes of the Overworld', 'Pri': 'Mitre of Holiness',
            'Ran': 'Longbow of Diana', 'Rog': 'Master Key of Thievery', 'Sam': 'Tsurugi of Muramasa',
            'Tou': 'Platinum Yendorian Express Card', 'Val': 'Orb of Fate', 'Wiz': 'Eye of the Aethiopica'}

# ---- message detectors (regex on normalised text).  id -> (regex, scope)
# scope: any | medusa | castle | quest
DET = [
    # Medusa (mhitu.c 1726, 1739, 1748-1753; apply.c 1133-1136; trap.c 3850, 3943, 3988, 5159-5171; mhitu/uhitm 3386, 3396)
    ('med_gaze_reflected', r"[Mm]edusa's gaze is reflected by your", 'any'),
    ('med_gaze_reflected_away', r"gaze is reflected away by", 'any'),
    ('med_stoned_by_gaze', r"Medusa is turned to stone", 'any'),
    ('med_hero_meets_gaze', r"You meet Medusa's gaze", 'any'),
    ('med_kill_msg', r"You (?:kill|destroy) Medusa", 'any'),
    ('med_float_up', r"You float up|You start to float in the air", 'any'),
    ('med_water_fall', r"You (?:fall|plunge) into the water|You try to crawl out of the water|You sink like|You drown", 'any'),
    ('med_eel_grab', r"(?:giant eel|electric eel|kraken) (?:swings|coils) itself around you", 'any'),
    ('med_eel_drown', r"drowns you", 'any'),
    ('med_dig_pit_hole', r"You dig a (?:pit|hole) (?:in|through) the", 'any'),
    ('med_fall_through', r"You fall through\.\.\.", 'any'),
    ('med_perseus', r"Perseus", 'any'),
    ('med_wear_levboots', r"You are now wearing .*levitation boots", 'any'),
    ('med_wear_waterwalk', r"You are now wearing .*water walking boots", 'any'),
    ('med_wear_blindfold', r"You are now wearing an? (?:\w+ )*(?:blindfold|towel)", 'medusa'),
    ('med_wear_reflection', r"You are now wearing .*(?:shield of reflection|silver dragon scale)|amulet of reflection \(being worn\)", 'medusa'),
    ('inv_levboots', r"levitation boots.*\(being worn\)", 'medusa'),
    ('inv_waterwalk', r"water walking boots.*\(being worn\)", 'medusa'),
    ('inv_ring_lev', r"ring of levitation.*\(on (?:left|right) hand\)", 'medusa'),
    ('inv_amulet_flying', r"amulet of flying.*\(being worn\)", 'medusa'),
    ('inv_bfold_worn', r"(?:blindfold|towel).*\((?:being worn|over your eyes)\)", 'medusa'),
    ('castle_instrument', r"You extract a strange sound from the|You produce (?:a|some) .* tune|You (?:play|blow) (?:a|the) ", 'castle'),
    ('med_cockatrice', r"cockatrice corpse", 'medusa'),
    ('med_mirror', r"You reflect .*gaze|use .*mirror", 'medusa'),
    ('med_helper_kill', r"You (?:kill|destroy) (?:the )?(?:giant eel|electric eel|kraken|jellyfish|shark)", 'any'),
    ('med_pickup', r"^[a-zA-Z] - .*(?:shield of reflection|levitation boots|scimitar|sack|water walking)", 'medusa'),
    # Castle (music.c 878-885; dbridge.c 786-860, 913)
    ('castle_tumblers', r"You hear \d tumblers? click", 'any'),
    ('castle_gears', r"You hear \d gears? turn", 'any'),
    ('castle_bridge_down_seen', r"You see a drawbridge (?:coming|going) down", 'any'),
    ('castle_bridge_down_heard', r"gears turning and chains rattling", 'any'),
    ('castle_bridge_up_seen', r"You see a drawbridge (?:coming|going) up", 'any'),
    ('castle_bridge_up_heard', r"chains rattling and gears turning", 'any'),
    ('castle_bridge_destroyed', r"portcullis of the drawbridge falls into the|The drawbridge (?:collapses|falls|is destroyed)|drawbridge.*(?:crumbles|collapses)", 'any'),
    ('castle_wand_wishing', r"wand of wishing", 'any'),
    ('castle_wish_prompt', r"For what do you wish\?", 'any'),
    ('castle_wrest', r"You wrest one last charge", 'any'),
    ('castle_soldier_kill', r"You (?:kill|destroy) (?:the |an? )?(?:soldier|sergeant|lieutenant|captain)", 'castle'),
    ('castle_dragon_kill', r"You (?:kill|destroy) (?:the |an? )?[a-z]+ dragon", 'castle'),
    ('castle_sea_kill', r"You (?:kill|destroy) (?:the |an? )?(?:giant eel|electric eel|kraken|shark|jellyfish)", 'castle'),
    ('castle_gold', r"^\$ - (\d+) gold pieces?", 'castle'),
    ('castle_pickup', r"^[a-zA-Z] - ", 'castle'),
    ('castle_moat_fall', r"You (?:fall|plunge) into the water|You try to crawl out of the water", 'castle'),
    ('castle_elbereth', r"Elbereth", 'castle'),
    ('castle_trapdoor_here', r"There is a (?:trap ?door|hole) here|trap door in the (?:floor|ceiling)", 'castle'),
    ('castle_force_fight_bridge', r"You (?:hit|strike|force bolt).*drawbridge", 'castle'),
]
DETC = [(i, re.compile(r), s) for i, r, s in DET]
KILL = re.compile(r"You (?:kill|destroy) (?:the |an? )?([\w' -]+?)[!.]")
PICK = re.compile(r"^([a-zA-Z$]) - (.+?)(?: \(.*\))?\.?$")
PET = 'dfu'


def norm(x):
    return re.sub(r'\s+', ' ', re.sub(r'[│┌┐└┘─|]', ' ', x)).strip()


def isnum(loc):
    return loc is not None and loc.isdigit()


# ------------------------------------------------------------------------ xlog / dumplog
def load_xlog():
    x = {}
    for line in open(XLOG, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in r:
            x[(r['name'], r['starttime'])] = r
    return x


def kind_of(r):
    a = r.get('achieveX', '')
    if r['death'] == 'ascended':
        return 'ascended'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20:
        return 'near'
    return None


def parse_dump(name, start):
    p = os.path.join(DUMP, '%s.%s.txt' % (name, start))
    if not os.path.exists(p):
        return None
    t = open(p, errors='replace').read()
    ev = []
    m = re.search(r'Major events:\n Turn\n(.*?)\n\n', t, re.S)
    if m:
        for line in m.group(1).split('\n'):
            mm = re.match(r'\s*(\d+): (.*)', line)
            if mm:
                ev.append((int(mm.group(1)), mm.group(2)))
    ov = {}
    cur = None
    for line in t.split('\n'):
        mm = re.match(r'\s+Level (\d+):', line)
        if mm:
            cur = int(mm.group(1))
            continue
        if cur is not None:
            if 'The castle' in line:
                ov['castle'] = cur
            if 'Valley of the Dead' in line:
                ov['valley'] = cur
            if 'Portal to The Quest' in line:
                ov['quest_portal'] = cur
            if 'Fort Ludios' in line or 'Portal to Fort' in line:
                ov['ludios_portal'] = cur
            if 'Vlad' in line and 'Tower' in line:
                ov['vlad'] = cur
    fm = re.search(r'You were in (?:the )?([^,]+), on level (\d+)', t)
    return {'events': ev, 'overview': ov, 'final': (fm.group(1), int(fm.group(2))) if fm else None}


# ------------------------------------------------------------------------ per game scan
def scan_game(name, start, files, xr, dump):
    role = xr.get('role'); kind = kind_of(xr)
    base = dict(game='%s|%s' % (name, start), kind=kind, name=name, role=role, race=xr.get('race'), align=xr.get('align'))
    events = []; seen = set()
    cover = collections.Counter()         # loc -> observed turns
    lvl = collections.defaultdict(lambda: {'n': 0, 'min_hp': None, 'min_frac': None, 'low_turns': 0, 'first_t': None, 'last_t': None,
                                           'max_xl': None})
    arrivals = []                         # L records
    series = []                           # (t, d, loc, xl, hp, mhp, ac)
    kills = collections.defaultdict(collections.Counter)   # loc -> monster -> n
    mention_depth = collections.Counter() # depth -> n messages naming Medusa
    cond_by_loc = collections.defaultdict(collections.Counter)
    recent_by_piece = []

    def ctx(r, key=None):
        return dict(t=r.get('t'), d=r.get('d'), loc=r.get('loc'), xl=r.get('xl'), hp=r.get('hp'), mhp=r.get('mhp'), ac=r.get('ac'))

    def emit(trick, r, x, n=None, extra=None):
        k = (trick, r.get('t'), x[:50])
        if k in seen:
            return
        seen.add(k)
        e = dict(base, trick=trick, x=x[:200], n=n, **ctx(r))
        if extra:
            e.update(extra)
        events.append(e)

    for f in sorted(files):
        prev = None; msgbuf = collections.deque(maxlen=40); piece_seen = set()
        pending_L = None
        for line in open(f):
            try:
                r = json.loads(line)
            except Exception:
                continue
            k = r.get('k')
            if k == 'L':
                to = r.get('to') or [None, None]; fr = r.get('from') or [None, None]
                pets = [c for c in (r.get('before') or []) if c and c[0] in PET]
                a = dict(t=r.get('t'), to_loc=to[0], to_d=to[1], from_loc=fr[0], from_d=fr[1],
                         pets_hilite=sum(1 for c in pets if c[2] == 'r'), pets_dfu=len(pets), hallu=bool(r.get('hallu')),
                         trapdoor=any(re.search(r'trap ?door|fall through|hole', m) for m in list(msgbuf)[-4:]),
                         recent=list(msgbuf)[-4:], file=os.path.basename(f))
                arrivals.append(a); pending_L = a
                continue
            if k != 'm':
                continue
            t = r.get('t'); loc = r.get('loc')
            x = norm(r.get('x', ''))
            if not x:
                continue
            dk = (t, x[:80])
            if dk in piece_seen:
                continue
            piece_seen.add(dk)
            msgbuf.append(x[:100])
            if pending_L is not None and t is not None:
                pending_L['ctx'] = ctx(r); pending_L = None
            if t is None or loc is None:
                continue
            # coverage + per-level summary
            if prev is not None and prev[1] == loc and 0 <= t - prev[0] <= 3000:
                cover[loc] += t - prev[0]
            prev = (t, loc)
            L = lvl[loc]; L['n'] += 1
            if L['first_t'] is None or t < L['first_t']:
                L['first_t'] = t
            if L['last_t'] is None or t > L['last_t']:
                L['last_t'] = t
            hp, mhp = r.get('hp'), r.get('mhp')
            if hp is not None and mhp:
                fr_ = hp / mhp
                if L['min_frac'] is None or fr_ < L['min_frac']:
                    L['min_frac'] = fr_; L['min_hp'] = hp
                if fr_ < 1 / 3:
                    L['low_turns'] += 1
            if r.get('xl') is not None and (L['max_xl'] is None or r['xl'] > L['max_xl']):
                L['max_xl'] = r['xl']
            for c in (r.get('cd') or []):
                cond_by_loc[loc][c] += 1
            series.append((t, r.get('d'), loc, r.get('xl'), hp, mhp, r.get('ac')))
            if re.search(r'\bMedusa\b', x) and r.get('d'):
                mention_depth[r['d']] += 1
            # quest text signatures
            xl_ = x.lower()
            if isnum(loc) or loc is None:
                for run, key in GLOBAL_RUNS:
                    if run in xl_:
                        emit('quest_text:' + key, r, x); break
            elif loc.startswith('Home'):
                for run, key in HOME_RUNS:
                    if run in xl_:
                        emit('quest_text:' + key, r, x); break
            # general detectors
            for tid, rx, scope in DETC:
                m = rx.search(x)
                if m:
                    n = None
                    if tid == 'castle_gold':
                        n = int(m.group(1))
                    emit(tid, r, x, n=n)
            m = KILL.search(x)
            if m and (loc.startswith('Home') or (isnum(loc) and int(loc) >= 18)):
                kills[loc][m.group(1)] += 1
    return base, events, cover, lvl, arrivals, series, kills, mention_depth, cond_by_loc


def depth_at(series, turn, tol=30):
    best = None
    for t, d, loc, *_ in series:
        if d is None or not isnum(loc):
            continue
        if abs(t - turn) <= tol and (best is None or abs(t - turn) < best[0]):
            best = (abs(t - turn), d)
    return best[1] if best else None


def bracket_depth(series, turn, tol=5000):
    """depth if the records just before and just after `turn` are on the same numeric level (hero stayed there)"""
    before = after = None
    for t, d, loc, *_ in series:
        if d is None or not isnum(loc):
            continue
        if t <= turn and (before is None or t > before[0]):
            before = (t, d)
        if t >= turn and (after is None or t < after[0]):
            after = (t, d)
    if before and after and before[1] == after[1] and turn - before[0] <= tol and after[0] - turn <= tol:
        return before[1]
    return None


def nearest_ctx(series, turn, tol=150):
    best = None
    for rec in series:
        if abs(rec[0] - turn) <= tol and (best is None or abs(rec[0] - turn) < abs(best[0] - turn)):
            best = rec
    if best is None:
        return None
    return dict(t=best[0], d=best[1], loc=best[2], xl=best[3], hp=best[4], mhp=best[5], ac=best[6])


def resolve_roles(xr, dump, series, mention_depth):
    ov = dump['overview'] if dump else {}
    ev = dump['events'] if dump else []
    castle = ov.get('castle'); valley = ov.get('valley')
    if castle is None and valley is not None:
        castle = valley - 1
    if valley is None and castle is not None and any('entered Gehennom' in e for _, e in ev):
        valley = castle + 1
    medusa = None; how = None
    for t, e in ev:
        if re.search(r'killed Medusa', e):
            medusa = depth_at(series, t); how = 'livelog' if medusa else None
            if medusa is None:
                medusa = bracket_depth(series, t); how = 'livelog_bracket' if medusa else None
            break
    if medusa is None and mention_depth:
        cands = [d for d, n in mention_depth.most_common() if 20 <= d <= 24 and (castle is None or castle - 4 <= d <= castle - 1)]
        if cands:
            medusa = cands[0]; how = 'messages'
    return dict(castle=castle, valley=valley, medusa=medusa, medusa_how=how, quest_portal=ov.get('quest_portal'),
                ludios_portal=ov.get('ludios_portal'))


def main():
    xlog = load_xlog()
    groups = collections.defaultdict(list)
    for f in sorted(glob.glob(RAW + '/*.jsonl')):
        m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
        if m:
            groups[(m.group(1), m.group(2))].append(f)
    G = {}
    n = 0
    for (name, start), files in sorted(groups.items()):
        xr = xlog.get((name, start))
        if not xr or kind_of(xr) is None:
            continue
        dump = parse_dump(name, start)
        base, events, cover, lvl, arrivals, series, kills, mention, cond = scan_game(name, start, files, xr, dump)
        series.sort(key=lambda z: z[0])
        roles = resolve_roles(xr, dump, series, mention)
        if roles['medusa'] is None and roles['castle'] is not None:
            cands = range(roles['castle'] - 4, roles['castle'])
            score = {}
            for dd in cands:
                key = str(dd)
                c = cond.get(key, collections.Counter())
                sc = 0
                if c.get('Lev') or c.get('Fly'):
                    sc += 1
                sc += sum(1 for e in events if e['loc'] == key and e['trick'] in ('med_dig_pit_hole', 'med_eel_grab', 'med_water_fall',
                                                                                     'med_gaze_reflected', 'med_float_up', 'med_wear_levboots'))
                if sc:
                    score[dd] = sc
            if len(score) == 1:
                roles['medusa'] = list(score)[0]; roles['medusa_how'] = 'evidence'
        # level_name assignment
        for e in events:
            loc = e['loc']
            if loc and loc.startswith('Home'):
                e['level_name'] = 'quest:' + loc
            elif loc == 'Fort Ludios':
                e['level_name'] = 'ludios'
            elif isnum(loc):
                d = int(loc)
                e['level_name'] = ('medusa' if d == roles['medusa'] else 'castle' if d == roles['castle'] else
                                   'valley' if d == roles['valley'] else 'dlvl')
            else:
                e['level_name'] = loc or 'unknown'
        scopes = {i: sc for i, r_, sc in DET}
        events = [e for e in events if e['trick'] not in scopes or scopes[e['trick']] == 'any'
                  or e['level_name'] == scopes[e['trick']]]
        # Medusa crossing method: evidence on the medusa level
        med = roles['medusa']; method = None
        if med is not None:
            mk = str(med)
            ev_m = [e for e in events if e['loc'] == mk]
            tr = {e['trick'] for e in ev_m}
            c = cond.get(mk, collections.Counter())
            m_ = []
            if 'med_dig_pit_hole' in tr or 'med_fall_through' in tr:
                m_.append('dig_down')
            if c.get('Lev') or 'med_float_up' in tr or 'med_wear_levboots' in tr:
                m_.append('levitation')
            if c.get('Fly') or 'inv_amulet_flying' in tr:
                m_.append('flying')
            if 'med_wear_waterwalk' in tr or 'inv_waterwalk' in tr:
                m_.append('water_walking')
            if 'inv_levboots' in tr or 'inv_ring_lev' in tr:
                if 'levitation' not in m_:
                    m_.append('levitation')
            method = dict(methods=m_, lev_records=c.get('Lev', 0), fly_records=c.get('Fly', 0), blind_records=c.get('Blind', 0),
                          n_records=lvl[mk]['n'] if mk in lvl else 0, observed_turns=cover.get(mk, 0))
        G[name + '|' + start] = dict(
            name=name, start=start, kind=kind_of(xr), role=xr.get('role'), race=xr.get('race'), align=xr.get('align'),
            gender=xr.get('gender'), death=xr.get('death'), deathlev=xr.get('deathlev'), deathdnum=xr.get('deathdnum'),
            maxlvl=xr.get('maxlvl'), turns=xr.get('turns'), points=xr.get('points'),
            roles=roles, medusa_method=method, livelog=dump['events'] if dump else None,
            livelog_ctx=[nearest_ctx(series, t) for t, _ in dump['events']] if dump else None,
            dump_final=dump['final'] if dump else None, has_dump=dump is not None,
            coverage=dict(cover), level_summary={k: v for k, v in lvl.items() if k.startswith('Home') or k == 'Fort Ludios' or
                                                 (isnum(k) and int(k) >= 18)},
            arrivals=[a for a in arrivals if (a['to_loc'] and (a['to_loc'].startswith('Home') or a['to_loc'] == 'Fort Ludios' or
                                                                (isnum(a['to_loc']) and int(a['to_loc']) >= 18)))],
            kills={k: dict(v) for k, v in kills.items()},
            medusa_mentions=dict(mention),
            n_pieces=len(files), n_events=len(events))
        with open(os.path.join(OUT, 'events', '%s-%s.jsonl' % (name, start)), 'w') as fh:
            for e in events:
                fh.write(json.dumps(e) + '\n')
        n += 1
        if n % 100 == 0:
            print(n, 'games', file=sys.stderr, flush=True)
    json.dump(G, open(os.path.join(OUT, 'games.json'), 'w'))
    print('games', len(G))


if __name__ == '__main__':
    main()
