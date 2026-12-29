#!/usr/bin/env python3
"""YBC check 'mmove': do ascenders step with the m prefix while hallucinating (or confused, stunned)?

The recordings are ttyrec OUTPUT only: no key is recorded, so "m" cannot be counted directly.  This tool counts
the messages that the m prefix and its alternatives leave behind (hack.c, NetHack 5.0.1):
  domove_bump_mon  m-prefix step into a visible monster: "You move right into <mon>." (any monster; hallucinating
                   or hostile target) or "Pardon me, <mon>." (peaceful, not hallucinating); wastes a turn
  domove_swap_with_pet  plain step, sober: "You swap places with <pet>." / "You frighten <mon>."
                   or "You stop.  <Pet> doesn't want to swap places." etc.
  uhitm: plain step into pet while Hallu/Conf/Stun: attacked, "You kill the poor <pet>!" if it dies

Run on minisforum:   python3 ybccheck_mmove.py scan OUT.json     (imports ybccheck_pets.py from the same directory)
Anywhere:            python3 tools/ybccheck_mmove.py analyze OUT.json data/ybccheck-mmove.md
"""
import sys, re, json, collections, statistics
RX_BUMP = re.compile(r'^You move right into ')
RX_PARDON = re.compile(r'^Pardon me, ')
RX_SWAP = re.compile(r'^You (?:swap places with|frighten) ')
RX_NOSWAP = re.compile(r"^You stop\.  .*(?:doesn't want to swap places|can't move diagonally|won't fit|can't move out of)")
RX_STOP = re.compile(r"^You stop\.  ")
RX_TRAVEL = re.compile(r'^Where do you want to travel to\?')
RX_POOR = re.compile(r'^You (?:kill|destroy|drown|murder|slay|dissolve|exterminate) (?:the )?poor ')
RX_YOUHIT = re.compile(r'^You (?:hit|bite|kick|punch|strike|smite|slash|thrust|pierce|whip|bash|club|slice|pound|jab|stab|chop|swing|miss|kill|destroy)\b')
RX_YELP = re.compile(r'^(?:Your |[A-Z][a-z]+ )[^.!]*\b(?:yelps|yowls|squeals|whines|whimpers)[.!]*$')
RX_WELL = re.compile(r'^Your [^.!]* (?:swings|snaps) ?')  # placeholder, unused
STATE = ('Hallu', 'Conf', 'Stun')


def st(s):
    f = [x for x in STATE if x in s['cd']]
    return '+'.join(f) if f else 'none'


def scan(outf):
    sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
    import ybccheck_pets as P
    rows = P.load_xlog()
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    games = collections.OrderedDict(); seen = set()
    for m in json.load(open(P.RAW + 'MANIFEST.json')):
        name, start = m['game']; r = X.get((name, start))
        if r is None or name in skip or int(r['turns']) < 1000 or m['id'] in seen:
            continue
        seen.add(m['id'])
        games.setdefault(('strong', name, start), (P.RAW, []))[1].append(m)
    for m in json.load(open(P.ORD + 'MANIFEST.json')):
        name, start = m['game']
        if (name, start) not in X:
            continue
        games.setdefault(('ordinary', name, start), (P.ORD + 'raw/', []))[1].append(m)
    res = []
    for (kind, name, start), (base, ps) in games.items():
        ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
        S = P.read_game(ps, base)
        c = collections.Counter(); ex = []
        for i, s in enumerate(S):
            x = s['x']; f = st(s)
            c['sent:' + f] += 1
            for tag, rx in (('bump', RX_BUMP), ('pardon', RX_PARDON), ('swap', RX_SWAP), ('noswap', RX_NOSWAP),
                            ('stop', RX_STOP), ('travelprompt', RX_TRAVEL), ('youhit', RX_YOUHIT), ('poorkill', RX_POOR)):
                if rx.match(x):
                    c[tag + ':' + f] += 1
                    if tag in ('bump', 'pardon', 'swap', 'poorkill') and (f != 'none' or tag == 'bump') and len(ex) < 8:
                        ex.append(dict(tag=tag, st=f, t=s['t'], x=x[:100], prev=S[i - 1]['x'][:80] if i else ''))
        ht = {s['t'] for s in S if 'Hallu' in s['cd']}
        # turns where a hallucinating hero's message shows hero coordinates changing between consecutive messages
        r = X[(name, start)]
        res.append(dict(kind=kind, group=ps[0]['group'], name=name, start=start, role=r.get('role'), turns=int(r['turns']),
                        observed=P.cov(ps), hallu_turns=len(ht), c=dict(c), ex=ex))
    json.dump(dict(games=res), open(outf, 'w'), separators=(',', ':'))
    print(len(res), 'games')


def pct(a, b):
    return '%.1f%%' % (100.0 * a / b) if b else 'n/a'


