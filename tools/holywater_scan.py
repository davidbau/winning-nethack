#!/usr/bin/env python3
"""Holy water, diluted potions, faded scrolls: per-game events from the rawN message tables.

Run on minisforum (reads /share/u/davidbau/nao/events/rawN/MANIFEST.json and the pieces it lists, ~/nao/xlog500.txt):
    python3 holywater_scan.py OUT.json            (about two minutes; read-only on the shared tables)
then  python3 tools/holywater_analyze.py OUT.json data/holywater-summary.json data/holywater-summary.md   (any machine).

Cohort: the book's strong players, the rawN groups 'ascended' and 'near' (near-ascender = not ascended and Medusa defeated,
Gehennom entered or deepest level 20+), games of 1,000+ turns, accounts over the book caps left out (more than 100 games of 1,000+
turns or more than 500 games of 100+ turns), exactly as tools/enchant_armor_plan.py.  One game = (account, start time); its
pieces are merged in time order.

Message strings were checked against nethack-c/upstream/src:
  pray.c water_prayer      "The potions on the altar glow light blue for a moment." / "One of the potion[s] ..." / "Some of the ..."
                           (One/Some of = other potions on the altar; "The potion ... glows" = exactly one water changed; black = cross-aligned altar)
  dothrow.c/do.c doaltarobj  "N uncursed clear potions land on the altar." (no flash = uncursed), "There is a black flash as N potions of
                           water hit the altar." (cursed), amber flash (blessed)
  trap.c water_damage      "Your <stack> dilute[s][ further]." (potion, whole stack, no count in the text), "Your <stack> fade[s]."
                           (scroll or spellbook); fountain.c dipfountain calls it with force, so a dip always damages
  potion.c potion_dip      "What do you want to dip N uncursed potions of water into?" then H2Opotion_dip:
                           "Your N potions of water glow with a light blue aura." (the dipped stack is blessed, one holy water is used up)
The dilute and fade messages carry no count; the stack size is taken from the dip prompt just before ("Dip 3 uncursed diluted
sky blue potions into the fountain? [yn]").  A dilute or fade with no matching dip prompt is 'other' (falling into water, rust
trap and so on).
"""
import os, re, json, sys, collections

RAW = '/share/u/davidbau/nao/events/rawN/'
XLOG = os.path.expanduser('~/nao/xlog500.txt')

BUCW = r'(?:uncursed |blessed |cursed )?'
WATER = r'(?:clear potions?|potions? of (?:holy |unholy )?water)'
RX = {
    'drop': re.compile(r'^(A|An|\d+) (.+?) (?:lands?|land) on the altar\.?$'),
    'flash': re.compile(r'^There is an? (black|amber) flash as (a|an|\d+) (.+?) hits? the altar\.?$'),
    'glow': re.compile(r'^(The|One of the|Some of the) (potions?) on the altar glows? (light blue|black) for a moment'),
    'pray': re.compile(r'^You begin praying to'),
    'pickup': re.compile(r'^(?:You have (?:a little )?(?:trouble|difficulty) (?:lifting|removing) )?[a-zA-Z] - (an?|\d+) (blessed |uncursed |cursed )?(' + WATER + r')(?: \((\d+) in total\))?\.?'),
    'prompt_dip': re.compile(r'^Dip (a|an|\d+) (.+?) into the (.+?)\? \[yn\]'),
    'prompt_into': re.compile(r'^What do you want to dip (.+?) into\?'),
    'dilute': re.compile(r'^Your (.+?) (dilutes?)( further)?\.?$'),
    'fade': re.compile(r'^Your (.+?) fades?\.?$'),
    'aura': re.compile(r'^Your (.+?) glows? with (a light blue|an amber) aura'),
}
BULK = re.compile(r'fall into|sink like a rock|crawl out|gush of water|swept|You enter the water|You jump into|You are (?:now )?(?:in|under) water|Your .* (?:gets|get) wet|rust trap|waterlogged')


