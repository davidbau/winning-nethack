#!/usr/bin/env python3
"""Spell scan: replay a ttyrec piece at its native size (combat_scan's replay) and write what a spell-use
analysis needs (teleport #3956, Wizard spells: strong humans vs ybc).

  {"k":"H", ...}                              header
  {"k":"m","t","x","hp","mhp","xl","pw","pwm"}  one per top-line message (split as combat_scan splits them)
  {"k":"C","t","pw","pwm","drop","spells"}    a cast: the "Choose which spell to cast" menu appeared;
                                 pw/pwm = energy when the menu appeared; drop = the first fall of Pw within 3
                                 turns (0 = none: cancelled, or nothing spent); spells = {letter: name} as
                                 the menu listed them, written only when the list differs from the last cast's;
                                 fb_fail = the Fail % the menu showed for force bolt

usage: spell_scan.py OUTDIR file.ttyrec[.bz2] ...
       spell_scan.py --list LIST OUTDIR SHARD NSHARDS
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events_extract as ee
import sizeaudit_extract as se
from sizeaudit_size import infer_size

SPLIT = re.compile(r'\s{2,}')
MORE = re.compile(r'\s*--More--\s*')
CASTMENU = 'Choose which spell to cast'
PWM = re.compile(r'Pw:\s*(\d+)\s*\((\d+)\)')
SPELLROW = re.compile(r'^\s*([a-zA-Z]) - ([a-z][a-z ]+?)\s{2,}\d+\*?\s+[a-z]+\s+(\d+)%')


def process(path, outdir):
    info = infer_size(path)
    cols = max(80, info['cols'] + 8); rows = max(24, info['rows'] + 2)
    ctx = se.Ctx(cols, rows)
    base = os.path.basename(path)
    if base.endswith('.bz2'): base = base[:-4]
    out = []; pend = None; lastrow0 = ''; lastrow0_raw = ''
    first_T = last_T = None
    pwm = None
    menu_open = False
    cast = None          # pending cast record, waiting for the Pw drop
    last_spells = None   # spells are written only when the list changes
    for ts, chunk in ee.records(path):
        ctx.stream.feed(chunk)
        dirty = ctx.screen.dirty
        if ctx.srow is None:
            if ctx.find_status(dirty): ctx.status()
        elif any(ctx.srow - 2 <= r_ <= ctx.srow for r_ in dirty):
            ctx.status()
            for r_ in range(max(0, ctx.srow - 2), ctx.srow + 1):
                m = PWM.search(ctx.line(r_))
                if m: pwm = int(m.group(2))
        if ctx.T is not None:
            if first_T is None: first_T = ctx.T
            last_T = ctx.T
        if dirty:
            dtext = '\n'.join(ctx.line(r) for r in dirty if r < rows)
            if CASTMENU in dtext: here = True
            elif menu_open and (0 in dirty or len(dirty) >= 8):
                here = CASTMENU in '\n'.join(ctx.line(r) for r in range(rows))
            else: here = menu_open
            if here and not menu_open:
                text = '\n'.join(ctx.line(r) for r in range(rows))
                spells = {}; fails = {}
                for line in text.split('\n'):
                    m = SPELLROW.search(line)
                    if m: spells[m.group(1)] = m.group(2).strip(); fails[m.group(2).strip()] = int(m.group(3))
                if cast: out.append(cast)
                cast = {'k': 'C', 't': ctx.T, 'pw': getattr(ctx, 'pw', None), 'pwm': pwm, 'drop': 0, 'fb_fail': fails.get('force bolt')}
                if spells != last_spells: cast['spells'] = spells; last_spells = spells
            menu_open = here
        if cast and not menu_open:
            p = getattr(ctx, 'pw', None)
            if p is not None and cast['pw'] is not None and p < cast['pw']:
                cast['drop'] = cast['pw'] - p; out.append(cast); cast = None
            elif ctx.T is not None and cast['t'] is not None and ctx.T > cast['t'] + 3:
                out.append(cast); cast = None
        if 0 in dirty:
            row0 = ctx.line(0).rstrip(); row0_new = True
        else:
            row0 = lastrow0_raw; row0_new = False
        lastrow0_raw = row0
        ctx.screen.dirty.clear()
        if row0_new:
            txt = MORE.sub('', row0).strip()
            if txt and txt != lastrow0:
                if pend and txt.startswith(pend[0]) and len(txt) > len(pend[0]):
                    pend[1]['x'] = txt
                else:
                    rec = {'k': 'm', 't': ctx.T, 'x': txt, 'hp': ctx.hp, 'mhp': ctx.mhp, 'xl': ctx.xl,
                           'pw': getattr(ctx, 'pw', None), 'pwm': pwm}
                    out.append(rec); pend = (txt, rec)
                lastrow0 = txt
                if pend: pend = (pend[1]['x'], pend[1])
            elif not txt:
                lastrow0 = ''
        cur = ctx.screen.cursor
        if 1 <= cur.y <= 21 and cur.x < se.MAPCOLS and ctx.screen.buffer[cur.y][cur.x].data == '@':
            lastrow0 = ''; pend = None
    if cast: out.append(cast)
    final = []
    for r in out:
        if r['k'] != 'm':
            final.append(r); continue
        parts = [p for p in SPLIT.split(MORE.sub('  ', r['x'])) if p.strip()]
        for p in parts or [r['x']]:
            q = dict(r); q['x'] = p; final.append(q)
    hdr = {'k': 'H', 'file': base, 'first_T': first_T, 'last_T': last_T, 'cols': cols, 'rows': rows}
    os.makedirs(outdir, exist_ok=True)
    tmp = os.path.join(outdir, base + '.jsonl.tmp')
    with open(tmp, 'w') as fh:
        fh.write(json.dumps(hdr) + '\n')
        for r in final: fh.write(json.dumps(r, separators=(',', ':')) + '\n')
    os.replace(tmp, os.path.join(outdir, base + '.jsonl'))
    return hdr


def main(args):
    if args and args[0] == '--list':
        lst, outdir, shard, nsh = args[1], args[2], int(args[3]), int(args[4])
        paths = [l.strip() for l in open(lst) if l.strip()]
        paths = [p for i, p in enumerate(paths) if i % nsh == shard]
    else:
        outdir, paths = args[0], args[1:]
    for p in paths:
        b = os.path.basename(p)
        if b.endswith('.bz2'): b = b[:-4]
        if os.path.exists(os.path.join(outdir, b + '.jsonl')): continue
        try:
            print(json.dumps(process(p, outdir)), flush=True)
        except Exception as e:
            print(json.dumps({'k': 'E', 'file': p, 'err': repr(e)}), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
