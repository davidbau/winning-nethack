#!/usr/bin/env python3
"""v2 of armor_screens.py: snapshot every on-screen list of worn and wielded items, on the native-size replay.
Output as armor_screens.py: OUTDIR/<piece id>.snap.json = [[T, dlvl, xl, ac, [[letter, text, flag], ...]], ['m', T, dlvl, xl, ac, text], ...]
Differences from the 80x24 original: all screen rows are read (a tall terminal shows the whole inventory), the inventory
panel and menus of a curses piece are read with the box-drawing characters blanked, and the marker messages come from the
message records (one per message, not one per top line).
usage: v2_armor_screens.py OUTDIR PIECE_ID ...     (also used by v2_screens.py)"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_replay as R

# flag() and MARK are armor_screens.py's; that file reads sys.argv at import and cannot be imported
MARK = re.compile(r'finish your dressing|You are now wearing|You finish taking off|You were wearing|You now wield|You are (?:empty|bare) handed|being worn\)\.$|weapon in hand\)\.$|You cannot (?:remove|take)|welds itself to your|You swap')


def flag(txt):
    if '(being worn)' in txt: return 'w'
    if '(weapon in hand)' in txt or '(wielded)' in txt or '(weapon in hand' in txt: return 'h'
    if '(alternate weapon' in txt or '(in quiver' in txt: return 'a'
    if re.search(r'\(on (?:left|right) hand\)', txt): return 'r'
    return ''

MANIFEST = os.path.expanduser('~/nao/events/v2/rawNs/MANIFEST.json')
BOX = str.maketrans({c: ' ' for c in '│┌┐└┘─├┤┬┴┼║═╔╗╚╝|'})
PAIR = re.compile(r'(?:^|\s)([A-Za-z]) - (.+?)(?=\s{2,}[^\s]|$)')


class ArmorScan:
    def __init__(self, nrows):
        self.res = []; self.last = None; self.lastmark = None; self.nrows = nrows

    def chunk(self, ctx):
        c = ctx.hooks.chunk
        if not ((b'being worn' in c) or (b'weapon in hand' in c)) or ctx.T is None: return
        items = []
        for y in range(min(ctx.rows, 80)):
            row = ctx.line(y).translate(BOX)
            if ' - ' not in row: continue
            for mm in PAIR.finditer(row):
                txt = mm.group(2).strip()
                items.append([mm.group(1), txt[:100], flag(txt)])
        if any(i[2] for i in items):
            key = json.dumps(items)
            if key != self.last:
                self.res.append([ctx.T, ctx.dlvl, ctx.xl, ctx.ac, items]); self.last = key

    def msg(self, ctx, txt):
        for part in R.split_messages(txt):
            r0 = re.sub(r'\s+', ' ', part.strip())
            if MARK.search(r0) and r0 != self.lastmark and ctx.T is not None:
                self.res.append(['m', ctx.T, ctx.dlvl, ctx.xl, ctx.ac, r0[:160]]); self.lastmark = r0


def process(piece_id, cls, outdir):
    H = R.Hooks(); a = ArmorScan(None)
    def on_chunk(ctx):
        ctx.refresh_status(); a.chunk(ctx)
    H.on_chunk = on_chunk; H.on_msg = a.msg
    R.run(piece_id, cls, H)
    json.dump(a.res, open(os.path.join(outdir, piece_id + '.snap.json'), 'w'), separators=(',', ':'))
    return {'file': piece_id, 'cls': cls, 'snaps': len(a.res)}


if __name__ == '__main__':
    outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    man = {e['id']: e for e in json.load(open(MANIFEST))}
    for p in sys.argv[2:]:
        os.environ['CX_MARGIN'] = '80,40' if man[p]['source'] in ('raw3fixed', 'reex') else '8,2'
        try: print(json.dumps(process(p, man[p]['layout_class'], outdir)), flush=True)
        except Exception as e:
            import traceback
            print(json.dumps({'file': p, 'err': repr(e), 'tb': traceback.format_exc()[-300:]}), flush=True)
