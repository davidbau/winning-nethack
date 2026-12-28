#!/usr/bin/env python3
"""Coverage of rawN against the old raw/: share of observed turns by group, message-count ratio old/new.
usage: rawn_report.py OUT.json   (RAWN env as in rawn.py; needs MANIFEST-old.json written by rawn_build.py)
Pieces added to the manifest after the first build (asc_manifest_append.py) have turns_old_raw null and no row in
MANIFEST-old.json: they count in every rawN figure, and the comparisons with the old raw/ use only the pieces that had an old file."""
import collections, json, os, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rawn
man = rawn.manifest(); old = json.load(open(os.path.join(rawn.RAWN, 'MANIFEST-old.json')))
ep = {}
for g in json.load(open(os.path.expanduser('~/nao/tools/events-pieces.json'))):
    for p in g['pieces']: ep[p['file'][:-6]] = max(0, (p['last_T'] or 0) - (p['first_T'] or 0)) if p['first_T'] is not None and p['last_T'] is not None else 0
out = {'pieces': len(man), 'ids_unique': len({e['id'] for e in man})}
out['by_class'] = collections.Counter(e['layout_class'] for e in man)
out['by_source'] = collections.Counter(e['source'] for e in man)
out['by_group_pieces'] = collections.Counter(e['group'] for e in man)
# old group labels (killed_medusa mistake) vs new definition
cache = rawn.load_xlog(); by = {rawn.game_key(r): r for r in cache}
old_group = {}
for e in man:
    r = by[tuple(e['game'])]
    near_old = r['death'] != 'ascended' and ({'killed_medusa', 'entered_gehennom'} & r['ach'] or int(r['maxlvl']) >= 20)
    old_group[e['id']] = 'ascended' if r['death'] == 'ascended' else ('near' if near_old else 'ordinary')
out['group_change_old_to_new'] = collections.Counter('%s>%s' % (old_group[e['id']], e['group']) for e in man if old_group[e['id']] != e['group'])
share = {}
for g in ('ascended', 'near', 'ordinary'):
    es = [e for e in man if e['group'] == g]
    if not es: continue
    es_old = [e for e in es if e['turns_old_raw'] is not None]   # pieces of the first build; later additions have no old file
    T_old = sum(e['turns_old_raw'] for e in es_old)         # old raw/: robust turns read from the old files
    use = lambda cls: sum(e['turns'] for e in es if e['layout_class'] == cls and e['status_ok'])
    T_new = sum(e['turns'] for e in es)
    share[g] = {'pieces': len(es), 'pieces_with_old_raw': len(es_old), 'old_raw_turns': T_old, 'rawN_turns': T_new,
                                'rawN_tty_ok_share': round(use('tty') / T_new, 4), 'rawN_curses_ok_share': round(use('curses') / T_new, 4),
                'rawN_usable_share': round((use('tty') + use('curses')) / T_new, 4),
                'rawN_legacy_share': round(sum(e['turns'] for e in es if e['layout_class'] == 'legacy-80x24') / T_new, 4),
                'rawN_notok_new_reader_share': round(sum(e['turns'] for e in es if e['layout_class'] != 'legacy-80x24' and not e['status_ok']) / T_new, 4),
                'rawN_games': len({tuple(e['game']) for e in es}),
                'rawN_games_with_usable': len({tuple(e['game']) for e in es if e['layout_class'] != 'legacy-80x24' and e['status_ok']})}
    # in the old raw the usable pieces were those with a trustworthy turn counter and 80x24 reading: tty only
    old_ok = sum(e['turns_old_raw'] for e in es_old if e['layout_label'] in ('tty', 'tty3', 'small'))
    share[g]['old_composition'] = {k: round(sum(e['turns_old_raw'] for e in es_old if e['layout_label'] == k) / T_old, 4) if T_old else None for k in ('tty', 'tty3', 'small', 'curses', 'none')}
    share[g]['old_tty_layout_share'] = round(old_ok / T_old, 4) if T_old else None
out['share_by_group'] = share
# message-count ratios new/old per piece
rat = collections.defaultdict(list)
for e in man:
    if e['id'] not in old: continue
    o = old[e['id']][0]; n = e['n_msgs']
    if e['layout_class'] != 'legacy-80x24' and o > 0: rat[e['layout_class']].append(n / o)
out['msg_ratio_new_over_old'] = {k: {'n': len(v), 'median': round(statistics.median(v), 3), 'p10': round(sorted(v)[len(v) // 10], 3),
                                      'p90': round(sorted(v)[(9 * len(v)) // 10], 3), 'total_new': None} for k, v in rat.items()}
tot = collections.defaultdict(lambda: [0, 0])
for e in man:
    if e['layout_class'] != 'legacy-80x24' and e['id'] in old:
        tot[e['layout_class']][0] += e['n_msgs']; tot[e['layout_class']][1] += old[e['id']][0]
for k, (n, o) in tot.items():
    out['msg_ratio_new_over_old'][k]['total_new'] = n; out['msg_ratio_new_over_old'][k]['total_old'] = o; out['msg_ratio_new_over_old'][k]['pooled'] = round(n / o, 3)
out['status_not_ok_new_reader'] = [e['id'] for e in man if e['layout_class'] != 'legacy-80x24' and not e['status_ok']]
json.dump(out, open(sys.argv[1], 'w'), indent=1, default=dict)
print(json.dumps(out, indent=1, default=dict)[:6000])
