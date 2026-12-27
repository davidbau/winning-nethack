#!/usr/bin/env python3
"""Enchant-armor scan: one json line per recording piece with the messages about enchanting, erodeproofing, greasing and
blessing scrolls, from a ttyrec (reader 'tty') or a rawN message table (reader 'jsonl').

usage: enchant_armor_scan.py OUT.jsonl PLAN.json SHARD NSHARD       (resumable; piece i with i % NSHARD == SHARD)
PLAN.json comes from enchant_armor_plan.py.  Output goes under data/enchant-scan/ (git-ignored).

Event rows are [kind, T, Xp, AC, Dlvl, ...text]; T, Xp, AC and Dlvl are the status line values shown with the message.
Messages (strings checked in nethack-c/upstream/src: read.c seffect_enchant_armor, apply.c use_grease, do_wear.c,
potion.c dipping, mkobj.c):
  glow   "Your X [violently] glows [silver|black] for a moment|while"       text X, color, 'violently', moment|while, 'evap'
         (+ the AC after the next status change and the T of that change)
  conf   "Your X is/are covered by a shimmering golden shield|layer" or "mottled black glow" (confused read of enchant
         armor; the confused scroll of destroy armor says "glows purple for a moment" instead).  text X, shimmering|mottled
  good   "Your X looks as good as new"  (erosion repaired by the confused read)
  skin   "Your skin glows then fades"   (read with no armor worn)
  purple "Your X glows purple for a moment"  (confused scroll of destroy armor: erodeproofs when the scroll is cursed,
         removes the proofing otherwise; read.c seffect_destroy_armor)
  warm   "Your X feels warm for a moment"  (a confused enchant armor read while blind)
  slip   "... slips off of / cannot hold onto your greased X"  (mhitu.c u_slip_free: the grease protected)
  greaseoff  "The grease wears off." / "The grease dissolves."  (u_slip_free half the time; trap.c erosion blocked)
  merge  "X merges and hardens"
  dip    "Your [N] X glow(s) with a light blue|amber aura"   (holy / unholy water dip), text N, X, color
  dipq   "What do you want to dip X into?"  text X  (the object, with its BUC when known)
  write  "What type of scroll do you want to write? enchant armor"  (magic marker), text typed
  altar  "There is a black|amber flash as X hit(s) the altar"  text color, X  (BUC test: amber blessed, black cursed)
  read   "As you read the scroll, it disappears."
  grease "You cover your X with a thick layer of grease."   text X
  wish   "For what do you wish?" prompt and the next 200 characters
  wear / off / dress   "You are now wearing X" / "You finish taking off X" / "You were wearing X" / dressing done
  wrow   an inventory row with "(being worn)" that is armor: text (item, with BUC, proofing, grease, enchantment)
  scr    an inventory or pick-up row naming a scroll of enchant armor: text
  got    a single "x - item." row of armor whose text has a proof or grease word (arrival of a treated piece)
"""
import bz2, json, os, re, struct, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ac_gainers_lib as L

STOP_T = int(os.environ.get('ENCH_STOP_T', '400000'))
ESC = re.compile(rb'\x1b\[[0-9;?]*[A-Za-z]|\x1b[()][A-Z0-9]|\x1b[=>78]|[\x0e\x0f\x08]')
RX_HEAD = re.compile(
    rb'(?P<T> T:(?P<Tn>\d+))|(?P<D>Dlvl:(?P<Dn>\d+))|(?P<X>Xp:(?P<Xn>\d+))|(?P<A>AC:(?P<An>-?\d+))'
    rb'|(?P<ROW>(?:^|[|\s])(?P<L>[a-zA-Z$#]) - \|?(?P<IT>[a-zA-Z0-9+\-"\'][^|\r\n]{1,110}))')
