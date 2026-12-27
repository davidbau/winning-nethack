"""Pace chart: interactive page brief/interactive/pace.html from data/pace-relations.json
(tools/v3_pace_scan.py -> tools/pace_relations.py).  Any of turn, XL and deepest Dlvl across; deepest Dlvl, AC, max HP, XL
or turn up; ascenders, average play and games of 5,000+ turns as checkboxes; optional Gaussian smoothing."""
import json
d = json.load(open('data/pace-relations.json'))
t = open('tools/pace_template.html').read()
open('brief/interactive/pace.html', 'w').write(t.replace('/*DATA*/null', json.dumps({'groups': d['groups']}, separators=(',', ':'))))
