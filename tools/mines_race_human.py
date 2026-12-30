#!/usr/bin/env python3
"""Strong human Valkyries and Archeologists split by race (teleport #3956): AC by turn, dwarves killed by 5,000, hard
helm and mithril by 5,000, the Mines and Minetown turn, protection bought, and what the 150 turns before each armor
piece first worn by 5,000 said (a dwarf's death, another armored monster's, a purchase, a wish, nothing).

usage: mines_race_human.py BRIEFING_DIR
"""
import collections, glob, json, os, re, statistics, sys
BR = sys.argv[1]
sys.path.insert(0, os.path.join(BR, 'tools'))
import rawn
CK = (2000, 5000, 10000, 20000); ROLES = ('Val', 'Arc')
KILL = re.compile(r'You kill (?:the|a|an) (?:poor |peaceful |invisible )*dwar(?:f|f lord|f king)[!.]')
DIES = re.compile(r'[Dd]war(?:f|f lord|f king) is killed')
OTHER = re.compile(r'(?:You kill (?:the|a|an) (?:poor |peaceful |invisible )*|\b)(hill orc|Mordor orc|Uruk-hai|orc-captain|orc shaman|snaga|soldier|watchman|Woodland-elf|Green-elf|Grey-elf|gnome lord|gnome king|hobbit|bugbear|human zombie|dwarf zombie|gnome mummy|dwarf mummy)(?:[!.]| is killed)')
PEACE = re.compile(r'peaceful dwar|Really attack the (?:peaceful )?dwar')
HELM = re.compile(r'dwarvish iron helm|hard hat'); COAT = re.compile(r'mithril')
def q(v):
    v = sorted(v)
    return [v[int((len(v) - 1) * p)] for p in (0.25, 0.5, 0.75)] if v else None
xl = {}
for r in rawn.load_xlog(): xl[tuple(str(x) for x in rawn.game_key(r))] = r
race_of = lambda k: xl[k].get('race') if k in xl else None
def cells():
    for role, races in (('Val', ('Hum', 'Dwa')), ('Arc', ('Hum', 'Dwa', 'Gno'))):
        for race in races: yield role, race

# dumplogs: Mines and Minetown turn
mines = collections.defaultdict(list); town = collections.defaultdict(list); nd = collections.Counter(); soko = collections.defaultdict(list)
for f in glob.glob(os.path.expanduser('~/nao/dumplogs/*.txt')):
    k = tuple(os.path.basename(f)[:-4].rsplit('.', 1)); r = xl.get(k)
    if r is None or rawn.group_of(r) == 'ordinary' or r['role'] not in ROLES: continue
    c = (r['role'], r.get('race')); nd[c] += 1; txt = open(f, errors='replace').read()
    for d, rx in ((mines, r'^\s*(\d+): entered the Gnomish Mines'), (town, r'^\s*(\d+): reached Mine Town'), (soko, r'^\s*(\d+): entered Sokoban')):
        m = re.search(rx, txt, re.M)
        if m: d[c].append(int(m.group(1)))
print('== dumplogs (strong games)')
for c in cells():
    print('  %s %s n=%3d  Mines entry %s, by 2,000 %d, by 5,000 %d | Minetown %s, by 5,000 %d | Sokoban %s, by 5,000 %d' % (c + (nd[c], q(mines[c]), sum(x <= 2000 for x in mines[c]), sum(x <= 5000 for x in mines[c]), q(town[c]), sum(x <= 5000 for x in town[c]), q(soko[c]), sum(x <= 5000 for x in soko[c]))))

# rawN
games = collections.defaultdict(list)
for e in rawn.iter_pieces(group=('ascended', 'near'), status_ok=True):
    if e['role'] in ROLES: games[tuple(str(x) for x in e['game'])].append(e)
