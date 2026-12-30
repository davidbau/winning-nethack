#!/usr/bin/env python3
"""Numbers and write-up for dips into holy water, from holydip_scan.py output.
usage: holydip_analyze.py SCAN.json OUT.json OUT.md
Every count is a lower bound (partial recordings).  A dip = one holy (or unholy) water bottle used.  Classes come from the item
name in the glow message ("Your 3 scrolls of enchant armor glow with a light blue aura.").  Quartiles are inclusive."""
import json, re, sys, statistics, collections

scan = json.load(open(sys.argv[1]))
GAMES = scan['games']
NG = len(GAMES)

WATER = re.compile(r'^(?:diluted )?(?:potions? (?:of|called) (?:holy |unholy )?[Ww]ater|clear potions?|potions? of water)')
ARMOR = re.compile(r'\b(cloak|cloaks|boots|helm|helmet|hat|cap|gloves|gauntlets|shield|mail|armor|shirt|robe|bracers|plate|jacket|mummy wrapping|coat|buckler|crystal plate|fedora|dented pot|visored helmet|hard hat|boots|kicking boots|alchemy smock|apron|leather armor|elven mithril|dragon scales|tribal)\b', re.I)
WEAPON = re.compile(r'\b(sword|saber|dagger|daggers|katana|axe|mace|spear|lance|bow|arrows?|darts?|shuriken|knife|club|whip|hammer|flail|pick-axe|trident|scimitar|polearm|bardiche|halberd|glaive|javelin|crossbow|sling|boomerang|aklys|athame|quarterstaff|morning star|pick|unicorn horn|silver saber|claymore|broadsword|long sword|two-handed|dwarvish mattock|bec de corbin|partisan|runesword|rapier|orcish|elven|dwarvish|stiletto|tsurugi|yumi|ya|lucern|ranseur|spetum|voulge|fauchard|guisarme|bill-guisarme|lochaber|scalpel)\b', re.I)
TOOL = re.compile(r'\b(bag|sack|lamp|candle|candles|candelabrum|bell|marker|horn|towel|stethoscope|kit|camera|blindfold|key|whistle|flute|harp|drum|crystal ball|mirror|lens|tinning|saddle|leash|pick-axe|can of grease|lock pick|credit card|tin opener|figurine|cream pie|magic lamp|oil lamp|brass lantern|beartrap|land mine|icebox|chest|box|bugle|horn)\b', re.I)
GEM = re.compile(r'\b(stones?|gems?|luckstones?|loadstones?|touchstones?|glass|diamond|ruby|emerald|sapphire|amethyst|topaz|opal|garnet|jade|agate|citrine|jasper|fluorite|obsidian|turquoise|aquamarine|jet|rock|boulder)\b', re.I)
FOOD = re.compile(r'\b(corpse|corpses|tin|lembas|ration|rations|egg|eggs|cram|apple|orange|banana|melon|pancake|candy|fortune cookie|wafer|wafers|food|slime mold|sprig|clove|carrot|tripe|meatball|lump of royal jelly|cream pie|kelp|eucalyptus)\b', re.I)


def stackname(item):
    """item phrase without count, article, BUC, 'diluted'"""
    n = re.sub(r'^(?:a|an|the|\d+) ', '', item.strip())
    return n


def singular(n):
    return re.sub(r'\b(potion|scroll|spellbook|ring|wand|amulet|bag|stone|ration|wafer|dagger|arrow|dart)s\b', r'\1', n)


ALIAS = [(re.compile(r'^(?:magic )?lamp(?: called .*)?$|^magic lamp$|^oil lamp$|^lamp \(lit\)$'), 'lamp or magic lamp'),
         (re.compile(r'^bag called holding$|^bag of holding$'), 'bag of holding'),
         (re.compile(r'^(?:luckstones?|stones? called (?:luck|Luckstone|luckstone).*)$|^luckstone named .*'), 'luckstone'),
         (re.compile(r'^(?:touchstones?|stones? called touch.*)$'), 'touchstone'),
         (re.compile(r'^gray stones?$'), 'gray stone (unidentified)')]


def classify(item):
    c, st = classify0(item)
    if c in ('scroll', 'other potion') and st.startswith('called '):
        st = st[7:]
    for rx, name in ALIAS:
        if rx.match(st):
            return ('gem or stone' if 'stone' in name else 'tool'), name
    return c, st


