"""brief/figures/timeline-strip.svg: milestones of an ascending game on one turn axis.
Sources: data/events-progression.json (stages, dumplogs), data/late2-timeline.json (livelog milestones),
data/firsts-summary.json (holy water, marker, polypile from recordings that start the game), data/altar-summary.json,
and medians quoted in data/events-progression.md (artifact, gift, protection) and events-story.md (shop, Elbereth),
data/early-summary.md (first prayer, 23 recorded-from-start ascender games), data/late1-summary.json (leader grants access)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from brief_svgkit_timeline import strip

D = lambda p: json.load(open(os.path.join(os.path.dirname(__file__), '..', 'data', p)))
ep, tl, fs = D('events-progression.json'), D('late2-timeline.json'), D('firsts-summary.json')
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
    dict(label='first shop sale', med=1900, near=1200),
    dict(label='first prayer', med=2271, q1=1484, q3=4266, n='23'),
    from_st('enter the Mines', 'mines'),
    from_st('reach Minetown', 'minetown'),
    dict(label='altar conversion tried', med=5960, n='17', near=9973),
    first('first holy water', 'hw_made', '20/32'),
    dict(label='first altar offering', med=7243, n='61', near=6045),
    from_st('enter Sokoban', 'soko'),
    first('first marker scroll written', 'marker', '14/32'),
    dict(label='first artifact', med=11300, share='98%'),
    dict(label='first sacrifice gift', med=13100, share='92%'),
    dict(label='first priest protection', med=13200, n='12'),
    from_st("Mines' End luckstone", 'luckstone'),
    from_st('Sokoban prize', 'sokoprize'),
    first('first polypile (zap, hard evidence)', 'polyhard', '12/32', dim=True, near_note='n=8'),
    from_tl('first wish', 'wish', 'first wish'),
    from_st('enter the Quest portal level', 'quest'),
    from_tl('first genocide', 'genocide', 'first genocide'),
    from_st('kill Medusa', 'medusa'),
    dict(label='Quest leader accepts you', med=qa['est'], q1=qa_q['q1'], q3=qa_q['q3'],
         share='99%', n=str(qa['n']), near=qn['est']),
    from_tl('Bell of Opening', 'bell'),
    from_st('enter Gehennom', 'gehennom'),
    from_tl('Vlad destroyed', 'vlad'),
    from_tl('kill the Wizard', 'wizard_kill'),
    from_tl('perform the invocation', 'invocation'),
    from_tl('enter the Astral Plane', 'astral'),
]
# keep the rows in the order of the ascender median
rows.sort(key=lambda r: r['med'])
svg_ = strip(rows, 'When ascenders do what', f'{NA} ascensions; near-ascender diamonds: the {NN} games that reached Medusa, Gehennom or Dlvl 20 and did not win',
             note='Rows without a bar are medians from recordings that begin the game, or from a few games, with no spread known; first Elbereth, shop and sale have no n.',
             note2='"Seen in good recordings": games out of 32 well-recorded ascender games that show the event, a lower bound. Near-ascender diamond at polypile is 8 games.')
open(os.path.join(os.path.dirname(__file__), '..', 'brief', 'figures', 'timeline-strip.svg'), 'w').write(svg_)
for r in rows: print(r['label'], r['med'], r.get('q1'), r.get('q3'), r.get('share'), r.get('lb'), r.get('n'), r.get('near'))
