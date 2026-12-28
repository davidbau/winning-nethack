#!/usr/bin/env python3
"""v2 of credclone_replay.py (which includes petshop_replay.py): the same output records, from a native-size replay
(tools/v2_replay.py: tty pieces at their own terminal size, curses pieces through the curses reader), one record per
message instead of one per top line.

usage: v2_shop_replay.py OUTDIR PIECE_ID ...     (piece id as in the rawN manifest, e.g. Booker-1786868270.ttyrec;
                                                  the layout class comes from ~/nao/events/v2/rawNs/MANIFEST.json)
Output OUTDIR/<id>.jsonl:  {'k':'m', t, d, loc, x, hero, xl, g, pets:[[glyph,x,y,'r'|'']...], map:[21 rows of 80 chars]}
and {'k':'S', t, d, scr:[screen rows], hero} for menu screens that mention containers (Take out what, Put in what, ...).
On a tty piece a message that wraps onto screen row 1 is joined with its continuation, as credclone_replay does."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2_replay as R

SHOP = re.compile(r'establish|Welcome( again)? to |You enter .*!|picks up |drops |^You drop |^You put |^You take |You bought |credit|You stole|You owe|Thank you for shopping|'
                  r'^[a-zA-Z$] - |You see here|contents of|You sold|offers? |gives you|robbed|angry|Be careful|Please pay|is no longer|dropped|leaves|You remove|You (?:carefully )?open|Hello, stranger')
MENU = re.compile(r'Take out what|Put in what|Do what with|Contents of|is empty|You carefully open|Looting|loot|Stash')
MENUB = re.compile(rb'Take out what|Put in what|Do what with|Contents of|is empty|You carefully open|Looting|loot|Stash')   # the same words as MENU, as a pre-filter on the chunk bytes
MANIFEST = os.path.expanduser('~/nao/events/v2/rawNs/MANIFEST.json')


def pets(ctx):
    out = []
    for y in range(1, 22):
        for x in range(R.MAPW):
            c = ctx.map_cell(x, y)
            if c.data in 'dfu' and (c.fg != 'default' or c.reverse):
                out.append([c.data, x, y, 'r' if c.reverse else ''])
    return out


def process(piece_id, layout_class, outdir):
    H = R.Hooks(); snaps = []; menus = []; state = {'last_menu': ''}

    def on_chunk(ctx):
        ctx.refresh_status()
        dirty = ctx.dirty_rows()
        if len(dirty) >= 4 and ctx.T is not None and MENUB.search(ctx.hooks.chunk):
            rows = ctx.rows if layout_class != 'curses' else ctx.real.lines
            txtm = ' '.join(ctx.line(y)[30:] for y in sorted(dirty) if 0 <= y < 23)
            if MENU.search(txtm):
                scr = [ctx.line(y).rstrip() for y in range(min(rows, 60))]
                key = '\n'.join(scr)
                if key != state['last_menu']:
                    state['last_menu'] = key
                    ctx.find_hero()
                    menus.append({'k': 'S', 't': ctx.T, 'd': ctx.dlvl, 'scr': scr, 'hero': ctx.hero, 'n': len(snaps)})
        # a long tty message wraps onto row 1 in a later chunk: patch the last snapshot
        if layout_class != 'curses' and 1 in dirty and snaps:
            row0 = ctx.line(0).rstrip(); r1 = ctx.line(1)
            if len(row0) >= ctx.cols - 6 and r1[:1] not in ('', ' ') and row0.startswith(snaps[-1]['x0'][:40]):
                snaps[-1]['x2'] = snaps[-1]['row0'] + ('' if snaps[-1]['row0'].endswith('-') else ' ') + re.split(r'\s{3,}', r1.rstrip())[0]

    def on_msg(ctx, txt):
        row0 = ''
        x2 = None
        if layout_class != 'curses':
            row0 = ctx.line(0).rstrip()
            if len(row0) >= ctx.cols - 6:
                r1 = ctx.line(1)
                if r1[:1] not in ('', ' '):
                    x2 = row0 + ('' if row0.endswith('-') else ' ') + re.split(r'\s{3,}', r1.rstrip())[0]
        want = ctx.T is not None and (x2 is not None or any(SHOP.search(re.sub(r'\s*--More--\s*$', '', q).strip()) for q in R.split_messages(txt)))
        snaps.append({'x0': txt, 'row0': row0, 'x2': x2, 't': ctx.T, 'd': ctx.dlvl, 'loc': ctx.loc, 'hero': ctx.hero, 'xl': ctx.xl, 'g': ctx.gold,
                      'pets': pets(ctx) if want else None, 'map': [ctx.map_row(y) for y in range(1, 22)] if want else None})
    H.on_chunk = on_chunk; H.on_msg = on_msg
    hdr, recs = R.run(piece_id, layout_class, H)
    ms = [r for r in recs if r['k'] == 'm']
    assert len(ms) == len(snaps), (piece_id, len(ms), len(snaps))
    out = []; last_txt = ''; mi = 0
    menus_by = {}
    for m in menus: menus_by.setdefault(m['n'], []).append(m)
    for i, (r, s) in enumerate(zip(ms, snaps)):
        for mn in menus_by.get(i, []): out.append({k: v for k, v in mn.items() if k != 'n'})
        full = s['x2'] if (s['x2'] and s['x2'].startswith(r['x'][:30])) else r['x']
        for part in R.split_messages(full):
            txt = re.sub(r'\s*--More--\s*$', '', part).strip()
            if not txt or txt == last_txt:
                if not txt: last_txt = ''
                continue
            last_txt = txt
            if s['t'] is None or not SHOP.search(txt): continue
            if s['map'] is None: continue     # the extension of a record after its snapshot was skipped
            out.append({'k': 'm', 't': s['t'], 'd': s['d'], 'loc': s['loc'], 'x': txt, 'hero': s['hero'], 'xl': s['xl'], 'g': s['g'],
                        'pets': s['pets'], 'map': s['map']})
    for mn in menus_by.get(len(ms), []): out.append({k: v for k, v in mn.items() if k != 'n'})
    with open(os.path.join(outdir, piece_id + '.jsonl'), 'w') as fh:
        for r in out: fh.write(json.dumps(r, separators=(',', ':')) + '\n')
    return {'file': piece_id, 'cls': layout_class, 'records': len(out), 'msgs': len(ms), 'rawN_records': R.expected_records(piece_id)}


if __name__ == '__main__':
    outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    man = {e['id']: e for e in json.load(open(MANIFEST))}
    cls = {k: e['layout_class'] for k, e in man.items()}
    for p in sys.argv[2:]:
        if os.path.exists(os.path.join(outdir, p + '.jsonl')): continue
        os.environ['CX_MARGIN'] = '80,40' if man[p]['source'] in ('raw3fixed', 'reex') else '8,2'    # as the curses reader was run for rawN
        try: print(json.dumps(process(p, cls[p], outdir)), flush=True)
        except Exception as e:
            import traceback
            print(json.dumps({'file': p, 'err': repr(e), 'tb': traceback.format_exc()[-300:]}), flush=True)
