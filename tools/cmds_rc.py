#!/usr/bin/env python3
"""rc-file option stats by account outcome. usage: cmds_rc.py RCDIR"""
import sys, os, re, json, collections
sys.path.insert(0, os.path.dirname(__file__))
import cohort_util
rows = cohort_util.load(os.path.join(os.path.dirname(__file__), '..', 'data', 'xlogfile.nh500'))
allrows = {}
for line in open(os.path.join(os.path.dirname(__file__), '..', 'data', 'xlogfile.nh500'), errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r and 'turns' in r: allrows.setdefault(r['name'], []).append(r)
def kind(name):
    g = allrows.get(name, [])
    if any(r['death'] == 'ascended' for r in g): return 'ascender'
    big = [r for r in g if int(r['turns']) >= 1000]
    if any(('Medusa' in r.get('achieveX', '') or 'killed Medusa' in r.get('achieve', '') or int(r.get('maxlvl', 0) or 0) >= 25) for r in big): return 'near'
    return 'other' if len(big) >= 3 else 'few'
OPT = ['autopickup', 'pickup_types', 'pickup_burden', 'autoopen', 'autodig', 'safe_pet', 'safe_wait', 'travel', 'number_pad', 'runmode',
       'mention_walls', 'verbose', 'showexp', 'showscore', 'time', 'hilite_pet', 'whatis_coord', 'whatis_filter', 'force_invmenu', 'menucolors',
       'msg_window', 'autoquiver', 'sortloot', 'paranoid_confirmation', 'disclose', 'dumplog', 'autodescribe', 'pile_limit', 'hilite_pile', 'color', 'lit_corridor', 'dark_room', 'implicit_uncursed', 'mention_decor', 'rest_on_space', 'pushweapon', 'fixinv', 'bones', 'checkpoint', 'sparkle', 'confirm', 'query_menu', 'use_inverse', 'hitpointbar', 'status_updates', 'verbose', 'cmdassist', 'help', 'tombstone']
def parse(path):
    on = {}; lines = []
    for ln in open(path, errors='replace'):
        s = ln.strip()
        if not s or s.startswith('#'): continue
        lines.append(s)
        if s.upper().startswith('OPTIONS='):
            for item in re.split(r',(?![^{]*})', s[8:]):
                item = item.strip()
                if not item: continue
                neg = item.startswith('!') or item.startswith('no') and item[2:] in OPT
                nm = item.lstrip('!').split(':', 1)[0]
                val = item.split(':', 1)[1] if ':' in item else None
                if item.startswith('no') and item[2:].split(':')[0] in OPT: nm = item[2:].split(':')[0]
                on[nm] = ('off' if neg else (val if val is not None else 'on'))
    return on, lines
if __name__ == '__main__':
    d = sys.argv[1]
    per = collections.defaultdict(list)
    for f in sorted(os.listdir(d)):
        if not f.endswith('.nh500rc'): continue
        nm = f[:-8]; k = kind(nm)
        on, lines = parse(os.path.join(d, f))
        per[k].append((nm, on, lines))
    print({k: len(v) for k, v in per.items()})
    out = {}
    for o in OPT + ['MSGTYPE', 'MENUCOLOR', 'autopickup_exception', 'BIND']:
        row = {}
        for k, v in per.items():
            if o in ('MSGTYPE', 'MENUCOLOR', 'autopickup_exception', 'BIND'):
                c = sum(1 for nm, on, lines in v if any(l.upper().startswith(o.upper()) or (o == 'autopickup_exception' and 'autopickup_exception' in l) for l in lines))
            else:
                c = sum(1 for nm, on, lines in v if on.get(o) not in (None, 'off'))
            row[k] = [c, len(v)]
        out[o] = row
    json.dump({'n': {k: len(v) for k, v in per.items()}, 'opts': out, 'detail': {k: [nm for nm, _, _ in v] for k, v in per.items()}}, open(os.path.join(os.path.dirname(__file__), '..', 'data', 'cmds-rc.json'), 'w'), indent=1)
    for o, row in out.items():
        print('%-22s' % o, '  '.join('%s %d/%d' % (k, *row[k]) for k in ('ascender', 'near', 'other', 'few') if k in row))
