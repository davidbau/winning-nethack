#!/usr/bin/env python3
"""First polypile / holy water made / marker scroll written, per game, from raw per-piece message tables.
Run on quadro: python3 firsts_scan.py  -> ~/nao/events/firsts/firsts.json
C checks: pray.c water_prayer ("potions on the altar glow light blue"), potion.c H2Opotion_dip ("... with a light blue aura"),
zap.c zapwrapup ("You feel shuddering vibrations." only when an object on a zapped floor pile was destroyed),
write.c (failure lines at 240-350; success = no failure line; spellbook success "warps strangely")."""
import os, re, json, glob, collections
RAW = os.path.expanduser('~/nao/events/raw'); OUT = os.path.expanduser('~/nao/events/firsts'); os.makedirs(OUT, exist_ok=True)
FAIL = re.compile(r"don't know how to write|fail to write|marker dries|too dry|give up on|tear it up|Great Yendorian|fan-fiction|not blank|obscene|No mere dungeon|enough information|Never mind|can't write|slip from|can't create braille|don't know whether")
HW_ALTAR = re.compile(r"potions? on the altar glows? light blue for a moment")
HW_DIP = re.compile(r"potions? of water glows? with a light blue aura|potions? of (?:water )?glows? with a light blue aura")
HW_SEEN = re.compile(r"(?:blessed|holy)[^.\"]{0,30}potions? of (?:holy )?water|potions? of holy water")
DILUTE = re.compile(r"potions?[^.!?]{0,60}dilutes?( further)?\.")
POT_WATER = re.compile(r"potions? of water")
WRITE = re.compile(r"What type of (scroll|spellbook) do you want to write\?\s*(.*)")
SHUD = re.compile(r"shuddering vibrations")
POLYDIP = re.compile(r"Dip [^\"]{0,60}into the potion of polymorph|into the potion of polymorph")
ZAP = re.compile(r"What do you want to zap")
def pk(p):
    m = re.match(r'(.+?)-(\d{9,10})(?:-.*)?\.ttyrec(?:\.bz2)?\.jsonl$', os.path.basename(p)); return (m.group(1), m.group(2)) if m else None
xlog = {}
for line in open(os.path.expanduser('~/nao/xlog500.txt'), errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: xlog[(r['name'], r['starttime'])] = r
games = collections.defaultdict(list)
for f in glob.glob(RAW + '/*.jsonl'):
    k = pk(f)
    if k: games[k].append(f)
out = []
for gk, fs in sorted(games.items()):
    r = xlog.get(gk)
    if not r: continue
    a = r.get('achieveX', '')
    kind = 'ascended' if r['death'] == 'ascended' else ('near' if ('defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20) else ('ordinary' if os.environ.get('FIRSTS_ORDINARY') else None))   # FIRSTS_ORDINARY: ordinary_firsts.sh
    if not kind: continue
    g = dict(kind=kind, account=gk[0], start=gk[1], role=r['role'], turns=int(r['turns']), pieces=[], ev={})
    def rec(name, e, extra=None):
        d = dict(t=e['t'], d=e.get('d'), xl=e.get('xl'), hp=e.get('hp'), ac=e.get('ac'), x=e['x'][:90], extra=extra)
        L = g['ev'].setdefault(name, [])
        L.append(d)
    for f in sorted(fs):
        M = []
        for l in open(f):
            try: e = json.loads(l)
            except Exception: continue
            if e.get('k') == 'H': g['pieces'].append([e.get('first_T'), e.get('last_T')])
            if e.get('k') == 'm' and e.get('t') is not None: M.append(e)
        M.sort(key=lambda e: e['t'])
        seen = set(); U = []
        for e in M:
            key = (e['t'], e['x'][:80])
            if key in seen: continue
            seen.add(key); U.append(e)
        for i, e in enumerate(U):
            x = e['x']
            if HW_ALTAR.search(x): rec('hw_altar', e)
            if HW_DIP.search(x): rec('hw_dipwater', e)
            if HW_SEEN.search(x): rec('hw_seen', e)
            if DILUTE.search(x): rec('dilute', e)
            if SHUD.search(x): rec('shudder', e)
            if POLYDIP.search(x): rec('polydip', e)
            m = WRITE.search(x)
            if m:
                ans = m.group(2).strip(' |')[:40]
                nxt = [u for u in U[i+1:i+8] if u['t'] - e['t'] <= 3]
                fail = any(FAIL.search(u['x']) for u in nxt)
                rec('write_' + m.group(1), e, dict(ans=ans, fail=fail, nxt=[u['x'][:60] for u in nxt[:4]]))
            if ZAP.search(x):
                ctx = [u for u in U[max(0, i-80):i] if 0 <= e['t'] - u['t'] <= 25]
                drops = sum(1 for u in ctx if 'You drop' in u['x'])
                later = [u for u in U[i+1:i+25] if u['t'] - e['t'] <= 6]
                pick = any('Pick up what' in u['x'] for u in later)
                dirq = any('In what direction' in u['x'] for u in later)
                if dirq and drops >= 4:
                    rec('zap_after_drops', e, dict(drops=drops, pick=pick))
    out.append(g)
json.dump(out, open(OUT + '/firsts.json', 'w'))
print(len(out), 'games')
