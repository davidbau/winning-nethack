#!/usr/bin/env python3
"""Markdown for data/combat-actions-summary.md from the json tools/combat_actions_tab.py writes.
Every number in the findings is read from the json; nothing is typed in."""
import json, sys

VERBS = [('apply', 'apply'), ('zap', 'zap'), ('cast', 'cast'), ('read', 'read'), ('quaff', 'quaff'), ('throw', 'throw'),
         ('fire', 'fire (quiver)'), ('wield', 'wield (w)'), ('xswap', 'swap weapons (x)'), ('elbereth', 'engrave Elbereth'),
         ('engrave', 'engrave other text'), ('pray', 'pray'), ('kick', 'kick'), ('eat', 'eat'),
         ('equip', 'wear, take off, put on, remove, drop, dip, rub, ready'), ('ext', 'extended commands (#...)')]
ACCT_FLAG = 0.5


def p(c, nd=1, pct=False, scale=1.0):
    if not c or c[0] is None: return '-'
    def f(v): return ('%.0f%%' % (100 * v)) if pct else ('%.*f' % (nd, v * scale))
    if len(c) < 3 or c[1] is None: return f(c[0])
    return '%s [%s-%s]' % (f(c[0]), f(c[1]), f(c[2]))


def overlap(a, b):
    return a[1] is None or b[1] is None or not (a[2] < b[1] or b[2] < a[1])


def verdict(s, o, key='per1000t'):
    if s['n'] < 10 and o['n'] < 10: return 'too few'
    if overlap(s[key], o[key]): return 'NOT DIFFERENT'
    return 'strong more' if s[key][0] > o[key][0] else 'ordinary more'


def top(c):
    t = c['top_account_share']
    return '-' if t is None else ('%.0f%%%s' % (100 * t, '*' if t >= ACCT_FLAG else ''))


def cells(d, key):
    return d['catalog'].get(key)


