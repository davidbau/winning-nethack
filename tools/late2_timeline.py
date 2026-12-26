#!/usr/bin/env python3
"""Late-game stage timeline for every ascender / near-ascender dumplog.

usage: late2_timeline.py DUMPLOG_DIR XLOG OUT_JSON

Reads the dumplog 'Major events' livelog (turn-stamped) and the 'dungeon overview' of each game and writes
OUT_JSON = {game_key: {...}} with:
  kind, name, role, race, align, turns, death, deathlev, hp, maxhp, xl_end
  ov: castle, valley, sanctum, vlad_conn, vlad_lo, vlad_hi, gehennom_lo, gehennom_hi, gehennom_bones (list of depths)
  ev: list of [turn, tag, text] with tags such as entered_gehennom, killed_asmodeus, vlad, candelabrum, book, bell,
      invocation, priest, amulet, planes, plane_<element>, astral, ascended, wizard_kill, rider_kill, lifesave, rank
Game key is 'name|starttime'.  Event strings were checked against the Airwolf dumplog (an ascension) and against
the livelog strings in /nethack-c/upstream/src/insight.c (livelog.c) ; see data/late2-catalog.json.
"""
import json, os, re, sys, glob

PRINCES = ['Asmodeus', 'Juiblex', 'Baalzebub', 'Orcus', 'Yeenoghu', 'Demogorgon', 'Dispater', 'Geryon', 'Ymir']
RIDERS = ['Death', 'Famine', 'Pestilence']


def kind_of(r):
    a = r.get('achieveX', '')
    if r['death'] == 'ascended': return 'ascended'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20: return 'near'
    return None


def tag_event(x):
    m = re.match(r'(?:killed|destroyed) (?:the )?(.+?)(?: \((\d+)(?:st|nd|rd|th) time\))?$', x)
    if m:
        who = m.group(1)
        for p in PRINCES:
            if who.startswith(p): return 'killed_' + p.lower(), who
        if who.startswith('Vlad'): return 'vlad', who
        if who.startswith('Wizard of Yendor'): return 'wizard_kill', who
        for r in RIDERS:
            if who.startswith(r): return 'rider_kill', who
        if 'high priest' in who or 'Moloch' in who: return 'priest', who
        if who.startswith('Croesus'): return 'croesus', who
        if who.startswith('Medusa'): return 'medusa', who
        return None, who
    m = re.match(r'(Death|Famine|Pestilence) has been killed', x)
    if m: return 'rider_died_other', m.group(1)
    if x.startswith('entered Gehennom'): return 'entered_gehennom', x
    if 'Candelabrum of Invocation' in x and x.startswith('acquired'): return 'candelabrum', x
    if 'Book of the Dead' in x and x.startswith('acquired'): return 'book', x
    if 'Bell of Opening' in x and x.startswith('acquired'): return 'bell', x
    if x.startswith('performed the invocation'): return 'invocation', x
    if 'Amulet of Yendor' in x and x.startswith('acquired'): return 'amulet', x
    if x.startswith('entered the Elemental Planes'): return 'planes', x
    m = re.match(r'entered Plane of (\w+)', x)
    if m: return 'plane_' + m.group(1).lower(), x
    if x.startswith('entered the Astral Plane'): return 'astral', x
    if x == 'ascended': return 'ascended', x
    if x.startswith('averted death'): return 'lifesave', x
    m = re.match(r'attained the rank of .* \(level (\d+)\)', x)
    if m: return 'rank', m.group(1)
    if x.startswith('genocided') or 'first genocide' in x: return 'genocide', x
    if 'wish' in x and (x.startswith('wished') or 'first' in x): return 'wish', x
    return None, x


def parse_overview(t):
    ov = {'castle': None, 'valley': None, 'sanctum': None, 'vlad_conn': None, 'vlad_lo': None, 'vlad_hi': None,
          'gehennom_lo': None, 'gehennom_hi': None, 'bones': [], 'orcus_like': []}
    i = t.find('The Dungeons of Doom: levels')
    if i < 0: return ov
    seg = t[i:]
    j = seg.find('Vanquished creatures')
    if j > 0: seg = seg[:j]
    cur = None; sect = None
    for line in seg.splitlines():
        m = re.match(r'\s*(The Dungeons of Doom|Gehennom|The Gnomish Mines|The Quest|Sokoban|Fort Ludios|Vlad\'s Tower|The Elemental Planes)\: levels? (\d+)(?: to| up to) (\d+)', line)
        if m:
            sect = m.group(1)
            if sect == 'Gehennom': ov['gehennom_lo'], ov['gehennom_hi'] = int(m.group(2)), int(m.group(3))
            if sect == "Vlad's Tower":
                a, b = int(m.group(2)), int(m.group(3)); ov['vlad_lo'], ov['vlad_hi'] = min(a, b), max(a, b)
            continue
        m = re.match(r'\s*Level (\d+):', line)
        if m: cur = int(m.group(1)); continue
        if cur is None: continue
        if sect == 'The Dungeons of Doom' and 'The castle' in line: ov['castle'] = cur
        if sect == 'Gehennom':
            if 'Valley of the Dead' in line: ov['valley'] = cur
            if "Moloch's Sanctum" in line: ov['sanctum'] = cur
            if "Stairs up to Vlad's Tower" in line: ov['vlad_conn'] = cur
            if 'Final resting place' in line: ov['bones'].append(cur)
            if re.search(r'shops?|temple', line) and sect == 'Gehennom' and cur != ov.get('valley'): ov['orcus_like'].append(cur)
    if ov['sanctum'] is None and ov['gehennom_hi'] and 'Moloch' in seg: ov['sanctum'] = ov['gehennom_hi']
    return ov


def main():
    dumpdir, xlog, out = sys.argv[1:4]
    x = {}
    for line in open(xlog, errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in r: x[(r['name'], r['starttime'])] = r
    res = {}
    for f in sorted(glob.glob(os.path.join(dumpdir, '*.txt'))):
        b = os.path.basename(f)[:-4]; name, _, start = b.rpartition('.')
        r = x.get((name, start))
        if not r: continue
        kind = kind_of(r)
        if not kind: continue
        t = open(f, errors='replace').read()
        ev = []
        i = t.find('Major events:')
        if i >= 0:
            seg = t[i:]; j = seg.find('\n\n'); seg = seg[:j if j > 0 else None]
            for line in seg.splitlines()[1:]:
                m = re.match(r'\s*(\d+): (.*)', line)
                if m:
                    tag, info = tag_event(m.group(2).strip())
                    if tag: ev.append([int(m.group(1)), tag, info])
        res[name + '|' + start] = dict(
            kind=kind, name=name, start=start, role=r.get('role'), race=r.get('race'), align=r.get('align'),
            gender=r.get('gender'), turns=int(r['turns']), death=r['death'], deathlev=int(r.get('deathlev', 0) or 0),
            hp=int(r.get('hp', 0) or 0), maxhp=int(r.get('maxhp', 0) or 0), xl_end=int(r.get('maxlvl', 0) or 0),
            xplevel=int(r.get('xplevel', 0) or 0) if r.get('xplevel') else None, ov=parse_overview(t), ev=ev)
    json.dump(res, open(out, 'w'))
    print(len(res), 'games;', sum(1 for g in res.values() if any(e[1] == 'entered_gehennom' for e in g['ev'])), 'entered Gehennom')


if __name__ == '__main__':
    main()
