#!/usr/bin/env python3
"""Detect late-game (Valley, Gehennom, demon lairs, Wizard, Vlad, invocation, Sanctum, Planes) behaviours.

usage: late2_detect.py TIMELINE_JSON RAWDIR OUTDIR [workers]

Input: data/late2-timeline.json (late2_timeline.py: per-game stage turns from the dumplog livelog and the dungeon
overview) and the per-piece raw message tables ~/nao/events/raw/<name>-<start>*.jsonl written by events_extract.py
(one record per top-line message with turn t, depth d, loc, xl, hp, mhp, ac, hg, hero cell, pets 'nb', and 'L' level-change
records).  Output: OUTDIR/events.jsonl (one JSON event per detection), OUTDIR/cov.json (observed-time segments per game),
OUTDIR/lvl.jsonl (level changes with hp/ac and pet-adjacent flag).

Every regular expression below is tied to a C source line (see CATALOG in data/late2-catalog.json); the line numbers refer to
/Users/davidbau/git/mazesofmenace/teleport/maud/nethack-c/upstream/src.
"""
import json, os, re, sys, glob, collections
from multiprocessing import Pool

R = re.compile
# (id, stage, regex, C source)
DETECTORS = [
    # ---- Valley / Gehennom
    ('valley_arrival', 'valley', R(r'You arrive at the Valley of the Dead'), 'do.c:1863'),
    ('valley_groans', 'valley', R(r'You hear groans and moans everywhere'), 'do.c:1869'),
    ('geh_hot', 'gehennom', R(r'It is hot here\.'), 'do.c hellish_smoke_mesg ~2001'),
    ('geh_smoke', 'gehennom', R(r'You (?:smell|sense) smoke\.\.\.'), 'do.c hellish_smoke_mesg ~2005'),
    ('geh_prayer_blocked', 'gehennom', R(r"Since you are in Gehennom, .{1,40}(?:can't|won't) help you"), 'pray.c:2308,2451'),
    ('pray_begin', 'any', R(r'You begin praying to'), 'pray.c:2223'),
    ('dig_pit', 'gehennom', R(r'You dig a pit in the (?:floor|ground)'), 'dig.c:707'),
    ('dig_hole', 'gehennom', R(r'You dig a hole through the (?:floor|ground)'), 'dig.c:707'),
    ('dig_adjacent', 'gehennom', R(r'You dig an adjacent (?:pit|hole)'), 'dig.c:705'),
    ('fall_through', 'gehennom', R(r'You fall through\.\.\.'), 'dig.c fall-through ~785; trap.c fall_through'),
    ('floor_too_hard', 'gehennom', R(r'(?:floor|ground) here is too hard to dig in'), 'dig.c:916,973'),
    ('trapdoor', 'gehennom', R(r"A trap door opens up under you!|There's a gaping hole under you!"), 'trap.c:626,628'),
    ('levelport_trap', 'gehennom', R(r'You (?:\w+ )?(?:step |trigger |float |fly )?(?:onto )?a level teleport trap'), 'teleport.c level_tele_trap 1544'),
    ('levelport_arrive', 'gehennom', R(r'You materialize on a different level'), 'teleport.c:1427'),
    ('wrenching', 'gehennom', R(r'You feel a wrenching sensation'), 'teleport.c level_tele_trap 1549'),
    ('magic_mapping', 'gehennom', R(r'A map coalesces in your mind!'), 'read.c:2142'),
    ('mapping_blocked', 'gehennom', R(r"Unfortunately, you can't grasp the details"), 'read.c:2151'),
    ('lava_burn', 'gehennom', R(r'lava here burns you|You (?:fall|dive|land|sink) (?:deeper )?into the lava|sink deeper into the lava'), 'trap.c:6873,6993'),
    ('engrave_prompt', 'any', R(r'What do you want to (?:write|engrave|burn|scribble|scrawl|etch)[^?]{0,60}here\?'), 'engrave.c:1187'),
    # ---- demon lords / princes
    ('demon_demands', 'lair', R(r'demands (\d+) .{0,12}for safe passage'), 'minion.c:330'),
    ('demon_vanishes_bribed', 'lair', R(r'vanishes, laughing about cowardly mortals'), 'minion.c:337'),
    ('demon_scowls', 'lair', R(r'scowls at you menacingly, then vanishes'), 'minion.c:341'),
    ('demon_angry', 'lair', R(r'gets angry\.\.\.'), 'minion.c:344'),
    ('demon_goodhunting', 'lair', R(r'says, "Good hunting,'), 'minion.c:301'),
    ('demon_gold_given', 'lair', R(r'You give (?:Asmodeus|Baalzebub|Orcus|Juiblex|Yeenoghu|Demogorgon|Dispater|Geryon|Ymir) (?:all your gold|(\d+) zorkmids)'), 'minion.c:380-383'),
    ('demon_summon_pay', 'lair', R(r'Thou shalt pay for thine indiscretion!'), 'minion.c:249'),
    # ---- Wizard of Yendor
    ('wiz_revive_taunt', 'wizard', R(r'So thou thought thou couldst (?:kill|destroy|\w+) me, fool'), 'wizard.c:777'),
    ('wiz_panic', 'wizard', R(r'Even now thy life force ebbs|Savor thy breath'), 'wizard.c:859-860'),
    ('wiz_return', 'wizard', R(r"I shall return\.|I'll be back\."), 'wizard.c:864'),
    ('wiz_relinquish', 'wizard', R(r'Relinquish the amulet'), 'wizard.c:855'),
    ('wiz_laugh', 'wizard', R(r'laughs fiendishly'), 'wizard.c:852'),
    ('wiz_curse_glow', 'wizard', R(r'You notice a (?:black|\w+) glow surrounding you'), 'wizard.c:797 (intervene)'),
    ('wiz_nervous', 'wizard', R(r'You feel vaguely nervous'), 'wizard.c intervene case 0-1'),
    ('book_pickup', 'wizard', R(r'\b[a-zA-Z] - (?:(?:an? |the )?(?:blessed |uncursed |cursed )?)?(?:Book of the Dead|[a-z ]*spellbook called .*Book of the Dead)'), 'invent.c prinv'),
    # ---- Vlad / candelabrum / bell
    ('candelabrum_pickup', 'vlad', R(r'\b[a-zA-Z] - (?:.{0,30})Candelabrum of Invocation'), 'invent.c prinv'),
    ('bell_pickup', 'vlad', R(r'\b[a-zA-Z] - (?:.{0,30})Bell of Opening'), 'invent.c prinv'),
    ('candles_seven', 'vlad', R(r'now has seven(?: lit)? candles attached'), 'apply.c:1456'),
    ('candles_ignite', 'vlad', R(r'The new candles? magically ignites?|The new candles? magically ignite'), 'apply.c:1442'),
    # ---- invocation / sanctum
    ('vibrating_square', 'invocation', R(r'You feel a strange vibration (?:under your|beneath)'), 'hack.c:3079'),
    ('candelabrum_glows', 'invocation', R(r'glows with a strange light!|throbs palpably|radiates? a strange warmth'), 'hack.c:3081; apply.c:1383'),
    ('bell_ring', 'invocation', R(r'You ring the Bell of Opening'), 'apply.c:1211'),
    ('bell_shrill', 'invocation', R(r'issues? an unsettling shrill sound'), 'apply.c:1272'),
    ('book_read', 'invocation', R(r'You turn the pages of the Book of the Dead'), 'spell.c:236'),
    ('invocation_fails', 'invocation', R(r'The invocation fails!|At least one of your relics is cursed'), 'spell.c:288-289'),
    ('invocation_amiss', 'invocation', R(r'You have a feeling that .{1,20} is amiss'), 'spell.c:301'),
    ('invocation_chill', 'invocation', R(r'A chill runs down your spine|Vlad\'s doppelganger is amused|You hear a faint chime'), 'spell.c:251-257'),
    ('sanctum_enter', 'sanctum', R(r"Infidel, you have entered Moloch's Sanctum|You desecrate this place by your presence"), 'priest.c:451,459'),
    ('moloch_priest_intones', 'sanctum', R(r'(?:priest|priestess|High Priest\w*) of Moloch intones'), 'priest.c:440'),
    ('moloch_temple_sound', 'valley', R(r'You hear someone (?:praising|beseeching|beseaching) Moloch'), 'sounds.c temple_sounds'),
    ('moloch_donation', 'sanctum', R(r'You give the (?:high )?(?:priest|priestess) of Moloch (\d+) zorkmids'), 'priest.c priest_talk'),
    ('protection_reward', 'any', R(r'Thou hast been rewarded for thy devotion'), 'priest.c:701'),
    ('angel_curses', 'sanctum', R(r'Angel of Moloch points at you, then curses'), 'mhitu.c castmu cursing'),
    ('priest_summons_insects', 'sanctum', R(r'(?:priest|priestess) of Moloch summons insects'), 'mcastu.c summon insects'),
    ('portal_activated', 'wizard', R(r'You activated a magic portal!'), 'trap.c magic portal'),
    ('fire_trap', 'gehennom', R(r'A tower of flame erupts from the floor!'), 'trap.c dofiretrap'),
    ('book_scorched', 'gehennom', R(r'Book of the Dead glows a strange dark red, but remains intact'), 'trap.c fire_damage ~4581'),
    ('lava_freezes', 'gehennom', R(r'The lava cools and solidifies'), 'zap.c cold ray'),
    ('boulder_lava', 'gehennom', R(r'large splash as the boulder falls into the molten lava'), 'do.c boulder_hits_pool'),
    ('elbereth_read', 'any', R(r'You read: "Elbereth"'), 'engrave.c read_engr_at'),
    ('conflict_on', 'any', R(r'ring of conflict \(on (?:right|left) hand\)\.'), 'invent.c prinv'),
    ('conflict_off', 'any', R(r'You were wearing .*ring of conflict'), 'invent.c'),
    ('wiz_appears', 'wizard', R(r'Wizard of Yendor suddenly appears next to you'), 'wizard.c tactics'),
    ('wiz_blinks', 'wizard', R(r'Wizard of Yendor vanishes and reappears'), 'wizard.c tactics'),
    ('wiz_killed_msg', 'wizard', R(r'You (?:kill|destroy) the (?:invisible )?Wizard of Yendor'), 'mon.c xkilled'),
    ('vlad_killed_msg', 'vlad', R(r'You (?:kill|destroy) (?:the invisible )?Vlad the Impaler'), 'mon.c xkilled'),
    ('vlad_seen', 'vlad', R(r'Vlad the Impaler'), 'monst.c'),
    ('juiblex_engulfs', 'lair', R(r'Juiblex engulfs you'), 'mhitu.c AD_SLIM/engulf'),
    ('prince_fight_asmodeus', 'lair', R(r'\bAsmodeus (?:hits|bites|casts|swings|misses)'), 'monst.c'),
    ('prince_fight_baalzebub', 'lair', R(r'\bBaalzebub (?:hits|bites|casts|swings|misses)'), 'monst.c'),
    ('prince_fight_orcus', 'lair', R(r'\bOrcus (?:hits|casts|swings|misses)'), 'monst.c'),
    ('prince_fight_yeenoghu', 'lair', R(r'\bYeenoghu (?:hits|swings|misses)'), 'monst.c'),
    ('death_touch', 'planes', R(r'Death reaches out with its deadly touch'), 'mhitu.c AD_DETH'),
    ('pestilence_touch', 'planes', R(r'Pestilence reaches out, and you feel fever and chills'), 'mhitu.c AD_PEST'),
    ('rider_killed_msg', 'planes', R(r'You kill (?:the invisible )?(Death|Famine|Pestilence)!'), 'mon.c xkilled'),
    ('elemental_killed', 'planes', R(r'You kill the (?:fire|earth|air|water) elemental'), 'mon.c xkilled'),
    # ---- Planes
    ('plane_earth', 'planes', R(r'Well done, mortal!|Prove thyself worthy or perish'), 'dat/earth.lua:17-19'),
    ('plane_air', 'planes', R(r'What a strange feeling!|no gravity here'), 'dat/air.lua:12-13'),
    ('plane_water', 'planes', R(r'suspended in an air bubble surrounded by water'), 'dat/water.lua:10'),
    ('plane_astral', 'planes', R(r'You arrive on the Astral Plane!|High Temple of .{1,20} is located|sense alarm, hostility, and excitement'), 'dat/astral.lua:10-12'),
    ('drowning', 'planes', R(r'You (?:drown|try to crawl out of the water)'), 'trap.c drown()'),
]

