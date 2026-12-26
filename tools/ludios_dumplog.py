"""Fort Ludios from the dumplogs: who visits, portal depth, Croesus kills, K/C-rations at the end, deaths there."""
import os, re, json, glob, collections, random, sys
DL = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/nao/dumplogs')
XL = sys.argv[2] if len(sys.argv) > 2 else 'data/xlogfile.nh500'
x = {}
for line in open(XL, errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r: x[(r['name'], r['starttime'])] = r
def group(r):
    a = r.get('achieveX', '')
    if r['death'] == 'ascended': return 'asc'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r.get('maxlvl', 0)) >= 20: return 'near'
    return None
games = []
for f in glob.glob(DL + '/*.txt'):
    m = re.match(r'(.+)\.(\d{9,10})\.txt$', os.path.basename(f))
    if not m: continue
    r = x.get((m.group(1), m.group(2)))
    if not r: continue
    g = group(r)
    if not g: continue
    t = open(f, errors='replace').read()
    d = dict(file=os.path.basename(f), name=m.group(1), grp=g, role=r['role'], turns=int(r['turns']))
    d['ludios_section'] = bool(re.search(r'^ Fort Ludios:', t, re.M))
    lvl = None; pl = None
    for ln in t.split('\n'):
        mm = re.match(r'\s+Level (\d+):', ln)
        if mm: lvl = int(mm.group(1))
        if 'Portal to Fort Ludios' in ln: pl = lvl
    d['portal_level'] = pl
    d['portal_seen'] = 'Portal to Fort Ludios' in t
    mc = re.search(r'(\d+): killed Croesus', t)
    d['croesus_turn'] = int(mc.group(1)) if mc else None
    d['croesus_overview'] = bool(re.search(r'^\s+Croesus', t, re.M))
    d['death_ludios'] = bool(re.search(r'in Fort Ludios', t[:6000]))
    inv = re.search(r'Inventory:(.*?)(?:\n\n|\nAttributes|\nSkills)', t, re.S)
    invt = inv.group(1) if inv else ''
    km = re.search(r'(\d+|a|an) (?:\w+ )*K-rations?', invt); cm = re.search(r'(\d+|a|an) (?:\w+ )*C-rations?', invt)
    def q(m): return 0 if not m else (1 if m.group(1) in ('a', 'an') else int(m.group(1)))
    d['k'] = q(km); d['c'] = q(cm)
    d['has_inv'] = bool(inv)
    d['bag_note'] = 'bag of holding' in invt
    games.append(d)
json.dump(games, open('/tmp/ludios_dumplog.json', 'w'))
S = collections.defaultdict(lambda: collections.Counter())
for d in games:
    g = d['grp']; S[g]['n'] += 1
    if d['portal_seen']: S[g]['portal_seen'] += 1
    if d['ludios_section']: S[g]['visited'] += 1
    if d['croesus_turn'] or (d['croesus_overview'] and d['ludios_section']): S[g]['croesus'] += 1
    if d['death_ludios']: S[g]['death'] += 1
    if d['has_inv']:
        S[g]['inv'] += 1
        if d['k']: S[g]['has_k'] += 1
        if d['c']: S[g]['has_c'] += 1
        if d['ludios_section']:
            S[g]['inv_vis'] += 1
            if d['k']: S[g]['vis_k'] += 1
            if d['c']: S[g]['vis_c'] += 1
            S[g]['vis_ksum'] += d['k']
        else:
            S[g]['inv_nov'] += 1
            if d['k']: S[g]['nov_k'] += 1
            if d['c']: S[g]['nov_c'] += 1
            S[g]['nov_ksum'] += d['k']
for g in S: print(g, dict(S[g]))
import statistics as st
for g in ('asc', 'near'):
    pl = [d['portal_level'] for d in games if d['grp'] == g and d['portal_level']]
    ct = [d['croesus_turn'] for d in games if d['grp'] == g and d['croesus_turn']]
    print(g, 'portal level median', st.median(pl) if pl else None, 'n', len(pl), 'range', (min(pl), max(pl)) if pl else None, '| croesus turn median', st.median(ct) if ct else None, len(ct))
