#!/usr/bin/env python3
"""Pace scan: status checkpoints every 500 turns from 500 to 30,000, one json line per game piece.

  v3_pace_scan.py plan XLOG LAYOUTS TTYREC_DIR RAWN_DIR[,RAWN_DIR...] OUT_PLAN.json
      Choose the pieces: every ttyrec (or .bz2) in TTYREC_DIR whose name NAME-STARTTIME[-DATE].ttyrec is an xlog game (the
      later pieces of a game carry a date suffix; only a piece whose first T is 300 or less counts as recorded from the start) and whose game is 'ascended' or 'ordinary' (tools/rawn.group_of's definition; 'near' is not scanned).
      Reader per piece: layout 'tty', 'tty3' or 'small' in LAYOUTS (quadro ~/nao/events/sizeaudit/layouts.json) -> the ttyrec bytes;
      anything else -> the rawN message table of the piece if one exists in RAWN_DIR (the curses and odd-size pieces
      the v2 analysis used), else the piece is left out and counted in the plan's 'skipped'.
  v3_pace_scan.py scan OUT.jsonl PLAN.json SHARD NSHARD
      Scan the pieces i with i % NSHARD == SHARD.  Resumable: pieces already in OUT.jsonl are skipped.  Read-only
      on the ttyrecs.  Run the shards one process each; this script does not fork.

Reader and regex follow v2_early_scan.py: the status fields T:, Dlvl:, Xp:, AC:, HP:n(m) Pw are matched in the screen
text (escape sequences replaced by '|'), the first status line with T in [c, c+150) gives the checkpoint c, and a T
that jumps backwards or more than 3000 forward is a misread and is ignored.  Differences from v2_early_scan:
every piece is scanned wherever it starts (first_T is recorded; the aggregator uses first_T <= 300 as 'recorded from the
start'), and a T that disagrees with the running T is ignored unless eight consistent values in a row follow it, and the scan stops at turn 30,150.
A tty status line repaints only the fields that changed, so '(maxHP)' is seen when its field is repainted (after HP:n or
before Pw:), not on every line; a stale max is raised to HP when HP exceeds it.
Per piece: file, first_T, last_T, ck = {c: [Xp, Dlvl, HP, maxHP, AC, maxDlvl so far]} (None for a field not yet shown).
"""
import bz2, json, os, re, struct, sys

CK = list(range(500, 30001, 500))
ESC = re.compile(rb'\x1b\[[0-9;?]*[A-Za-z]|\x1b[()][A-Z0-9]|\x1b[=>78]|[\x0e\x0f\x08]')
RX = re.compile(rb'(?P<T> T:(?P<Tn>\d+))|(?P<D>Dlvl:(?P<Dn>\d+))|(?P<X>Xp:(?P<Xn>\d+))|(?P<A>AC:(?P<An>-?\d+))'
                rb'|(?P<H>HP:(?P<Hn>\d+)(?:\|*\((?P<H2>\d+)\))?)|(?P<M>\((?P<Mn>\d+)\)[ |]*Pw:)')
END = (b'You die...', b'Do you want your possessions identified', b'You ascend to the status', b'You escaped the dungeon')
TAIL = 300          # bytes of screen text carried between chunks so a status field is not cut in two
CHUNK = 4 << 20


class Tracker:
    def __init__(self):
        self.T = self.D = self.Xp = self.AC = self.HP = self.MHP = None
        self.first_T = None; self.maxD = 0; self.ck = {}; self.bad = []

    def feed(self, text, limit):
        """Run the status regex over text, handling only matches that start before limit.  Returns True when the
        scan is finished (T is past the last checkpoint)."""
        for m in RX.finditer(text):
            if m.start() >= limit:
                break
            if m.group('T'):
                n = int(m.group('Tn'))
                if self.T is None:
                    self.T = n; self.first_T = n
                elif self.T <= n <= self.T + 3000:
                    self.T = n; self.bad = []
                else:
                    # a misread digit, unless several consistent values in a row say the screen really moved here
                    self.bad = self.bad + [n] if self.bad and self.bad[-1] <= n <= self.bad[-1] + 3000 else [n]
                    if len(self.bad) < 8:
                        continue
                    self.T = n; self.bad = []
                for c in CK:
                    if self.T >= c and c not in self.ck and self.T < c + 150:
                        self.ck[c] = [self.Xp, self.D, self.HP, self.MHP, self.AC, self.maxD]
                if self.T >= CK[-1] + 150:
                    return True
            elif m.group('D'):
                n = int(m.group('Dn'))
                if 1 <= n <= 60:
                    self.D = n; self.maxD = max(self.maxD, n)
            elif m.group('X'): self.Xp = int(m.group('Xn'))
            elif m.group('A'): self.AC = int(m.group('An'))
            elif m.group('H'):
                self.HP = int(m.group('Hn'))
                if m.group('H2'): self.MHP = int(m.group('H2'))
                elif self.MHP is not None and self.HP > self.MHP: self.MHP = self.HP   # max HP grew without a repaint of its field
            elif m.group('M'): self.MHP = int(m.group('Mn'))
        return False


