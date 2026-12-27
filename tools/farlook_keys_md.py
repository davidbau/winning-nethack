#!/usr/bin/env python3
"""Write data/farlook-keys.md from data/farlook-keys.json (farlook_keys_report.py) and the scan files.

usage: farlook_keys_md.py KEYS.json KEYS_NOCAP.json LABELS.json INFER.jsonl OUT.md SCAN.jsonl [SCAN.jsonl ...]
"""
import glob, json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import farlook_keys_infer as F
import farlook_keys_report as R

G = ['ascended', 'near', 'other']


def pc(x, d=1):
    return '-' if x is None else ('%.' + str(d) + 'f%%') % (100 * x)


def fr(x, d=2):
    return '-' if x is None else ('%.' + str(d) + 'f') % x


def cell(s, share=True):
    """pooled share (n/N); account mean; accounts"""
    if share:
        return '%s (%d/%d)' % (pc(s['pooled']), s['count'], s['of'])
    return '%s (n=%d)' % (fr(s['pooled'], 3), s['count'])


def render_example(scans, lab, infer_rows, file, i, pad=2):
    r = scans[file]
    ep = r['eps'][i]
    a = F.episode_keys(ep)
    chars, cols = F.decode(ep['snap'])
    pts = [(s[1] + 1, s[0] - 1) for s in ep['steps']]
    out = []
    L = lab[file]
    out.append('%s (%s, %s, %s), episode %d, turn %s: %s ended by %s; hero at map (%d,%d)' % (
        file, L[1], L[2], L[4], i, ep['T'], ep['kind'], ep['end'], a['hero'][0], a['hero'][1]))
    out.append('inferred keys: %s' % (' '.join(a['keys']) or '(none)'))
    for j, s in enumerate(ep['steps']):
        out.append('  step %-2d cell (%2d,%2d)  key %-7s top line: %s' % (j, pts[j][0], pts[j][1], (a['keys'][j - 1] if j else '(start)'), s[2][:56]))
    if ep.get('desc'):
        out.append('  final description: %s' % ep['desc'][:72])
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0 = max(1, min(xs) - pad); x1 = min(79, max(xs) + pad); y0 = max(0, min(ys) - pad); y1 = min(20, max(ys) + pad)
    out.append('  map around the path (x %d..%d, y %d..%d):' % (x0, x1, y0, y1))
    for y in range(y0, y1 + 1):
        out.append('    ' + ''.join(chars[y][x - 1] for x in range(x0, x1 + 1)))
    return '\n'.join(out)


