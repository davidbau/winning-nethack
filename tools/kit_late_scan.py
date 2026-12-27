#!/usr/bin/env python3
"""Late kit scan for the chapter on speed, resistances and escape tools.
Run on quadro from a directory holding rawn.py (e.g. ~/nao/events/kitmile): python3 kit_late_scan.py OUT.json
Dumplogs (~/nao/dumplogs, DUMPLOGS env) and xlog (~/nao/xlog500.txt) give: bribed demon princes with amounts,
averted deaths (life saving) with the cause, wands at the end of the game.
rawN message records give: what a scroll of charging was read on (the message after 'What do you want to charge?')."""
import glob, json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn
DUMP = os.path.expanduser(os.environ.get('DUMPLOGS', '~/nao/dumplogs'))
xl = {(r['name'], r['starttime']): r for r in rawn.load_xlog()}
out = {'dump': {}, 'charge': []}
for f in glob.glob(os.path.join(DUMP, '*.txt')):
    name, st = os.path.basename(f)[:-4].rsplit('.', 1)
    r = xl.get((name, st))
    if not r: continue
    g = rawn.group_of(r)
    if g == 'ordinary': continue
    t = open(f, errors='replace').read()
    major = t[t.index('Major events'):] if 'Major events' in t else ''
    inv = ''
    if '\nInventory:' in t:
        keep = []
        for l in t.split('\nInventory:\n', 1)[1].split('\n'):
            if l.strip() and not l.startswith(' '): break
            keep.append(l)
        inv = '\n'.join(keep)
    out['dump'][name + '.' + st] = dict(
        group=g, role=r.get('role'), turns=int(r['turns']), death=r.get('death'),
        has_major=bool(major), has_inv=bool(inv),
        bribes=[(int(a), b, int(c)) for a, b, c in re.findall(r'^(\d+): bribed ([A-Za-z\' ]+?) with (\d+) zorkmids? for safe passage', major, re.M)],
        averted=[(int(a), b) for a, b in re.findall(r'^(\d+): averted death \(([^)\n]*)\)', major, re.M)],
        lsamulet=bool(re.search(r'amulet of life saving', inv)),
        wands=re.findall(r'wand of (death|teleportation|digging|sleep|create monster|cancellation|polymorph|speed monster|striking|fire|cold|lightning|slow monster)', inv),
        conflict=bool(re.search(r'ring of conflict', inv)))
for e in rawn.iter_pieces(group=('ascended', 'near')):
    last = None
    msgs = list(rawn.iter_messages(e['id']))
    for i, m in enumerate(msgs):
        if 'What do you want to charge?' in m.get('x', ''):
            nxt = [(x.get('x') or '')[:110] for x in msgs[i + 1:i + 5]]
            out['charge'].append(dict(id=e['id'], group=e['group'], t=m.get('t'), next=nxt))
json.dump(out, open(sys.argv[1], 'w'))
print(len(out['dump']), len(out['charge']))
