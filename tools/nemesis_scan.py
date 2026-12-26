#!/usr/bin/env python3
"""Quest nemesis fights: coverage (step 1) and fight extraction (step 2).

usage: nemesis_scan.py LATE1_GAMES RAWDIR DUMPDIR OUT.json
Per recorded game (late1 games.json: role, kind ascended|near): finds the nemesis kill turn or the hero's death by the
nemesis from the dumplog Major events, then reads the raw message tables (RAWDIR/<name>-<start>-*.jsonl, records 'm')
and extracts the window at the goal level."""
import collections, glob, json, os, re, sys

G, RAW, DUMP, OUT = sys.argv[1:5]
NEM = {'Arc': 'Minion of Huhetotl', 'Bar': 'Thoth Amon', 'Cav': 'Chromatic Dragon', 'Hea': 'Cyclops', 'Kni': 'Ixoth',
       'Mon': 'Master Kaen', 'Pri': 'Nalzok', 'Rog': 'Master Assassin', 'Ran': 'Scorpius', 'Sam': 'Ashikaga Takauji',
       'Tou': 'Master of Thieves', 'Val': 'Lord Surtur', 'Wiz': 'Dark One'}
ART = {'Arc': 'Orb of Detection', 'Bar': 'Heart of Ahriman', 'Cav': 'Sceptre of Might', 'Hea': 'Staff of Aesculapius',
       'Kni': 'Magic Mirror of Merlin', 'Mon': 'Eyes of the Overworld', 'Pri': 'Mitre of Holiness', 'Ran': 'Longbow of Diana',
       'Rog': 'Master Key of Thievery', 'Sam': 'Tsurugi of Muramasa', 'Tou': 'Platinum Yendorian Express Card',
       'Val': 'Orb of Fate', 'Wiz': 'Eye of the Aethiopica'}
