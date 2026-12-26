"""Scan raw message tables for Fort Ludios stays. Run on quadro: python3 ludios_scan.py OUT.json"""
import os, re, json, glob, sys, collections
R = os.path.expanduser('~/nao/events/raw')
x = {}
cnt = collections.Counter()
for line in open(os.path.expanduser('~/nao/xlog500.txt'), errors='replace'):
    r = dict(f.split('=', 1) for f in line.rstrip('\n').split('\t') if '=' in f)
    if 'name' in r and 'turns' in r and int(r['turns']) >= 1000:
        cnt[r['name']] += 1; x[(r['name'], r['starttime'])] = r
def group(r):
    if cnt[r['name']] > 100: return None
    a = r.get('achieveX', ''); t = int(r['turns'])
    if r['death'] == 'ascended': return 'asc'
    if 'defeated_medusa' in a or 'entered_gehennom' in a or int(r.get('maxlvl', 0)) >= 20: return 'near'
    if t >= 5000: return 'ord'
    return None
PAT = {
 'portal': re.compile(r'You feel dizzy for a moment'),
 'hidden': re.compile(r'You find a hidden (?:door|passage)'),
 'killsol': re.compile(r'You (?:kill|destroy) (?:the |an? )?(soldier|sergeant|lieutenant|captain)'),
 'killdrag': re.compile(r'You (?:kill|destroy) the \w+ dragon'),
 'croesus': re.compile(r'You (?:kill|destroy) Croesus|Croesus'),
 'ration': re.compile(r'\b(\d+|an?) (?:\w+ )?([KC])-rations?'),
 'pickgold': re.compile(r'(\d+) gold pieces?'),
 'eel': re.compile(r'giant eel'),
 'water': re.compile(r'You fall into the water|You try to crawl out of the water|You drown'),
 'mine': re.compile(r'KAABLAMM'),
 'lev': re.compile(r'You float up|You are no longer levitating|You (?:start|stop) flying'),
 'throne': re.compile(r'throne'),
 'zoo': re.compile(r'leprechaun'),
 'pray': re.compile(r'You begin praying'),
}
out = {}
for f in glob.glob(R + '/*.jsonl'):
    b = os.path.basename(f)
    m = re.match(r'(.+?)-(\d{9,10})\.ttyrec', b)
    if not m: continue
    r = x.get((m.group(1), m.group(2)))
    if not r: continue
    g = group(r)
    if not g: continue
    key = m.group(1) + '|' + m.group(2)
    G = out.setdefault(key, dict(grp=g, role=r['role'], turns=int(r['turns']), stays=[]))
    cur = None; seen = set(); last = None
    for line in open(f):
        if '"k":"L"' in line or '"k": "L"' in line:
            try: e = json.loads(line)
            except: continue
            to = e['to'][0]; fr = e['from'][0]
            if to == 'Fort Ludios':
                cur = dict(entry_T=e['t'], from_depth=e['from'][1], xl=None, hp=None, ac=None, g_in=None, ev=collections.Counter(), rations=[], golds=[], first_m=None)
                G['stays'].append(cur)
            elif fr == 'Fort Ludios' and cur is not None:
                cur['exit_T'] = e['t']; cur['to'] = to
                cur['last'] = last
                cur = None
            continue
        if cur is None: continue
        if '"k":"m"' not in line and '"k": "m"' not in line: continue
        try: e = json.loads(line)
        except: continue
        if e.get('loc') != 'Fort Ludios': continue
        if cur['xl'] is None: cur.update(xl=e.get('xl'), hp=e.get('hp'), mhp=e.get('mhp'), ac=e.get('ac'), g_in=e.get('g'), first_m=e.get('t'))
        last = dict(t=e.get('t'), xl=e.get('xl'), hp=e.get('hp'), mhp=e.get('mhp'), ac=e.get('ac'), g=e.get('g'))
        cur['last_t'] = e.get('t')
        t = e.get('x') or ''
        k2 = (e.get('t'), t[:70])
        if k2 in seen: continue
        seen.add(k2)
        for name, p in PAT.items():
            mm = p.search(t)
            if not mm: continue
            if name == 'ration':
                cur['rations'].append((e.get('t'), mm.group(1), mm.group(2), t[:90]))
            elif name == 'pickgold':
                cur['golds'].append((e.get('t'), int(mm.group(1)), t[:60]))
            else:
                cur['ev'][name] += 1
for k, G in out.items():
    for s in G['stays']: s['ev'] = dict(s['ev'])
json.dump({k: v for k, v in out.items() if v['stays']}, open(sys.argv[1], 'w'))
print('games with stays', sum(1 for v in out.values() if v['stays']), 'of', len(out))
