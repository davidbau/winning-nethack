#!/usr/bin/env python3
"""AC-gainer scan: one json line per ttyrec piece with the armor on screen and the AC-gaining messages.

usage: ac_gainers_scan.py OUT.jsonl PLAN.json SHARD NSHARD
Resumable (ids already in OUT.jsonl are skipped), shardable (piece i with i % NSHARD == SHARD), read-only on the
ttyrecs, one process per shard.  PLAN.json comes from ac_gainers_plan.py.

The reader follows v3_pace_scan.py: escape sequences become '|', the status line fields T: Dlvl: Xp: AC: are matched in
the text, and a T that jumps is ignored unless eight consistent values follow.  The scan of a piece stops at turn
STOP_T (40,000; env ACG_STOP_T).  Per piece it records, each with the status (T, Xp, AC, Dlvl) last seen:
  ac   [[T, AC], ...]   every change of the status-line AC
  xl   [[T, Xp], ...]   every change of Xp
  snaps  inventory screens.  A run of "x - item" rows (a menu) is one screen; its class headers (Weapons, Armor, ...)
         and the end mark "(end)" or "(n of n)" are noted, so a screen is 'inv' (a full inventory: the Armor class
         header, an end mark and at least one equipment marker such as (being worn) or (weapon in hand), which a floor
         or shop menu never has, together with unmarked rows or another class header), 'armor' (only the Armor header and an end mark, as '[' or a take-off menu) or
         'part' (anything else, e.g. a menu cut short).  Only worn rows are kept: [letter, text, flag] with flag
         w (being worn) or r (ring on a hand); n_rows counts all rows.
  ev   [[kind, T, Xp, AC, Dlvl, text...], ...]  messages (verified against nethack-c upstream):
         glow     "Your X glows silver|black for a moment|while" (read.c seffects SCR_ENCHANT_ARMOR; also the
                  colorless same-color form for silver dragon scale mail / shield of reflection).  text = X, color,
                  'violently' (net change zero), 'moment|while', 'evap' (violently ... then evaporates); the AC
                  shown after the next status change is appended
         merge    "X merges and hardens!" (scales read with enchant armor)
         rew      "Thou hast been rewarded for thy devotion." (priest.c: protection points gained)
         gen      "Thy selfless generosity is deeply appreciated." (donation in the protection window, no gain)
         cheap    "Cheapskate."   pious "Thou art indeed a pious individual." (clairvoyance only)
         offer    "How much will you offer" (a donation prompt)
         spellprot  "...begins to shimmer with a golden haze" / "haze around you becomes more dense" (spell.c)
         wish     "For what do you wish?" prompt and the next 200 characters (the typed wish)
         bought   "You bought X for N gold pieces."
         got      a single row "x - item." for an armor item (a pick-up, a wish result, a purchase message)
         wear     "You are now wearing X."   off  "You finish taking off X." / "You were wearing X."
         dress    "You finish your dressing maneuver."
         petpick  "The kitten picks up X." for an armor item
"""
import bz2, json, os, re, struct, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ac_gainers_lib as L

STOP_T = int(os.environ.get('ACG_STOP_T', '40000'))
ESC = re.compile(rb'\x1b\[[0-9;?]*[A-Za-z]|\x1b[()][A-Z0-9]|\x1b[=>78]|[\x0e\x0f\x08]')
RX_HEAD = re.compile(
    rb'(?P<T> T:(?P<Tn>\d+))|(?P<D>Dlvl:(?P<Dn>\d+))|(?P<X>Xp:(?P<Xn>\d+))|(?P<A>AC:(?P<An>-?\d+))'
    rb'|(?P<ROW>(?:^|[|\s])(?P<L>[a-zA-Z$#]) - \|?(?P<IT>[a-zA-Z0-9+\-"\'][^|\r\n]{1,110}))'
    rb'|(?P<HDR>(?<![A-Za-z/])(?:Weapons|Armor|Comestibles|Tools|Rings|Wands|Potions|Scrolls|Spellbooks|Gems/Stones|Gems|Amulets|Coins|Iron balls|Chains|Boulders/Statues|Venom)(?![A-Za-z]))'
    rb'|(?P<END>\((?:end|(?P<E1>\d+) of (?P<E2>\d+))\))')
MSG_ALT = (
    rb'(?P<EVAP>Your (?P<EI>[^|.!?]{3,70}?) violently glows?(?: (?P<EC>silver|black))? for a while, then evaporates)'
    rb'|(?P<GLOW>Your (?P<GI>[^|.!?]{3,70}?) (?P<GV>violently )?glows?(?: (?P<GC>silver|black))? for a (?P<GD>moment|while))'
    rb'|(?P<MERGE>(?P<MI>[A-Za-z][^|.!?]{3,60}?) merges and hardens)'
    rb'|(?P<REW>rewarded for thy devotion)|(?P<GEN>selfless generosity is deeply appreciated)|(?P<CHEAP>Cheapskate\.)'
    rb'|(?P<PIOUS>indeed a pious individual)|(?P<OFFER>How much will you offer)'
    rb'|(?P<SPELL>begins to shimmer with an? [a-z ]+ haze|haze around you becomes more dense)'
    rb'|(?P<WISH>For what do you wish[^\r\n]{0,200})'
    rb'|(?P<BOUGHT>You bought (?P<BI>[^|]{3,110}?) for (?P<BP>\d+) gold piece)'
    rb'|(?P<WEAR>You are now wearing (?P<WE>[^|]{3,110}?)\.)'
    rb'|(?P<OFF>You (?:finish taking off|were wearing) (?P<OF>[^|]{3,110}?)\.)'
    rb'|(?P<DRESS>You finish your dressing maneuver)'
    rb'|(?P<PET>(?P<PN>[A-Za-z][^|.]{2,40}?) picks up (?P<PI>[^|.]{3,110})\.)')