def norm(name):
    """item phrase without count, article, BUC, 'diluted', singular form"""
    n = re.sub(r'^(?:a|an|\d+) ', '', name.strip())
    n = re.sub(r'\b(?:uncursed|blessed|cursed|diluted) ', '', n)
    n = re.sub(r'\b(potion|scroll|spellbook)s\b', r'\1', n)
    return n.strip()


def parse_count(tok):
    return 1 if tok.lower() in ('a', 'an') else int(tok)


def read_game(pieces):
    """sentences of one game in order: list of dict(t,d,loc,cd,x,piece,cls)"""
    out = []
    seen_prior = set()          # (t, x) of earlier pieces
    last_seen = {}              # curses: sentence -> t of last kept occurrence
    for pi, m in enumerate(pieces):
        cls = m['layout_class']
        this = set()
        for l in open(RAW + m['path']):
            try:
                e = json.loads(l)
            except Exception:
                continue
            if e.get('k') != 'm' or e.get('t') is None:
                continue
            key = (e['t'], e['x'])
            if key in seen_prior or key in this:
                continue
            this.add(key)
            for s in re.split(r'  +', e['x'].replace('│', ' ')):
                s = s.strip()
                if not s:
                    continue
                if cls == 'curses':
                    # the curses message window shows old lines again for a few turns: keep the first sighting
                    lt = last_seen.get(s)
                    if lt is not None and 0 <= e['t'] - lt <= 30:
                        continue
                    last_seen[s] = e['t']
                out.append(dict(t=e['t'], d=e.get('d'), loc=e.get('loc'), xl=e.get('xl'), cd=e.get('cd') or [], x=s, p=pi, cls=cls))
        seen_prior |= this
    return out


def find_prompt(S, i, name):
    """the dip prompt just before sentence i whose item matches name; returns dict(n, buc, src, diluted, text) or None"""
    s = S[i]
    for j in range(i - 1, max(-1, i - 9), -1):
        u = S[j]
        if s['t'] - u['t'] > 3 or u['p'] != s['p']:
            break
        m = RX['prompt_dip'].match(u['x'])
        if m and norm(m.group(2)) == norm(name):
            return dict(n=parse_count(m.group(1)), src=m.group(3), diluted='diluted' in m.group(2), x=u['x'][:100],
                        buc=(re.search(r'(uncursed|blessed|cursed)', m.group(2)) or [None, None])[1])
    return None


