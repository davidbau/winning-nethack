"""brief/figures/timeline-strip.svg: milestones of an ascending game on one turn axis.
Sources: data/events-progression.json (stages, dumplogs), data/late2-timeline.json (livelog milestones),
data/firsts-summary.json (holy water, marker, polypile from recordings that start the game), data/altar-summary.json,
and medians quoted in data/events-progression.md (artifact, gift, protection) and events-story.md (shop, Elbereth),
data/early-summary.md (first prayer, 23 recorded-from-start ascender games), data/late1-summary.json (leader grants access)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit_timeline import strip

D = lambda p: json.load(open(os.path.join(os.path.dirname(__file__), '..', 'data', p)))
ep, tl, fs = D('events-progression.json'), D('late2-timeline.json'), D('v2/firsts-summary.json')
NA, NN = 383, 571

def q(xs):
    xs = sorted(xs); n = len(xs); f = lambda p: xs[int(round(p * (n - 1)))]
    return n, f(.25), f(.5), f(.75)

def live(kind, key, must=''):
    xs = []
    for v in tl.values():
        if v['kind'] != kind: continue
        ts = [e[0] for e in v['ev'] if e[1] == key and must in e[2]]
        if ts: xs.append(min(ts))
    return q(xs)

def from_tl(label, key, must='', share_den=NA):
    n, a, m, b = live('ascended', key, must); nn, _, nm, _ = live('near', key, must)
    return dict(label=label, med=m, q1=a, q3=b, share=f'{round(100 * n / NA)}%', n=f'{n}', near=nm)

st = {s['key']: s for s in ep['stages']}
def from_st(label, key):
    s = st[key]
    return dict(label=label, med=s['ascender_turn_median'], q1=s['ascender_turn_iqr'][0], q3=s['ascender_turn_iqr'][1],
                share=f'{round(100 * s["ascenders_n"] / NA)}%', n=str(s['ascenders_n']), near=s['others_turn_median'])

def first(label, key, lb, near_key=None, **kw):
    a = fs[f'ascended|{key}']; f = a['fromstart']
    nr = fs[f'near|{near_key or key}']['fromstart']['t'][2]
    return dict(label=label, med=f['t'][2], q1=f['t'][1], q3=f['t'][3], share='-', lb=lb, n=str(f['n']), near=nr, **kw)

l1 = D('late1-summary.json')['stages']['quest_access']
qa = l1['ascended']['turn']; qa_q = l1['ascended']['turn_q']; qn = l1['near']['turn']

rows = [
    dict(label='first Elbereth (users)', med=1200),
    dict(label='first shop purchase', med=1570, near=1540),
    dict(label='first prayer', med=2271, q1=1484, q3=4266, n='23'),
    from_st('enter the Mines', 'mines'),
    from_st('reach Minetown', 'minetown'),
    first('first holy water', 'hw_made', '20/32'),
    dict(label='first altar offering', med=7243, n='61', near=6045),
    from_st('enter Sokoban', 'soko'),
    first('first marker scroll written', 'marker', '14/32'),
    dict(label='first sacrifice gift', med=13100, share='92%'),
    dict(label='first priest protection', med=17600, q1=11900, q3=21300, n='134'),  # data/protbuy-summary.json: Kaplan-Meier over start-recorded games
    from_st("Mines' End luckstone", 'luckstone'),
    from_st('Sokoban prize', 'sokoprize'),
    dict(label='first polypile (zap, hard evidence)', med=20200, q1=14800, q3=33000, n='10'),  # data/polypile2-summary.json: pile zaps, games recorded from the start
    from_tl('first wish', 'wish', 'first wish'),
    from_st('enter the Quest portal level', 'quest'),
    from_tl('first genocide', 'genocide', 'first genocide'),
    from_st('kill Medusa', 'medusa'),
    dict(label='Quest leader accepts you', med=qa['est'], q1=qa_q['q1'], q3=qa_q['q3'],
         share='99%', n=str(qa['n']), near=qn['est']),
    from_tl('Bell of Opening', 'bell'),
    from_st('enter Gehennom', 'gehennom'),
    from_tl('Vlad destroyed', 'vlad'),
    from_tl('get the Amulet', 'amulet'),
    from_tl('enter the Astral Plane', 'astral'),
]

SH = {'first Elbereth (users)': .90, 'first shop purchase': .90, 'first shop sale': .80, 'first prayer': .99,
      'altar conversion tried': .12, 'first holy water': .62, 'first altar offering': .93,
      'first marker scroll written': .85, 'first artifact': .98, 'first sacrifice gift': .92,
      'first priest protection': .87, 'first polypile (zap, hard evidence)': .50}
for r in rows:
    if r['label'] in SH: r['share'] = SH[r['label']]
    else: r['share'] = int(str(r['share']).rstrip('%')) / 100
REN = {'first Elbereth (users)': 'engrave Elbereth', 'first shop purchase': 'shop purchase', 'first shop sale': 'shop sale',
       'first prayer': 'prayer', 'altar conversion tried': 'altar conversion', 'first holy water': 'make holy water',
       'first altar offering': 'altar offering', 'first marker scroll written': 'write a scroll',
       'first artifact': 'artifact', 'first sacrifice gift': 'get a gift from your god', 'first priest protection': 'priest protection',
       'first polypile (zap, hard evidence)': 'polypile', 'first wish': 'make a wish', 'first genocide': 'genocide',
       'enter the Quest portal level': 'reach Quest', 'Quest leader accepts you': 'accept Quest', 'Bell of Opening': 'defeat Quest nemesis'}
for r in rows: r['label'] = REN.get(r['label'], r['label'])
HREF = {'enter the Mines': 'the-mines-and-minetown', 'engrave Elbereth': 'attacking-from-elbereth-erases-it', 'shop purchase': 'shops',
        'shop sale': 'shops', 'prayer': 'the-first-prayer-works-earlier-than-you-think', 'reach Minetown': 'the-mines-and-minetown',
        'make holy water': 'holy-water', 'altar offering': 'altars', 'enter Sokoban': 'sokoban', 'write a scroll': 'the-marker',
        'get a gift from your god': 'altars', 'priest protection': 'protection-from-the-priest',
        "Mines' End luckstone": 'the-mines-and-minetown', 'Sokoban prize': 'sokoban', 'polypile': 'polypiling-and-the-other-pipelines',
        'make a wish': 'wishes-and-genocide', 'reach Quest': 'quest', 'vault heist': 'vaults', 'genocide': 'wishes-and-genocide',
        'kill Medusa': 'medusa', 'accept Quest': 'quest', 'defeat Quest nemesis': 'quest', 'enter Gehennom': 'gehennom',
        'Vlad destroyed': 'gehennom', 'kill the Wizard': 'invocation-and-planes', 'get the Amulet': 'invocation-and-planes',
        'enter the Astral Plane': 'invocation-and-planes'}
for r in rows: r['href'] = HREF[r['label']]
# kit and trick milestones: first turn in the pack among start-recorded ascenders (data/kitmile-summary.json)
KIT_HREF = {'get a unicorn horn': 'cures', 'get a lizard corpse': 'cures', 'get a stethoscope': 'cures', 'eat a giant': 'corpses',
            'get speed': 'speed', 'get reflection': 'reflection', 'get free action': 'free-action', 'get magic resistance': 'magic-resistance',
            'get a wand of teleportation': 'wand-of-teleportation', 'polymorph yourself': 'polymorphing-yourself', 'get a ring of conflict': 'ring-of-conflict',
            'read charging': 'charging', 'get a wand of death': 'wand-of-death', 'bribe a demon prince': 'bribing-a-demon-prince', 'get life saving': 'life-saving'}   # headings of the kit chapters
for r in D('kitmile-summary.json')['rows']:
    r = dict(r); r['share'] = r['share']; r['n'] = str(r.get('n', ''))
    r['href'] = KIT_HREF.get(r['label'], r.get('href'))
    rows.append(r)
# vault heist: data/vaultheist-summary.json figure_input (ascenders and near-ascenders pooled, Kaplan-Meier over 339 start-covered games)
# Fort Ludios: Croesus killed (dumplog Major events), 163 ascender games with a turn, median 35,448 (26,007 to 44,245); 174 of 383 killed Croesus
rows.append(dict(label='loot Fort Ludios', med=35448, q1=26007, q3=44245, share=174 / 383, n='163', href='fort-ludios'))
rows.append(dict(label='vault heist', med=24400, q1=12100, q3=42000, share=.60, n='339'))
rows.sort(key=lambda r: r['med'])
# survival: games of 100+ turns by accounts with at most 100 games of 1,000+ turns
import collections
X_ = [dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv) for l in open(os.path.join(os.path.dirname(__file__), '..', 'data', 'xlogfile.nh500'))]
cnt = collections.Counter(r['name'] for r in X_ if int(r['turns']) >= 1000)
import collections as _c
cnt100 = _c.Counter(r['name'] for r in X_ if int(r['turns']) >= 100)  # one account (a bot repeatedly slipping while mounting a pony) has 1,935 short games
T = sorted(int(r['turns']) for r in X_ if cnt[r['name']] <= 100 and cnt100[r['name']] <= 500 and int(r['turns']) >= 100)
surv = [(t, 100 * sum(x > t for x in T) / len(T)) for t in list(range(0, 70001, 100))]
surv += [(t, 100 * sum(x > t for x in T) / len(T)) for t in (1000, 5000, 10000, 30000) if (t, 0) not in surv]
surv = sorted(set(surv))
from brief_svgkit_timeline import strip2
svg_ = strip2(rows, surv, '')
open(os.path.join(os.path.dirname(__file__), '..', 'brief', 'figures', 'timeline-strip.svg'), 'w').write(svg_)
print(len(T), [ (t, round(p,1)) for t,p in surv if t in (1000,2000,5000,10000,30000,50000,70000)])