def classify0(item):
    """returns (class, subtype)"""
    n = stackname(item)
    diluted = n.startswith('diluted ')
    n2 = re.sub(r'^diluted ', '', n)
    s = singular(n2)
    if WATER.match(n):
        return 'potion of water', 'water'
    if re.match(r'^potions? ', s) or re.search(r'\bpotions?\b', s):
        m = re.match(r'^potion(?:s)? of (.+?)(?: named .*)?$', s)
        if m:
            return 'other potion', m.group(1)
        m = re.match(r'^potion(?:s)? called (.+)$', s)
        if m:
            return 'other potion', 'called ' + m.group(1)
        return 'other potion', 'unidentified (' + s + ')'
    if re.search(r'\bscrolls?\b|^unlabeled scroll|parchment', s):
        m = re.match(r'^scroll(?:s)? of (.+?)(?: named .*)?$', s)
        if m:
            return 'scroll', m.group(1)
        m = re.match(r'^scroll(?:s)? called (.+)$', s)
        if m:
            return 'scroll', 'called ' + m.group(1)
        if s.startswith('unlabeled'):
            return 'scroll', 'blank paper (unlabeled)'
        return 'scroll', 'unidentified'
    if re.search(r'\bspellbooks?\b', s) or s.startswith('Book of the Dead'):
        if s.startswith('Book of the Dead'):
            return 'quest artifact (invocation)', 'Book of the Dead'
        m = re.match(r'^spellbook of (.+)$', s)
        return 'spellbook', m.group(1) if m else 'unidentified'
    if re.match(r'^(?:Candelabrum of Invocation|Bell of Opening)', s):
        return 'quest artifact (invocation)', s.split(' of ')[0]
    if s.startswith('Amulet of Yendor') or s.startswith('cheap plastic imitation'):
        return 'quest artifact (invocation)', 'Amulet of Yendor'
    if re.match(r'^(?:ring|rings)\b|\bring of ', s) or re.search(r'\b[a-z ]+ ring$', s) and 'ring' in s.split():
        m = re.match(r'^ring of (.+)$', s)
        return 'ring', m.group(1) if m else 'unidentified'
    if re.search(r'\bamulet\b', s):
        m = re.match(r'^amulet of (.+)$', s)
        return 'amulet', m.group(1) if m else 'unidentified'
    if re.search(r'\bwands?\b', s):
        m = re.match(r'^wand of (.+)$', s)
        return 'wand', m.group(1) if m else 'unidentified'
    if re.search(r'\bunicorn horn\b', s):
        return 'tool', 'unicorn horn'
    if FOOD.search(s) and not TOOL.search(s):
        return 'food', s
    if GEM.search(s) and not ARMOR.search(s):
        return 'gem or stone', s
    if ARMOR.search(s) or re.match(r'^pair of ', s):
        return 'armor', s
    if TOOL.search(s):
        return 'tool', s
    if WEAPON.search(s):
        return 'weapon', s
    return 'other', s


def dist(v):
    v = sorted(v)
    if not v:
        return None
    q = statistics.quantiles(v, n=4, method='inclusive') if len(v) > 1 else [v[0]] * 3
    return dict(n=len(v), median=statistics.median(v), q1=q[0], q3=q[2], max=v[-1], mean=round(sum(v) / len(v), 2), sum=sum(v))


def bins(v):
    n = len(v)
    if not n:
        return None
    b = [('1', sum(1 for x in v if x == 1)), ('2-4', sum(1 for x in v if 2 <= x <= 4)), ('5-9', sum(1 for x in v if 5 <= x <= 9)), ('10+', sum(1 for x in v if x >= 10))]
    return {k: dict(n=c, pct=round(100 * c / n, 1)) for k, c in b}


def pct(a, b):
    return round(100 * a / b, 1) if b else None


def worn(e):
    m = re.search(r'\((being worn|wielded|weapon in hand|alternate weapon; not wielded|in quiver|lit)\)', e['prompt'])
    return m.group(1) if m else None


def tidy_item(it):
    return re.sub(r'^\d+ ', '', it)


# ---------- collect
DIPS = []   # (game, event, class, subtype)
for g in GAMES:
    for e in g['events']:
        if e['k'] == 'dip':
            c, st = classify(e['item'])
            DIPS.append((g, e, c, st))