def scan_game(S):
    ev = []
    pile = 0                    # uncursed/cursed water on the altar square (this level)
    other = False
    pile_d = None
    last_d = None
    for i, s in enumerate(S):
        x = s['x']
        if s['d'] is not None:
            if last_d is not None and s['d'] != last_d:
                pile = 0; other = False
            last_d = s['d']
        base = dict(t=s['t'], d=s['d'], xl=s['xl'], i=i, cls=s['cls'], x=x[:120])
        m = RX['drop'].match(x)
        fl = None if m else RX['flash'].match(x)
        if m or fl:
            if m:
                n = parse_count(m.group(1)); nm = m.group(2); color = None
            else:
                color = fl.group(1); n = parse_count(fl.group(2)); nm = fl.group(3)
            if re.search(r'potions?\b', nm):
                if re.search(r'^' + BUCW + WATER + r'$', nm):
                    blessed = ('blessed' in nm) or ('holy water' in nm and 'unholy' not in nm) or color == 'amber'
                    if not blessed:
                        pile += n
                    ev.append(dict(base, k='drop_water', n=n, blessed=blessed))
                else:
                    other = True
            continue
        m = RX['pray'].match(x)
        if m:
            ev.append(dict(base, k='pray', pile=pile))
            continue
        m = RX['glow'].match(x)
        if m:
            c1 = pile
            # pickup of the blessed water right after
            c2 = None
            for j in range(i + 1, min(len(S), i + 25)):
                u = S[j]
                if u['t'] - s['t'] > 15:
                    break
                pm = RX['pickup'].match(u['x'])
                if pm and (pm.group(2) == 'blessed ' or 'holy' in pm.group(3)):
                    c2 = parse_count(pm.group(1)); break
            ev.append(dict(base, k='glow', who=m.group(1), plural=m.group(2) == 'potions', color=m.group(3), pile=c1, pickup=c2))
            pile = 0
            continue
        m = RX['pickup'].match(x)
        if m and m.group(2) != 'blessed ' and 'holy' not in m.group(3):
            pile = max(0, pile - parse_count(m.group(1)))
        m = RX['aura'].match(x)
        if m:
            name = m.group(1)
            n = 1
            mm = re.match(r'(\d+) (.+)$', name)
            if mm:
                n = int(mm.group(1)); name = mm.group(2)
            into = None
            for j in range(i - 1, max(-1, i - 9), -1):
                u = S[j]
                if s['t'] - u['t'] > 3 or u['p'] != s['p']:
                    break
                if RX['prompt_into'].match(u['x']):
                    into = u['x'][:100]
                    break
            ev.append(dict(base, k='aura', color=m.group(2), n=n, item=norm(name), into=into))
            continue
        m = RX['dilute'].match(x) or RX['fade'].match(x)
        if m:
            fade = RX['fade'].match(x) is not None
            name = m.group(1)
            if fade and not re.search(r'scroll|spellbook|parchment', name):
                continue
            if not fade and 'potion' not in name:
                continue
            ctx = ' '.join(S[j]['x'] for j in range(max(0, i - 2), min(len(S), i + 3)) if abs(S[j]['t'] - s['t']) <= 1)
            pr = find_prompt(S, i, name)
            ev.append(dict(base, k='fade' if fade else 'dilute', item=norm(name), called=' called ' in name,
                           further=bool(not fade and m.group(3)), diluted_prefix='diluted' in name,
                           prompt=pr, bulk=bool(BULK.search(ctx)), hallu='Hallu' in s['cd']))
    return ev


def main():
    outf = sys.argv[1]
    rows = []
    for l in open(XLOG, errors='replace'):
        d = dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv)
        if 'name' in d and 'starttime' in d and 'turns' in d:
            rows.append(d)
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    man = json.load(open(RAW + 'MANIFEST.json'))
    games = collections.OrderedDict()
    seen = set()
    drop = collections.Counter()
    for m in man:
        name, start = m['game']
        r = X.get((name, start))
        if r is None:
            drop['no xlog row'] += 1; continue
        if name in skip:
            drop['capped account'] += 1; continue
        if int(r['turns']) < 1000:
            drop['under 1000 turns'] += 1; continue
        if m['id'] in seen:
            continue
        seen.add(m['id'])
        games.setdefault((name, start), []).append(m)
    res = []
    for (name, start), ps in games.items():
        ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
        r = X[(name, start)]
        iv = sorted((m.get('first_T') or 0, m.get('last_T') or 0) for m in ps)
        cov = 0; cur = None
        for a, b in iv:
            if cur is None or a > cur[1]:
                if cur: cov += cur[1] - cur[0]
                cur = [a, b]
            else:
                cur[1] = max(cur[1], b)
        if cur: cov += cur[1] - cur[0]
        S = read_game(ps)
        res.append(dict(name=name, start=start, kind=ps[0]['group'], role=r.get('role'), turns=int(r['turns']), observed=cov,
                        first_T=min(a for a, b in iv), layouts=sorted({m['layout_class'] for m in ps}),
                        n_pieces=len(ps), events=scan_game(S)))
    json.dump(dict(games=res, excluded=dict(drop), capped_accounts=len(skip)), open(outf, 'w'), separators=(',', ':'))
    print(len(res), 'games', len({g['name'] for g in res}), 'accounts', sum(len(g['events']) for g in res), 'events', dict(drop))


if __name__ == '__main__':
    main()
