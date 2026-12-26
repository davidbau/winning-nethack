#!/usr/bin/env python3
"""Replay ttyrec pieces and snapshot every on-screen list of worn/wielded items.

usage: armor_screens.py LIBDIR OUTDIR NPROC piece-list-file
LIBDIR holds a copy of events_extract.py (used read-only for its status-line parser).
Each snapshot: [T, dlvl, xl, ac, [[letter, text, flag], ...]] where flag is
w (being worn), h (weapon in hand), a (alternate/quivered), r (ring/amulet slot text), '' (plain item).
Row-0 marker messages are logged as ['m', T, text].
"""
import sys, os, re, json, bz2, multiprocessing
sys.path.insert(0, sys.argv[1])
import events_extract as ee
OUT = sys.argv[2]
LINE = re.compile(r'(?:^|\s)([A-Za-z]) - (.+?)\s*$')
MARK = re.compile(r'finish your dressing|You are now wearing|You finish taking off|You were wearing|You now wield|You are (?:empty|bare) handed|being worn\)\.$|weapon in hand\)\.$|You cannot (?:remove|take)|welds itself to your|You swap')

def flag(txt):
    if '(being worn)' in txt: return 'w'
    if '(weapon in hand)' in txt or '(wielded)' in txt or '(weapon in hand' in txt: return 'h'
    if '(alternate weapon' in txt or '(in quiver' in txt: return 'a'
    if re.search(r'\(on (?:left|right) hand\)', txt): return 'r'
    return ''

def do(path):
    base = os.path.basename(path)
    outp = os.path.join(OUT, base + '.snap.json')
    if os.path.exists(outp): return
    ctx = ee.Ctx(); res = []; last = None; lastmark = None
    for ts, chunk in ee.records(path):
        ctx.stream.feed(chunk)
        d = ctx.screen.dirty
        if 22 in d or 23 in d: ctx.status()
        trig = (b'being worn' in chunk) or (b'weapon in hand' in chunk)
        if 0 in d:
            r0 = ctx.line(0).strip()
            if MARK.search(r0) and r0 != lastmark and ctx.T is not None:
                res.append(['m', ctx.T, ctx.dlvl, ctx.xl, ctx.ac, re.sub(r'\s+', ' ', r0)[:160]]); lastmark = r0
        ctx.screen.dirty.clear()
        if trig and ctx.T is not None:
            items = []
            for y in range(0, 22):
                row = ctx.line(y)
                if ' - ' not in row: continue
                m = LINE.search(row)
                if not m: continue
                # take the last "X - " that starts the menu column: search all
                for mm in re.finditer(r'(?:^|\s)([A-Za-z]) - (.+?)(?=\s{2,}[^\s]|$)', row):
                    txt = mm.group(2).strip()
                    items.append([mm.group(1), txt[:100], flag(txt)])
            if any(i[2] for i in items):
                key = json.dumps(items)
                if key != last:
                    res.append([ctx.T, ctx.dlvl, ctx.xl, ctx.ac, items]); last = key
    json.dump(res, open(outp, 'w'), separators=(',', ':'))

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    paths = [l.strip() for l in open(sys.argv[4]) if l.strip()]
    with multiprocessing.Pool(int(sys.argv[3])) as p:
        for i, _ in enumerate(p.imap_unordered(do, paths)):
            if i % 50 == 0: print(i, len(paths), flush=True)
