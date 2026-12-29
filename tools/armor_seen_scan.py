#!/usr/bin/env python3
"""Armor seen, picked up and worn, and temple priests, from ybc terminal output (.tty, raw stream with
the 7777 input markers). Teleport #3956, the Wizard AC gap after job CF.

Reads the raw byte stream (no screen replay). Every event takes the turn and Dlvl last written on the
status line before it. A message written twice (screen and input marker) at one turn counts once.

Writes one JSON object per game:
  {"seed", "seen": [[T, dlvl, how, text]], "picked": [[T, dlvl, text]], "wear": [[T, text]],
   "look": [[T, text]], "priest": [[T, dlvl, kind, text]], "gold": [[T, gold]]}
  how = "here" (You see here) or "pile" (a Things that are here list); look = a farlook answer
  that starts with the armor glyph '['.

usage: armor_seen_scan.py OUT.jsonl file.tty ...
"""
import json, os, re, sys

TREX = re.compile(r'T:(\d+)')
DLVL = re.compile(r'Dlvl:(\d+)')
GOLD = re.compile(r'\$:(\d+)')
SEE = re.compile(r'You see here (.+?)\.(?=\x1b|\x07| |-|$)')
PILE = re.compile(r'(?:Other t|T)hings that are here:(.*?)--More--', re.S)
PILEITEM = re.compile(r'\x1b\[K ?([^\x1b\x07]+)')
PICK = re.compile(r'(?:\x1b\[H|\x07)([a-zA-Z]) - ([^\x1b\x07]+?)\.(?=\x1b|\x07|  |$)')
WEAR = re.compile(r'You are now wearing ([^\x1b\x07]+?)\.')
LOOK = re.compile(r'\x07\[\s{2,}([^\x1b\x07]+)')
PRIEST = [('intone', re.compile(r'([A-Z][^\x1b\x07]{0,60}?) intones:')),
          ('ask', re.compile(r'asks you for a contribution')),
          ('offer', re.compile(r'How much will you offer \(suggested: (\d+) or (\d+)\)')),
          ('reward', re.compile(r'Thou hast been rewarded for thy devotion|Thy selfless generosity|'
                                r'Thou art indeed a pious individual|I thank thee for thy contribution|'
                                r'Cheapskate|Thou shalt regret thine action'))]


def scan(path):
    raw = open(path, 'rb').read().decode('latin-1')
    marks = []   # (pos, kind, value)
    for rx, k in ((TREX, 'T'), (DLVL, 'D'), (GOLD, 'G')):
        for m in rx.finditer(raw): marks.append((m.start(), k, int(m.group(1))))
    marks.sort()
    import bisect
    pos = [p for p, _, _ in marks]
    # running state per mark index
    state = []; T = D = G = 0
    for _, k, v in marks:
        if k == 'T': T = v
        elif k == 'D': D = v
        else: G = v
        state.append((T, D, G))

    def at(p):
        i = bisect.bisect_right(pos, p) - 1
        return state[i] if i >= 0 else (0, 0, 0)

    seen = set(); picked = set(); wear = set(); look = set(); priest = set()
    for m in SEE.finditer(raw):
        T, D, _ = at(m.start()); seen.add((T, D, 'here', m.group(1).strip()))
    for m in PILE.finditer(raw):
        T, D, _ = at(m.start())
        for it in PILEITEM.findall(m.group(1)):
            it = it.strip()
            if it and it != '--More--': seen.add((T, D, 'pile', it))
    for m in PICK.finditer(raw):
        T, D, _ = at(m.start()); picked.add((T, D, m.group(2).strip()))
    for m in WEAR.finditer(raw):
        T, _, _ = at(m.start()); wear.add((T, m.group(1).strip()))
    for m in LOOK.finditer(raw):
        T, _, _ = at(m.start()); look.add((T, m.group(1).strip()))
    for k, rx in PRIEST:
        for m in rx.finditer(raw):
            T, D, _ = at(m.start()); priest.add((T, D, k, m.group(0)[:80]))
    gold = []
    last = None
    for (p, k, v), (T, D, G) in zip(marks, state):
        if k == 'G' and G != last: gold.append([T, G]); last = G
    seed = os.path.basename(path).split('.')[0]
    return {'seed': int(seed) if seed.isdigit() else seed,
            'seen': sorted(seen), 'picked': sorted(picked), 'wear': sorted(wear),
            'look': sorted(look), 'priest': sorted(priest), 'gold': gold}


def main():
    with open(sys.argv[1], 'w') as out:
        for p in sys.argv[2:]:
            out.write(json.dumps(scan(p)) + '\n')


if __name__ == '__main__':
    main()
