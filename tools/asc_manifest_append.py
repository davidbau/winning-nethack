#!/usr/bin/env python3
"""Append the pieces written by asc_extract_new.py to the rawN directory and its MANIFEST.json (entries as rawn_build.py
makes them: same fields, same 'turns' rule).  Run on the cluster.

usage: asc_manifest_append.py NEWROOT RAWN_DIR XLOG [--dry]
NEWROOT holds classes.json and the raw / raw2 / raw3 directories of asc_extract_new.py.  Each piece becomes a symlink
RAWN_DIR/<id>.jsonl into NEWROOT/<src>/ (a copy for the legacy pieces, as in rawn_build.py).  Pieces already in the manifest
are skipped.  turns_old_raw is null for these pieces (no old raw/ file); rawn_report.py compares with the old raw/ only for pieces that have one.  The xlog row gives group, role, game turns and death; games not in the xlog are an error."""
import json, os, re, shutil, sys

NAOTOOLS = os.path.expanduser(os.environ.get('NAOTOOLS', '~/nao/tools'))
sys.path.insert(0, NAOTOOLS)
import rawn
from rawn_build import scan


def main(newroot, rawdir, xlog, dry):
    newroot = os.path.abspath(newroot)
    cl = json.load(open(os.path.join(newroot, 'classes.json')))
    by = {rawn.game_key(r): r for r in rawn.load_xlog(xlog)}
    mpath = os.path.join(rawdir, 'MANIFEST.json')
    man = json.load(open(mpath))
    have = {m['id'] for m in man}
    add = []
    for pid, c in sorted(cl.items()):
        if pid in have:
            continue
        m = re.match(r'(.+?)-(\d{9,10})', pid)
        key = (m.group(1), m.group(2)); r = by[key]
        src = os.path.join(newroot, c['src'], pid + '.jsonl')
        h, n, rate, back, rt = scan(src)
        f, l = h.get('first_T'), h.get('last_T')
        turns = min(rt, int(r['turns']))
        if c['cls'] == 'legacy-80x24':
            turns = max(0, (l or 0) - (f or 0)) if f is not None and l is not None else 0
        add.append(({'id': pid, 'path': pid + '.jsonl', 'source': c['src'], 'layout_class': c['cls'], 'layout_label': c['label'],
                     'group': rawn.group_of(r), 'game': [key[0], key[1]], 'role': r.get('role'), 'first_T': f, 'last_T': l,
                     'turns': turns, 'turns_old_raw': None,
                     'status_ok': bool(rate >= 0.95 and back <= 5 and n > 0 and c['cls'] != 'legacy-80x24'),
                     'n_msgs': n, 'T_rate': round(rate, 4), 'game_turns': int(r['turns']), 'death': r['death']}, src))
    print(len(add), 'pieces to add')
    if dry:
        return
    for e, src in add:
        dst = os.path.join(rawdir, e['path'])
        if os.path.lexists(dst):
            os.remove(dst)
        if e['source'] == 'raw':
            shutil.copyfile(src, dst)
        else:
            os.symlink(src, dst)
        man.append(e)
    json.dump(man, open(mpath + '.tmp', 'w'), indent=1)
    os.replace(mpath + '.tmp', mpath)
    print('manifest now', len(man), 'pieces')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], '--dry' in sys.argv)