def analyze(scanf, outm):
    G = json.load(open(scanf))['games']
    cohorts = [('ascended', [g for g in G if g['kind'] == 'strong' and g['group'] == 'ascended']),
               ('near-ascended', [g for g in G if g['kind'] == 'strong' and g['group'] == 'near']),
               ('ordinary', [g for g in G if g['kind'] == 'ordinary'])]
    L = ['# Do ascenders use the m prefix while hallucinating? (candidate 2 follow-up)', '',
         'Tool: `tools/ybccheck_mmove.py` (scan on minisforum, `analyze` here). Cohorts as `data/ybccheck-pets.md`: strong = ascended and near-ascended games of 1,000+ turns, accounts over the book caps left out; ordinary = the 656 games of `data/ordinary-summary.md`. Message counts come from partial recordings (lower bounds); curses re-displays within 30 turns are dropped.', '',
         '## Verdict', '',
         '**The m prefix itself CANNOT BE MEASURED.** The recordings are ttyrec output only; no keystroke is stored in the raw tables (`data/cmds-summary.md`: "keys are not recorded"), and `m` prints no echo. Only the bump message it leaves behind, and the swap message a plain step leaves, are visible. See the counts below for what those messages show.', '']
    states = ['none', 'Hallu', 'Conf', 'Stun', 'other']
    def tot(gs, tag, which):
        t = 0
        for g in gs:
            for k, v in g['c'].items():
                a, _, b = k.partition(':')
                if a != tag: continue
                has = [x for x in STATE if x in b.split('+')]
                if which == 'none' and b == 'none': t += v
                elif which == 'any' and b != 'none': t += v
                elif which in STATE and which in has: t += v
        return t
    L += ['## Counts by status line state', '',
          '"state" is the status line at the message (Hallu, Conf, Stun may overlap; "any" is any of the three). sentences = recorded message sentences, a denominator for exposure.', '',
          '| cohort | games | accounts | sentences sober | sentences Hallu | Conf | Stun |', '|---|---|---|---|---|---|---|']
    for nm, gs in cohorts:
        L.append('| %s | %d | %d | %d | %d | %d | %d |' % (nm, len(gs), len({g['name'] for g in gs}), tot(gs, 'sent', 'none'), tot(gs, 'sent', 'Hallu'), tot(gs, 'sent', 'Conf'), tot(gs, 'sent', 'Stun')))
    L += ['', '| cohort | message | sober (games) | Hallu (games) | Conf (games) | Stun (games) |', '|---|---|---|---|---|---|']
    def games_with(gs, tag, which):
        n = 0
        for g in gs:
            if any(k.startswith(tag + ':') and ((which == 'none' and k == tag + ':none') or (which != 'none' and which in k.split(':')[1].split('+'))) for k in g['c']): n += 1
        return n
    lab = [('bump', '"You move right into ..." (m-prefix bump)'), ('pardon', '"Pardon me, ..." (m into a peaceful, sober)'),
           ('swap', '"You swap places with / frighten ..." (plain step, sober only)'), ('noswap', '"You stop. ... doesn\'t want to swap places" etc.'),
           ('travelprompt', 'travel prompt "Where do you want to travel to?"'), ('youhit', '"You hit/miss/kill ..." (any target)'), ('poorkill', '"You kill the poor ..." (pet kill)')]
    for nm, gs in cohorts:
        for tag, d in lab:
            L.append('| %s | %s | %d (%d) | %d (%d) | %d (%d) | %d (%d) |' % (nm, d, tot(gs, tag, 'none'), games_with(gs, tag, 'none'), tot(gs, tag, 'Hallu'), games_with(gs, tag, 'Hallu'),
                                                                       tot(gs, tag, 'Conf'), games_with(gs, tag, 'Conf'), tot(gs, tag, 'Stun'), games_with(gs, tag, 'Stun')))
    L += ['', '## Reading', '', 'A bump message is the only visible trace of an m-prefix step (any visible monster; while hallucinating the name is random, so it cannot tell a pet from a hostile). A swap message while Hallu/Conf/Stun should not happen in C; the ones seen sit right after a magic-portal prompt and are status-line lag around the level change, so read them as noise.', '']
    for nm, gs in cohorts:
        b_s = tot(gs, 'bump', 'none'); b_a = tot(gs, 'bump', 'any'); b_h = tot(gs, 'bump', 'Hallu')
        sw = tot(gs, 'swap', 'none'); swa = tot(gs, 'swap', 'any')
        hs = tot(gs, 'sent', 'Hallu'); ss = tot(gs, 'sent', 'none')
        L.append('- **%s**: bump messages: %d sober, %d while Hallu, %d while Hallu/Conf/Stun in total (per 10,000 sentences: sober %.2f, Hallu %.2f). Pet swaps (sober plain steps): %d; swaps while Hallu/Conf/Stun: %d (C allows none: a swap needs is_safemon()). Pet-kill messages while Hallu/Conf/Stun: %d.' % (
            nm, b_s, b_h, b_a, 10000.0 * b_s / ss if ss else 0, 10000.0 * b_h / hs if hs else 0, sw, swa, tot(gs, 'poorkill', 'any')))
    L += ['', '## Verbatim examples (bump, pardon, swap and pet-kill lines in a Hallu/Conf/Stun state, plus bumps)', '']
    shown = 0
    for nm, gs in cohorts:
        for g in gs:
            for e in g['ex']:
                if 'Hallu' in e['st'] or (shown < 14 and e['st'] != 'none'):
                    L.append('- %s, %s, state %s, turn %s: `%s` (previous message: `%s`)' % (nm, g['name'][:2] + '...', e['st'], e['t'], e['x'], e['prev']))
                    shown += 1
    open(outm, 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[-30:]))


if __name__ == '__main__':
    if sys.argv[1] == 'scan': scan(sys.argv[2])
    elif sys.argv[1] == 'analyze': analyze(sys.argv[2], sys.argv[3])