HOME = re.compile(r'^Home (\d+)')
games = json.load(open(G))
out = {}
PAT = dict(
    pray=r'You begin praying', heal=r'You feel (?:much )?better|You feel completely healed|You feel a (?:little|lot) better',
    engrave=r'You (?:write|engrave|burn|scrawl) ', read=r'As you read the scroll', shoot=r'You (?:shoot|throw|fire) ',
    cast=r'You cast |You are (?:conjuring|casting)', lifesave=r'But wait|Your medallion|You survived that attempt|amulet crumbles',
    steal=r'(?:stole|steals|snatches|grabs) ', zapped=r'zaps a wand|zaps a staff', hero_zap=r'You wrest|The bugs on the ground|You zap',
    kill_escort=r'You (?:kill|destroy) (?!Ashikaga)', teleport=r'Your position suddenly|You feel disoriented|teleports? (?:itself|away)',
    wield=r'You (?:are now wielding|now wield)|You are wielding', vanish=r'vanishes',
    hole=r'You (?:dig a hole through|fall through)|trap ?door|You fall down', stairs=r'You (?:climb|remember)',
)
for key, g in games.items():
    role = g['role']; name, start = key.split('|')
    nem = NEM.get(role)
    if not nem: continue
    dl = os.path.join(DUMP, f'{name}.{start}.txt')
    ev = []
    if os.path.exists(dl):
        inev = False
        for line in open(dl, errors='replace'):
            m = re.match(r'\s*(\d+): (.*)', line)
            if m: ev.append((int(m.group(1)), m.group(2).strip()))
    kill = next((t for t, x in ev if re.match(r'killed ' + re.escape(nem), x) or re.match(r'killed (?:the )?' + re.escape(nem), x)), None)
    averted = [t for t, x in ev if x.startswith('averted death') and nem in x]
    diedby = nem in (g.get('death') or '')
    arts = [t for t, x in ev if ART[role] in x and ('found' in x or 'acquired' in x)]
    home_arr = [(t, int(re.search(r'Home (\d+)', x).group(1))) for t, x in ev if x.startswith('entered Home')]
    rec = []
    for f in sorted(glob.glob(os.path.join(RAW, f'{name}-{start}-*.jsonl'))) + glob.glob(os.path.join(RAW, f'{name}-{start}.ttyrec.jsonl')):
        for line in open(f, errors='replace'):
            if '"k":"m"' not in line[:12] and '"k": "m"' not in line[:12]: continue
            try: r = json.loads(line)
            except Exception: continue
            if r.get('t') is None: continue
            rec.append(r)
    rec.sort(key=lambda r: r['t'])
    inquest = [r for r in rec if r.get('loc') and HOME.match(r['loc'])]
    nem_msgs = [r for r in rec if nem in r['x']]
    # end turn of the fight: kill turn (dumplog), else death turn by the nemesis, else last nemesis mention
    end = kill
    if end is None and diedby: end = int(g.get('turns') or 0) or (rec[-1]['t'] if rec else None)
    d = dict(role=role, kind=g['kind'], name=name, start=start, nemesis=nem, kill=kill, averted=averted, died_by_nemesis=diedby,
             home_arrivals=home_arr, art_turns=arts, n_quest_records=len(inquest), n_nem_msgs=len(nem_msgs),
             quest_turn_span=[inquest[0]['t'], inquest[-1]['t']] if inquest else None,
             nem_first=nem_msgs[0]['t'] if nem_msgs else None, nem_last=nem_msgs[-1]['t'] if nem_msgs else None,
             goal_locs=sorted({r['loc'] for r in nem_msgs if r.get('loc') and HOME.match(r['loc'])}))
    kmsg = [r for r in rec if re.search(r'You (?:kill|destroy) ' + re.escape(nem) + r'|' + re.escape(nem) + r' is (?:killed|destroyed)', r['x'])]
    d['kill_msg_t'] = kmsg[0]['t'] if kmsg else None
    d['end'] = end
    if end is not None:
        goal = d['goal_locs'][-1] if d['goal_locs'] else (max((r['loc'] for r in inquest), key=lambda s: int(HOME.match(s).group(1))) if inquest else None)
        d['goal_loc'] = goal
        win = [r for r in rec if end - 2500 <= r['t'] <= end]
        atgoal = [r for r in win if r.get('loc') == goal]
        d['pre100'] = sum(1 for r in rec if r['t'] <= end and r.get('loc') == goal)
        d['pre_window_all'] = len(win)
        d['pre_window_goal'] = len(atgoal)
        if atgoal:
            # stay: last contiguous run of the goal loc ending at end
            idx = max(i for i, r in enumerate(rec) if r['t'] <= end and r.get('loc') == goal)
            j = idx
            while j > 0 and rec[j - 1].get('loc') == goal and rec[idx]['t'] - rec[j - 1]['t'] < 4000: j -= 1
            stay = rec[j:idx + 1]
            d['arrive_t'] = stay[0]['t']; d['fight_t'] = end - stay[0]['t']
            s0 = stay[0]
            d['state_arrive'] = dict(xl=s0['xl'], hp=s0['hp'], mhp=s0['mhp'], ac=s0['ac'], cd=s0['cd'], hg=s0['hg'])
            hp = [(r['t'], r['hp'], r['mhp']) for r in stay if r.get('hp') is not None and r.get('mhp')]
            if hp:
                d['min_hp'] = min(h for _, h, _ in hp); d['min_frac'] = min(h / m for _, h, m in hp)
                low = 0
                for (t1, h1, m1), (t2, _, _) in zip(hp, hp[1:]):
                    if h1 * 3 < m1: low += t2 - t1
                d['low_hp_turns'] = low
                d['low_records'] = sum(1 for _, h, m in hp if h * 3 < m)
                d['end_hp'] = hp[-1][1]
            d['n_stay_records'] = len(stay)
            wide = [r for r in rec if stay[0]['t'] - 300 <= r['t'] <= end]
            cnt = {k: sum(1 for r in wide if re.search(p, r['x'])) for k, p in PAT.items()}
            d['counts'] = cnt
            d['nem_msgs_in_stay'] = sum(1 for r in stay if nem in r['x'])
            d['wield'] = [r['x'][:70] for r in rec if r['t'] <= end and re.search(PAT['wield'], r['x'])][-1:]
            d['stay_levels'] = sorted({r.get('loc') for r in rec if stay[0]['t'] <= r['t'] <= end})
            d['sample'] = [(r['t'], r['x'][:90]) for r in stay if nem in r['x']][:14]
    out[key] = d
json.dump(out, open(OUT, 'w'), indent=0)
print(len(out), 'games', sum(1 for v in out.values() if v.get('kill')), 'with dumplog kill')