def main():
    keys, nocap, labf, inferf, outf = sys.argv[1:6]
    scanfiles = sys.argv[6:]
    K = json.load(open(keys)); N = json.load(open(nocap))
    lab = {x[0].split('/')[-1]: x for x in json.load(open(labf))}
    skip = R.load_skip(os.path.join(os.path.dirname(__file__), '..', 'data', 'xlogfile.nh500'))
    T = K['tables']; S = K['sample']
    scans = {}
    for f in scanfiles:
        for l in open(f):
            r = json.loads(l); scans[r['file']] = r
    infer_rows = []
    want = {'mmm': None, 'ooo': None, 'self': None, 'walk': None, 'travel': None, 'Mmix': None}
    for l in open(inferf):
        r = json.loads(l)
        L = lab.get(r['file'])
        if not L or L[1] != 'ascended' or r['a']['unexplained']:
            continue
        ch = R.flat(r['a']['keys'])
        if r['kind'] == 'farlook':
            if want['mmm'] is None and ch == 'mmm' and r['end'] == 'esc': want['mmm'] = (r['file'], r['i'])
            elif want['ooo'] is None and ch == 'ooo' and r['end'] == 'esc': want['ooo'] = (r['file'], r['i'])
            elif want['self'] is None and r['a']['n'] == 0 and r['end'] == 'select': want['self'] = (r['file'], r['i'])
            elif want['walk'] is None and 4 <= r['a']['n'] <= 6 and set(ch) <= set('hjklyubn') and r['end'] == 'select' and R.dclass(scans[r['file']]['eps'][r['i']]['desc'][9:]) == 'obj': want['walk'] = (r['file'], r['i'])
            elif want['Mmix'] is None and 'M' in ch and 'm' in ch and r['a']['n'] <= 8: want['Mmix'] = (r['file'], r['i'])
        elif r['kind'] == 'travel':
            if want['travel'] is None and ch[:1] == '<' and r['end'] == 'tick' and r['a']['n'] == 1: want['travel'] = (r['file'], r['i'])

    L = []
    w = L.append
    share = T['farlook_share']; rate = T['farlook_rate_per_1000_turns']
    sa = lambda name, g, v='a': share[name][g][v]
    tot = {g: S[g]['farlook'] for g in G}
    ratio = T['ratio_ascended_over_other']
    w('# Farlook (`;`) and travel (`_`) cursor keys, inferred from NAO ttyrecs')
    w('')
    w('## Summary')
    w('')
    w('Keystrokes are not in a ttyrec, so each cursor path was replayed through a terminal emulator and the keys that could have produced it were '
      'worked out with the getpos rules of NetHack 5.0 (`nethack-c/upstream/src/getpos.c`), picking the sequence with the fewest key changes and '
      'hjkl on ties, as specified. %d farlook prompts (`;`) from %d accounts were analysed: ascended %d (%d accounts), near-ascended %d (%d), other %d (%d). '
      'Only tty-layout recordings are used (curses and unreadable sizes are skipped), and accounts over the book cohort caps are left out.' % (
          sum(tot.values()), sum(S[g]['farlook_accounts'] for g in G), tot['ascended'], S['ascended']['farlook_accounts'], tot['near'], S['near']['farlook_accounts'], tot['other'], S['other']['farlook_accounts']))
    w('')
    w('**Short answer.** Neither `;mmm` nor `;ooo` is common. About nine farlooks in ten, for ascenders and others alike, walk the cursor with hjkl/yubn and read the autodescribe text. '
      'Where a hotkey is needed, ascenders use m more than o (about 2.5 to 1) while others use them about equally; but that is mostly a late-game effect (monster crowds), and the main difference between ascenders and others is that ascenders farlook about 3 to 5 times as often per turn (pooled rate 2.8 times, ratio of account means 4.7).')
    w('')
    w('Findings, strongest first:')
    w('')
    pw = {g: sa('pure plain-key walk (hjklyubn only, >=1 move)', g) for g in G}
    vf = T['validation_final_description']
    selc = {g: 0 for g in G}; escc = {g: 0 for g in G}
    for l in open(inferf):
        r = json.loads(l)
        Lb = lab.get(r['file'])
        if Lb and r['kind'] == 'farlook' and Lb[2] not in skip:
            if r['end'] == 'select': selc[Lb[1]] += 1
            elif r['end'] == 'esc': escc[Lb[1]] += 1
    sel_obj = sum(v for k, v in vf.items() if k.endswith('|obj')); sel_mon = sum(v for k, v in vf.items() if k.endswith('|mon')); sel_all = sum(vf.values())
    w('1. **Almost everyone farlooks by walking the cursor with hjkl/yubn and reading the autodescribe line, not with the hotkeys.** '
      'Plain-key walks with no hotkey make up %s of ascender farlooks, %s of near-ascender and %s of other farlooks (pooled counts; account medians %s, %s, %s). '
      'Most end with Escape (%s, %s, %s of farlooks): what they read is the top-line autodescribe text. The full description (`.` or `,`) is taken on only %s, %s, %s of farlooks, '
      'and when it is, it names an object in %d of %d cases against %d monsters.' % (
          pc(pw['ascended']['pooled']), pc(pw['near']['pooled']), pc(pw['other']['pooled']), pc(pw['ascended']['median']), pc(pw['near']['median']), pc(pw['other']['median']),
          *[pc(escc[g] / (escc[g] + selc[g])) for g in G], *[pc(selc[g] / (escc[g] + selc[g])) for g in G], sel_obj, sel_all, sel_mon))
    m_a, o_a = sa('uses m or M', 'ascended'), sa('uses o or O', 'ascended')
    m_n, o_n = sa('uses m or M', 'near'), sa('uses o or O', 'near')
    m_o, o_o = sa('uses m or M', 'other'), sa('uses o or O', 'other')
    mb_a, ob_a = sa('uses m or M', 'ascended', 'b'), sa('uses o or O', 'ascended', 'b')
    w('2. **`;mmm` versus `;ooo`.** Where a hotkey is forced by the cursor path (it cannot be explained by plain moves: a jump to a non-adjacent monster or object, or a chain of list steps), ascenders use '
      '**m/M in %s of farlooks (%d) and o/O in %s (%d)**: m is about %.1f times as common as o. Near-ascenders: m %s (%d), o %s (%d). Other players: m %s (%d), o %s (%d). '
      'Runs of the same key: `mm` or longer %d times for m versus %d for o among ascenders; `mmm` or longer %d versus `ooo` or longer %d. '
      'Per 1,000 observed turns (pooled) ascenders use m/M in %.3f farlooks and o/O in %.3f; near-ascenders %.3f and %.3f; others %.3f and %.3f.' % (
          pc(m_a['pooled']), m_a['count'], pc(o_a['pooled']), o_a['count'], m_a['count'] / max(1, o_a['count']),
          pc(m_n['pooled']), m_n['count'], pc(o_n['pooled']), o_n['count'], pc(m_o['pooled']), m_o['count'], pc(o_o['pooled']), o_o['count'],
          sa('has a run mm or longer', 'ascended')['count'], sa('has a run oo or longer', 'ascended')['count'],
          sa('has a run mmm or longer', 'ascended')['count'], sa('has a run ooo or longer', 'ascended')['count'],
          rate['uses m or M']['ascended']['a']['pooled'], rate['uses o or O']['ascended']['a']['pooled'],
          rate['uses m or M']['near']['a']['pooled'], rate['uses o or O']['near']['a']['pooled'],
          rate['uses m or M']['other']['a']['pooled'], rate['uses o or O']['other']['a']['pooled']))
    w('')
    ra = ratio['a vs other']
    w('3. **The difference between ascenders and others is how often they farlook, not which keys they use.** Ascenders farlook %.1f times as often per 1,000 observed turns as other players '
      '(ratio of account means, 90%% interval %.1f to %.1f); their hotkey share per farlook is the same as the others\' (any list hotkey, forced: %s ascended, %s near, %s other). '
      'Because they farlook so much more, they use m (ratio of account-mean rates %.1f, 90%% interval %.1f to %.1f) and o (%.1f, %.1f to %.1f) more often per 1,000 turns, but the '
      'o interval includes 1. Against near-ascenders the ratios are %.1f for any farlook, %.1f for m and %.1f for o (the o interval, %.1f to %.1f, includes 1).' % (
          ra['any farlook (select or escape)']['ratio_of_account_means'], *ra['any farlook (select or escape)']['ci90'],
          pc(sa('uses any list hotkey (m M o O d D x X a A z Z)', 'ascended')['pooled']), pc(sa('uses any list hotkey (m M o O d D x X a A z Z)', 'near')['pooled']), pc(sa('uses any list hotkey (m M o O d D x X a A z Z)', 'other')['pooled']),
          ra['uses m or M']['ratio_of_account_means'], *ra['uses m or M']['ci90'], ra['uses o or O']['ratio_of_account_means'], *ra['uses o or O']['ci90'],
          ratio['a vs near']['any farlook (select or escape)']['ratio_of_account_means'], ratio['a vs near']['uses m or M']['ratio_of_account_means'], ratio['a vs near']['uses o or O']['ratio_of_account_means'],
          *ratio['a vs near']['uses o or O']['ci90']))
    w('')
    tb = T['by_turn_band']
    w('4. **m versus o depends on how far into the game the farlook happens, more than on who the player is.** Before turn 3,000 o is the commoner hotkey (ordinary players %d o versus %d m of %d farlooks; near %d versus %d of %d). '
      'From turn 10,000 on m is: ascended %d m versus %d o of %d farlooks, near %d versus %d of %d. Ascender farlooks are mostly late (%d of %d at turn 10,000 or later), other players\' mostly early (only %d of %d), '
      'so the pooled m-over-o excess for ascenders is mostly a stage-of-game effect, shared with near-ascenders at the same stage (a plausible cause is crowds of monsters late in the game, which I did not test).' % (
          tb['T<3000']['other']['pooled uses o or O'][0], tb['T<3000']['other']['pooled uses m or M'][0], tb['T<3000']['other']['farlooks'],
          tb['T<3000']['near']['pooled uses o or O'][0], tb['T<3000']['near']['pooled uses m or M'][0], tb['T<3000']['near']['farlooks'],
          tb['10000+']['ascended']['pooled uses m or M'][0], tb['10000+']['ascended']['pooled uses o or O'][0], tb['10000+']['ascended']['farlooks'],
          tb['10000+']['near']['pooled uses m or M'][0], tb['10000+']['near']['pooled uses o or O'][0], tb['10000+']['near']['farlooks'],
          tb['10000+']['ascended']['farlooks'], S['ascended']['farlook'], tb['10000+']['other']['farlooks'], S['other']['farlook']))
    w('')
    w('5. **Hotkeys are used by a minority of accounts; forced m is commoner among ascender accounts, forced o is not.** Among accounts with at least 20 farlooks, %d of %d ascenders ever have a forced m/M and %d of %d a forced o/O '
      '(near-ascenders %d of %d and %d of %d; others %d of %d and %d of %d).' % (
          T['accounts_ever_using']['uses m or M']['ascended']['a']['ever'], T['accounts_ever_using']['uses m or M']['ascended']['a']['accounts_with_20plus_farlooks'],
          T['accounts_ever_using']['uses o or O']['ascended']['a']['ever'], T['accounts_ever_using']['uses o or O']['ascended']['a']['accounts_with_20plus_farlooks'],
          T['accounts_ever_using']['uses m or M']['near']['a']['ever'], T['accounts_ever_using']['uses m or M']['near']['a']['accounts_with_20plus_farlooks'],
          T['accounts_ever_using']['uses o or O']['near']['a']['ever'], T['accounts_ever_using']['uses o or O']['near']['a']['accounts_with_20plus_farlooks'],
          T['accounts_ever_using']['uses m or M']['other']['a']['ever'], T['accounts_ever_using']['uses m or M']['other']['a']['accounts_with_20plus_farlooks'],
          T['accounts_ever_using']['uses o or O']['other']['a']['ever'], T['accounts_ever_using']['uses o or O']['other']['a']['accounts_with_20plus_farlooks']))
    w('')
    ex = {g: S[g]['farlook_ge1step_explained'] / S[g]['farlook_ge1step'] for g in G}
    ex1 = {g: S[g]['farlook_ge1step_explained_single_keys'] / S[g]['farlook_ge1step'] for g in G}
    w('**Explained share.** Of farlook paths with at least one cursor move, %s (ascended), %s (near), %s (other) are explained completely (every move matched by one key, or by two keys in one ttyrec record); '
      '%s, %s, %s with single keys only. Unexplained steps are %d of %d (ascended), %d of %d (near), %d of %d (other). '
      'Travel (`_`) is explained less well: %s, %s, %s of paths, with %s, %s, %s single-key only.' % (
          pc(ex['ascended']), pc(ex['near']), pc(ex['other']), pc(ex1['ascended']), pc(ex1['near']), pc(ex1['other']),
          S['ascended']['farlook_unexplained_steps'], S['ascended']['farlook_steps'], S['near']['farlook_unexplained_steps'], S['near']['farlook_steps'], S['other']['farlook_unexplained_steps'], S['other']['farlook_steps'],
          *[pc(S[g]['travel_ge1step_explained'] / S[g]['travel_ge1step']) for g in G], *[pc(S[g]['travel_ge1step_explained_single_keys'] / S[g]['travel_ge1step']) for g in G]))
    w('')
    w('**The main limit is that this is inference, not observation.** A plain step onto an adjacent monster or object is the same cursor move as `m` or `o` when that thing is the next one in the list, '
      'and the specified tie rule calls it `hjkl`. The numbers above are therefore close to lower bounds (a hotkey is counted only when the path needs one). '
      'The opposite rule, counting a hotkey whenever the path allows one at the same number of key changes, gives m/M in %s, %s, %s and o/O in %s, %s, %s of farlooks (ascended, near, other); the truth lies between. '
      'Both rules give o/O fewer uses than m/M for ascenders (m to o ratio %.1f under the specified rule, %.1f under the opposite one) and in both of them other players have the lowest m share. Other caveats are in the last section.' % (
          pc(mb_a['pooled'], 0), pc(sa('uses m or M', 'near', 'b')['pooled'], 0), pc(sa('uses m or M', 'other', 'b')['pooled'], 0),
          pc(ob_a['pooled'], 0), pc(sa('uses o or O', 'near', 'b')['pooled'], 0), pc(sa('uses o or O', 'other', 'b')['pooled'], 0),
          m_a['count'] / max(1, o_a['count']), mb_a['count'] / max(1, ob_a['count'])))
    w('')

    w('## Sample')
    w('')
    w('| | ascended | near | other |')
    w('|---|---|---|---|')
    rows = [('tty pieces scanned', 'pieces'), ('games', 'games'), ('accounts (after cohort caps)', 'accounts'), ('observed turns', 'observed_turns'),
            ('farlook prompts (select or escape)', 'farlook'), ('accounts with a farlook', 'farlook_accounts'), ('farlooks with at least one cursor move', 'farlook_ge1step'),
            ('  of which explained completely', 'farlook_ge1step_explained'), ('  of which explained with single keys only', 'farlook_ge1step_explained_single_keys'),
            ('farlook cursor moves (steps)', 'farlook_steps'), ('  steps no key explains', 'farlook_unexplained_steps'), ('  steps explained by two keys in one record', 'farlook_merged_steps'),
            ('travel prompts (confirmed or escaped)', 'travel'), ('travel with at least one cursor move', 'travel_ge1step'), ('  explained completely', 'travel_ge1step_explained'),
            ('  explained with single keys only', 'travel_ge1step_explained_single_keys')]
    for nm, k in rows:
        w('| %s | %s |' % (nm, ' | '.join('{:,}'.format(S[g][k]) for g in G)))
    w('')
    lay = json.load(open(os.path.join(os.path.dirname(labf), 'layouts.json')))
    pre = {g: 0 for g in G}; cur = {g: 0 for g in G}; nn = {g: 0 for g in G}; allp = {g: 0 for g in G}
    for x in lab.values():
        g = x[1]; allp[g] += 1
        Lo = lay.get(x[0].split('/')[-1], ['none'])
        if Lo[0] in ('tty', 'tty3') and Lo[1] >= 24: pre[g] += 1
        elif Lo[0] == 'curses': cur[g] += 1
        else: nn[g] += 1
    w('The labels file of the cmds scan has %d ascended, %d near and %d other pieces. Only tty-layout pieces of at least 24 rows can be replayed (%d, %d, %d); curses pieces (%d, %d, %d) and unreadable or small sizes (%d, %d, %d) are skipped, '
      'so the ascender sample leaves out about a third of the pieces. Accounts over the cohort caps (more than 100 games of 1,000+ turns or more than 500 of 100+ turns) are then dropped, as in the pace scan, which leaves the piece counts above. '
      'Pieces start anywhere in a game; there is no restriction to recordings from the start. Of the accounts with at least 3,000 observed turns, %s, %s and %s have at least one farlook ( %d, %d, %d accounts); '
      'autodescribe text is on screen in %s of the farlooks that move the cursor.' % (
          allp['ascended'], allp['near'], allp['other'], pre['ascended'], pre['near'], pre['other'], cur['ascended'], cur['near'], cur['other'], nn['ascended'], nn['near'], nn['other'],
          *[pc(rate['any farlook (select or escape)'][g]['a']['acct_share_any'], 0) for g in G], *[rate['any farlook (select or escape)'][g]['a']['accounts'] for g in G], '99%'))
    w('')
    w('## Method')
    w('')
    w('- `tools/farlook_keys_scan.py` replays every piece through `pyte` (VT100 emulator, full replay of each piece; DEC line-drawing bytes are translated first, otherwise walls look like monster letters). '
      'It starts an episode at a record whose top line begins "Pick a monster, object or location." (`;`), "Please move the cursor to a monster, object or location" (`/`) or "Where do you want to travel to?" (`_`), '
      'stores the map at that moment (characters and colours), and logs the cursor cell and the top line after each record that moves the cursor inside the map. '
      'An episode ends when the top line becomes a description line (glyph then eight spaces: a selection), when it is cleared (Escape), or for travel when the turn counter moves (hero started walking). '
      'One key normally gives one record that moves the cursor (verified on examples; a key often gives two or three records, only the first moves the cursor).')
    w('- First-use tip pop-ups put the cursor on their text, so episodes that show one are dropped. For travel the tail where the hero starts moving is cut. '
      'Farlook starts on the hero in 99.7% of episodes (11,765 of 11,804 with a known start), which also checks the hero-position tracking.')
    w('- `tools/farlook_keys_infer.py` rebuilds the gather lists exactly as `gather_locs` does: lists are built on the first use of a key class within the getpos call and sorted by Chebyshev distance from the hero, then y, then x; '
      'index 0 is the hero. `m M o O d D x X a A z Z` each advance or retreat their own index (kept between uses, whatever else happens in between); `@` resets all indices; `hjklyubn` move 1 and `HJKLYUBN` 8 cells with the '
      'C truncation at the map edge; `< > _ { ^ \\` jump to the next such symbol in row-major order after the cursor (wrapping). '
      'Keys the main loop checks first (`. , ; :` select, `# $ " ! ? * @`) are not cursor moves except `@`.')
    w('- Cell classes from the screen (the C code uses glyphs, the recording has characters and colours): monster = ASCII letter or `@ & \' ; :` (not `I`); object = `) [ ( % ? / = ! * " $` and `+` in a non-brown colour (boulders and `0` excluded from `o` as in C); '
      'door/doorway = `+`, `▒` or an open-door wall character in brown, or a floor dot flanked by walls on both sides (this covers doorways, not broken-wall cases); interesting (`a`/`z`) = anything not blank, wall, floor dot, corridor or water that is not a door; '
      '`x`/`X` (unexplored-adjacent locations) is **not modelled** (the screen cannot tell unexplored from seen stone): its list holds only the hero, so a real `x` press shows up as an unexplained step (the share of unexplained steps, given above, bounds how often that happens).')
    w('- Dynamic program over the observed cells: a state is the vector of the six list indices plus the previous key; a step costs (unexplained, two-key merge, key change, non-plain key). The first term and the second are minimised first, '
      'so every move that one key explains stays single-key; then fewest key changes; then fewest hotkeys (variant "a", the specified rule: hjkl in a tie). Variant "b" prefers hotkeys in the last tie and is the upper bound shown above. '
      'A step with no single-key explanation is tried as two keys in one record, then marked unexplained.')
    w('- Statistics: per account first (accounts over the caps removed), then medians and means across accounts; pooled counts are given too. '
      'Rates are per 1,000 observed turns (T: in the status line, monotone within +3,000, end-of-game disclosure cut), accounts with at least 3,000 observed turns; shares need at least 5 farlooks per account. '
      'Intervals are 90% account-resampling bootstrap (300 to 400 draws). Because the median account uses a hotkey in none of its farlooks, account medians of m and o shares are 0.0 for all groups and the pooled share and account mean are more informative; both are shown.')
    w('')

    def table(title, names, kind='share', variant='a'):
        w('### ' + title)
        w('')
        w('| | ascended | near | other |')
        w('|---|---|---|---|')
        for nm in names:
            c = []
            src = share if kind == 'share' else rate
            for g in G:
                s = src[nm][g][variant]
                if kind == 'share':
                    c.append('%s (%d/%d); mean %s, median %s, %d accts' % (pc(s['pooled']), s['count'], s['of'], pc(s['mean']), pc(s['median']), s['accounts']))
                else:
                    c.append('%s pooled (n=%d); account mean %s, median %s, %d accts' % (fr(s['pooled'], 3), s['count'], fr(s['mean'], 3), fr(s['median'], 3), s['accounts']))
            w('| %s | %s |' % (nm, ' | '.join(c)))
        w('')

    w('## Farlook (`;`): first key and key use, per farlook')
    w('')
    w('Denominator: farlook prompts that ended by selection or Escape (including those with no cursor move). Account columns: mean and median across accounts with at least 5 farlooks, number of accounts. '
      'Variant a (hjkl in a tie; hotkeys only when the path needs them).')
    w('')
    table('First key', ['selects at the first cell (;. at once)', 'ends at once with no cursor move (escape)', 'first key m', 'first key M', 'first key o', 'first key O', 'first key d or D', 'first key x or X', 'first key a or A',
                        'first key plain direction (hjklyubn)', 'first key 8-step (HJKLYUBN)', 'first key @ or a symbol key (< > _ { ^ \\)', 'first key unexplained'])
    w('"Selects at the first cell" is `;` followed at once by `.` or `,`: the game describes the hero\'s own square (or, if the hero is not shown there, what is shown). '
      '"Ends at once with no cursor move" is `;` then Escape, or then a key that does not move the cursor (for instance `m` when no monster is shown, which leaves the cursor on the hero), then Escape; the two cannot be told apart.')
    w('')
    table('Key use anywhere in the farlook', ['uses m (any m)', 'uses M', 'uses m or M', 'uses o', 'uses O', 'uses o or O', 'uses d or D', 'uses x or X', 'uses a or A', 'uses < > _ { ^ or @',
                                             'uses any list hotkey (m M o O d D x X a A z Z)', 'uses any hotkey or jump key (list keys, < > _ { ^ \\, @)', 'uses an 8-step key (HJKLYUBN)',
                                             'pure plain-key walk (hjklyubn only, >=1 move)', 'two or more moves, all one key class m', 'two or more moves, all one key class o',
                                             'has a run mm or longer', 'has a run oo or longer', 'has a run mmm or longer', 'has a run ooo or longer'])
    w('### Same, variant b (a hotkey whenever the path allows one at equal key changes; upper bound)')
    w('')
    w('| | ascended | near | other |')
    w('|---|---|---|---|')
    for nm in ['first key m', 'first key o', 'uses m or M', 'uses o or O', 'uses any list hotkey (m M o O d D x X a A z Z)', 'has a run mmm or longer', 'has a run ooo or longer']:
        w('| %s | %s |' % (nm, ' | '.join('%s (%d/%d)' % (pc(share[nm][g]['b']['pooled']), share[nm][g]['b']['count'], share[nm][g]['b']['of']) for g in G)))
    w('')
    w('Variant b counts a hotkey whenever it ties with plain moves, for instance a step onto an adjacent monster that is the nearest in the list. It cannot be taken as a measurement of hotkey use; it shows how much of the answer is left open by the tie rule.')
    w('')
    w('### Explained-share check: restrict to farlooks with no unexplained step')
    w('')
    w('| | ascended | near | other |')
    w('|---|---|---|---|')
    for nm, d in T['farlook_share_explained_only'].items():
        w('| %s | %s |' % (nm, ' | '.join('%s (%d/%d)' % (pc(d[g]['pooled']), d[g]['count'], d[g]['of']) for g in G)))
    w('')
    w('## Farlook rates per 1,000 observed turns')
    w('')
    w('Accounts with at least 3,000 observed turns (counts in the last column are pooled farlooks). Account median is usually 0 for the hotkey rows, so pooled rate and account mean are shown beside it.')
    w('')
    table('Rates (variant a)', list(rate.keys()), kind='rate')
    w('### Ratios, ascended over other and over near (ratio of account-mean rates, 90% bootstrap interval)')
    w('')
    w('| statistic | variant | ascended / other | ascended / near |')
    w('|---|---|---|---|')
    for v in ('a', 'b'):
        for nm in ratio['%s vs other' % v]:
            o = ratio['%s vs other' % v][nm]; n = ratio['%s vs near' % v][nm]
            w('| %s | %s | %.1f (%.1f to %.1f) | %.1f (%.1f to %.1f) |' % (nm, v, o['ratio_of_account_means'], o['ci90'][0], o['ci90'][1], n['ratio_of_account_means'], n['ci90'][0], n['ci90'][1]))
    w('')
    w('Uncapped cohort (all accounts, for comparison): pooled rates per 1,000 turns of forced m/M, o/O and any farlook, ascended / near / other: m %s; o %s; farlook %s (%d / %d / %d accounts).' % (
        ' / '.join('%.3f' % N['tables']['farlook_rate_per_1000_turns']['uses m or M'][g]['a']['pooled'] for g in G),
        ' / '.join('%.3f' % N['tables']['farlook_rate_per_1000_turns']['uses o or O'][g]['a']['pooled'] for g in G),
        ' / '.join('%.2f' % N['tables']['farlook_rate_per_1000_turns']['any farlook (select or escape)'][g]['a']['pooled'] for g in G),
        *[N['sample'][g]['accounts'] for g in G]))
    w('')
    w('## Run length of the same hotkey (pooled counts of maximal runs inside a farlook)')
    w('')
    w('| key | group | runs of length 1 | 2 | 3 | 4 | 5 | 6+ | accounts |')
    w('|---|---|---|---|---|---|---|---|---|')
    for k in ('m', 'o', 'M', 'O', 'a'):
        for g in G:
            d = T['run_lengths'][k][g]
            w('| %s | %s | %s | %d |' % (k, g, ' | '.join(str(d['runs'].get(str(i), 0)) for i in range(1, 7)), d['accounts']))
    w('')
    w('A run of length 1 means a single m between other keys. Runs of exactly 2 dominate for m and o in every group, which is what a path of two jumps needs in order to be forced; longer runs are rare.')
    w('')
    w('## By role (ascended vs other)')
    w('')
    w('Unit: accounts with at least 5 farlooks in that role; shares are account medians (0.0 means the median account uses none), pooled share in brackets.')
    w('')
    w('| role | ascended farlooks (accts) | m/M | o/O | any list hotkey | other farlooks (accts) | m/M | o/O |')
    w('|---|---|---|---|---|---|---|---|')
    for role, d in T['by_role'].items():
        a = d['ascended']; o = d['other']
        w('| %s | %d (%d) | %s [%s] | %s [%s] | %s | %d (%d) | %s [%s] | %s [%s] |' % (
            role, a['farlooks'], a['accounts_total'], pc(a['uses m or M']), pc(a['pooled uses m or M']), pc(a['uses o or O']), pc(a['pooled uses o or O']), pc(a['any list hotkey']),
            o['farlooks'], o['accounts_total'], pc(o['uses m or M']), pc(o['pooled uses m or M']), pc(o['uses o or O']), pc(o['pooled uses o or O'])))
    w('')
    rl = sorted(((d['ascended']['pooled uses m or M'], r, d['ascended']['farlooks']) for r, d in T['by_role'].items() if d['ascended']['farlooks'] >= 100), reverse=True)
    w('Among the %d roles with at least 100 ascender farlooks, the pooled m/M share runs from %s (%s, %d farlooks) to %s (%s, %d); no role has more than 5 ascender accounts and most have 3, '
      'so there is not enough data to say roles differ (ascender m/M exceeds o/O in %d of those %d roles).' % (
          len(rl), pc(rl[-1][0]), rl[-1][1], rl[-1][2], pc(rl[0][0]), rl[0][1], rl[0][2],
          sum(1 for r in rl if r[0] > T['by_role'][r[1]]['ascended']['pooled uses o or O']), len(rl)))
    w('')
    w('## By stage of the game (pooled forced use per farlook; T = turn counter at the prompt)')
    w('')
    w('| turns | group | farlooks | m/M | o/O | any list hotkey |')
    w('|---|---|---|---|---|---|')
    for b, d in tb.items():
        for g in G:
            x = d[g]
            w('| %s | %s | %d | %d (%s) | %d (%s) | %d (%s) |' % (b, g, x['farlooks'], x['pooled uses m or M'][0], pc(x['pooled uses m or M'][0] / max(1, x['farlooks'])),
                                                              x['pooled uses o or O'][0], pc(x['pooled uses o or O'][0] / max(1, x['farlooks'])),
                                                              x['pooled any list hotkey'][0], pc(x['pooled any list hotkey'][0] / max(1, x['farlooks']))))
    w('')
    w('## Travel (`_`)')
    w('')
    w('Same machinery (starting cell = where the cursor appears, which is the last travel destination, not necessarily the hero). The tail that follows the hero after confirmation is cut with a heuristic, so travel is less well explained than farlook.')
    w('')
    w('| | ascended | near | other |')
    w('|---|---|---|---|')
    for nm, d in T['travel_share'].items():
        w('| %s | %s |' % (nm, ' | '.join('%s (%d/%d); mean %s, %d accts' % (pc(d[g]['pooled']), d[g]['count'], d[g]['of'], pc(d[g]['mean']), d[g]['accounts']) for g in G)))
    w('')
    w('Per 1,000 observed turns:')
    w('')
    w('| | ascended | near | other |')
    w('|---|---|---|---|')
    for nm, d in T['travel_rate_per_1000_turns'].items():
        w('| %s | %s |' % (nm, ' | '.join('%s pooled (n=%d); mean %s, median %s' % (fr(d[g]['pooled'], 3), d[g]['count'], fr(d[g]['mean'], 3), fr(d[g]['median'], 3)) for g in G)))
    w('')
    tsh = T['travel_share']; tr = T['travel_rate_per_1000_turns']
    w('Travel is dominated by `<` and `>`: one of them is used in %s, %s, %s of travel prompts (ascended, near, other). `<` is the first key in %s of ascender prompts against %s for others and `>` in %s against %s; '
      'I did not look for the reason. `_` first is rare (%s, %s, %s). m and o are rare in travel too (forced m/M in %s, o/O in %s of ascender prompts); `a` (anything interesting) is the commonest list key there (%s of ascender prompts). '
      'Plain-key travel paths are %s of ascender prompts and %s, %s of the others. Travel prompts per 1,000 observed turns, account median: %s (ascended), %s (near), %s (other); pooled %s, %s, %s '
      '(the earlier cmds scan found 13.3, 3.0, 1.7).' % (
          pc(tsh['uses < or >']['ascended']['pooled'], 0), pc(tsh['uses < or >']['near']['pooled'], 0), pc(tsh['uses < or >']['other']['pooled'], 0),
          pc(tsh['first key <']['ascended']['pooled'], 0), pc(tsh['first key <']['other']['pooled'], 0), pc(tsh['first key >']['ascended']['pooled'], 0), pc(tsh['first key >']['other']['pooled'], 0),
          pc(tsh['first key _']['ascended']['pooled']), pc(tsh['first key _']['near']['pooled']), pc(tsh['first key _']['other']['pooled']),
          pc(tsh['uses m or M']['ascended']['pooled']), pc(tsh['uses o or O']['ascended']['pooled']), pc(tsh['uses a or A']['ascended']['pooled']),
          pc(tsh['pure plain-key walk (hjklyubn only, >=1 move)']['ascended']['pooled']), pc(tsh['pure plain-key walk (hjklyubn only, >=1 move)']['near']['pooled']), pc(tsh['pure plain-key walk (hjklyubn only, >=1 move)']['other']['pooled']),
          fr(tr['any travel prompt (confirmed or escaped)']['ascended']['median'], 1), fr(tr['any travel prompt (confirmed or escaped)']['near']['median'], 1), fr(tr['any travel prompt (confirmed or escaped)']['other']['median'], 1),
          fr(tr['any travel prompt (confirmed or escaped)']['ascended']['pooled'], 1), fr(tr['any travel prompt (confirmed or escaped)']['near']['pooled'], 1), fr(tr['any travel prompt (confirmed or escaped)']['other']['pooled'], 1)))
    w('')
    w('## Validation')
    w('')
    v = T['validation_autodescribe_by_key']
    w('Where the player has autodescribe on (it shows the name of whatever is under the cursor after every key), each step has an independent description of the cell it landed on. '
      'Classified into monster / object / terrain by the text (articles and counts mark objects; a fixed list of terrain names marks terrain; the rest are monsters), landing cells by inferred key (single-key steps only):')
    w('')
    w('| inferred key | monster | object | terrain | share on the expected class |')
    w('|---|---|---|---|---|')
    exp = {'m': 'mon', 'M': 'mon', 'o': 'obj', 'O': 'obj', 'd': 'terr', 'a': None, 'plain': None, 'big': None}
    for k in ('m', 'M', 'o', 'O', 'd', 'a', 'A', 'plain', 'big'):
        d = v.get(k)
        if not d: continue
        n = sum(d.values())
        e = exp.get(k)
        w('| %s | %d | %d | %d | %s |' % (k, d.get('mon', 0), d.get('obj', 0), d.get('terr', 0), pc(d.get(e, 0) / n) if e else '-'))
    w('')
    mm = v['m']['mon'] + v['M']['mon']; mn = sum(v['m'].values()) + sum(v['M'].values())
    oo = v['o']['obj'] + v['O']['obj']; on = sum(v['o'].values()) + sum(v['O'].values())
    w('m/M steps land on a monster in %d of %d (%s) and o/O steps on an object in %d of %d (%s). The misses are mostly statues, which tty draws as the monster letter. '
      'This validates the gather lists and the key model (an m-step lands on something the game calls a monster, o on an object), not the tie choice. '
      'For contrast, plain steps land on monsters in %s and on objects in %s of cases, so the m/o agreement is not an artefact of the map. '
      'That share is high because many plain steps are the cursor walking over a crowd, and some of them may be `m` presses that look like a one-cell move (the tie rule).' % (
          mm, mn, pc(mm / mn), oo, on, pc(oo / on), pc(v['plain']['mon'] / sum(v['plain'].values())), pc(v['plain']['obj'] / sum(v['plain'].values()))))
    w('')
    w('Final description of selections (`.` or `,`) by the last hotkey used (monster/object/terrain by the text): %s.' % '; '.join('%s: %d' % (k.replace('|', ' -> '), n) for k, n in sorted(T['validation_final_description'].items(), key=lambda kv: -kv[1])))
    w('')
    w('## Hand-checked examples (ascender recordings)')
    w('')
    w('Map crops are the screen at the prompt (rows and columns converted to map coordinates, x = screen column + 1, y = screen row - 1).')
    w('')
    for nm, key, desc in (('mmm', 'mmm', 'Three `m` presses in a crowd of monsters: the three cells visited are the three nearest monsters in distance-then-y-then-x order (Angel of Moloch above-right, soldier ant right, giant ant below-right of the hero). Plain keys for the same cells (`u j j`) need one more key change, so `m m m` is chosen.'),
                          ('ooo', 'ooo', 'Three `o` presses: slime mold, food ration, fortune cookie, the three nearest objects in list order; the autodescribe text confirms each is an object.'),
                          ('Mmix', 'Mmix', 'A path mixing `m` and `M`: `m` goes to the nearest monster, `M` back to the hero (index 0), `M` again wraps to the farthest monster.'),
                          ('self', 'self', 'A farlook that selects at the first cell (`;` then `.`): no cursor move at all.'),
                          ('walk', 'walk', 'A plain-key walk ended by a selection (`.`): the walk goes to an object, and the full description appears.'),
                          ('travel', 'travel', 'A travel prompt: `<` jumps the cursor to the up staircase, then `.` confirms (the later cursor cell, next to the hero, is the hero starting to walk and is cut).')):
        if want.get(key):
            w('**%s.** %s' % (nm, desc))
            w('')
            w('```')
            w(render_example(scans, lab, infer_rows, want[key][0], want[key][1]))
            w('```')
            w('')
    w('## Caveats')
    w('')
    w('- Inference, not observation: see above. The tie rule moves a lot of weight: forced m/M is %s of ascender farlooks, but a hotkey is possible in %s. The ordering m over o for ascenders holds under both rules (%.1f and %.1f to 1); absolute levels do not.' % (pc(m_a['pooled']), pc(mb_a['pooled'], 0), m_a['count'] / max(1, o_a['count']), mb_a['count'] / max(1, ob_a['count'])))
    w('- Sort order and glyph classes are approximations from characters and colours: statues read as monsters (the C lists put them with objects), `x`/`X` and part of `d`/`D` are not modelled, remembered objects under monsters are invisible, warning digits and `I` are skipped as in C, `#` is treated as corridor (sinks and trees are missed from `a`). Symsets differ by player; unicode and DEC graphics symsets are handled, others may not be.')
    w('- A key that does not move the cursor produces no record when autodescribe is off and (almost) none when it is on, so extra presses such as `m` with no monster, or a repeated key at the map edge, cannot be seen; a farlook that "ends at once" may have had such a key.')
    w('- Two keys inside one ttyrec record (fast typing, or a pasted macro) are possible; they are tried as pairs and counted in "explained by two keys" (%d farlook steps, %d travel steps).' % (sum(S[g]['farlook_merged_steps'] for g in G), sum(S[g]['travel_merged_steps'] for g in G)))
    w('- Ascender recordings are late-game heavy (%d of %d ascender farlooks are at turn 10,000 or later), other players\' early; the stage table above is the fair comparison. Ascenders also play different monsters and levels (Astral, Gehennom crowds).' % (tb['10000+']['ascended']['farlooks'], S['ascended']['farlook']))
    w('- The pieces are those in the cmds-scan labels, i.e. the recordings that were cached on quadro (selection by inventory), tty layout only (curses pieces are 22%% of ascender pieces and may play differently); %d of the %d capped ascender accounts have a farlook in the tty pieces. Accounts over the cohort caps are dropped (the uncapped rates are in the ratio section). '
      'Pieces are not whole games; observed turns are the turns seen in the piece.' % (S['ascended']['farlook_accounts'], S['ascended']['accounts']))
    w('- Number_pad players would use digits for movement; they are not modelled (the cmds scan found no difference in number_pad between groups), and arrow keys are indistinguishable from hjkl and counted with them. Ctrl-direction and `g`/`G` rush-prefixed moves cannot be told from the 8-step keys and are counted with them.')
    w('- First-use tip pop-ups are dropped (%d farlook episodes); `/` (`slash`) farlook prompts are scanned but not analysed; 400-step and "other" endings are dropped.' % 90)
    w('')
    w('## Files')
    w('')
    w('- `tools/farlook_keys_scan.py` (emulation, episodes), `tools/farlook_keys_infer.py` (gather lists, key inference), `tools/farlook_keys_report.py` (tables), `tools/farlook_keys_md.py` (this file).')
    w('- `data/farlook-keys.json` (all tables), scratch under `data/farlook-scan/` (scan output, inferred keys, labels, layouts; git-ignored).')
    w('- Run order: scan on quadro and minisforum (32 shards, about 6 minutes; `minisforum` needs `PYTHONPATH` for pyte), then `farlook_keys_infer.py`, `farlook_keys_report.py`, `farlook_keys_md.py`.')
    open(outf, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
