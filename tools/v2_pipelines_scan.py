#!/usr/bin/env python3
# v2 copy of pipelines_scan.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Scan the raw per-piece event logs for production-pipeline events and per-level dwell.

Run on quadro (reads ~/nao/events/raw, ~/nao/xlog500.txt; writes ~/nao/events/pipelines/).
Read-only on the shared tables.  Output: scan.json = list of games, each with
  kind (ascended|near), account, role, events [(type, t, d, loc, xl, extra)], pieces [...],
  levels [(piece, loc, d, dwell_turns, features{...}, msgs)]
Message strings were checked against nethack-c/upstream/src (see PATTERNS below).
"""
import os, re, json, glob, collections

RAW = os.path.expanduser('~/nao/events/v2/rawNs')
OUT = os.path.expanduser('~/nao/events/v2/pipelines')
os.makedirs(OUT, exist_ok=True)

# C sources: trap.c water_damage_chain/water_damage ("Your X fade(s)." scrolls/spellbooks, "dilute(s)[ further]." potions),
# pray.c water_prayer ("potion(s) on the altar glow(s) light blue/black for a moment"), dosacrifice
# ("Your sacrifice is consumed in a flash of light/plume of smoke/burst of flame!"), priest.c
# ("Thou hast been rewarded for thy devotion." = protection point), read.c ("You feel charged up!"),
# uhitm.c ("divides as you hit it"), do.c revive_corpse ("rises from the dead"), dothrow.c gem_accept.
PAT = {
    'dilute': re.compile(r"Your (?:\d+ )?[^.!?]*?potions?[^.!?]*? dilutes?( further)?\."),
    'fade': re.compile(r"Your (?:\d+ )?[^.!?]*?(?:scrolls?|spellbooks?)[^.!?]*? fades?\."),
    'holy_water': re.compile(r"potions? on the altar glows? (light blue|black) for a moment"),
    'protection': re.compile(r"Thou hast been rewarded for thy devotion"),
    'cheapskate': re.compile(r"Cheapskate\."),
    'selfless': re.compile(r"Thy selfless generosity is deeply appreciated"),
    'sacrifice': re.compile(r"Your sacrifice is consumed in a (?:flash of light|plume of smoke|burst of flame)"),
    'sac_lucky': re.compile(r"glimpse a four-leaf clover"),
    'sac_hopeful': re.compile(r"You have a hopeful feeling|You have a feeling of reconciliation"),
    'xp_up': re.compile(r"You feel more experienced"),
    'pudding': re.compile(r"divides as you hit it"),
    'troll_revive': re.compile(r"troll[^.!?]* rises from the dead"),
    'charged': re.compile(r"You feel charged up"),
    'write': re.compile(r"What type of (scroll|spellbook) do you want to write\?\s*(.*)"),
    'unicorn': re.compile(r"accepts your gift"),
    'elbereth': re.compile(r"write in the dust here\?|write in the dust\?"),
    'pray': re.compile(r"You begin praying to"),
    'pray_ok': re.compile(r"You are surrounded by a shimmering light"),
    'pray_soon': re.compile(r"You feel that \w+ is (?:well-pleased|satisfied|displeased)"),
}
CAMP = {
    'boulder': re.compile(r"With great effort you move the boulder|You try to move the boulder|boulder (?:fills|plugs)|fills a pit|Perhaps that's why you cannot move past it"),
    'dig': re.compile(r"You dig a (?:pit|hole)|You succeed in cutting|You make an opening|dig a hole through"),
    'search': re.compile(r"You find a hidden"),
    'kill': re.compile(r"You (?:kill|destroy) "),
    'shop': re.compile(r"Welcome to [^.]*(?:store|shop|market|delicatessen|emporium|lighting|bookstore|supplies)|You (?:sold|bought) "),
    'temple': re.compile(r"Welcome to (?:the )?(?:\w+ )*temple|You have a (?:strange forbidding|reverent) feeling|You have a sense of (?:peace|unease)"),
    'altar': re.compile(r"There is an altar|You (?:see|feel) here an altar|altar (?:to|of) "),
    'mines_mon': re.compile(r"(?:kill|destroy|hit|miss|bite|hits|misses) (?:the )?(?:gnome|dwarf|hill orc|gnome lord|dwarf lord|gnome king)"),
    'engrave': re.compile(r"write in the dust|You engrave|Elbereth"),
    'eat': re.compile(r"You (?:finish eating|eat the)"),
}
QUEST = re.compile(r'^Home \d+')


def piece_key(path):
    b = os.path.basename(path)
    m = re.match(r'(.+?)-(\d{9,10})(?:-(\d{4}-\d\d-\d\d\.\d\d_\d\d_\d\d(?:\.\d+)?))?\.ttyrec(?:\.bz2)?\.jsonl$', b)
    return (m.group(1), m.group(2), m.group(3) or '') if m else None


def main():
    xlog = {}
    for line in open(os.path.expanduser('~/nao/xlog500.txt'), errors='replace'):
        r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
        if 'name' in r:
            xlog[(r['name'], r['starttime'])] = r
    games = collections.defaultdict(list)
    for f in glob.glob(RAW + '/*.jsonl'):
        k = piece_key(f)
        if k:
            games[(k[0], k[1])].append((k[2], f))
    out = []
    for gk, fs in sorted(games.items()):
        r = xlog.get(gk)
        if not r:
            continue
        a = r.get('achieveX', '')
        kind = 'ascended' if r['death'] == 'ascended' else (
            'near' if ('defeated_medusa' in a or 'entered_gehennom' in a or int(r['maxlvl']) >= 20) else None)
        if not kind:
            continue
        g = dict(kind=kind, account=gk[0], start=gk[1], role=r['role'], turns=int(r['turns']), events=[], levels=[], pieces=[])
        for ts, f in sorted(fs):
            M = []
            for l in open(f):
                try:
                    e = json.loads(l)
                except Exception:
                    continue
                if e.get('k') == 'H':
                    g['pieces'].append(dict(file=os.path.basename(f), first=e.get('first_T'), last=e.get('last_T')))
                if e.get('k') == 'm' and e.get('t') is not None:
                    M.append(e)
            seen = set(); U = []
            for e in M:
                key = (e['t'], e['x'][:80])
                if key in seen:
                    continue
                seen.add(key); U.append(e)
            pname = os.path.basename(f)
            # dwell per (loc, d) within the piece, gaps capped at 300 turns
            dw = collections.Counter(); feat = collections.defaultdict(collections.Counter)
            prev = None
            for i, e in enumerate(U):
                lk = (str(e.get('loc')), e.get('d'))
                if prev is not None:
                    gap = e['t'] - prev['t']
                    if 0 <= gap <= 300:
                        dw[(str(prev.get('loc')), prev.get('d'))] += gap
                prev = e
                feat[lk]['msgs'] += 1
                x = e['x']
                for name, rx in CAMP.items():
                    if rx.search(x):
                        feat[lk][name] += 1
                for name, rx in PAT.items():
                    m = rx.search(x)
                    if not m:
                        continue
                    extra = None
                    if name == 'xp_up':
                        ctx = ' '.join(u['x'] for u in U[max(0, i - 14):i])
                        extra = 'wraith' if 'wraith corpse' in ctx else 'other'
                    if name == 'write':
                        extra = m.group(2).strip(' │')[:30]
                        if len(extra) < 3:
                            continue
                    if name == 'protection':
                        g0 = max((u.get('g') or 0) for u in U[max(0, i - 10):i + 1])
                        g1 = min((u.get('g') if u.get('g') is not None else g0) for u in U[i:i + 6]) if i + 1 < len(U) else None
                        extra = (g0 - g1) if g1 is not None else None
                    g['events'].append([name, e['t'], e.get('d'), str(e.get('loc')), e.get('xl'), extra, pname])
                    feat[lk][name] += 1
            for lk, secs in dw.items():
                g['levels'].append([pname, lk[0], lk[1], secs, dict(feat[lk])])
        out.append(g)
    json.dump(out, open(OUT + '/scan.json', 'w'))
    print(len(out), 'games', sum(len(g['events']) for g in out), 'events')


if __name__ == '__main__':
    main()