MSG_ALT = (
    rb'(?P<EVAP>Your (?P<EI>[^|.!?]{3,70}?) violently glows?(?: (?P<EC>silver|black))? for a while, then evaporates)'
    rb'|(?P<GLOW>Your (?P<GI>[^|.!?]{3,70}?) (?P<GV>violently )?glows?(?: (?P<GC>silver|black))? for a (?P<GD>moment|while))'
    rb'|(?P<CONF>Your (?P<CI>[^|.!?]{3,70}?) (?:is|are) covered by an? (?P<CM>shimmering|mottled) (?:[a-z]+ )?(?P<CK>shield|layer|glow))'
    rb'|(?P<GOOD>Your (?P<OI>[^|.!?]{3,70}?) (?:looks|look|feels|feel) as good as new)'
    rb'|(?P<SKIN>Your skin glows then fades)'
    rb'|(?P<PURPLE>Your (?P<PI>[^|.!?]{3,70}?) glows? purple for a moment)'
    rb'|(?P<WARM>Your (?P<WI>[^|.!?]{3,70}?) (?:feels|feel) warm for a moment)'
    rb'|(?P<SLIP>(?:slips off of|cannot hold onto) your (?P<SK>greased|slippery) (?P<SI>[^|!.]{3,50}))'
    rb'|(?P<GOFF>The grease (?:wears off|dissolves))'
    rb'|(?P<MERGE>(?P<MI>[A-Za-z][^|.!?]{3,60}?) merges and hardens)'
    rb'|(?P<DIP>Your (?P<DN>\d+ )?(?P<DI>[^|.!?]{3,80}?) (?:glows?|glow) with an? (?P<DC>light blue|amber) aura)'
    rb'|(?P<DIPQ>What do you want to dip (?P<DQ>[^|?]{3,80}?) into\?)'
    rb'|(?P<WRITE>What type of scroll do you want to write\?[| ]*(?P<WT>[A-Za-z ]{0,30}))'
    rb'|(?P<ALTAR>There is an? (?P<AC>black|amber) flash as (?P<AI>[^|.!?]{3,70}?) hits? the altar)'
    rb'|(?P<READ>As you read the scroll, it disappears)'
    rb'|(?P<GREASE>You cover (?P<GR>[^|.]{3,60}?) with a thick layer of grease)'
    rb'|(?P<WISH>For what do you wish[^\r\n]{0,200})'
    rb'|(?P<WEAR>You are now wearing (?P<WE>[^|]{3,110}?)\.)'
    rb'|(?P<OFF>You (?:finish taking off|were wearing) (?P<OF>[^|]{3,110}?)\.)'
    rb'|(?P<DRESS>You finish your dressing maneuver)')
RX = re.compile(RX_HEAD.pattern + b'|' + MSG_ALT)
RX_MSG = re.compile(MSG_ALT)
RX_ROWMSG = re.compile(r'^([a-zA-Z$#]) [-)] (.+)$')
END = (b'You die...', b'Do you want your possessions identified', b'You ascend to the status', b'You escaped the dungeon')
TAIL = 400
CHUNK = 4 << 20
PROOF = re.compile(r'\b(?:rustproof|fireproof|corrodeproof|rotproof|tempered|fixed|erodeproof|greased)\b')
ROW_WINDOW = 300


def s(b):
    return b.decode('latin-1').strip() if b else ''


class Scan:
    def __init__(self):
        self.T = self.D = self.Xp = self.AC = None
        self.first_T = None; self.bad = []; self.maxD = 0
        self.ev = []; self.pending = []; self.recent = {}

    def emit(self, kind, *text, window=0):
        key = (kind, text)
        last = self.recent.get(key)
        if last is not None and self.T is not None and last - window <= self.T <= last + window:
            return
        self.recent[key] = self.T
        e = [kind, self.T, self.Xp, self.AC, self.D] + list(text)
        self.ev.append(e)
        if kind in ('glow', 'conf', 'merge', 'skin'):
            self.pending.append(e)

    def status_ac(self, n):
        if n != self.AC:
            self.AC = n
            for e in self.pending:
                e.extend([n, self.T])
            self.pending = []

    def handle_row(self, lt, it):
        it = it[:110]
        low = it.lower()
        if '(being wo' in low:
            if L.find_armor(it)[0] is not None:
                self.emit('wrow', it, window=ROW_WINDOW)
        elif 'scroll' in low and 'enchant armor' in low:
            self.emit('scr', it[:90], window=ROW_WINDOW)
        elif it.endswith('.') and PROOF.search(low) and L.find_armor(it)[0] is not None:
            self.emit('got', it, window=ROW_WINDOW)

    def handle_msg(self, m):
        g = m.groupdict()
        if g['EVAP']:
            self.emit('glow', s(g['EI']), s(g['EC']) or '-', 'violently', 'while', 'evap')
        elif g['GLOW']:
            self.emit('glow', s(g['GI']), s(g['GC']) or '-', 'violently' if g['GV'] else '', s(g['GD']), '')
        elif g['CONF']:
            self.emit('conf', s(g['CI']), s(g['CM']), s(g['CK']))
        elif g['GOOD']:
            self.emit('good', s(g['OI']))
        elif g['SKIN']:
            self.emit('skin')
        elif g['PURPLE']:
            self.emit('purple', s(g['PI']))
        elif g['WARM']:
            self.emit('warm', s(g['WI']))
        elif g['SLIP']:
            self.emit('slip', s(g['SK']), s(g['SI']))
        elif g['GOFF']:
            self.emit('greaseoff')
        elif g['MERGE']:
            self.emit('merge', s(g['MI']))
        elif g['DIP']:
            self.emit('dip', s(g['DN']) or '1', s(g['DI']), s(g['DC']))
        elif g['DIPQ']:
            self.emit('dipq', s(g['DQ']))
        elif g['WRITE']:
            self.emit('write', s(g['WT']))
        elif g['ALTAR']:
            self.emit('altar', s(g['AC']), s(g['AI']))
        elif g['READ']:
            self.emit('read')
        elif g['GREASE']:
            self.emit('grease', s(g['GR']))
        elif g['WISH']:
            self.emit('wish', s(g['WISH']))
        elif g['WEAR']:
            self.emit('wear', s(g['WE']))
        elif g['OFF']:
            self.emit('off', s(g['OF']))
        elif g['DRESS']:
            self.emit('dress')

    def feed(self, text, limit):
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
                    self.bad = self.bad + [n] if self.bad and self.bad[-1] <= n <= self.bad[-1] + 3000 else [n]
                    if len(self.bad) < 8:
                        continue
                    self.T = n; self.bad = []
                if self.T >= STOP_T:
                    return True
                continue
            if m.group('D'):
                n = int(m.group('Dn'))
                if 1 <= n <= 60:
                    self.D = n; self.maxD = max(self.maxD, n)
                continue
            if m.group('X'):
                self.Xp = int(m.group('Xn')); continue
            if m.group('A'):
                self.status_ac(int(m.group('An'))); continue
            if self.T is None:
                continue
            if m.group('ROW'):
                self.handle_row(s(m.group('L')), s(m.group('IT'))); continue
            self.handle_msg(m)
        return False


