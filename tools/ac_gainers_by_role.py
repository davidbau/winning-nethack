#!/usr/bin/env python3
"""The AC decomposition of data/ac-gainers.json, split by role (teleport #4179: compare ybc's Valkyries like
for like).

Same scan input, games, matched points and account weighting as ac_gainers_analyze.py; each cell is
summarized once per role with summarize_cell's own code (components, slots, actions on the
start-recorded games).  Small cells are reported with their counts; read them with those.

usage: ac_gainers_by_role.py OUT.json SCAN.jsonl [SCAN.jsonl ...]
  (the inputs of data/ac-gainers.json: ~/nao/acg/out4/acg.all.jsonl ~/nao/acg/out4/acg.rawn.jsonl)
"""
import collections, json, sys, os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ac_gainers_analyze as A  # noqa: E402


def actions_summary(rc):
    keys = sorted(set().union(*[r['act'] for r in rc])) if rc else []
    return {k: {'mean_per_game': A.acc_mean(rc, lambda r, k=k: r['act'][k])[0],
                'share_games_any': A.acc_mean(rc, lambda r, k=k: 1.0 if r['act'][k] else 0.0)[0]} for k in keys}


def role_cell(cell, role):
    sub = {g: {k: [r for r in v if r['role'] == role] for k, v in cell[g].items()} for g in cell}
    out = {}
    for grp in A.GROUPS:
        rc = sub[grp]['reaching']; cv = sub[grp]['covered']
        o = {'reaching_games': len(rc), 'reaching_accounts': len({r['acct'] for r in rc}),
             'covered_games': len(cv), 'covered_accounts': len({r['acct'] for r in cv})}
        if rc:
            o['status_ac_all_reaching'] = {'median': A.acc_median(rc, lambda r: r['ac'])[0],
                                           'mean': A.acc_mean(rc, lambda r: r['ac'])[0]}
            o['actions'] = actions_summary(rc)
        if cv:
            o['components'] = {c: A.acc_mean(cv, A.feature(c))[0] for c in A.COMP}
            o['slots_filled'] = A.acc_mean(cv, A.feature('nslots'))[0]
            o['slots'] = {}
            for s in A.SLOTS:
                pw, pb, pe = A.slot_stats(cv, s)
                o['slots'][s] = {'share': pw, 'mean_base_all': pb, 'mean_ench_net_all': pe}
        out[grp] = o
    return out


def main(outj, *scanfs):
    pieces = [json.loads(l) for f in scanfs for l in open(f)]
    games = A.merge_games(pieces)
    cells = A.build_cells(games)
    roles = sorted({g['role'] for g in games if g['role']})
    res = {'meta': {'games': len(games), 'by_role_group': {r: dict(collections.Counter(g['group'] for g in games if g['role'] == r)) for r in roles}},
           'cells': {name: {r: role_cell(cell, r) for r in roles} for name, cell in cells.items()}}
    json.dump(res, open(outj, 'w'), indent=1)
    print(json.dumps(res['meta']))


if __name__ == '__main__':
    main(*sys.argv[1:])