QUICK = re.compile('|'.join(r.pattern for _, _, r, _ in DETECTORS))
ARTIFACT_NAMES = None


def level_names(g):
    """map depth -> label for one game (from the dumplog overview and the livelog kill depths filled in by the caller)"""
    ov = g['ov']; m = {}
    if ov.get('castle'): m[ov['castle']] = 'Castle'
    if ov.get('valley'): m[ov['valley']] = 'Valley'
    if ov.get('sanctum'):
        m[ov['sanctum']] = 'Sanctum'
        m[ov['sanctum'] - 1] = 'Vibrating square level'
    return m


def endgame_stage(g, t):
    """plane name from livelog times, or None"""
    ev = {e[1]: e[0] for e in g['ev']}
    order = [('earth', 'plane_earth'), ('air', 'plane_air'), ('fire', 'plane_fire'), ('water', 'plane_water'), ('astral', 'astral')]
    cur = None
    for nm, tag in order:
        if tag in ev and t >= ev[tag]: cur = nm
    if cur is None and 'planes' in ev and t >= ev['planes']: cur = 'planes'
    return cur


def stage_of(g, d, t, kills_depth):
    ov = g['ov']; ev = {}
    for e in g['ev']: ev.setdefault(e[1], e[0])
    p = endgame_stage(g, t)
    if p: return 'Plane of ' + p
    names = level_names(g)
    # Vlad's tower window
    if ov.get('vlad_lo') and 'entered_gehennom' in ev:
        lo, hi = ov['vlad_lo'], ov['vlad_hi']
        end = ev.get('candelabrum', ev.get('vlad', 10 ** 9)) + 800
        if d is not None and lo <= d <= hi and ev['entered_gehennom'] <= t <= end and ov.get('vlad_conn') and d < ov['vlad_conn']:
            # past the connection level and above it: tower, not the main Gehennom chain
            tconn = kills_depth.get('conn_first')
            if tconn is None or t >= tconn: return "Vlad's Tower"
    if d is None: return None
    if d in names: return names[d]
    for k, dd in kills_depth.items():
        if k != 'conn_first' and dd == d:
            return {'asmodeus': "Asmodeus' lair", 'juiblex': "Juiblex' swamp", 'baalzebub': "Baalzebub's lair",
                    'orcus': 'Orcus Town', 'wizard3': "Wizard's tower (bottom)", 'yeenoghu': "Yeenoghu's lair",
                    'demogorgon': "Demogorgon's lair", 'dispater': "Dispater's lair", 'geryon': "Geryon's lair"}.get(k, k)
    if ov.get('valley') and d > ov['valley']: return 'Gehennom maze'
    if ov.get('castle') and d == ov['castle']: return 'Castle'
    if ov.get('castle') and d < ov['castle']: return 'above Castle'
    return None


