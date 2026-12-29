#!/usr/bin/env python3
"""Hunger counts from NAO recordings (teleport #4049 handoff): time at each hunger status, what people eat
and in what status, and prayers made while Weak or worse, with the gap since the previous prayer.

Reads the per-message records of the tty pieces (rawN for ascended and near-ascended players, the ordinary
scan for ordinary players): each message carries T and the status line's hunger word "hg" ('' = Not hungry).
- Time: between two messages the status is the earlier message's (the last one at that turn); a gap over
  GAPCAP turns counts only GAPCAP (status words change with a message, so long gaps are travel or rest).
- Eating: an eat prompt ("What do you want to eat?" or "There is ... here; eat it/one?") followed within the
  next 6 messages and 40 turns by a message that shows a meal. The item class comes from those messages:
  corpse (a message naming a corpse while eating it), ration (food/cram/C-/K-ration, "This food really hits
  the spot"), other (fruit, tins, lembas, ...). A prompt with no meal message (Never mind, cancelled) is not
  counted. Status at eating = the prompt message's hunger word.
- Prayers: "You begin praying to"; status = that message's hunger word. Gap = turns since the previous
  prayer seen in the same game (all pieces of a game pooled); "first" when none was seen before. Outcome, from
  the messages within 5 turns: fixed ("Your stomach feels content"), displeased (prayed too soon, Luck -3),
  angry (an angry god), other.
usage: hunger_nao.py OUT.json"""
import json, os, re, sys, glob, collections
GAPCAP = 500
PH = lambda t: 'pre5k' if t < 5000 else '5-15k' if t < 15000 else '15k+'
HG = {'': 'not_hungry', 'Satiated': 'satiated', 'Hungry': 'hungry', 'Weak': 'weak', 'Fainting': 'fainting', 'Fainted': 'fainting'}
PROMPT = re.compile(r'What do you want to eat\?|here; eat (?:it|one)\?')
CORPSE = re.compile(r'(?:This|this) [^.!]*corpse|eating the [^.!]*corpse|(?:stop|finish) eating the [^.!]*corpse|meat was tainted')
RATION = re.compile(r'food ration|cram ration|[CK]-ration|This food really hits the spot')
MEAL = re.compile(r'is delicious|is bland|yummy|You finish eating|You consume|Core dumped|You resume your meal|Blecch|Ecch|tastes|'
                  r'stomach acid|hard time getting all of it|You stop eating|open this tin|You succeed in opening|cookie|is (?:gamey|stringy|tough|fatty|chewy|cheesy|rubbery|okay)|'
                  r'Mmm|hits the spot|That satiated|You feel guilty|Cannibal|You\'re having')
PRAY = re.compile(r'You begin praying to')


def pieces():
    H = os.path.expanduser('~/nao')
    out = []
    for e in json.load(open(H + '/events/rawN/MANIFEST.json')):
        if e['layout_class'] == 'tty': out.append((H + '/events/rawN/' + e['path'], 'strong', e))
    for e in json.load(open(os.path.expanduser('~/scratch-ordinary/ord/MANIFEST.json'))):
        if e['layout_class'] == 'tty': out.append((os.path.expanduser('~/scratch-ordinary/ord/raw/') + e['path'], 'ordinary', e))
    return out


def one(arg):
    path, cohort, e = arg
    ms = []
    for l in open(path):
        r = json.loads(l)
        if r.get('k') == 'm' and r.get('t') is not None: ms.append((r['t'], HG.get(r.get('hg') or '', 'not_hungry'), r['x']))
    time = collections.Counter(); eats = []; prays = []
    for i in range(len(ms) - 1):
        t, s, _ = ms[i]; t2 = ms[i + 1][0]
        if t2 > t: time[(PH(t), s)] += min(t2 - t, GAPCAP)
    for i, (t, s, x) in enumerate(ms):
        if PROMPT.search(x):
            nxt = [m for m in ms[i + 1:i + 7] if m[0] - t <= 40]
            txt = '  '.join(m[2] for m in nxt)
            if not MEAL.search(txt) and not CORPSE.search(txt): continue
            # the first prompt of a run of repeated prompts owns the meal; skip a prompt whose meal a later one owns
            if any(PROMPT.search(m[2]) for m in nxt[:1]): continue
            k = 'corpse' if CORPSE.search(txt) else 'ration' if RATION.search(txt) else 'other'
            eats.append((t, s, k))
        if PRAY.search(x):
            txt = '  '.join(m[2] for m in ms[i + 1:i + 10] if m[0] - t <= 5)
            out = 'fixed' if 'stomach feels content' in txt else 'displeased' if re.search(r'is displeased', txt) else \
                'angry' if re.search(r'Thou hast angered|Thou durst|black glow|You feel that [A-Z][a-z]+ is angry|Then die|fry to a crisp', txt) else 'other'
            prays.append((t, s, out))
    return {'cohort': cohort, 'role': e.get('role'), 'game': '-'.join(e['game']), 'time': [[a, b, v] for (a, b), v in time.items()],
            'eats': eats, 'prays': prays}


def main():
    import multiprocessing as mp
    with mp.Pool(int(os.environ.get('JOBS', '16'))) as pool:
        res = pool.map(one, pieces(), chunksize=8)
    # prayers: pool pieces per game, dedupe repeated draws of the same message
    games = collections.defaultdict(list)
    for r in res:
        for t, s, o in r['prays']: games[(r['cohort'], r['role'], r['game'])].append((t, s, o))
    pray_rows = []
    for (c, role, g), L in games.items():
        L = sorted(set(L)); last = None
        for t, s, o in L:
            if last is not None and t - last < 3: continue
            pray_rows.append({'cohort': c, 'role': role, 'game': g, 't': t, 'status': s, 'outcome': o, 'gap': None if last is None else t - last})
            last = t
    json.dump({'pieces': [{k: r[k] for k in ('cohort', 'role', 'game', 'time', 'eats')} for r in res], 'prayers': pray_rows},
              open(sys.argv[1], 'w'))


if __name__ == '__main__':
    main()
