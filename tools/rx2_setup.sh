#!/usr/bin/env bash
# Build the fake homes used to run existing analysis scripts against the new tables (run on quadro).
#   ~/rx2/old/nao  : raw -> old extraction restricted to the same tty pieces (unsplit)
#   ~/rx2/new/nao  : raw -> native-size extraction, split per message (rx2_messages.py)
# Inputs (xlog, dumplogs, gold games) are symlinked read-only; outputs go to fresh dirs inside the fake home.
set -e
E=~/nao/events
python3 - <<'PY'
import json, os
P = json.load(open(os.path.expanduser('~/nao/events/raw2_pieces.json')))
names = [x for l in ('tty', 'tty3', 'small') for x in P.get(l, [])]
os.makedirs(os.path.expanduser('~/nao/events/raw_tty'), exist_ok=True)
for n in names:
    src = os.path.expanduser('~/nao/events/raw/') + n + '.jsonl'
    dst = os.path.expanduser('~/nao/events/raw_tty/') + n + '.jsonl'
    if os.path.exists(src) and not os.path.lexists(dst): os.symlink(src, dst)
open(os.path.expanduser('~/nao/events/raw2_ttylist.txt'), 'w').write('\n'.join(n + '.jsonl' for n in names) + '\n')
print(len(names), 'tty pieces')
PY
for v in old new; do
  H=~/rx2/$v; mkdir -p $H/nao/events
  ln -sfn ~/nao/xlog500.txt $H/nao/xlog500.txt
  ln -sfn ~/nao/dumplogs $H/nao/dumplogs
  for d in gold shopbag petshop credclone loopwatch armor ; do [ -e $E/$d ] && ln -sfn $E/$d $H/nao/events/$d; done
done
ln -sfn $E/raw_tty ~/rx2/old/nao/events/raw
ln -sfn $E/raw2m ~/rx2/new/nao/events/raw