def process(args):
    key, g, files, outdir = args
    name, start = key.split('|')
    recs = []
    for f in files:
        for l in open(f):
            try: e = json.loads(l)
            except Exception: continue
            if e.get('k') in ('m', 'L') and e.get('t') is not None:
                recs.append(e)
    recs = [e for e in recs if e['t'] <= g['turns'] * 1.03 + 300]
    recs.sort(key=lambda e: e['t'])
    if not recs: return key, [], [], []
    # robust depth: median over the neighbouring message records (status-line parse glitches are single records)
    mi = [i for i, e in enumerate(recs) if e['k'] == 'm']
    for a, i in enumerate(mi):
        ds = [recs[j].get('d') for j in mi[max(0, a - 2):a + 3] if recs[j].get('d') is not None]
        if ds:
            ds.sort(); recs[i]['d'] = ds[len(ds) // 2]
    ev = {}
    for e in g['ev']: ev.setdefault(e[1], e[0])
    # depth of specific kills (livelog turn matched to the nearest raw record depth)
    mrecs = [e for e in recs if e['k'] == 'm' and e.get('d') is not None]
    def depth_at(t, tol=80):
        best = None
        for e in mrecs:
            dt = abs(e['t'] - t)
            if dt <= tol and (best is None or dt < best[0]): best = (dt, e['d'])
        return best[1] if best else None
    kd = {}
    for tag, nm in (('killed_asmodeus', 'asmodeus'), ('killed_juiblex', 'juiblex'), ('killed_baalzebub', 'baalzebub'),
                    ('killed_orcus', 'orcus'), ('killed_yeenoghu', 'yeenoghu'), ('killed_demogorgon', 'demogorgon'),
                    ('killed_dispater', 'dispater'), ('killed_geryon', 'geryon'), ('book', 'wizard3')):
        if tag in ev:
            d = depth_at(ev[tag])
            if d is not None and (d >= (g['ov'].get('valley') or 26) or nm == 'wizard3' and d >= 26): kd[nm] = d
    ov = g['ov']
    if ov.get('vlad_conn'):
        # first turn the hero was at the connection depth after entering Gehennom
        for e in mrecs:
            if e['d'] == ov['vlad_conn'] and e['t'] >= ev.get('entered_gehennom', 10 ** 9):
                kd['conn_first'] = e['t']; break
    events = []; lvl = []; cov = []
    seen = set(); last = None
    seg = None
    for e in recs:
        if e['k'] == 'L':
            dfrom = e['from'][1] if e.get('from') else None; dto = e['to'][1] if e.get('to') else None
            pet = bool(e.get('before'))
            h = last
            lvl.append(dict(game=key, kind=g['kind'], name=name, t=e['t'], d_from=dfrom, d_to=dto, pet=pet,
                            hp=h.get('hp') if h else None, mhp=h.get('mhp') if h else None, ac=h.get('ac') if h else None,
                            xl=h.get('xl') if h else None, stage=stage_of(g, dto, e['t'], kd)))
            continue
        d = e.get('d'); loc = e.get('loc')
        if d is None and loc == 'Astral Plane': d = -5
        # coverage segments: consecutive records within 300 turns on the same depth
        if seg is not None and e['t'] - seg[1] <= 300 and seg[2] == d:
            seg[1] = e['t']
        else:
            if seg is not None: cov.append(seg)
            seg = [e['t'], e['t'], d]
        last = e
        x = e.get('x') or ''
        if not QUICK.search(x): continue
        for tid, stg, rx, src in DETECTORS:
            m = rx.search(x)
            if not m: continue
            k = (e['t'], tid, x[:40])
            if k in seen: continue
            seen.add(k)
            ev_ = dict(game=key, kind=g['kind'], name=name, role=g['role'], race=g['race'], align=g['align'], t=e['t'], d=d,
                       level_name=stage_of(g, d, e['t'], kd), xl=e.get('xl'), hp=e.get('hp'), mhp=e.get('mhp'), ac=e.get('ac'),
                       trick=tid, x=x[:140])
            if m.groups():
                try: ev_['n'] = int(m.group(1))
                except Exception: pass
            events.append(ev_)
    if seg is not None: cov.append(seg)
    return key, events, lvl, cov


def main():
    tl = json.load(open(sys.argv[1])); rawdir = sys.argv[2]; outdir = sys.argv[3]
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    os.makedirs(outdir, exist_ok=True)
    files = collections.defaultdict(list)
    for f in glob.glob(os.path.join(rawdir, '*.jsonl')):
        m = re.match(r'(.+?)-(\d{9,10})', os.path.basename(f))
        if m: files[m.group(1) + '|' + m.group(2)].append(f)
    jobs = [(k, tl[k], sorted(v), outdir) for k, v in files.items() if k in tl]
    print(len(jobs), 'games with raw pieces', file=sys.stderr)
    evf = open(os.path.join(outdir, 'events.jsonl'), 'w'); lvf = open(os.path.join(outdir, 'lvl.jsonl'), 'w')
    covd = {}
    with Pool(workers) as p:
        for key, events, lvl, cov in p.imap_unordered(process, jobs, chunksize=2):
            for e in events: evf.write(json.dumps(e) + '\n')
            for e in lvl: lvf.write(json.dumps(e) + '\n')
            covd[key] = cov
    json.dump(covd, open(os.path.join(outdir, 'cov.json'), 'w'))
    evf.close(); lvf.close()


if __name__ == '__main__':
    main()
