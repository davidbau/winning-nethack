"""Pool ascenders and near-ascenders into one group, "strong players", where the two groups do not differ enough to show apart.
Counts pool as k/n (never as an average of percentages). Intervals that were resampled by account cannot be recomputed from
counts, so pool_pct() combines the two groups' own intervals: the pooled estimate is the k/n share, and each side's distance
to the interval is the root of the sum of squares of the groups' distances, each weighted by its share of n."""
import math

STRONG = 'strong players'
POOLED = 'strong players (ascenders and near-ascenders pooled)'


def pool_kn(*parts):
    """parts: (k, n) pairs -> (k, n) summed."""
    return sum(k for k, n in parts), sum(n for k, n in parts)


def kn_from_pct(pct, n):
    """Back out k from a percentage printed to 0.1 and its n (within one count of the true k)."""
    return round(pct * n / 100), n


def pool_pct(parts):
    """parts: (pct, lo, hi, n) per group, percentages -> pooled (pct, lo, hi, n), pct = pooled k/n."""
    N = sum(n for _, _, _, n in parts)
    p = sum(n * pc for pc, _, _, n in parts) / N
    dlo = math.sqrt(sum((n / N * (pc - lo)) ** 2 for pc, lo, _, n in parts))
    dhi = math.sqrt(sum((n / N * (hi - pc)) ** 2 for pc, _, hi, n in parts))
    return p, max(0.0, p - dlo), min(100.0, p + dhi), N


def quart(xs):
    """(q1, median, q3, n) with the same rule as brief_late_data.quart."""
    xs = sorted(xs); n = len(xs)
    return xs[int(n * .25)], xs[n // 2], xs[int(n * .75)], n
