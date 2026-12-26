#!/usr/bin/env python3
"""Parse every NAO dumplog: role, kind, final attributes, skills, wielded weapon, worn kit.

usage: kitskills_dump.py DUMPLOG_DIR XLOG OUT_JSON
kind: ascended / near (Medusa killed, Gehennom entered or maxlvl>=20, not ascended).
"""
import glob, json, os, re, sys, collections
dd, xlog, outf = sys.argv[1:4]
X = {}
for line in open(xlog, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: X[(r['name'], r['starttime'])] = r
ROLES = ['Archeologist', 'Barbarian', 'Caveman', 'Cavewoman', 'Healer', 'Knight', 'Monk', 'Priest', 'Priestess', 'Rogue', 'Ranger',
         'Samurai', 'Tourist', 'Valkyrie', 'Wizard']
def kind_of(r):
    a = r.get('achieveX', '')
    if r['death'] == 'ascended': return 'ascended'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20: return 'near'
    return None
rows = []
for f in sorted(glob.glob(os.path.join(dd, '*.txt'))):
    b = os.path.basename(f)[:-4]; name, st = b.rsplit('.', 1)
    r = X.get((name, st))
    if not r: continue
    k = kind_of(r)
    if not k: continue
    t = open(f, errors='replace').read()
    m = re.search(r'^(\S+), (\w+) (\w+) (\w+) (\w+)\s+(\w+)\s*$', t, re.M)
    hdr = re.search(r'^[^\n]*, (lawful|neutral|chaotic) (male|female) (human|elf|dwarf|gnome|orc) ([A-Za-z]+)', t, re.M)
    role = r.get('role'); 
    row = dict(name=name, start=st, kind=k, role=role, race=r.get('race'), align=r.get('align'), turns=int(r['turns']))
    mm = re.search(r'Final Attributes:\n(.*?)\n\n', t, re.S)
    row['attrs'] = [l.strip() for l in mm.group(1).split('\n')] if mm else []
    mm = re.search(r'Final Status:\n(.*?)\n\n', t, re.S)
    row['status'] = [l.strip() for l in mm.group(1).split('\n')] if mm else []
    mm = re.search(r'\nSkills:\n(.*?)\n\n', t, re.S)
    sk = {}
    if mm:
        for l in mm.group(1).split('\n'):
            q = re.match(r'\s+(.*?)\s+\[(\w[\w ]*)\]', l)
            if q: sk[q.group(1)] = q.group(2)
    row['skills'] = sk
    mm = re.search(r'\nInventory:\n(.*?)\n\n(?:Contents|\S)', t, re.S)
    inv = []
    if mm:
        for l in mm.group(1).split('\n'):
            q = re.match(r'\s+([A-Za-z]) - (.*)$', l)
            if q: inv.append(q.group(2).strip())
    row['inv'] = inv
    ev = re.search(r'Major events:\n(.*?)\n\n', t, re.S)
    row['events'] = [l.strip() for l in ev.group(1).split('\n')[1:]] if ev else []
    rows.append(row)
json.dump(rows, open(outf, 'w'))
print(len(rows), collections.Counter(r['kind'] for r in rows))