RX = re.compile(RX_HEAD.pattern + b'|' + MSG_ALT)
RX_MSG = re.compile(MSG_ALT)
END = (b'You die...', b'Do you want your possessions identified', b'You ascend to the status', b'You escaped the dungeon')
TAIL = 400
CHUNK = 4 << 20
MARK = re.compile(r'\((?:being worn|weapon in hands?|wielded|alternate weapon|in quiver|on (?:left|right) hand|at the ready)')
GAP = 900            # bytes of text between two rows of one menu (a page turn included)


def s(b):
    return b.decode('latin-1').strip() if b else ''


class Scan:
    def __init__(self):
        self.T = self.D = self.Xp = self.AC = None
        self.first_T = None; self.bad = []; self.maxD = 0
        self.ac = []; self.xl = []; self.snaps = []; self.ev = []
        self.grp = None; self.hdrs = []; self.recent = []; self.pending_ac = []

    def emit(self, kind, *text):
        key = (kind, self.T, text)
        if key in self.recent:          # the same message redrawn (message history, a repeated record)
            return
        self.recent = (self.recent + [key])[-6:]
        e = [kind, self.T, self.Xp, self.AC, self.D] + list(text)
        self.ev.append(e)
        if kind in ('glow', 'rew', 'spellprot', 'merge'):
            self.pending_ac.append(e)      # the AC after the next status change is appended

    def close_group(self):
        g = self.grp
        if g is None:
            return
        self.grp = None
        rows = g['rows']; hdr = g['hdr']
        if len(rows) == 1 and not hdr and not g['end']:
            # a single row: a message (pick-up, wish result, purchase)
            lt, txt = rows[0]
            if txt.endswith('.') and L.find_armor(txt)[0] is not None:
                self.ev.append(['got', g['T'], g['Xp'], g['AC'], g['D'], txt[:110]])
            return
        worn = []
        for lt, txt in rows:
            if '(being worn)' in txt:
                worn.append([lt, txt[:100], 'w'])
            elif re.search(r'\(on (?:left|right) hand\)', txt):
                worn.append([lt, txt[:100], 'r'])
        marked = [t for _, t in rows if MARK.search(t)]
        if g['end'] and 'Armor' in hdr and len(worn) == len(rows):
            typ = 'armor'
        elif g['end'] and 'Armor' in hdr and marked and (len(hdr) > 1 or len(marked) < len(rows)):
            typ = 'inv'
        else:
            typ = 'part'
        if len(rows) >= 2 or worn:
            self.snaps.append({'T': g['T'], 'xp': g['Xp'], 'ac': g['AC'], 'dlvl': g['D'], 'type': typ,
                               'n_rows': len(rows), 'hdr': sorted(hdr), 'worn': worn})

    def handle_msg(self, m):
        if m.group('EVAP'):
            self.emit('glow', s(m.group('EI')), s(m.group('EC')) or '-', 'violently', 'while', 'evap')
        elif m.group('GLOW'):
            self.emit('glow', s(m.group('GI')), s(m.group('GC')) or '-', 'violently' if m.group('GV') else '',
                      s(m.group('GD')), '')
        elif m.group('MERGE'):
            self.emit('merge', s(m.group('MI')))
        elif m.group('REW'): self.emit('rew')
        elif m.group('GEN'): self.emit('gen')
        elif m.group('CHEAP'): self.emit('cheap')
        elif m.group('PIOUS'): self.emit('pious')
        elif m.group('OFFER'): self.emit('offer')
        elif m.group('SPELL'): self.emit('spellprot', s(m.group('SPELL'))[:40])
        elif m.group('WISH'): self.emit('wish', s(m.group('WISH')))
        elif m.group('BOUGHT'): self.emit('bought', s(m.group('BI')), int(m.group('BP')))
        elif m.group('WEAR'): self.emit('wear', s(m.group('WE')))
        elif m.group('OFF'): self.emit('off', s(m.group('OF')))
        elif m.group('DRESS'): self.emit('dress')
        elif m.group('PET'):
            it = s(m.group('PI'))
            if L.find_armor(it)[0] is not None:
                self.emit('petpick', s(m.group('PN')), it)

    def feed(self, text, limit, base):
        """Handle matches starting before limit.  base = absolute offset of text[0].  Returns True when done."""
        for m in RX.finditer(text):
            if m.start() >= limit:
                break
            pos = base + m.start()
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
                self.close_group()
                if self.T >= STOP_T:
                    return True
                continue
            if m.group('D'):
                n = int(m.group('Dn'))
                if 1 <= n <= 60:
                    self.D = n; self.maxD = max(self.maxD, n)
                continue
            if m.group('X'):
                n = int(m.group('Xn'))
                if n != self.Xp:
                    self.Xp = n
                    if self.T is not None:
                        self.xl.append([self.T, n])
                continue
            if m.group('A'):
                n = int(m.group('An'))
                if n != self.AC:
                    self.AC = n
                    if self.T is not None:
                        self.ac.append([self.T, n])
                    for e in self.pending_ac:
                        e.append(n)
                    self.pending_ac = []
                continue
            if m.group('ROW'):
                it = s(m.group('IT')); lt = s(m.group('L'))
                g = self.grp
                if g is not None and (pos - g['last'] > GAP or any(r[0] == lt for r in g['rows'])):
                    self.close_group(); g = None
                if g is None:
                    pend = [h for h in self.hdrs if pos - h[1] <= GAP]
                    g = self.grp = {'rows': [], 'hdr': {h[0] for h in pend}, 'end': False, 'last': pos,
                                    'T': self.T, 'Xp': self.Xp, 'AC': self.AC, 'D': self.D}
                    self.hdrs = []
                g['rows'].append((lt, it)); g['last'] = pos + len(m.group(0))
                continue
            if m.group('HDR'):
                h = s(m.group('HDR'))
                if self.grp is not None and pos - self.grp['last'] <= GAP:
                    self.grp['hdr'].add(h); self.grp['last'] = pos
                else:
                    self.hdrs = [x for x in self.hdrs if pos - x[1] <= GAP] + [(h, pos)]
                continue
            if m.group('END'):
                if self.grp is not None and pos - self.grp['last'] <= GAP:
                    if m.group('E1') is None or m.group('E1') == m.group('E2'):
                        self.grp['end'] = True
                    self.grp['last'] = pos
                continue
            if self.T is None:
                continue
            self.handle_msg(m)
        return False


