#!/usr/bin/env python3
"""Make tools/v2_<name>.py from tools/<name>.py: the byte reader becomes tools/v2_stream.read, 'file' drops '.jsonl',
imports of cmds_scan point at v2_cmds_scan.  Run once; the generated files are checked in."""
import re, sys, os
D = os.path.dirname(os.path.abspath(__file__))
READ = re.compile(r"def read\(path\):.*?return t\[:min\(cut\)\] if cut else t\n", re.S)
for name in sys.argv[1:]:
    s = open(os.path.join(D, name + '.py')).read()
    s2 = READ.sub("from v2_stream import read   # rawN message tables instead of the byte stream\n", s, count=1)
    s2 = s2.replace('from cmds_scan import', 'from v2_cmds_scan import')
    s2 = s2.replace("path.split('/')[-1]", "path.split('/')[-1].replace('.jsonl', '')")
    s2 = s2.replace("p.split('/')[-1]", "p.split('/')[-1].replace('.jsonl', '')")
    s2 = s2.replace("sys.path.insert(0, '/share/u/davidbau/nao/events/early')\n", '')
    open(os.path.join(D, 'v2_' + name + '.py'), 'w').write(s2)
    print(name, 'read replaced:', s2 != s)