G = {}
for k, ps in games.items():
    ps.sort(key=lambda e: e['first_T']); end = 0
    if ps[0]['first_T'] <= 300:
        end = ps[0]['last_T']
        for e in ps[1:]:
            if e['first_T'] <= end + 200: end = max(end, e['last_T'])
    rec = {'role': ps[0]['role'], 'race': race_of(k), 'to': end, 'ac': {}, 'kill': [], 'dies': [], 'peace': [], 'prot': [], 'msgs': []}
    seen = set()
    for e in ps:
        for r in rawn.iter_messages(e['id']):
            t = r.get('t')
            if t is None: continue
            if r.get('ac') is not None:
                for c in CK:
                    if e['first_T'] <= c <= e['last_T'] and t <= c + 150 and (c not in rec['ac'] or t <= c): rec['ac'][c] = (r['ac'], t)
            x = r['x']
            if t > 5200 or (t, x) in seen: continue
            seen.add((t, x))
            for _ in KILL.findall(x): rec['kill'].append(t)
            for _ in DIES.findall(x): rec['dies'].append(t)
            if PEACE.search(x): rec['peace'].append(t)
            if 'rewarded for thy devotion' in x: rec['prot'].append(t)
            if 'kill' in x or 'killed' in x or 'bought' in x or 'unpaid' in x or 'wish' in x or 'destroy' in x: rec['msgs'].append((t, x[:240]))
    rec['ac'] = {c: v[0] for c, v in rec['ac'].items() if abs(v[1] - c) <= 600}
    G[k] = rec
print('== status line and messages (strong games with rawN pieces)')
for role, race in cells():
    sel = [g for g in G.values() if g['role'] == role and g['race'] == race]
    line = '  %s %s games %3d | AC' % (role, race, len(sel))
    for c in CK:
        v = [g['ac'][c] for g in sel if c in g['ac']]
        line += '  %dk: %s (n=%d)' % (c // 1000, q(v)[1] if v else '-', len(v))
    print(line)
    s5 = [g for g in sel if g['to'] >= 5000]
    n5 = [sum(1 for t in g['kill'] if t <= 5000) for g in s5]
    print('      recorded start to 5,000: %d | killed a dwarf by 5,000: %d (mean kills %.2f) | saw a dwarf die any way: %d | a peaceful-dwarf line: %d | protection bought by 5,000: %d games (%d points)' % (
        len(s5), sum(1 for n in n5 if n), statistics.mean(n5) if n5 else 0, sum(1 for g in s5 if [t for t in g['kill'] + g['dies'] if t <= 5000]),
        sum(1 for g in s5 if [t for t in g['peace'] if t <= 5000]), sum(1 for g in s5 if [t for t in g['prot'] if t <= 5000]), sum(len([t for t in g['prot'] if t <= 5000]) for g in s5)))

# ledger: helm and coat by 5,000, and the source of every piece first worn in turns 50 to 5,000
led = json.load(open(os.path.join(BR, 'data', 'armor-ledger.json')))
print('== armor ledger (strong games recorded from the start to 5,000)')
for role, race in cells():
    sel = [g for g in led if g['role'] == role and race_of((g['name'], str(g['start']))) == race and g['first_T'] <= 300 and g['last_T'] >= 5000]
    def worn(rx, slot): return sum(1 for g in sel if any(rx.search(p['name']) and p['t_on'] <= 5000 for p in g['kept'].get(slot, [])))
    src = collections.Counter(); names = collections.Counter(); pieces = 0; per = []
    for g in sel:
        rec = G.get((g['name'], str(g['start']))); n = 0
        for slot, ps in g['kept'].items():
            for p in ps:
                if not (50 < p['t_on'] <= 5000): continue
                n += 1; pieces += 1; names[p['name']] += 1
                if rec is None: src['no message table'] += 1; continue
                txt = ' '.join(x for t, x in rec['msgs'] if p['t_on'] - 150 <= t <= p['t_on'] + 5)
                if 'For what do you wish' in txt: s = 'a wish'
                elif 'bought' in txt or 'unpaid' in txt: s = 'a purchase line'
                elif KILL.search(txt) or DIES.search(txt): s = 'a dwarf died'
                elif OTHER.search(txt): s = 'another armored monster died (orc, elf, soldier, watchman, gnome lord, hobbit, zombie, mummy)'
                else: s = 'none of these (floor, chest, or unseen)'
                src[s] += 1
        per.append(n)
    print('  %s %s games %2d | hard helm by 5,000: %d | mithril by 5,000: %d | pieces first worn in T50-5,000: %d (per game %s)' % (role, race, len(sel), worn(HELM, 'helm'), worn(COAT, 'body'), pieces, q(per)))
    print('      the 150 turns before each piece:', dict(src.most_common()))
    print('      pieces:', names.most_common(14))
