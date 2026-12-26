"""Shared loaders for the late-game brief figures (sections 15 to 20).  Run scripts from the briefing root."""
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(__file__))

def j(name):
    return json.load(open(os.path.join('data', name)))

def late1():
    return j('late1-summary.json')

def late2():
    return j('late2-summary.json')

def timeline():
    """late2-timeline.json: per-game livelog events for 383 ascenders and 571 near-ascenders."""
    return j('late2-timeline.json')

def kit_from_late1(block):
    """late1 arrival block -> {'xl': (est, lo, hi), 'hp': ..., 'ac': ..., 'n': n}; 90% account-resampled intervals of the median."""
    return {k: (block[k]['est'], block[k]['lo'], block[k]['hi']) for k in ('xl', 'hp', 'ac')} | {'n': block['n']}

def kit_from_late2(block):
    """late2 stage_entry block -> same shape, but the 'interval' is the interquartile range."""
    return {k: (block[k][1], block[k][0], block[k][2]) for k in ('xl', 'hp', 'ac')} | {'n': block['n']}

def quart(a):
    a = sorted(a); n = len(a)
    return (a[int(n * .25)], a[n // 2], a[int(n * .75)], n)

def games(kind):
    return [v for v in timeline().values() if v['kind'] == kind]

def wish_request(e):
    m = re.search(r'wish - "([^"]*)"|wished for "([^"]*)"', e[2])
    return ((m.group(1) or m.group(2)) if m else e[2]) or ''