def cut_end(t):
    cut = [t.find(x) for x in END]
    cut = [c for c in cut if c >= 0]
    return (t[:min(cut)], True) if cut else (t, False)


def scan_ttyrec(path):
    tr = Tracker(); carry = b''; buf = []; size = 0
    with (bz2.open(path, 'rb') if path.endswith('.bz2') else open(path, 'rb')) as fh:
        def flush(final):
            nonlocal carry, buf, size
            text = carry + ESC.sub(b'|', b''.join(buf)); buf = []; size = 0
            text, ended = cut_end(text)
            done = tr.feed(text, len(text) if (final or ended) else max(0, len(text) - TAIL))
            carry = b'' if (final or ended) else text[max(0, len(text) - TAIL):]
            return done or ended
        while True:
            h = fh.read(12)
            if len(h) < 12:
                break
            s, u, l = struct.unpack('<III', h)
            buf.append(fh.read(l)); size += l
            if size >= CHUNK and flush(False):
                return tr
        flush(True)
    return tr


def scan_jsonl(path):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from v2_stream import read
    tr = Tracker(); text = read(path)
    tr.feed(text, len(text))
    return tr


def plan(xlog, layouts, ttydir, rawdirs, out):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import rawn
    xl = {}
    for r in rawn.load_xlog(xlog):
        xl[r['name'] + '-' + r['starttime']] = r
    lay = json.load(open(layouts))
    rawdirs = [d for d in rawdirs.split(',') if d]
    pieces = []; skipped = {'not an xlog game (name-starttime)': 0, 'near': 0, 'layout not tty and no rawN piece': 0}
    name_re = re.compile(r'^(.+)-(\d{9,10})(?:-(\d{4}-\d\d-\d\d\.[\d_.]+))?\.ttyrec(?:\.bz2)?$')
    for f in sorted(os.listdir(ttydir)):
        mm = name_re.match(f)
        if not mm:
            continue
        g = mm.group(1) + '-' + mm.group(2)
        r = xl.get(g)
        if r is None:
            skipped['not an xlog game (name-starttime)'] += 1; continue
        grp = rawn.group_of(r)
        if grp == 'near':
            skipped['near'] += 1; continue
        iface = lay.get(f, [None])[0]
        path = reader = None
        if iface in ('tty', 'tty3', 'small'):
            path, reader = os.path.join(ttydir, f), 'tty'
        else:
            for d in rawdirs:
                if os.path.exists(os.path.join(d, f + '.jsonl')):
                    path, reader = os.path.join(d, f + '.jsonl'), 'jsonl'; break
        if path is None:
            skipped['layout not tty and no rawN piece'] += 1; continue
        pieces.append({'id': f, 'key': g, 'date': mm.group(3) or '', 'name': r['name'], 'start': r['starttime'], 'group': grp,
                       'role': r.get('role'), 'turns': int(r['turns']), 'death': r['death'], 'maxlvl': int(r['maxlvl']),
                       'iface': iface, 'reader': reader, 'path': path})
    json.dump({'pieces': pieces, 'skipped': skipped}, open(out, 'w'))
    import collections
    print(len(pieces), 'pieces', collections.Counter((p['group'], p['reader']) for p in pieces), skipped)


def scan(out, planf, shard, nshard):
    P = json.load(open(planf))['pieces']
    done = set()
    if os.path.exists(out):
        for l in open(out):
            done.add(json.loads(l)['id'])
    with open(out, 'a') as fo:
        for i, p in enumerate(P):
            if i % nshard != shard or p['id'] in done:
                continue
            try:
                tr = scan_ttyrec(p['path']) if p['reader'] == 'tty' else scan_jsonl(p['path'])
            except Exception as e:
                sys.stderr.write('ERR %s %r\n' % (p['id'], e)); continue
            rec = {k: p[k] for k in ('id', 'key', 'date', 'name', 'group', 'role', 'turns', 'iface', 'reader')}
            rec.update({'first_T': tr.first_T, 'last_T': tr.T, 'maxD_end': tr.maxD,
                        'ck': {str(c): v for c, v in tr.ck.items()}})
            fo.write(json.dumps(rec) + '\n'); fo.flush()


if __name__ == '__main__':
    if sys.argv[1] == 'plan':
        plan(*sys.argv[2:7])
    elif sys.argv[1] == 'scan':
        scan(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    else:
        sys.exit(__doc__)
