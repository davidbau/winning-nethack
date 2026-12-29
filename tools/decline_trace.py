# For each "left, nothing visible against it" case in left-<role>.out, the armor-related
# trace lines within 2 turns of the sighting, and whether the hero itself dropped the kind earlier.
import re, sys, collections
role, out, tracedir = sys.argv[1:4]
cases = []; cur = None
for l in open(out):
    m = re.match(r"\s+\('(\w+)', 'left', 'nothing visible against it'\)", l)
    if m: cur = m.group(1); continue
    if re.match(r"\s+\('", l): cur = None; continue
    m = re.match(r"\s+(\d+) T(\d+) D\d+ (.*?) \[", l)
    if cur and m: cases.append((cur, int(m.group(1)), int(m.group(2)), m.group(3)))
PAT = re.compile(r'^(decline-armor-pickup|pickup-memory|recover-floor-armor|armor-fit|armor-trip-[a-z-]+|wear-[a-z-]+|remove-[a-z-]+|drop-[a-z-]+|excess-[a-z-]+|shed-[a-z-]+|floor-decline|takeoff-[a-z-]+|curse-[a-z-]+|flee[a-z-]*|strategy) (\S+)(.*)')
tally = collections.Counter()
for slot, seed, T, what in cases:
    near = collections.Counter(); strat = collections.Counter(); earlier_drop = 0
    for l in open('%s/%d.log' % (tracedir, seed), errors='replace'):
        m = PAT.match(l)
        if not m: continue
        ev = m.group(1)
        if ev == 'strategy': last = m.group(2); continue
        try: t = int(m.group(2))
        except ValueError: continue
        if ev.startswith(('drop-', 'excess-', 'shed-', 'remove-')) and t <= T: earlier_drop += 1
        if T - 2 <= t <= T + 2:
            near[ev + (' ' + m.group(3).split()[1] if ev == 'pickup-memory' and len(m.group(3).split()) > 1 else '')] += 1
    key = ', '.join(sorted(near)) or 'no armor line'
    tally[key] += 1
    print(role, slot, seed, T, what, '|', dict(near), '| earlier drop/remove lines', earlier_drop)
print(role, 'TALLY', dict(tally))
