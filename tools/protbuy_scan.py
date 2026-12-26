#!/usr/bin/env python3
"""Scan the cohort message tables (rawN) for temple and priest-donation events.
Writes ~/nao/events/protbuy/events.json: {piece id: {...header fields, 'ev': [events]}}.
Events (all carry t=turn, d=dlvl, xl, g=gold on the status line):
  enter   'Pilgrim, you enter a sacred/desecrated place!'            (kind enter_sacred / enter_desecrated)
  mood    'You experience a sense of peace' / 'have a (strange) forbidding feeling'   (peace / forbidding / strange)
  ask     'asks you for a contribution for the temple'
  offer   'How much will you offer (suggested: S or S2)?' with the typed amount, outcome tier from the reply
Run on quadro:  python3 protbuy_scan.py   (RAWN env var overrides the directory).
Priest texts: nethack-c/upstream/src/priest.c priest_talk: tiers by offer against suggested S*quan:
  offer < S: 'Cheapskate' (or 'I thank thee' if you have no gold left to be cheap with)
  S <= offer < 2S: 'Thou art indeed a pious individual' + 'I bestow upon thee a blessing' (clairvoyance)
  2S <= offer < 3S: protection: 'Thou hast been rewarded for thy devotion' if u.ublessed rose, else
                    'Thy selfless generosity is deeply appreciated'
  offer >= 3S: 'Thy selfless generosity is deeply appreciated' (never protection)
The prompt shows S*quan and 2*S*quan, so the protection window is [sug2, 1.5*sug2)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn

OUT = os.path.expanduser('~/nao/events/protbuy')
R_OFFER = re.compile(r'How much will you offer(?: \(suggested: (\d+) or (\d+)\))?\?\s*(\d*)')
R_ENTER = re.compile(r'Pilgrim, you enter a (sacred|desecrated) place')
R_MOOD = re.compile(r'You (?:experience (?:a|an unusual) sense of peace|have a(?:n? strange)? forbidding feeling)')
R_ASK = re.compile(r'asks you for a contribution for the temple')
TIERS = [('protection', re.compile(r'Thou hast been rewarded for thy devotion')),
         ('selfless', re.compile(r'Thy selfless generosity is deeply appreciated')),
         ('pious', re.compile(r'Thou art indeed a pious individual|I bestow upon thee a blessing')),
         ('cheapskate', re.compile(r'Cheapskate')),
         ('thanks', re.compile(r'I thank thee for thy contribution')),
         ('regret', re.compile(r'Thou shalt regret thine action'))]


def scan(piece):
    H, recs = rawn.load_piece(piece['id'])
    M = [r for r in recs if r['k'] == 'm' and r.get('t') is not None]
    ev = []
    skip = -1
    for i, r in enumerate(M):
        x = r['x']
        base = dict(t=r['t'], d=r.get('d'), xl=r.get('xl'), g=r.get('g'))
        m = R_ENTER.search(x)
        if m:
            ev.append(dict(base, k='enter', what=m.group(1))); continue
        m = R_MOOD.search(x)
        if m:
            ev.append(dict(base, k='mood', what='peace' if 'peace' in x else ('strange' if 'strange' in x else 'forbidding'))); continue
        if R_ASK.search(x):
            ev.append(dict(base, k='ask')); continue
        m = R_OFFER.search(x)
        if not m or i <= skip:
            continue
        j = i; offer = m.group(3); sug = (m.group(1), m.group(2))
        while j + 1 < len(M) and R_OFFER.search(M[j + 1]['x']) and abs(M[j + 1]['t'] - r['t']) <= 2:
            j += 1; mm = R_OFFER.search(M[j]['x'])
            if mm.group(3): offer = mm.group(3)
            if mm.group(1): sug = (mm.group(1), mm.group(2))
        skip = j
        if not sug[0]:
            continue
        tier = None
        for k in range(j, min(len(M), j + 30)):
            if abs(M[k]['t'] - r['t']) > 5: break
            for tn, rx in TIERS:
                if rx.search(M[k]['x']): tier = tn; break
            if tier: break
        ev.append(dict(base, k='offer', s1=int(sug[0]), s2=int(sug[1]), offer=int(offer) if offer else None, tier=tier))
    return dict(id=piece['id'], group=piece['group'], game=piece['game'], role=piece['role'], first_T=piece['first_T'],
                last_T=piece['last_T'], game_turns=piece.get('game_turns'), death=piece.get('death'),
                layout=piece['layout_class'], n_msgs=piece['n_msgs'], ev=ev)


def main():
    os.makedirs(OUT, exist_ok=True)
    out = {}
    pieces = [p for p in rawn.iter_pieces(group=('ascended', 'near'), layouts=('tty', 'curses'), status_ok=True)]
    for n, p in enumerate(pieces):
        out[p['id']] = scan(p)
        if n % 200 == 0: print(n, len(pieces), flush=True)
    json.dump(out, open(os.path.join(OUT, 'events.json'), 'w'))
    c = sum(len([e for e in v['ev'] if e['k'] == 'offer']) for v in out.values())
    print('pieces', len(out), 'offers', c)


if __name__ == '__main__':
    main()
