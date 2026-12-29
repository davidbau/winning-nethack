#!/usr/bin/env python3
"""Wizard spell use before 10k turns, from spell_scan.py output (teleport #3956): strong humans, ordinary humans,
ybc.  Counts only.

- Coverage: turns before 10k seen in each piece (gaps between messages capped at 500, as in hunger_nao.py).
- Casts: C records with a Pw drop (drop 0 = menu cancelled or nothing spent: not a cast). The spell is read from
  the messages near the cast (same turn to 2 turns on, within 12 records either side): force bolt ("The spell
  hits/misses", "Boing!", or a 5-point drop with "In what direction?"), magic missile, sleep, healing
  ("You feel better"), failed ("You fail to cast the spell correctly"); otherwise "other level N" from the drop
  (5 Pw per spell level).
- Fights: hero-attack and monster-attack messages grouped per monster name, a gap of 8 turns or more ends one.
  Hero attacks: melee ("You hit/miss/smite/strike/bash/kick the X"), spell ("The spell hits/misses the X",
  "Boing!" goes to the hero's latest target), other (thrown or fired: "The dagger hits the X", ...).  A kill
  ("You kill/destroy the X!") goes to the hero's last attack on that monster within 2 turns.  Danger = the
  monster's difficulty (data/monster-difficulty.json): 0-2, 3-5, 6+, and "at or above the hero's XL".
- Energy: Pw and Pw/max at each cast; Pw at each melee swing (a swing with Pw >= 5 could have been a force bolt).
- Deaths before 10k (DEATHS json: piece id -> death turn): the hero's attacks in the last 20 turns before the
  death, the Pw at the last of them, and whether any was a spell.
usage: spell_analyze.py OUT.json [--deaths DEATHS.json] COHORT=SCANDIR[:IDLIST] ..."""
import json, os, re, sys, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
DIFF = json.load(open(os.path.join(HERE, '..', 'data', 'monster-difficulty.json')))
TMAX = 10000
ART = r'(?:the |an? |your )?'
MELEE = re.compile(r'^You (?:hit|miss|smite|strike|bash|kick|thrust|pummel|bite|butt) ' + ART + r'(?P<m>[a-zA-Z][a-zA-Z \-\']*?)[.!]?$')
SPELL = re.compile(r'^The spell (?:hits|misses) ' + ART + r'(?P<m>[a-zA-Z][a-zA-Z \-\']*?)[.!]?$')
OTHER = re.compile(r'^The (?:[a-z][a-z \-]*?)(?:dagger|arrow|dart|knife|shuriken|stone|rock|bolt|spear|bullet|missile) (?:hits|misses) ' + ART + r'(?P<m>[a-zA-Z][a-zA-Z \-\']*?)[.!]?$')
KILL = re.compile(r'^You (?:kill|destroy) ' + ART + r'(?P<m>[a-zA-Z][a-zA-Z \-\']*?)!?$')
MATK = re.compile(r'^The (?P<m>[a-zA-Z][a-zA-Z \-\']*?) (?:hits|bites|misses|claws|stings|kicks|butts|touches|thrusts|swings|strikes|smites|grabs|bumps|kisses|charges|wildly misses|pretends to be friendly)(?: you)?[.!]$')
BOING = re.compile(r'^Boing!')
FB = re.compile(r'The spell (?:hits|misses)|Boing!')


def norm(m):
    m = m.strip().lower()
    m = re.sub(r'^(?:invisible |poor |tame |peaceful )', '', m)
    return m


def diff_of(m):
    d = DIFF.get(m)
    return d['difficulty'] if d else None


def piece(path):
    recs = [json.loads(l) for l in open(path)][1:]
    out = {'turns': 0, 'casts': collections.Counter(), 'cast_pw': [], 'fights': [], 'melee_pw': collections.Counter(), 'atk': []}
    ms = [(i, r) for i, r in enumerate(recs) if r['k'] == 'm' and r['t'] is not None and r['t'] < TMAX]
    for (i, a), (j, b) in zip(ms, ms[1:]):
        if b['t'] > a['t']: out['turns'] += min(b['t'] - a['t'], 500)
    # casts
    for i, r in enumerate(recs):
        if r['k'] != 'C' or r['t'] is None or r['t'] >= TMAX or not r['drop']: continue
        near = [q['x'] for q in recs[max(0, i - 12):i + 12] if q['k'] == 'm' and q['t'] is not None and r['t'] <= q['t'] <= r['t'] + 2]
        txt = '  '.join(near); d = r['drop']
        if 'fail to cast the spell correctly' in txt: k = 'failed'
        elif FB.search(txt) or (d == 5 and 'In what direction?' in txt): k = 'force bolt'
        elif 'magic missile' in txt: k = 'magic missile'
        elif 'sleep ray' in txt: k = 'sleep'
        elif re.search(r'You feel (?:much )?better', txt) and d == 5: k = 'healing'
        else: k = 'other level %d' % max(1, round(d / 5))
        out['casts'][k] += 1
        if r['pw'] is not None and r['pwm']: out['cast_pw'].append([k, r['pw'], r['pwm']])
    # fights
    open_f = {}; last_target = None
    def close(m):
        f = open_f.pop(m); out['fights'].append(f)
    for i, r in ms:
        t = r['t']; x = r['x']
        for m in [m for m, f in open_f.items() if t - f['end'] >= 8]: close(m)
        kind = None
        for rx, kd in ((MELEE, 'melee'), (SPELL, 'spell'), (OTHER, 'other')):
            mm = rx.match(x)
            if mm: kind = kd; name = norm(mm.group('m')); break
        if not kind and BOING.match(x) and last_target: kind = 'spell'; name = last_target
        km = KILL.match(x); am = MATK.match(x)
        if kind:
            if name in ('it', 'you'): continue
            f = open_f.setdefault(name, {'m': name, 'diff': diff_of(name), 'xl': r['xl'], 'start': t, 'end': t, 'melee': 0, 'spell': 0, 'other': 0,
                                         'monatk': 0, 'killed': None, 'last': None, 'pw0': r['pw'], 'pwm0': r['pwm'], 'melee_pw5': 0})
            f[kind] += 1; f['end'] = t; f['last'] = (kind, t); last_target = name
            out['atk'].append((t, kind, r['pw'], r['pwm'], r['hp'], r['mhp']))
            if kind == 'melee':
                out['melee_pw'][('pw>=5' if (r['pw'] or 0) >= 5 else 'pw<5')] += 1
                if (r['pw'] or 0) >= 5: f['melee_pw5'] += 1
        elif km:
            name = norm(km.group('m'))
            f = open_f.get(name)
            if f:
                f['killed'] = f['last'][0] if f['last'] and t - f['last'][1] <= 2 else 'unclear'
                f['end'] = t; close(name)
        elif am:
            name = norm(am.group('m'))
            if name in DIFF:
                f = open_f.setdefault(name, {'m': name, 'diff': diff_of(name), 'xl': r['xl'], 'start': t, 'end': t, 'melee': 0, 'spell': 0, 'other': 0,
                                             'monatk': 0, 'killed': None, 'last': None, 'pw0': r['pw'], 'pwm0': r['pwm'], 'melee_pw5': 0})
                f['monatk'] += 1; f['end'] = t
    for m in list(open_f): close(m)
    for f in out['fights']: f.pop('last', None)
    return out


