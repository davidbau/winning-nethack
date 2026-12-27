#!/usr/bin/env python3
"""Refresh the field-chart data from the dumplog corpus, then rebuild every view that can be rebuilt.

usage: field_update.py                       reduce from the committed intermediates and check
       field_update.py --dumplogs DIR --xlog FILE
                                             first refresh the intermediates from the corpus

What it does, in order:
 1. (with --dumplogs and --xlog) rerun the extractors that own the committed intermediates:
      tools/kitskills_dump.py DUMPLOGS XLOG data/kitskills-dump.json     games, kind, role, skills, inventory
      tools/weapons_dump.py DUMPLOGS data/weapons-dump.json              spells, wielded weapons
      tools/field_dump_facts.py DUMPLOGS                                 potions held, handedness
 2. run each reducer in tools/field_reduce.py, and store its rows in data/field/<chart>.json.
 3. leave the 'frozen' views alone (see data/field/manifest.json) and say so.
 4. check what a page build would check about the data (field_charts.check_data).

Corpus layout. DUMPLOGS is a directory of NAO dumplogs named NAME.STARTTIME.txt, one for every ascended
and every near-ascended game of the NetHack 5.0.0 archive (the committed numbers use 383 and 571, copied
to the git-ignored data/dumplogs-all-scan/). XLOG is the NAO xlogfile that decides which games those are
(kitskills_dump.py: ascended, or Medusa killed / Gehennom entered / maxlvl >= 20). Nothing here reads
~/nao/events: the frozen views come from the ev_dd message tables, which only their own extractor can use.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
FIELD = ROOT / 'data' / 'field'


def write_chart(chart, views):
    """One row per line, so a changed number is one changed line."""
    lines = [f'  {json.dumps(v, ensure_ascii=False)}: [\n    ' +
             ',\n    '.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n  ]' for v, rows in views.items()]
    (FIELD / f'{chart}.json').write_text('{\n' + ',\n'.join(lines) + '\n}\n')


def run(*cmd):
    print('+', ' '.join(map(str, cmd)))
    subprocess.run([str(c) for c in cmd], cwd=ROOT, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dumplogs', help='directory of NAME.STARTTIME.txt dumplogs')
    ap.add_argument('--xlog', help='NAO xlogfile for the same games')
    a = ap.parse_args()
    if bool(a.dumplogs) != bool(a.xlog):
        ap.error('--dumplogs and --xlog go together')
    if a.dumplogs:
        run('python3', '-I', 'tools/kitskills_dump.py', a.dumplogs, a.xlog, 'data/kitskills-dump.json')
        run('python3', '-I', 'tools/weapons_dump.py', a.dumplogs)
        run('python3', '-I', 'tools/field_dump_facts.py', a.dumplogs)

    import field_reduce
    manifest = json.loads((FIELD / 'manifest.json').read_text())
    held = field_reduce.stored()
    by_chart = {}
    for view in manifest['order']:
        spec = manifest['views'][view]
        rows = field_reduce.REDUCERS[view]() if spec['status'] == 'reduced' else held[view]
        if spec['status'] == 'reduced' and rows != held[view]:
            print(f'changed: {view}')
        by_chart.setdefault(spec['home'], {})[view] = rows
    for chart, views in by_chart.items():
        write_chart(chart, views)
    frozen = [v for v in manifest['order'] if manifest['views'][v]['status'] == 'frozen']
    print(f"{len(manifest['order']) - len(frozen)} views reduced, {len(frozen)} frozen and not refreshed: " + ', '.join(frozen))

    import field_charts
    field_charts.check_data()
    print('chart data OK')


if __name__ == '__main__':
    main()
