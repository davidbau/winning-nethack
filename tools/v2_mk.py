#!/usr/bin/env python3
"""Make tools/v2_<name>.py from tools/<name>.py: the same code with the input and output paths pointed at the rerun on rawN
(quadro ~/nao/events/v2/..., data/v2/...).  Every substitution must match; the script prints the number of replacements.
usage: v2_mk.py        (rewrites all copies; the originals are not touched)"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
RAWS = ("os.path.expanduser('~/nao/events/raw')", "os.path.expanduser('~/nao/events/v2/rawNs')")
GAMES = ("os.path.expanduser('~/nao/events/gold/games')", "os.path.expanduser('~/nao/events/v2/gold/games')")
DATAV2 = ("os.path.join(HERE, '..', 'data')", "os.path.join(HERE, '..', 'data', 'v2')")
SPEC = {
    'shopbag_ledger': [RAWS, GAMES, ("os.path.expanduser('~/nao/events/shopbag')", "os.path.expanduser('~/nao/events/v2/shopbag')")],
    'shopgold2_extract': [RAWS, GAMES, ("os.path.expanduser('~/nao/events/shopgold2')", "os.path.expanduser('~/nao/events/v2/shopgold2')")],
    'pipelines_scan': [RAWS, ("os.path.expanduser('~/nao/events/pipelines')", "os.path.expanduser('~/nao/events/v2/pipelines')")],
    'pipelines_analyze': [("os.path.expanduser('~/nao/events/pipelines')", "os.path.expanduser('~/nao/events/v2/pipelines')")],
    'armorbuy_extract': [RAWS, GAMES],
    'credclone_detect': [("os.path.expanduser('~/nao/tools')", "os.path.expanduser('~/nao/v2tools')")],
    'credclone_analyze': [("os.path.expanduser('~/nao/tools')", "os.path.expanduser('~/nao/v2tools')"), ("import credclone_detect as D", "import v2_credclone_detect as D"),
                          ("os.path.expanduser('~/nao/events/gold/games')", "os.path.expanduser('~/nao/events/v2/gold/games')"),
                          ("os.path.expanduser('~/nao/events/petshop/analysis.json')", "os.path.expanduser('~/nao/events/v2/petshop/analysis.json')")],
    'shopgold2_windows': [("D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')", "D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'v2')"),
                          ("D + '/shopgold2-windows.json'", "D + '/shopgold2-windows.json'")],
    'shopgold2_analyze': [DATAV2, ("from shopbag_ledger import cls", "from v2_shopbag_ledger import cls")],
    'shopgold2_report': [("D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')", "D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'v2')")],
    'optional_vault_analyze': [("open('data/optional-vault-rows.json')", "open('data/v2/optional-vault-rows.json')")],
    'optional_fs_analyze': [("open('data/optional-fs-units.json')", "open('data/v2/optional-fs-units.json')")],
}
HEAD = '# v2 copy of %s.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)\n'
for name, subs in SPEC.items():
    s = open(os.path.join(HERE, name + '.py')).read()
    for old, new in subs:
        n = s.count(old)
        assert n >= 1, (name, old)
        s = s.replace(old, new)
    if s.startswith('#!'):
        first, rest = s.split('\n', 1); s = first + '\n' + HEAD % name + rest
    open(os.path.join(HERE, 'v2_' + name + '.py'), 'w').write(s)
    print(name, 'ok')