HOLY = [x for x in DIPS if x[1]['eff'] in ('blessed', 'uncursed')]
UNHOLY = [x for x in DIPS if x[1]['eff'] in ('cursed', 'unblessed')]


def summarize(rows, total_games=NG):
    """rows: list of (g,e,c,st)"""
    per = collections.Counter(g['name'] + '|' + g['start'] for g, e, c, st in rows)
    games = len(per)
    accts = len({g['name'] for g, e, c, st in rows})
    ns = [e['n'] for g, e, c, st in rows]
    eff = collections.Counter(e['eff'] for g, e, c, st in rows)
    return dict(dips=len(rows), games=games, accounts=accts, pct_games=pct(games, total_games), per_game=dist(list(per.values())),
                units=sum(ns), stack=dist(ns), stack_bins=bins(ns), effects=dict(eff),
                share_dips=pct(len(rows), len(HOLY)))


def example(rows, k=3):
    out = []; seen = set()
    for g, e, c, st in sorted(rows, key=lambda r: -r[1]['n']):
        if g['name'] in seen:
            continue
        seen.add(g['name'])
        out.append('%s-%s turn %s: "%s" then "%s"' % (g['name'], g['start'], e['t'], e['prompt'], e['x']))
        if len(out) >= k:
            break
    return out


