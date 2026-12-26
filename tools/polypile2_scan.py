#!/usr/bin/env python3
"""Deliberate polymorph zaps at floor piles, per game, from the merged raw message tables (rawN).
Run on quadro: python3 polypile2_scan.py  -> ~/nao/events/polypile2/zaps.json
What C counts (zap.c bhito, potion.c dip): one polypile per object polymorphed by a wand or spell zap that
reaches a floor object (down, up at the stack under you, or along a beam over a pile), or by a dip into a potion
of polymorph.  No message appears when a polymorph zap changes an object, except 'You feel shuddering
vibrations' when an object is destroyed.  So a zap is recognised from:
  hard      'shuddering vibrations' within 3 turns of an 'In what direction?' prompt that follows a zap prompt;
  changed   the floor list after the zap (pick-up menu or 'Things that are here') holds item names that were
            not among the names dropped on that square just before the zap;
  known     the zap prompt offers one wand letter and that letter was last seen as a wand of polymorph.
Pile size = distinct 'You drop ...' lines at the hero's square since the last pick-up there (stacks)."""
import os, re, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn

OUT = os.path.expanduser('~/nao/events/polypile2'); os.makedirs(OUT, exist_ok=True)
ZAPQ = re.compile(r'^What do you want to zap\? \[([^\]]*?)(?: or \?\*)?\]')
DIRQ = re.compile(r'^In what direction\?')
SHUD = re.compile(r'shuddering vibrations')
DROP = re.compile(r'^You drop (.*?)\.?$')
LETS = re.compile(r'(?:^|\s\s)([A-Za-z$]) [-+] (.*?)\.(?=\s\s|$)')
LET = re.compile(r'^([A-Za-z$]) [-+] (.*?)\.?$')
PICKQ = re.compile(r'^Pick up what\?')
HERE = re.compile(r'^Things that are here:|^You (?:see|feel) here ')
CHG = re.compile(r'turns into|polymorph', re.I)
DIPPOLY = re.compile(r'into the potion of polymorph')

def expand(spec):
    out = []; i = 0
    while i < len(spec):
        if i + 2 < len(spec) and spec[i + 1] == '-':
            out += [chr(c) for c in range(ord(spec[i]), ord(spec[i + 2]) + 1)]; i += 3
        else:
            out.append(spec[i]); i += 1
    return out

STOP = {'a', 'an', 'the', 'uncursed', 'cursed', 'blessed', 'your', 'some', 'being', 'worn', 'wielded', 'in', 'hand', 'rustproof', 'fixed',
        'erodeproof', 'rusty', 'very', 'thoroughly', 'burnt', 'corroded', 'rotted', 'greased', 'poisoned', 'partly', 'eaten', 'lit', 'empty',
        'unlabeled', 'unlabelled', 'tarnished', 'cracked', 'badly', 'worn'}
def norm(s):
    s = s.lower()
    s = re.sub(r'\([^)]*\)', ' ', s); s = re.sub(r'\b(named|called) .*$', ' ', s)
    s = re.sub(r'[+-]\d+', ' ', s); s = re.sub(r'\d+', ' ', s)
    w = [x.rstrip('s') for x in re.findall(r"[a-z']+", s) if x not in STOP]
    return ' '.join(w)