def band(d):
    return 'unknown' if d is None else '0-2' if d <= 2 else '3-5' if d <= 5 else '6+'


def main():
    outp = sys.argv[1]; args = sys.argv[2:]
    deaths = {}
    if args[0] == '--deaths': deaths = json.load(open(args[1])); args = args[2:]
    res = {}
    for arg in args:
        coh, _, rest = arg.partition('=')
        d, _, idl = rest.partition(':')
        ids = set(l.strip() for l in open(idl)) if idl else None
        files = [f for f in glob.glob(d + '/*.jsonl') if ids is None or os.path.basename(f)[:-6] in ids]
        P = [piece(f) for f in files]
        dc = collections.Counter()
        for f, p in zip(files, P):
            dt = deaths.get(os.path.basename(f)[:-6])
            if dt is None or dt >= TMAX: continue
            last = [a for a in p['atk'] if dt - 20 <= a[0] <= dt]
            if not last:
                dc['no_attack_seen_last_20_turns'] += 1; continue
            dc['deaths_with_attacks'] += 1
            sp = sum(1 for a in last if a[1] == 'spell'); me = sum(1 for a in last if a[1] == 'melee')
            dc['spell_attacks'] += sp; dc['melee_attacks'] += me
            dc['any_spell'] += sp > 0; dc['melee_no_spell'] += me > 0 and sp == 0
            pw = last[-1][2]
            dc['last_attack_pw>=5'] += (pw or 0) >= 5
            dc['melee_no_spell_pw>=5'] += me > 0 and sp == 0 and (pw or 0) >= 5
        turns = sum(p['turns'] for p in P)
        casts = sum((p['casts'] for p in P), collections.Counter())
        pwb = collections.Counter(); pwabs = collections.Counter()
        for p in P:
            for k, pw, pwm in p['cast_pw']:
                fr = pw / pwm
                pwb[(k if k == 'force bolt' else 'other', '<25%' if fr < .25 else '25-50%' if fr < .5 else '50-75%' if fr < .75 else '75-100%')] += 1
                pwabs[(k if k == 'force bolt' else 'other', '<10' if pw < 10 else '10-19' if pw < 20 else '20-39' if pw < 40 else '40+')] += 1
        fights = [f for p in P for f in p['fights'] if f['melee'] + f['spell'] + f['other'] > 0]
        fb = collections.defaultdict(collections.Counter)
        for f in fights:
            keys = [band(f['diff'])]
            if f['diff'] is not None and f['xl'] is not None and f['diff'] >= f['xl']: keys.append('diff>=XL')
            keys.append('all')
            for k in keys:
                c = fb[k]; c['fights'] += 1
                c['with_spell'] += f['spell'] > 0; c['spell_attacks'] += f['spell']; c['melee_attacks'] += f['melee']; c['other_attacks'] += f['other']
                c['melee_only'] += f['spell'] == 0 and f['other'] == 0 and f['melee'] > 0
                c['melee_swings_pw>=5'] += f['melee_pw5']
                c['killed_by:' + str(f['killed'])] += 1
        melee_pw = sum((p['melee_pw'] for p in P), collections.Counter())
        res[coh] = {'pieces': len(P), 'turns_before_10k': turns,
                    'casts': dict(casts), 'casts_per_1000_turns': {k: round(1000 * v / turns, 2) for k, v in casts.items()} if turns else {},
                    'cast_energy_fraction': {f'{a}|{b}': v for (a, b), v in sorted(pwb.items())},
                    'cast_energy_points': {f'{a}|{b}': v for (a, b), v in sorted(pwabs.items())},
                    'fights_by_difficulty': {k: dict(v) for k, v in fb.items()},
                    'melee_swings_by_pw': dict(melee_pw), 'deaths_before_10k_last_20_turns': dict(dc),
                    'top_fight_monsters_6plus': collections.Counter(f['m'] for f in fights if band(f['diff']) == '6+').most_common(15)}
    json.dump(res, open(outp, 'w'), indent=1)
    print(json.dumps(res, indent=1)[:6000])


if __name__ == '__main__':
    main()
