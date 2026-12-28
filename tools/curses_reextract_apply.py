#!/usr/bin/env python3
"""Point the curses pieces of the rawN manifest at a re-extraction (curses_reextract.py output) and refresh their entries.

usage: curses_reextract_apply.py REEX_DIR RAWN_DIR CHANGES.json [--dry]
For every manifest entry of layout class 'curses' that has REEX_DIR/<id>.jsonl: scan the new file the way rawn_build.py does
(message count, T parse rate, backward steps, robust turns), rewrite first_T, last_T, turns, n_msgs, T_rate, status_ok, set
source 'reex' and replace RAWN_DIR/<id>.jsonl by a symlink to the new file.  Fields that describe the piece rather than the
reader (id, group, game, role, layout_label, turns_old_raw, game_turns, death) are kept.  A piece is left alone and listed under
'kept' when the new file has no layout or no messages, or when its robust observed turns fall below 90% of the old piece's (the new
reader voted a different window layout and lost the status line partway: the two PawnOfGerald pieces of 2026-12-22 and -23, where
the status turn counter stops after 12 and 3 turns).  A lower share of messages carrying a turn is not a reason: a reader that
recovers the early messages, drawn before the status line, has more messages without a turn, and status_ok follows the 95% rule.  CHANGES.json records old and new numbers per piece."""
import json, os, sys

sys.path.insert(0, os.path.expanduser(os.environ.get('NAOTOOLS', '~/nao/tools')))
from rawn_build import scan


def main(reex, rawdir, changes, dry):
    reex = os.path.abspath(reex)
    mpath = os.path.join(rawdir, 'MANIFEST.json')
    man = json.load(open(mpath))
    out = {'changed': [], 'same': [], 'kept': []}
    for e in man:
        src = os.path.join(reex, e['id'] + '.jsonl')
        if e['layout_class'] != 'curses' or not os.path.exists(src):
            continue
        h, n, rate, back, rt = scan(src)
        old = {k: e[k] for k in ('source', 'first_T', 'last_T', 'turns', 'n_msgs', 'T_rate', 'status_ok')}
        turns = min(rt, int(e['game_turns']))
        if not h.get('layout') or n == 0 or (e['turns'] > 20 and turns < 0.9 * e['turns']):
            out['kept'].append({'id': e['id'], 'old': old, 'new_n_msgs': n, 'new_T_rate': round(rate, 4), 'new_turns': turns, 'layout': bool(h.get('layout'))})
            continue
        new = dict(old, source='reex', first_T=h.get('first_T'), last_T=h.get('last_T'), turns=turns,
                   n_msgs=n, T_rate=round(rate, 4), status_ok=bool(rate >= 0.95 and back <= 5 and n > 0))
        rec = {'id': e['id'], 'group': e['group'], 'game': e['game'], 'role': e['role'], 'old': old, 'new': new}
        out['changed' if {k: v for k, v in old.items() if k != 'source'} != {k: v for k, v in new.items() if k != 'source'} else 'same'].append(rec)
        if not dry:
            e.update(new)
            dst = os.path.join(rawdir, e['path'])
            if os.path.lexists(dst):
                os.remove(dst)
            os.symlink(src, dst)
    if not dry:
        json.dump(man, open(mpath + '.tmp', 'w'), indent=1)
        os.replace(mpath + '.tmp', mpath)
    json.dump(out, open(changes, 'w'), indent=1)
    print({k: len(v) for k, v in out.items()})


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], '--dry' in sys.argv)