def scan_piece(recs):
    """Yield zap episodes from the message records of one piece (in file order)."""
    M = [r for r in recs if r['k'] == 'm' and r.get('t') is not None]
    letter = {}       # inventory letter -> normalised name
    drops = []        # (idx, t, pos, name)
    eps = []
    n = len(M)
    for i, r in enumerate(M):
        x = r['x']; t = r['t']; pos = tuple(r['hero']) if r.get('hero') else None
        for m in LETS.finditer(x): letter[m.group(1)] = m.group(2).lower()
        nd = len(re.findall(r'You drop ', x))
        if nd and pos: drops.append((i, t, pos, r.get('loc'), nd, ' '.join(norm(a) for a in re.findall(r'You drop (.*?)(?:\.  |\.$|$)', x))))
        if DIPPOLY.search(x): eps.append(dict(kind='dip', t=t, i=i, d=r.get('d')))
        if PICKQ.match(x) and pos:
            drops = [d for d in drops if d[2] != pos or d[0] > i]    # a pick-up menu clears the square's record
        if not DIRQ.match(x): continue
        # zap prompt within the 6 previous records and 2 turns
        zq = None
        for j in range(i - 1, max(-1, i - 7), -1):
            mm = ZAPQ.match(M[j]['x'])
            if mm and t - M[j]['t'] <= 2: zq = expand(mm.group(1).replace(' ', '')); break
        if zq is None: continue
        shud = any(SHUD.search(M[j]['x']) and M[j]['t'] - t <= 3 for j in range(i + 1, min(n, i + 25)))
        loc = r.get('loc')
        near = [d for d in drops if d[3] == loc and i - d[0] <= 500 and t - d[1] <= 300]
        here = sum(d[4] for d in near if d[2] == pos)
        line = here
        if pos:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx == 0 and dy == 0: continue
                    c = sum(d[4] for d in near if d[2] != pos and any(d[2] == (pos[0] + dx * k, pos[1] + dy * k) for k in range(1, 15)))
                    line = max(line, here + c)
        dnames = {d[5] for d in near}
        # floor list after the zap
        floor = []
        for j in range(i + 1, min(n, i + 120)):
            if M[j]['t'] - t > 80: break
            if PICKQ.match(M[j]['x']) and M[j].get('hero') and tuple(M[j]['hero']) == pos:
                for k in range(j + 1, min(n, j + 60)):
                    mm = LET.match(M[k]['x'])
                    if mm: floor.append(norm(mm.group(2)))
                    elif re.match(r'^(Weapons|Armor|Scrolls|Spellbooks|Wands|Potions|Rings|Amulets|Tools|Gems|Comestibles|Coins|Iron balls|Boulders|Other|Pick up what)', M[k]['x']): continue
                    else: break
                break
        changed = len(floor) >= 2 and len([f for f in floor if f and f not in dnames]) >= 1 and bool(dnames)
        wl = [letter.get(c, '?') for c in zq]
        isp = lambda w: 'wand' in w and 'polymorph' in w
        known_single = len(zq) == 1 and isp(wl[0])
        poly_cand = any(isp(w) for w in wl)
        ev = 'hard' if shud else 'changed' if changed else 'known' if known_single else 'cand' if (poly_cand and line >= 3) else None
        eps.append(dict(kind='zap', t=t, i=i, d=r.get('d'), xl=r.get('xl'), ev=ev, poly_cand=poly_cand, nzq=len(zq),
                        here=here, line=line, floor=len(floor), shud=shud, changed=changed))
    return eps

def main():
    xl = {rawn.game_key(r): r for r in rawn.load_xlog()}
    games = collections.defaultdict(lambda: dict(pieces=[]))
    for e in rawn.iter_pieces(layouts=('tty', 'curses')):
        if not e['status_ok']: continue
        g = games[tuple(e['game'])]; g['group'] = e['group']; g['role'] = e['role']
        h, recs = rawn.load_piece(e['id'])
        eps = scan_piece(recs)
        for ep in eps: ep['piece'] = e['id']
        g['pieces'].append(dict(id=e['id'], first_T=e['first_T'], last_T=e['last_T'], eps=eps))
    out = []
    for gk, g in games.items():
        r = xl.get(gk)
        iv = sorted((p['first_T'], p['last_T']) for p in g['pieces'] if p['first_T'] is not None and p['last_T'] is not None)
        cov = 0; cur = None
        for a, b in iv:
            if cur and a <= cur[1]: cur[1] = max(cur[1], b)
            else:
                if cur: cov += cur[1] - cur[0]
                cur = [a, b]
        if cur: cov += cur[1] - cur[0]
        out.append(dict(account=gk[0], start=gk[1], group=g['group'], role=g['role'], turns=int(r['turns']) if r else None,
                        cov=cov, first_T=iv[0][0] if iv else None, intervals=iv,
                        eps=[ep for p in g['pieces'] for ep in p['eps']]))
    json.dump(out, open(OUT + '/zaps.json', 'w'))
    print(len(out), 'games', sum(len(o['eps']) for o in out), 'episodes')

if __name__ == '__main__':
    main()