def analyze():
    R = {}
    R['cohort'] = dict(games=NG, accounts=len({g['name'] for g in GAMES}), ascended=sum(1 for g in GAMES if g['kind'] == 'ascended'),
                       near=sum(1 for g in GAMES if g['kind'] == 'near'))
    R['totals'] = dict(glow_dips=len(DIPS), holy_dips=len(HOLY), unholy_dips=len(UNHOLY),
                       holy_games=len({g['name'] + g['start'] for g, *_ in HOLY}),
                       holy_accounts=len({g['name'] for g, *_ in HOLY}),
                       effects=dict(collections.Counter(e['eff'] for g, e, c, st in DIPS)),
                       per_game=dist(list(collections.Counter(g['name'] + '|' + g['start'] for g, *_ in HOLY).values())))
    nochange = [(g, e) for g in GAMES for e in g['events'] if e['k'] == 'nochange']
    R['totals']['interesting_no_change'] = dict(events=len(nochange), games=len({g['name'] + g['start'] for g, e in nochange}))
    # classes
    byc = collections.defaultdict(list)
    for r in HOLY:
        byc[r[2]].append(r)
    R['classes'] = {}
    for c, rows in sorted(byc.items(), key=lambda kv: -len(kv[1])):
        s = summarize(rows)
        sub = collections.defaultdict(list)
        for r in rows:
            sub[r[3]].append(r)
        s['top_types'] = [dict(type=t, **{k: v for k, v in summarize(rs).items() if k in ('dips', 'games', 'accounts', 'pct_games', 'units', 'stack', 'effects', 'share_dips')})
                          for t, rs in sorted(sub.items(), key=lambda kv: -len(kv[1]))[:14]]
        s['examples'] = example(rows)
        R['classes'][c] = s
    # types across classes (flat ranking)
    flat = collections.defaultdict(list)
    for r in HOLY:
        flat[(r[2], r[3])].append(r)
    R['types'] = [dict(cls=c, type=t, **{k: v for k, v in summarize(rs).items() if k in ('dips', 'games', 'pct_games', 'units', 'stack', 'effects', 'share_dips', 'accounts')})
                  for (c, t), rs in sorted(flat.items(), key=lambda kv: -len(kv[1]))[:40]]
    # worn or wielded (the dip prompt shows "(being worn)", "(wielded)")
    R['worn'] = {}
    for c in ('armor', 'ring', 'amulet', 'weapon', 'tool'):
        rows = byc.get(c, [])
        R['worn'][c] = dict(dips=len(rows), marked=dict(collections.Counter(worn(r[1]) for r in rows if worn(r[1]))))
    # unholy
    R['unholy'] = dict(summarize(UNHOLY), examples=example(UNHOLY, 4),
                       by_class=dict(collections.Counter(r[2] for r in UNHOLY)),
                       top=[(r[3], n) for r, n in []])
    ut = collections.Counter((r[2], r[3]) for r in UNHOLY)
    R['unholy']['top'] = [['%s: %s' % k, v] for k, v in ut.most_common(12)]
    # first dip per game
    firsts = collections.OrderedDict()
    for g in GAMES:
        hs = [(e['t'], e['i'], c, st, e) for gg, e, c, st in HOLY if gg is g]
        if hs:
            hs.sort(key=lambda r: (r[0], r[1]))
            firsts[g['name'] + '|' + g['start']] = (g, hs)
    scov = {k: v for k, v in firsts.items() if (v[0].get('first_T') or 0) <= 100}
    R['first'] = {}
    for tag, F in (('all_games', firsts), ('from_start', scov)):
        cc = collections.Counter(); tt = collections.Counter(); turn = collections.defaultdict(list)
        for k, (g, hs) in F.items():
            cc[hs[0][2]] += 1
            tt[hs[0][2] + ': ' + hs[0][3]] += 1
        n = len(F)
        R['first'][tag] = dict(games=n, by_class=[[c, v, pct(v, n)] for c, v in cc.most_common()], by_type=[[c, v, pct(v, n)] for c, v in tt.most_common(15)])
    # first-ever dip of each type: median turn among games recorded from the start; and share of games in which class's first dip precedes others
    firstturn = collections.defaultdict(list)
    for k, (g, hs) in scov.items():
        seen = {}
        for t, i, c, st, e in hs:
            key = c if c not in ('scroll', 'other potion') else c + ': ' + st
            if key not in seen:
                seen[key] = t
        for key, t in seen.items():
            firstturn[key].append(t)
    R['first_turn'] = sorted([dict(key=k, games=len(v), median_turn=statistics.median(v), q1=dist(v)['q1'], q3=dist(v)['q3']) for k, v in firstturn.items() if len(v) >= 5],
                             key=lambda r: r['median_turn'])
    # per-game bottle use
    pg = collections.Counter(g['name'] + '|' + g['start'] for g, e, c, st in HOLY)
    R['bottles_per_game'] = dist(list(pg.values()))
    R['bottles_per_game_all_games'] = dist([pg.get(g['name'] + '|' + g['start'], 0) for g in GAMES])
    R['bottles_per_game_from_start'] = dist([pg.get(g['name'] + '|' + g['start'], 0) for g in GAMES if (g.get('first_T') or 0) <= 100])
    # water stack: net bottles
    wat = [r for r in HOLY if r[2] == 'potion of water' and r[1]['eff'] == 'blessed']
    R['water_net'] = dict(dips=len(wat), made=sum(r[1]['n'] for r in wat), net=sum(r[1]['n'] - 1 for r in wat))
    # share of bottles vs share of units
    tot_units = sum(r[1]['n'] for r in HOLY)
    R['unit_share'] = {c: pct(sum(r[1]['n'] for r in rs), tot_units) for c, rs in byc.items()}
    R['bottle_share_net'] = None
    # drinking and nochange
    dr = collections.defaultdict(list)
    for g in GAMES:
        ev = g['events']
        for e in ev:
            if e['k'] == 'drink':
                w_ = e['what']
                if w_ in ('purified', 'cured'):
                    after_awe = any(o['k'] == 'drink' and o['what'] == 'awe' and 0 <= e['i'] - o['i'] <= 4 for o in ev)
                    w_ = w_ + ('_after_awe' if after_awe else '_other_source')
                dr[w_].append((g, e))
    R['drink'] = {k: dict(events=len(v), games=len({g['name'] + g['start'] for g, e in v}), accounts=len({g['name'] for g, e in v}),
                          examples=['%s-%s turn %s: "%s"' % (g['name'], g['start'], e['t'], e['x']) for g, e in v[:2]]) for k, v in dr.items()}
    # concentration
    acc = collections.Counter(g['name'] for g, *_ in HOLY)
    top = acc.most_common(5)
    R['concentration'] = dict(top5=top, top5_share=pct(sum(v for k, v in top), len(HOLY)))
    # sensitivity: non-curses pieces only
    nc = [r for r in HOLY if r[1]['cls'] != 'curses']
    R['noncurses'] = dict(holy_dips=len(nc), by_class=dict(collections.Counter(r[2] for r in nc).most_common()))
    # group comparison
    R['groups'] = {k: dict(games=sum(1 for g in GAMES if g['kind'] == k), dips=sum(1 for r in HOLY if r[0]['kind'] == k),
                           games_with=len({r[0]['name'] + r[0]['start'] for r in HOLY if r[0]['kind'] == k})) for k in ('ascended', 'near')}
    # games with at least one dip and class presence
    R['classes_per_game'] = dist([len({r[2] for r in rs}) for rs in [[r for r in HOLY if r[0] is g] for g in GAMES] if rs])
    # other-class audit
    R['other_audit'] = collections.Counter(r[3] for r in HOLY if r[2] == 'other').most_common(25)
    return R