def scan_ttyrec(path):
    sc = Scan(); carry = b''; buf = []; size = 0; consumed = 0
    with (bz2.open(path, 'rb') if path.endswith('.bz2') else open(path, 'rb')) as fh:
        def flush(final):
            nonlocal carry, buf, size, consumed
            text = carry + ESC.sub(b'|', b''.join(buf)); buf = []; size = 0
            cut = [text.find(x) for x in END]; cut = [c for c in cut if c >= 0]
            ended = bool(cut)
            if ended:
                text = text[:min(cut)]
            limit = len(text) if (final or ended) else max(0, len(text) - TAIL)
            base = consumed - len(carry)
            done = sc.feed(text, limit, base)
            consumed = base + len(text)
            carry = b'' if (final or ended) else text[max(0, len(text) - TAIL):]
            return done or ended
        while True:
            h = fh.read(12)
            if len(h) < 12:
                break
            _, _, l = struct.unpack('<III', h)
            buf.append(fh.read(l)); size += l
            if size >= CHUNK and flush(False):
                sc.close_group(); return sc
        flush(True)
    sc.close_group()
    return sc


def scan_jsonl(path):
    """rawN message table (curses and odd-size pieces): messages with the status fields shown with them.  No inventory
    screens, so only the AC and XL series and the message events are filled."""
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
        if r.get('xl') is not None and r['xl'] != sc.Xp:
            sc.Xp = r['xl']; sc.xl.append([sc.T, sc.Xp])
        if r.get('ac') is not None and r['ac'] != sc.AC:
            sc.AC = r['ac']; sc.ac.append([sc.T, sc.AC])
            for e in sc.pending_ac:
                e.append(sc.AC)
            sc.pending_ac = []
        x = r.get('x') or ''
        if x:
            xb = x.encode('latin-1', 'replace')
            for m in RX_MSG.finditer(xb):
                sc.handle_msg(m)
            mm = re.match(rb'^([a-zA-Z$#]) - (.+\.)$', xb.strip())
            if mm and L.find_armor(s(mm.group(2)))[0] is not None:
                sc.ev.append(['got', sc.T, sc.Xp, sc.AC, sc.D, s(mm.group(2))[:110]])
        if sc.T >= STOP_T:
            break
    return sc


def main(out, planf, shard, nshard):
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
                sc = scan_ttyrec(p['path']) if p.get('reader', 'tty') == 'tty' else scan_jsonl(p['path'])
            except Exception as e:
                sys.stderr.write('ERR %s %r\n' % (p['id'], e)); continue
            rec = {k: p[k] for k in ('id', 'key', 'name', 'group', 'role', 'turns')}; rec['reader'] = p.get('reader', 'tty')
            rec.update({'first_T': sc.first_T, 'last_T': sc.T, 'maxD': sc.maxD, 'ac': sc.ac, 'xl': sc.xl,
                        'snaps': sc.snaps, 'ev': sc.ev})
            fo.write(json.dumps(rec, separators=(',', ':')) + '\n'); fo.flush()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
