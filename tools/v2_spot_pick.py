#!/usr/bin/env python3
"""Pick detections that exist in the new (dd) message tables but not in the old raw tables, for v2_spot.py.
usage: v2_spot_pick.py OUT_SPEC.json     (on quadro)"""
import glob, json, os, random, re, sys
random.seed(11)
man = {e['id'] + '.jsonl': e for e in json.load(open(os.path.expanduser('~/nao/events/rawN/MANIFEST.json')))}
OLD = os.path.expanduser('~/nao/events/raw/'); NEW = os.path.expanduser('~/nao/events/v2/ev_dd/raw/')
KINDS = [('protection purchase', r'rewarded for thy devotion', r'rewarded for thy devotion'),
         ('altar converted', r'You feel the power of .* increase', r'power of .* increase'),
         ('holy water made', r'potions? on the altar glows? light blue', r'on the altar glows? light blue'),
         ('life saving used', r'^Your medallion (?:begins to glow|feels warm)', r'medallion (?:begins to glow|feels warm)'),
         ('polypile shudder', r'shuddering vibrations', r'shuddering vibrations'),
         ('wish prompt', r'For what do you wish', r'For what do you wish'),
         ('marker write prompt', r'What type of (?:scroll|spellbook) do you want to write', r'want to write'),
         ('sacrifice consumed', r'Your sacrifice is consumed', r'sacrifice is consumed')]
cand = {k[0]: {'tty': [], 'curses': []} for k in KINDS}
for f in glob.glob(NEW + '*.jsonl'):
    name = os.path.basename(f); e = man[name]
    try: oldtxt = open(OLD + name).read()
    except OSError: continue
    for l in open(f):
        r = json.loads(l)
        if r.get('k') != 'm' or r['t'] is None: continue
        for lab, rx, screen in KINDS:
            if re.search(rx, r['x']):
                if ('"t":%d,' % r['t']) in oldtxt and re.search(rx, ''.join(re.findall(r'"t":%d,"x":"[^"]*"' % r['t'], oldtxt))):
                    continue
                cand[lab][e['layout_class']].append(dict(piece=name[:-6], layout=e['layout_class'], t=r['t'], phrase=screen, label=lab + ' (new, absent from old table)'))
spec = []
for lab in cand:
    for lay, n in (('tty', 1), ('curses', 1)):
        c = cand[lab][lay]
        spec += random.sample(c, min(n, len(c)))
json.dump(spec, open(sys.argv[1], 'w'), indent=1)
print(len(spec), {l: (len(c['tty']), len(c['curses'])) for l, c in cand.items()})