def fmt(d):
    if not d:
        return 'n/a'
    return 'median %s, quartiles %s to %s, max %s (n=%d)' % (d['median'], d['q1'], d['q3'], d['max'], d['n'])


def write_md(R, path):
    L = []
    w = L.append
    T = R['totals']
    w('# Holy water dips: what strong players bless, in what stacks\n')
    w('Source: rawN per-piece message tables, same cohort and de-duplication as `data/holywater-summary.md` (%d games, %d accounts: %d ascended, %d near-ascended). Scanner `tools/holydip_scan.py`, summary `tools/holydip_analyze.py`, numbers `data/holydip-summary.json`. Counts are lower bounds (recordings are partial).\n' % (R['cohort']['games'], R['cohort']['accounts'], R['cohort']['ascended'], R['cohort']['near']))
    w('## Rules (potion.c H2Opotion_dip, mkobj.c bless/unbless/curse/uncurse)\n')
    w(RULES + '\n')
    w('## 1. All holy-water dips\n')
    w('* Dips that changed something: **%d** (%d with holy water, %d with unholy water), in %d games from %d accounts (%s of the %d strong games). Effects: %s.' % (T['glow_dips'], T['holy_dips'], T['unholy_dips'], T['holy_games'], T['holy_accounts'], pct(T['holy_games'], NG), NG, T['effects']))
    w('* Holy dips (one bottle each) per game with any: %s. Over all %d games: %s; games recorded from the start: %s.' % (fmt(T['per_game']), NG, fmt(R['bottles_per_game_all_games']), fmt(R['bottles_per_game_from_start'])))
    w('* Classes of thing blessed in one game (games with any): %s.' % fmt(R['classes_per_game']))
    w('* Concentration: top five accounts hold %s%% of the holy dips (%s). Groups: %s.' % (R['concentration']['top5_share'], R['concentration']['top5'], R['groups']))
    w('* Dips with no visible change ("Interesting..." right after the dip prompt; holy water on an already blessed thing or plain water on something it cannot harm; not separable): %d in %d games.' % (T['interesting_no_change']['events'], T['interesting_no_change']['games']))
    w('* Water stacks blessed: %d dips made %d holy waters and used %d bottles: net %d.\n' % (R['water_net']['dips'], R['water_net']['made'], R['water_net']['dips'], R['water_net']['net']))
    w('## 2. By class of the dipped item (holy water only: light blue = blessed, amber = uncursed a cursed item)\n')
    w('| class | dips | share of bottles | games | %% of %d games | accounts | dips per game (games with any) | stack median (quartiles) | max | light blue | amber |' % NG)
    w('|---|---|---|---|---|---|---|---|---|---|---|')
    for c, s in R['classes'].items():
        st = s['stack']
        w('| %s | %d | %s%% | %d | %s%% | %d | %s | %s (%s to %s) | %s | %d | %d |' % (c, s['dips'], s['share_dips'], s['games'], s['pct_games'], s['accounts'], s['per_game']['median'], st['median'], st['q1'], st['q3'], st['max'], s['effects'].get('blessed', 0), s['effects'].get('uncursed', 0)))
    w('\nShare of items (units) rather than bottles: %s.\n' % R['unit_share'])
    for c, s in R['classes'].items():
        w('### %s\n' % c)
        w('* %d dips in %d games from %d accounts (%s%% of games); dips per game with any: %s; units blessed %d; stack size: %s; shares %s; effects %s.' % (s['dips'], s['games'], s['accounts'], s['pct_games'], fmt(s['per_game']), s['units'], fmt(s['stack']), {k: '%s (%s%%)' % (v['n'], v['pct']) for k, v in s['stack_bins'].items()}, s['effects']))
        w('* Types: ' + '; '.join('%s %d dips / %d games (stack median %s)' % (t['type'], t['dips'], t['games'], t['stack']['median']) for t in s['top_types'][:10]) + '.')
        for e in s['examples']:
            w('  * ' + e)
        w('')
    w('## 3. What they bless first\n')
    for tag, lab in (('from_start', 'games recorded from the start (first_T <= 100)'), ('all_games', 'all games with a dip')):
        f = R['first'][tag]
        w('First holy dip of the game, %s, %d games: ' % (lab, f['games']) + '; '.join('%s %d (%s%%)' % tuple(x) for x in f['by_class']) + '.')
        w('By type: ' + '; '.join('%s %d (%s%%)' % tuple(x) for x in f['by_type'][:12]) + '.\n')
    w('Median turn of the first holy dip of each kind (games recorded from the start, at least 5 games):\n')
    for r in R['first_turn']:
        w('* %s: turn %s (quartiles %s to %s), %d games' % (r['key'], r['median_turn'], r['q1'], r['q3'], r['games']))
    w('\n## 4. Ranking by type (all classes)\n')
    w('| class | type | dips | games | % games | stack median | units |')
    w('|---|---|---|---|---|---|---|')
    for r in R['types'][:30]:
        w('| %s | %s | %d | %d | %s%% | %s | %d |' % (r['cls'], r['type'], r['dips'], r['games'], r['pct_games'], r['stack']['median'], r['units']))
    w('Worn or wielded when dipped (from the dip prompt): %s.\n' % R['worn'])
    w('\n## 5. Unholy water (black = cursed, brown = unblessed)\n')
    u = R['unholy']
    w('* %d dips in %d games from %d accounts; by class %s; top %s; stack %s.' % (u['dips'], u['games'], u['accounts'], u['by_class'], u['top'][:8], fmt(u['stack'])))
    for e in u['examples']:
        w('  * ' + e)
    w('\n## 6. Drinking\n')
    for k, v in R['drink'].items():
        w('* %s: %d events in %d games (%d accounts). e.g. %s' % (k, v['events'], v['games'], v['accounts'], v['examples'][:1]))
    w('\nThrowing holy water and holy water used on monsters leave no distinctive message line in these tables and are not counted. "full of awe" is holy water drunk by a non-chaotic living hero; "purified" follows it when lycanthropy is cured; "burns like acid" is ambiguous (holy water for a chaotic or undead hero, unholy for a lawful one).\n')
    w('## Caveats\n')
    w('* The dip prompt does not name the water, and the effect text names the colour only: a dip with holy water on an already blessed item shows nothing and reads like a plain-water dip. Only dips that changed something are counted: every number is a floor of the bottles used.')
    w('* Classes are read from the item name in the glow message, which carries the stack count; worn, wielded or lit state comes from the dip prompt ("(being worn)"), which shows it only for items the hero has identified as such. Cursed-versus-uncursed before the dip is the colour (amber = was cursed).')
    w('* Curses-layout pieces repaint old lines; the scan keeps the first sighting inside 30 turns. Non-curses sensitivity: %d dips, classes %s.' % (R['noncurses']['holy_dips'], R['noncurses']['by_class']))
    w('* Audit of class "other": %s.' % R['other_audit'])
    open(path, 'w').write('\n'.join(L) + '\n')


RULES = """A potion of water dipped into holy water (blessed): the whole stack you dip is one object, so the whole stack changes at once and exactly one bottle of the holy water is used up (a stack of holy water dipped into counts as one potion consumed). A cursed stack becomes uncursed ("glows amber"). Anything not cursed and not already blessed becomes blessed ("glows with a light blue aura"). So a cursed stack needs two dips, one for each step; a stack that is already blessed does nothing, and dipping a stack into plain water harms it instead (potions dilute, scrolls and books go blank). Unholy (cursed) water does the opposite: a blessed stack becomes uncursed ("glows brown"), anything else becomes cursed ("glows with a black aura"); it is also one bottle for the whole stack. Because the change applies to the stack and costs one bottle whatever its size, a stack is worth blessing in proportion to its count; and only identical objects stack (same type, same BUC, same dilution), which is why blanking a mixed pile is expensive but a single scroll type is cheap. Blessed water dipped into a stack of water makes N holy waters for one bottle (N-1 net)."""


def main():
    R = analyze()
    json.dump(R, open(sys.argv[2], 'w'), indent=1, default=str)
    write_md(R, sys.argv[3])


if __name__ == '__main__':
    main()
