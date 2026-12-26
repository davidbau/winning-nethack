#!/usr/bin/env python3
"""Scan the cohort message tables (rawN) for the first time each kit item or event appears.
Writes ~/nao/events/kitmile/events.json: {piece id: {header fields, 'ev': {row: [events]}}}.
Run on quadro from ~/nao/events/kitmile (needs rawn.py next to it; RAWN env var overrides the directory).

Rule (the user's): an item counts from the first record where it appears in the pack under its IDENTIFIED name:
  - a pickup / wield / wear message or an inventory or prompt menu line of the form '<letter> - <item>'
    (the pickup MENU body is not in the tables, so floor items never carry a letter; 'Things that are here'
    and 'You see here' lines have no letter either);
  - '(for sale' and '(unpaid' items are skipped (not owned yet).
Unidentified items ('a clear wand') never match, so nothing is back-dated.
Effect rows use the game's own message (polyself.c, eat.c, do_wear.c, potion.c, read.c).
Each event carries t (turn), d (Dlvl), xl, and s (the record text, cut to 160 characters)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn

OUT = os.path.expanduser('~/nao/events/kitmile')
LET = r"(?<![A-Za-z0-9'])[a-zA-Z] - (?:[A-Za-z0-9+\-]+ ){0,6}?"


def pack(names):
    return re.compile(LET + '(?:' + names + r')\b')


GIANTS = r'(?:giant|stone giant|hill giant|fire giant|frost giant|storm giant)'
ROWS = {
    # in-pack rows (identified name, letter-prefixed)
    'uhorn': pack(r'unicorn horns?'),
    'steth': pack(r'stethoscopes?'),
    'charge_pack': pack(r'scrolls? of charging'),
    'lizard': pack(r'lizard corpses?'),
    'wdeath': pack(r'wands? of death'),
    'wtele': pack(r'wands? of teleportation'),
    'lifesave': pack(r'amulets? of life saving'),
    'conflict': pack(r'rings? of conflict'),
    'refl_pack': pack(r'amulets? of reflection|shields? of reflection|silver dragon scale mail|silver dragon scales'),
    'mr_pack': pack(r'cloaks? of magic resistance|gray dragon scale mail|gray dragon scales'),
    'speed_pack': pack(r'speed boots|blue dragon scale mail|blue dragon scales'),
    'freeact': pack(r'rings? of free action'),
    # effect rows
    'charge_read': re.compile(r'What do you want to charge\?|This is a charging scroll'),
    'giant': re.compile(r'You (?:begin|finish|resume|continue|start) eating (?:the |an? )?' + GIANTS + r' corpse'),
    'strong': re.compile(r'You feel strong!'),
    'poly_turn': re.compile(r'You turn into (?:an? |the )?(?!stone|a green slime)'),
    'poly_new': re.compile(r'You feel like a new (?:man|woman|elf|dwarf|gnome|orc|human|female|male)[a-z ]*!'),
    'speed_msg': re.compile(r'You feel yourself speed up|You speed up|You are suddenly moving (?:much )?faster|Your legs get new energy'),
    'refl_msg': re.compile(r'(?:amulet|shield) of reflection[^.]*\(being worn\)|silver dragon scale mail[^.]*\(being worn\)|silver dragon scales[^.]*\(being worn\)|You are now wearing [^.]*(?:amulet|shield) of reflection|You are now wearing [^.]*silver dragon scale'),
    'wear_mr_msg': re.compile(r'(?:cloak of magic resistance|gray dragon scale mail|gray dragon scales)[^.]*\(being worn\)|You are now wearing [^.]*(?:cloak of magic resistance|gray dragon scale)'),
}
PACK_ROWS = [k for k in ROWS if k.endswith('_pack') or k in ('uhorn', 'steth', 'lizard', 'wdeath', 'wtele', 'lifesave', 'conflict', 'freeact')]
KEEP = 3


def scan(piece):
    H, recs = rawn.load_piece(piece['id'])
    ev = {k: [] for k in ROWS}
    for r in recs:
        if r['k'] != 'm' or r.get('t') is None:
            continue
        x = r['x']
        for k, rx in ROWS.items():
            if len(ev[k]) >= KEEP:
                continue
            m = rx.search(x)
            if not m:
                continue
            if k in PACK_ROWS and re.search(r'\((?:for sale|unpaid)', x[m.end():m.end() + 70]):
                continue
            ev[k].append(dict(t=r['t'], d=r.get('d'), xl=r.get('xl'), s=x[:160], m=m.group(0)[:80]))
    return dict(id=piece['id'], group=piece['group'], game=piece['game'], role=piece['role'], first_T=piece['first_T'],
                last_T=piece['last_T'], game_turns=piece.get('game_turns'), death=piece.get('death'),
                layout=piece['layout_class'], n_msgs=piece['n_msgs'], ev=ev)


def main():
    os.makedirs(OUT, exist_ok=True)
    out = {}
    pieces = list(rawn.iter_pieces(group=('ascended', 'near'), layouts=('tty', 'curses'), status_ok=True))
    for n, p in enumerate(pieces):
        out[p['id']] = scan(p)
        if n % 100 == 0:
            print(n, len(pieces), flush=True)
    json.dump(out, open(os.path.join(OUT, 'events.json'), 'w'))
    c = {k: sum(len(v['ev'][k]) > 0 for v in out.values()) for k in ROWS}
    print('pieces', len(out), c)


if __name__ == '__main__':
    main()