def scan_ttyrec(path):
    sc = Scan(); carry = b''; buf = []; size = 0
    with (bz2.open(path, 'rb') if path.endswith('.bz2') else open(path, 'rb')) as fh:
        def flush(final):
            nonlocal carry, buf, size
            text = carry + ESC.sub(b'|', b''.join(buf)); buf = []; size = 0
            cut = [text.find(x) for x in END]; cut = [c for c in cut if c >= 0]
            ended = bool(cut)
            if ended:
                text = text[:min(cut)]
            limit = len(text) if (final or ended) else max(0, len(text) - TAIL)
            done = sc.feed(text, limit)
            carry = b'' if (final or ended) else text[max(0, len(text) - TAIL):]
            return done or ended
        while True:
            h = fh.read(12)
            if len(h) < 12:
                break
            _, _, l = struct.unpack('<III', h)
            buf.append(fh.read(l)); size += l
            if size >= CHUNK and flush(False):
                return sc
        flush(True)
    return sc


def scan_jsonl(path):
    sc = Scan()
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        if r.get('k') != 'm':
            continue
        t = r.get('t')
        if t is not None:
            if sc.T is None:
                sc.T = t; sc.first_T = t
            elif sc.T <= t <= sc.T + 3000:
                sc.T = t
        if sc.T is None:
            continue
        if r.get('d') is not None:
            sc.D = r['d']; sc.maxD = max(sc.maxD, sc.D)
        if r.get('xl') is not None:
            sc.Xp = r['xl']
        if r.get('ac') is not None:
            sc.status_ac(r['ac'])
        x = r.get('x') or ''
        if x:
            xb = x.encode('latin-1', 'replace')
            for m in RX_MSG.finditer(xb):
                sc.handle_msg(m)
            mm = RX_ROWMSG.match(x.strip())
            if mm:
                sc.handle_row(mm.group(1), mm.group(2))
            elif '(being wo' in x:
                sc.handle_row('', re.sub(r'^\S*\)? ', '', x.strip(), count=1))
        if sc.T >= STOP_T:
            break
    return sc


def main(out, planf, shard, nshard):
    P = json.load(open(planf))['pieces']
    done = set()
    if os.path.exists(out):
        for l in open(out):
            d = json.loads(l)
            done.add(d['id'] + '|' + d['reader'])
    with open(out, 'a') as fo:
        for i, p in enumerate(P):
            if i % nshard != shard or p['id'] + '|' + p['reader'] in done:
                continue
            try:
                sc = scan_ttyrec(p['path']) if p['reader'] == 'tty' else scan_jsonl(p['path'])
            except Exception as e:
                sys.stderr.write('ERR %s %r\n' % (p['id'], e)); continue
            rec = {k: p[k] for k in ('id', 'key', 'name', 'group', 'role', 'turns', 'reader', 'cal', 'layout')}
            rec.update({'first_T': sc.first_T, 'last_T': sc.T, 'maxD': sc.maxD, 'ev': sc.ev})
            fo.write(json.dumps(rec, separators=(',', ':')) + '\n'); fo.flush()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