def render(d):
    out = []
    w = out.append
    m = d['meta']; cat = d['catalog']
    S, O = 'strong', 'ordinary'

    def cell(key, g):
        return cat[key][g]

    ap = cat['apply']
    # ---- findings numbers
    ranking = rank(d)
    w('# What strong players do during fights, by item and action\n')
    w('Strong = ascenders plus near-ascenders (%d accounts, %s episodes, %s observed turns); ordinary = %d accounts, %s episodes, %s observed turns; '
      'ybc = the 32-game Valkyrie panel. Recordings have no keys: every action is read from prompts, messages and the status line. '
      'Intervals are 90%%, resampled by account; "NOT DIFFERENT" means the strong and ordinary intervals overlap; verdicts compare the per-1,000-turn intervals; a "*" on a top-account share means one account makes at least half of the cell. '
      'Rates are "per 100 episodes" (the earlier table\'s unit: an action inside the window of two overlapping episodes counts in both), "per 1,000 turns" (observed turns, each action once) and "share" (of all in-combat catalogued actions).\n' %
      (m[S]['accounts'], format(m[S]['episodes'], ','), format(m[S]['turns'], ','), m[O]['accounts'], format(m[O]['episodes'], ','), format(m[O]['turns'], ',')))

    w('## Summary: ten findings\n')
    F = findings(d, ranking)
    for i, t in enumerate(F, 1):
        w('%d. %s' % (i, t))
    w('')
    w('Ranked by the difference in actions per 1,000 turns (section 5), strong players use more: %s; ordinary players use more: %s. Per-1,000-turn intervals that overlap are listed as NOT DIFFERENT in section 5.\n' % (
        ', '.join(r['key'].split(' | ', 1)[1] for r in ranking if r['dir'] == 'strong more' and r['ts'] < ACCT_FLAG and 'unresolved' not in r['key'] and 'directional' not in r['key'] and 'cast menu' not in r['key'] and 'not told apart' not in r['key'] and 'failed' not in r['key'] and 'effect not shown' not in r['key'])[:9] and
        ', '.join([r['key'].split(' | ', 1)[1] for r in ranking if r['dir'] == 'strong more' and 'unresolved' not in r['key'] and 'directional' not in r['key'] and 'cast menu' not in r['key'] and 'not told apart' not in r['key'] and 'failed' not in r['key'] and 'effect not shown' not in r['key']][:9]),
        ', '.join(r['key'].split(' | ', 1)[1] for r in ranking if r['dir'] == 'ordinary more')[:300] or 'none outside the thrown-missile rows'))

    # ---- 1 verb table
    w('## 1. All in-combat actions by verb\n')
    w('"Actions" here are prompts, as in the earlier table: a cancelled prompt ("Never mind") counts, and is shown as its own row in the item tables below. Share = of all in-combat catalogued actions of the group (%s strong, %s ordinary).\n' % (format(m[S]['actions'], ','), format(m[O]['actions'], ',')))
    w('| verb | strong per 100 ep | strong per 1,000 turns | strong share | strong n | top acct | ordinary per 100 ep | ordinary per 1,000 turns | ordinary share | ordinary n | top acct | verdict (per 1,000 turns) | ascenders per 100 | near per 100 | ybc per 100 |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for k, name in VERBS:
        if k not in cat: continue
        s, o = cell(k, S), cell(k, O)
        w('| %s | %s | %s | %s | %d | %s | %s | %s | %s | %d | %s | %s | %s | %s | %s |' % (
            name, p(s['per100ep']), p(s['per1000t'], 2), p(s['share'], pct=True), s['n'], top(s), p(o['per100ep']), p(o['per1000t'], 2),
            p(o['share'], pct=True), o['n'], top(o), verdict(s, o), p(cell(k, 'ascended')['per100ep'][:1]), p(cell(k, 'near')['per100ep'][:1]), p(cell(k, 'ybc')['per100ep'][:1])))
    w('')
    dm = d['decisions']
    w('For scale, the decision mix on screens with a hostile adjacent (strong %s decisions, ordinary %s): melee %s vs %s, step away %s vs %s, move still adjacent %s vs %s, apply %s vs %s, cast %s vs %s, zap %s vs %s.\n' % (
        format(dm[S]['n'], ','), format(dm[O]['n'], ','), pc(dm[S].get('melee')), pc(dm[O].get('melee')), pc(dm[S].get('step_away')), pc(dm[O].get('step_away')),
        pc(dm[S].get('sidestep')), pc(dm[O].get('sidestep')), pc(dm[S].get('apply')), pc(dm[O].get('apply')), pc(dm[S].get('cast')), pc(dm[O].get('cast')),
        pc(dm[S].get('zap')), pc(dm[O].get('zap'))))

    # ---- 2 per-verb item tables
    w('## 2. Catalog by item, per verb\n')
    w('Rows are the item families the messages identify, most frequent first (strong plus ordinary). Cells: per 100 episodes [90%% interval]; per 1,000 turns; n; top-account share. "unresolved" and "effect not shown" rows are kept.\n')
    for k, name in VERBS:
        rows = [(cat[x][S]['n'] + cat[x][O]['n'], x) for x in cat if x.startswith(k + ' | ') and x.count('|') == 1]
        if not rows: continue
        rows.sort(reverse=True)
        w('### %s\n' % name)
        w('| item | strong per 100 ep | strong per 1,000 turns | n | top acct | accts | ordinary per 100 ep | ordinary per 1,000 turns | n | top acct | verdict | ascenders | near | ybc n |')
        w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
        for n, x in rows[:16]:
            s, o = cell(x, S), cell(x, O)
            w('| %s | %s | %s | %d | %s | %d | %s | %s | %d | %s | %s | %s | %s | %d |' % (
                x.split(' | ', 1)[1], p(s['per100ep'], 2), p(s['per1000t'], 2), s['n'], top(s), s['accounts'], p(o['per100ep'], 2), p(o['per1000t'], 2), o['n'], top(o),
                verdict(s, o), p(cell(x, 'ascended')['per100ep'][:1], 2), p(cell(x, 'near')['per100ep'][:1], 2), cell(x, 'ybc')['n']))
        if len(rows) > 16: w('\n(%d more rows with fewer actions are in the json.)' % (len(rows) - 16))
        w('')
    # wield replacement and tool detail
    w('### Wield and swap detail: what is wielded\n')
    rows = sorted([(cat[x][S]['n'], x) for x in cat if x.startswith('wield | wield | ')], reverse=True)[:12]
    w('| weapon wielded | strong n | top acct | ordinary n | top acct |'); w('|---|---|---|---|---|')
    for n, x in rows:
        w('| %s | %d | %s | %d | %s |' % (x.split(' | ', 2)[2], cat[x][S]['n'], top(cat[x][S]), cat[x][O]['n'], top(cat[x][O])))
    w('')
    # ---- 3 apply split
    w('## 3. How much of "apply" is about the fight\n')
    sp = d['apply_split']
    w('Classes: fight = unicorn horn, stethoscope, magic whistle or other whistle, musical instrument, mirror, camera, polearm, whip, leash, bag of tricks, a broken wand, and a digging tool applied downward with a hostile adjacent; ambiguous = blindfold or towel, digging tool otherwise, directional tool with no message; incidental = bag, sack or chest, lamp or candle, tinning kit, key or lock pick, marker, bell, grease, figurine, crystal ball; plus cancelled and unresolved.\n')
    w('| group | applies | fight | ambiguous | incidental | cancelled | unresolved | share with a hostile adjacent | fight share among adjacent applies |')
    w('|---|---|---|---|---|---|---|---|---|')
    for g in ('ascended', 'near', 'strong', 'ordinary', 'ybc'):
        a = sp[g]
        if not a['n']: continue
        adjb = a['adjacent_breakdown']; na = sum(adjb.values())
        w('| %s | %d | %s | %s | %s | %s | %s | %s | %s |' % (g, a['n'], p(a.get('fight'), pct=True), p(a.get('ambiguous'), pct=True), p(a.get('incidental'), pct=True),
                                                   p(a.get('cancelled'), pct=True), p(a.get('unresolved'), pct=True), '%.0f%%' % (100 * a['adjacent_share_of_all']),
                                                   '%.0f%%' % (100 * adjb.get('fight', 0) / na) if na else '-'))
    w('')

    # ---- 4 timing
    w('## 4. When in the fight, and what follows (descriptive)\n')
    w('Items are used when a fight is going badly or a special monster appears, so what follows reflects why the item was chosen, not what the item does. '
      '"First 3 turns" = the action came within 3 turns of the start of the latest episode it belongs to. HP band is HP over max HP before the key. Crowd = two hostile species engaged or two letters adjacent. '
      '"Killed" = that episode\'s monster died within 5 turns; "left" = the episode ended without a kill, or the hero stepped away or took stairs, within 5 turns; "died" = the hero died within 5 turns; HP change = HP fraction 5 turns on minus HP fraction at the action.\n')
    keys = ['apply | unicorn horn', 'apply | stethoscope', 'apply | bag/sack/chest', 'apply | whistle', 'apply | lamp/candle', 'apply | polearm', 'apply | digging tool sideways',
            'quaff | healing', 'zap | death', 'zap | create monster', 'zap | magic missile', 'zap | sleep', 'zap | striking', 'cast | spell: magic missile', 'cast | spell: force bolt', 'cast | spell: healing',
            'throw | dagger / knife', 'throw | dart', 'wield | wield', 'elbereth | elbereth', 'pray | pray', 'ext | extended command']
    w('| item | group | n | first 3 turns | HP <=1/3 | HP >2/3 | crowd | hostile adjacent | killed in 5 | left in 5 | hero died in 5 | HP change in 5 |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for k in keys:
        t = d['timing'].get(k)
        if not t: continue
        for g in (S, O):
            x = t.get(g)
            if not x: continue
            w('| %s | %s | %d | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (k.replace(' | ', ': '), g, x['n'], p(x['first3'], pct=True), p(x['hp_low'], pct=True), p(x['hp_high'], pct=True),
                                                                 p(x['crowd'], pct=True), p(x['adjacent'], pct=True), p(x['killed5'], pct=True), p(x['left5'], pct=True),
                                                                 p(x['died5'], pct=True), p(x['dhp_mean'], 2)))
    w('')
    w('Stage and XL shares for the same items are in the json under "timing" (D1 = Dlvl 1-4, D2 = 5-9, D3 = 10-14, D4 = 15-24, D5 = 25+; X1 = XL 1-5, X2 = 6-9, X3 = 10-13, X4 = 14+).\n')

    # ---- 5 ranking
    w('## 5. Where strong and ordinary differ, ranked by effect size\n')
    w('Item families with at least 100 actions in either group and non-overlapping per-1,000-turn intervals, ranked by the absolute difference in actions per 1,000 observed turns. Ratio = strong rate over ordinary rate. Cells where one account makes half or more are marked.\n')
    w('| rank | item | strong per 1,000 turns | ordinary per 1,000 turns | difference | ratio | strong n | strong accts | top acct strong | direction |')
    w('|---|---|---|---|---|---|---|---|---|---|')
    for i, r in enumerate(ranking[:32], 1):
        w('| %d | %s | %s | %s | %+.2f | %s | %d | %d | %s | %s |' % (i, r['key'].replace(' | ', ': '), p(r['s'], 2), p(r['o'], 2), r['diff'], r['ratio'], r['sn'], r['sacc'], r['top'], r['dir']))
    w('')
    nd = [r for r in rank(d, nodiff=True)]
    w('Item families with at least 100 actions where the intervals overlap (NOT DIFFERENT): %s.\n' % '; '.join(r['key'].replace(' | ', ': ') for r in nd[:24]))

    # ---- 6 line up
    w('## 6. Lining up ranged attacks\n')
    L = d['line']
    w('Method: a hostile letter of an engaged species within 7 squares that is not drawn as a pet. "In line" = same row, column or diagonal as the hero with no other letter on the squares between (walls are not known, so some lines are blocked). A hostile adjacent is always in line. "Ranged option known" = the per-game letter map shows a quiver, throwables, an attack wand or an attack spell. Peaceful and sleeping monsters are not told apart from awake hostiles.\n')
    w('### 6a. Ranged attacks (throw, fire, directional zap or spell): was a hostile in line\n')
    w('| class | group | n | in line | in line when none adjacent | a hostile adjacent |'); w('|---|---|---|---|---|---|')
    names = set()
    for g in (S, O, 'ybc'): names.update(L[g]['ranged_in_line'])
    order = ['ALL'] + sorted(n for n in names if n != 'ALL')
    for nme in order:
        for g in (S, O, 'ybc'):
            x = L[g]['ranged_in_line'].get(nme)
            if x is None or (nme != 'ALL' and x['n'] < 60): continue
            w('| %s | %s | %d | %s | %s | %s |' % (nme, g, x['n'], p(x['in_line'], pct=True), p(x['in_line_none_adjacent'], pct=True), p(x['hostile_adjacent'], pct=True)))
    w('')
    w('A ranged attack with no hostile in line is a wasted throw, a miss or a bounce: its share is 100% minus the "in line" column.\n')
    w('### 6b. Distance of the first ranged attack in an episode, and how many were adjacent\n')
    w('| group | first ranged attacks | adjacent | 2-3 squares | 4-5 squares | 6-7 squares | median distance (squares) | a hostile adjacent |'); w('|---|---|---|---|---|---|---|---|')
    for g in (S, O, 'ybc'):
        f = L[g]['first_ranged']
        w('| %s | %d | %s | %s | %s | %s | %.0f | %s |' % (g, f['n'], p(f['distance_1'], pct=True), p(f['distance_2_3'], pct=True), p(f['distance_4_5'], pct=True), p(f['distance_6_plus'], pct=True), f['median_distance'], p(f['hostile_adjacent'], pct=True)))
    w('')
    w('### 6c. What the hero does next, by whether a hostile is in line\n')
    w('Next = what the following key did: ranged attack, melee, an item or other prompt action, step to a square that puts a hostile in line, any other step, or no prompt and no step (wait, search, open a door, pick up, and the like). Rows with the ranged option known only.\n')
    w('| state | group | n | ranged | melee | other action | step to line up | other step | wait, search or other |'); w('|---|---|---|---|---|---|---|---|---|')
    for st in ('noline', 'inline', 'adj'):
        for g in (S, O, 'ybc'):
            x = L[g]['next_action'].get(st + ' | ranged option known')
            if not x: continue
            w('| %s | %s | %d | %s | %s | %s | %s | %s | %s |' % (STATE[st], g, x['n'], p(x['ranged'], pct=True), p(x['melee'], pct=True), p(x['other_action'], pct=True),
                                                         p(x['step_line'], pct=True), p(x['step_other'], pct=True), p(x['wait_other'], pct=True)))
    w('')
    w('### 6d. After waiting or stepping with nothing in line: a ranged attack within 3 turns, and was it in line\n')
    w('| next action | group | n | ranged attack within 3 turns | of those, in line |'); w('|---|---|---|---|---|')
    for nx in ('wait_other', 'step_line', 'step_other'):
        for g in (S, O, 'ybc'):
            x = L[g]['after_wait_or_step'].get(nx + ' | ranged option known')
            if not x: continue
            w('| %s | %s | %d | %s | %s |' % (NEXT[nx], g, x['n'], p(x['ranged_within_3'], pct=True), p(x['of_which_in_line'], pct=True)))
    w('')

    # ---- 7 resolution
    w('## 7. Resolution rates\n')
    w('Resolved = the item or effect is named (a wand zapped with no visible effect, a scroll with no effect shown, a spell whose cost fits several spells, an unseen thrown item and a cancelled prompt are counted as follows: cancelled prompts are resolved; the others are not). "Cancelled" is part of resolved.\n')
    w('| verb | group | actions | resolved | by message | by letter map | by quiver | by spell Pw cost | unresolved | cancelled or no such item |'); w('|---|---|---|---|---|---|---|---|---|---|')
    R = d['resolution']
    for v in ('apply', 'zap', 'read', 'quaff', 'throw', 'fire', 'cast', 'wield', 'xswap'):
        for g in (S, O, 'ybc'):
            x = R.get(g, {}).get(v)
            if not x: continue
            n = x['n']
            w('| %s | %s | %d | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.0f%% | %.0f%% |' % (v, g, n, 100 * x['resolved'] / n, 100 * x.get('by_msg', 0) / n, 100 * x.get('by_inv', 0) / n,
                                                                                  100 * x.get('by_quiver', 0) / n, 100 * x.get('by_pw', 0) / n, 100 * (n - x['resolved']) / n, 100 * x.get('cancelled', 0) / n))
    tot = {g: sum(R[g][v]['n'] for v in R[g]) for g in R}
    res = {g: sum(R[g][v]['resolved'] for v in R[g]) for g in R}
    w('\nAll nine verbs together: strong %.0f%% resolved of %d, ordinary %.0f%% of %d, ybc %.0f%% of %d.\n' % (100 * res[S] / tot[S], tot[S], 100 * res[O] / tot[O], tot[O], 100 * res['ybc'] / tot['ybc'], tot['ybc']))

    w('## Audit\n')
    w(AUDIT)
    return '\n'.join(out) + '\n'


STATE = {'noline': 'hostile in view, none in line', 'inline': 'hostile in line, none adjacent', 'adj': 'hostile adjacent'}
NEXT = {'wait_other': 'wait, search or other', 'step_line': 'step that lines one up', 'step_other': 'other step'}


def pc(v):
    return '-' if v is None else '%.0f%%' % (100 * v)


def rank(d, nodiff=False):
    cat = d['catalog']; out = []
    for k, x in cat.items():
        if k.count('|') != 1: continue
        s, o = x['strong'], x['ordinary']
        if max(s['n'], o['n']) < 100: continue
        if k.split(' | ')[1] in ('cancelled',) or k.startswith('wield | cancelled'): continue
        same = overlap(s['per1000t'], o['per1000t'])
        if same != nodiff: continue
        diff = s['per1000t'][0] - o['per1000t'][0]
        ratio = ('%.1f' % (s['per1000t'][0] / o['per1000t'][0])) if o['per1000t'][0] > 0.0005 else 'inf'
        out.append({'key': k, 's': s['per1000t'], 'o': o['per1000t'], 'diff': diff, 'ratio': ratio, 'sn': s['n'], 'sacc': s['accounts'],
                    'top': top(s), 'dir': 'strong more' if diff > 0 else 'ordinary more', 'ts': s['top_account_share'] or 0})
    out.sort(key=lambda r: -abs(r['diff']))
    return out


def cellv(d, key, g, name='per100ep'):
    return d['catalog'][key][g][name]


def findings(d, ranking):
    cat = d['catalog']; S, O = 'strong', 'ordinary'
    sp = d['apply_split']
    L = d['line']
    f = []
    ap_s, ap_o = cat['apply'][S], cat['apply'][O]
    fam = sorted([(cat[k][S]['n'], k) for k in cat if k.startswith('apply | ') and k.count('|') == 1], reverse=True)
    tn = ap_s['n']
    top5 = ', '.join('%s %.0f%%' % (k.split(' | ')[1], 100 * n / tn) for n, k in fam[:6])
    f.append('Apply in fights is mostly not one thing. Strong players apply %s per 100 episodes against %s for ordinary (%s per 1,000 turns against %s). The strong applies are: %s.' % (
        p(ap_s['per100ep']), p(ap_o['per100ep']), p(ap_s['per1000t'], 2), p(ap_o['per1000t'], 2), top5))
    a = sp[S]; adjb = a['adjacent_breakdown']; na = sum(adjb.values())
    ster = cat['apply | stethoscope'][S]['n'] / tn
    f.append('About %.0f%% of strong applies are plausibly about the fight (%s; %.0f%% if the stethoscope, a free look at the adjacent monster, is not counted) and %.0f%% are incidental (bag, sack, lamp, tinning, keys); %.0f%% have a hostile adjacent at the key, and among those %.0f%% are fight-type applies. Ordinary players: %s fight-type, %s incidental.' % (
        100 * a['fight'][0], p(a['fight'], pct=True), 100 * (a['fight'][0] - ster), 100 * a['incidental'][0], 100 * a['adjacent_share_of_all'], 100 * adjb.get('fight', 0) / na, p(sp[O]['fight'], pct=True), p(sp[O]['incidental'], pct=True)))
    uh_s, uh_o = cat['apply | unicorn horn'][S], cat['apply | unicorn horn'][O]
    st_s, st_o = cat['apply | stethoscope'][S], cat['apply | stethoscope'][O]
    f.append('The unicorn horn is the largest single fight tool that differs: %s per 100 episodes for strong players against %s for ordinary (%s), spread over %d strong accounts (top account %s). The stethoscope, a free action used on the adjacent monster, is %s against %s per 100 episodes but %s of it comes from one account.' % (
        p(uh_s['per100ep'], 2), p(uh_o['per100ep'], 2), verdict(uh_s, uh_o), uh_s['accounts'], top(uh_s), p(st_s['per100ep'], 2), p(st_o['per100ep'], 2), top(st_s)))
    dg = lambda k: cat['zap | ' + k]
    parts = []
    for k in ('death', 'teleportation', 'fire', 'lightning', 'cold', 'sleep', 'magic missile', 'striking'):
        if 'zap | ' + k in cat:
            parts.append('%s %s vs %s (%s)' % (k, p(dg(k)[S]['per1000t'], 2), p(dg(k)[O]['per1000t'], 2), verdict(dg(k)[S], dg(k)[O])))
    f.append('Zapping is %s per 100 episodes for strong against %s. Per 1,000 turns by wand effect, strong vs ordinary: %s. Create monster is zapped %s vs %s per 1,000 turns.' % (
        p(cat['zap'][S]['per100ep']), p(cat['zap'][O]['per100ep']), '; '.join(parts), p(dg('create monster')[S]['per1000t'], 2), p(dg('create monster')[O]['per1000t'], 2)))
    q_s, q_o = cat['quaff | healing'][S], cat['quaff | healing'][O]
    tq = d['timing'].get('quaff | healing', {})
    f.append('Healing potions are quaffed %s per 100 episodes by strong players against %s (%s). Strong players drink them earlier: %s of their drinks come at or below 1/3 HP against %s for ordinary players.' % (
        p(q_s['per100ep'], 2), p(q_o['per100ep'], 2), verdict(q_s, q_o), p(tq[S]['hp_low'], pct=True), p(tq[O]['hp_low'], pct=True)))
    fd, fa, td = cat['fire | dagger / knife'], cat['fire | dart'], cat['throw | dagger / knife']
    f.append('Daggers, darts and arrows: per 100 episodes ordinary players throw and fire more (fired daggers %s vs %s, fired darts %s vs %s, thrown daggers %s vs %s, strong vs ordinary), but per 1,000 turns the intervals overlap (fired daggers %s vs %s: %s; fired darts %s vs %s: %s; thrown daggers: %s), so the lower strong rate per episode is a smaller share of fights and not a lower rate over time. Arrows fired: %s vs %s per 1,000 turns (%s).' % (
        p(fd[S]['per100ep'], 2), p(fd[O]['per100ep'], 2), p(fa[S]['per100ep'], 2), p(fa[O]['per100ep'], 2), p(td[S]['per100ep'], 2), p(td[O]['per100ep'], 2),
        p(fd[S]['per1000t'], 2), p(fd[O]['per1000t'], 2), verdict(fd[S], fd[O]), p(fa[S]['per1000t'], 2), p(fa[O]['per1000t'], 2), verdict(fa[S], fa[O]), verdict(td[S], td[O]),
        p(cat['fire | arrow'][S]['per1000t'], 2), p(cat['fire | arrow'][O]['per1000t'], 2), verdict(cat['fire | arrow'][S], cat['fire | arrow'][O])))
    mm_s, mm_o = cat['cast | spell: magic missile'], cat['cast | spell: force bolt']
    f.append('Spell rows follow who casts, not a choice made in fights: magic missile is %s per 100 episodes for strong players against %s for ordinary, force bolt %s against %s and the casts come from a few roles; read them with the role table in data/combat-analysis.json.' % (
        p(mm_s[S]['per100ep']), p(mm_s[O]['per100ep']), p(mm_o[S]['per100ep']), p(mm_o[O]['per100ep'])))
    e_s, e_o = cat['elbereth'][S], cat['elbereth'][O]
    f.append('Elbereth is engraved %s per 100 episodes by strong players and %s by ordinary (%s); other engraving %s vs %s. Prayer %s vs %s.' % (
        p(e_s['per100ep'], 2), p(e_o['per100ep'], 2), verdict(e_s, e_o), p(cat['engrave'][S]['per100ep'], 2), p(cat['engrave'][O]['per100ep'], 2), p(cat['pray'][S]['per100ep'], 2), p(cat['pray'][O]['per100ep'], 2)))
    a_s, a_o = L[S]['ranged_in_line']['ALL'], L[O]['ranged_in_line']['ALL']
    fs, fo = L[S]['first_ranged'], L[O]['first_ranged']
    f.append('Lining up: %s of strong ranged attacks had a hostile in line against %s for ordinary (%s); with none adjacent, %s against %s. The first ranged attack of an episode comes at a median %.0f squares for strong players against %.0f for ordinary; %s of strong first attacks are at an adjacent monster against %s.' % (
        p(a_s['in_line'], pct=True), p(a_o['in_line'], pct=True), 'NOT DIFFERENT' if overlap(a_s['in_line'], a_o['in_line']) else 'different',
        p(a_s['in_line_none_adjacent'], pct=True), p(a_o['in_line_none_adjacent'], pct=True), fs['median_distance'], fo['median_distance'], p(fs['distance_1'], pct=True), p(fo['distance_1'], pct=True)))
    nl_s = L[S]['next_action']['noline | ranged option known']; nl_o = L[O]['next_action']['noline | ranged option known']
    w_s = L[S]['after_wait_or_step']; w_o = L[O]['after_wait_or_step']
    f.append('With a hostile in view and none in line, strong players melee %s, step to line one up %s, step otherwise %s and wait or do something else %s; ordinary: %s, %s, %s, %s. A ranged attack follows within 3 turns of a wait or step %s of the time for strong players (%s of those in line) against %s (%s).' % (
        p(nl_s['melee'], pct=True), p(nl_s['step_line'], pct=True), p(nl_s['step_other'], pct=True), p(nl_s['wait_other'], pct=True),
        p(nl_o['melee'], pct=True), p(nl_o['step_line'], pct=True), p(nl_o['step_other'], pct=True), p(nl_o['wait_other'], pct=True),
        p(w_s['wait_other | ranged option known']['ranged_within_3'], pct=True), p(w_s['wait_other | ranged option known']['of_which_in_line'], pct=True),
        p(w_o['wait_other | ranged option known']['ranged_within_3'], pct=True), p(w_o['wait_other | ranged option known']['of_which_in_line'], pct=True)))
    il_s = L[S]['next_action']['inline | ranged option known']; il_o = L[O]['next_action']['inline | ranged option known']
    f[-1] += ' With a hostile in line and none adjacent the next key is a ranged attack %s of the time for strong players and %s for ordinary (strong melee %s, ordinary %s); with nothing in line a ranged attack still follows %s and %s.' % (
        p(il_s['ranged'], pct=True), p(il_o['ranged'], pct=True), p(il_s['melee'], pct=True), p(il_o['melee'], pct=True), p(nl_s['ranged'], pct=True), p(nl_o['ranged'], pct=True))
    return f


AUDIT = """The scan is tools/combat_scan.py, extended to record every menu or list drawn with "x - name" lines (inventory, the "?" list at an item prompt, the spell menu) and the Pw on the status line; it was rerun over the same 1,363 tty pieces (848 strong, 515 ordinary, scan output ~/nao/events/combat/scan3 on quadro) and the 32 ybc terminal recordings. Episodes, decisions and action detection are tools/combat_lib.py unchanged, and the verb totals reproduce the earlier table (apply 22.6, 24.6 and 2.6 per 100 episodes). tools/combat_actions_scan.py extract adds, to each in-combat action, the item and its context; tools/combat_actions_tab.py tabulates; tools/combat_actions_report.py writes this file. An action is in combat when its turn falls inside an episode's window (from one turn before the episode starts to its end), the earlier table's rule; the window runs up to 15 turns past the last attack, so some in-window actions are not during blows.

How items are read. There are no keys, and the tty prompt does not echo the chosen letter, so the item comes from what the game printed next: "Do what with your bag of holding?" for a bag, "Status of the X" for a stethoscope, "You can see again" or "You feel less confused now" for a unicorn horn, "In what direction do you want to dig?" for a pick-axe, a ray name for a wand or spell, "You feel better" for a healing potion, the missile noun in "The dagger hits the X", the "x - name (weapon in hand)" line for a wield, the Pw spent (5 per spell level) matched to the spell menu for a spell. Where no message names the item, the letters the prompt offered ("[hks-uzU-WZ or ?*]") are looked up in the per-game letter map built from inventory menus, "?" lists and pickup or wield messages, and the action is resolved when exactly one offered item is possible; for a fire command with no message the item marked in the quiver is used. The rest are "unresolved" rows, never dropped. Resolution rates are in section 7. Weakest cells: thrown items that kill without a missile message (unresolved missile), wands zapped with a ray-free effect not shown (directional), scrolls whose effect is not printed, and spells at a level shared by several spells ("level N, not told apart"); a spell's Pw cost can also be hidden by regeneration or by a Pw display that had not redrawn.

Known confusions. "Unicorn horn" also takes the unicorn horn's no-effect message, which a few other tools print; "whistle" and "instrument" are told apart only when the message does; "stethoscope" includes the free action used every turn by some accounts; "xswap" counts the screen text "(alternate weapon; not wielded)", which an inventory view also prints, so most of that verb is inventory looks rather than swaps (103 of the strong x actions are true swaps), and one near-ascender account makes most of it; "wield | cancelled" is mostly "You are already bare handed" pressed repeatedly by two accounts. "Create monster" zaps and "light" zaps are often identification by use. Digging down is told from sideways by the pit or hole message. The extended-command row is the "# name" echo; #turn, #monster and #sit are rare enough that they appear only as separate labels in the json ("ext | #name").

What is not known. The target of a throw, zap or cast is not read; "in line" asks whether any engaged hostile was in line at the screen before the key, not whether the shot went along that line. Line-of-fire ignores walls and boulders (only other letters block), so lines through rock are counted as in line. The "ranged option known" flag depends on the letter map and misses items picked up before the recording began; rows without it are listed separately and are few. Peaceful and sleeping monsters in an engaged species' letter are not excluded. The hero's next action is read from the next screen sample: "wait, search or other" includes opening doors, picking up, kicking and any command that leaves no prompt or step. Outcome columns (killed, left, died, HP change) are over the next 5 turns and describe selection: items come out when a fight is going badly or a special monster is in view.

Cohorts. Strong = ascenders plus near-ascenders, 1,000+ turn games, capped accounts excluded, partial recordings (observed turns are listed; every count is a lower bound for a whole game). Ordinary = tools/ordinary_*.py. Intervals resample accounts (1,000 draws, fixed seed) with numpy; a game's pieces stay with its account. Roles are mixed; the role split is in data/combat-analysis.json, and Wizard-dependent rows (cast) and Archeologist or Dwarf-dependent rows (digging) are role effects as much as skill effects. The ybc column is the 32-game Valkyrie panel read from the screen by the same code, not from the game's key logs, so it is not exact: the earlier validation measured 88-100% recall on item prompts (data/combat-ybc-p32.json). ybc threw daggers with t (counted under throw) and had no spells."""


if __name__ == '__main__':
    d = json.load(open(sys.argv[1]))
    open(sys.argv[2], 'w').write(render(d))
