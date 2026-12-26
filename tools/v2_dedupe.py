"""Re-emission filter for curses message streams (data/v2/group1-compare.md, 'curses re-emission').
The curses reader emits a message-window line as a new message whenever the window is repainted with lines it
had already shown, so one turn can carry a block of old lines.  dedupe(recs) -> set of indexes of such repeats.
recs = [(turn, text), ...] in record order.  A block is the run of consecutive records with one turn number.
A block is a repaint when it has at least 3 distinct non-prompt texts, at least 60% of its non-prompt records
repeat a text seen in the 600 records before the block, and the turn is later than the turn of that earlier text.
Every record of a repaint block whose text was seen in those 600 records is dropped (new lines are kept)."""
import re

PROMPT = re.compile(r"\?\s*(?:\[[^\]]*\])?\s*(?:\(.\))?\s*$|^#|\(end\)|\[[^\]]*\]|^Do what|--More--|\(\d+ of \d+\)$|^[A-Z][a-z/ ]+\s+\(['\"]?.['\"]?\)$")
W = 600


def dedupe(recs):
    n = len(recs)
    dup = set()
    i = 0
    while i < n:
        t = recs[i][0]
        j = i
        while j < n and recs[j][0] == t:
            j += 1
        if t is not None and j - i >= 3:
            prior = {}
            for k in range(max(0, i - W), i):
                prior[recs[k][1]] = recs[k][0]
            old = lambda k: recs[k][1] in prior and prior[recs[k][1]] is not None and prior[recs[k][1]] < t
            np_ = [k for k in range(i, j) if not PROMPT.search(recs[k][1])]
            rep = [k for k in np_ if old(k)]
            if len({recs[k][1] for k in np_}) >= 3 and np_ and len(rep) >= 0.6 * len(np_) and len({recs[k][1] for k in rep}) >= 3:
                for k in range(i, j):
                    if old(k):
                        dup.add(k)
        i = j
    return dup
