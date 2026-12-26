#!/usr/bin/env python3
# v2 copy of credclone_detect.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Pet credit-cloning detector over petshop_replay.py output.

usage: credclone_detect.py OUT.json REPLAY.jsonl [REPLAY.jsonl ...]

What it looks for (shk.c, verified): dropping a container that holds gold in a shop calls sellobj -> donate_gold(),
which prints "<N> zorkmids added to your credit; total is now <T> zorkmids." (or "You have established <N> zorkmids
credit." the first time).  When the hero picks the container up again inside the shop, addtobill -> costly_gold()
removes the same amount ("Your credit is reduced by <N> zorkmids." / "Your credit is erased.").  If instead the PET
carries the container out of the shop and the hero picks it up outside, costly_gold() never runs and the credit stays:
the gold exists twice (in the bag and as credit).  Repeating that mints credit.

Per piece the script emits, for every drop of a container (or gold) that produced a credit-add message:
  round  : t, d, shop, container, A (credit added), total, pet pick-up / drop of that container, where the pet dropped it,
           whether a matching credit reduction followed before the next drop, and an outcome:
    CLONE            pet carried the container out (dropped outside the shop or picked up outside again) and no reduction
    CLONE_INFERRED   no pet message (!verbose or message lost) but no reduction of ~A, and the hero left and re-entered
    PET_INSIDE       pet moved it but it stayed in the shop and the credit was reduced when the hero took it back
    NO_PET           ordinary round: drop, credit, pick up, credit reduced
    OPEN             window ended without enough evidence
It also emits every pet pick-up / drop of any container in a shop (for recall checks and for the non-gold variant).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.expanduser('~/nao/v2tools'))
from petshop_analyze import footprint, shop_of, pet_cell, SPECIES, GREET, SHOPT

CONT_W = r'(?:bag|sack|large box|ice box|chest|box|case)'
SPEC_RX = r'(little dog|large dog|dog|kitten|housecat|large cat|pony|horse|warhorse)'
PETACT = re.compile(r'(?:The |Your |This )?' + SPEC_RX + r'(?: called \w+)? (picks up|drops) (an?|the|\d+) ([^.]*?)\.(?=\s|$)')
NAMEACT = re.compile(r'(?:^|[\s.!?])([A-Z][a-z]{2,12}) (picks up|drops) (an?|the) ([^.]*?)\.(?=\s|$)')
# credit messages are matched on a copy of the text with all whitespace removed: a message that wraps at column 80 is
# cut mid-word ('total i' + 's now', 'establish' + 'ed') and the replay joins the pieces with a space
CRADD = re.compile(r'(\d+)zorkmids?added(?:back)?toyourcredit(?:;totalisnow(\d+))?')
ESTAB = re.compile(r'Youhave(?:re-)?established(\d+)zorkmids?credit')
DROPTRUNC = re.compile(r'Youdrop(?:an?|the)[^.]*?' + CONT_W + r'[^.]*?\.(\d+)zorkm')
CRRED = re.compile(r'Yourcreditisreducedby(\d+)zorkmids?|Yourcreditiserased')
HAVE = re.compile(r'Youhave(\d+)zorkmids?creditat')
DROPC = re.compile(r'You drop (an?|the) ([^.]*?' + CONT_W + r'[^.]*?)\.')
DROPG = re.compile(r'You drop (\d+) gold pieces?\.')
PUTG = re.compile(r'You put (\d+) gold pieces? into (?:the|your) ([\w ]+?)\.')
HPICK = re.compile(r'(?:^|\s)([a-zA-Z$]) - (an?|the|\d+) ([^.]*?' + CONT_W + r'[^.]*?)\.')
SOLD = re.compile(r'You sold (.+?) for (\d+) gold pieces?')
OFFER = re.compile(r'(\S+) offers (\d+) gold pieces? for')
BOUGHT = re.compile(r'You bought (.+?) for (\d+) gold pieces?')
UNINT = re.compile(r'seems uninterested|cannot pay|can\'t pay|doesn\'t have enough|has no money|only (\d+) gold pieces?')
CONTCOUNT = re.compile(r' (?:containing|holding) \d+ items?| and its contents')


def cname(s):
    """container noun phrase normalized for matching drops, pick-ups and pet carries"""
    s = re.sub(r'^(?:an?|the)\s+', '', s.strip())
    s = CONTCOUNT.sub('', s)
    s = re.sub(r'\b(?:uncursed|cursed|blessed|unlocked|locked|empty)\b\s*', '', s)
    m = re.search(r'(bag of holding|bag of tricks|oilskin sack|large box|ice box|chest|sack|bag|box|case)', s)
    base = m.group(1) if m else s
    call = re.search(r'called ([\w/?]+)', s)
    return base + ((' called ' + call.group(1)) if call else '')


def cbase(s):
    m = re.search(r'(large box|ice box|chest|sack|bag|box|case)', s)
    return m.group(1) if m else s


def read(path):
    return [json.loads(l) for l in open(path)]


def events(path):
    recs = read(path)
    highlight = any(c[3] == 'r' for r in recs if r['k'] == 'm' for c in r['pets'])
    shops = {}; loc = None; ev = []; last_greet = None
    ctx = []   # (t, text) of the previous two message records: the drop or put message is now a separate record from its credit message
    for i, r in enumerate(recs):
        if r['k'] != 'm': continue
        if (r['loc'], r['d']) != loc:
            loc = (r['loc'], r['d']); shops = {}; last_greet = None
        x = r['x']; t = r['t']; d = r['d']; hero = tuple(r['hero']) if r.get('hero') else None
        base = {'t': t, 'd': d, 'loc': r['loc'], 'i': i, 'g': r['g'], 'xl': r['xl']}
        g = GREET.search(x)
        if g:
            nm = g.group(1) or g.group(2)
            if re.search(SHOPT, nm):
                F = footprint(r)
                again = 'Welcome again' in x or 'again!' in x
                if F: shops[nm] = {'F': F, 'door': tuple(r['hero'])}
                last_greet = nm
                ev.append(dict(base, ev='greet', shop=nm, again=again, fp=bool(F)))
        hs = shop_of(hero, shops) if hero and shops else None
        for m in PETACT.finditer(x):
            who, act, art, item = m.group(1), m.group(2), m.group(3), m.group(4)
            if not re.search(CONT_W, item): continue
            P = pet_cell(r, who, highlight, shops) if shops else None
            ps = shop_of(P, shops) if (P and shops) else None
            ev.append(dict(base, ev='pet_pick' if act == 'picks up' else 'pet_drop', who=who, item=item, c=cname(item), cb=cbase(item),
                           pet_shop=ps, pet_cell=P, hero_shop=hs, fp=bool(shops), gold=bool(re.search(r'gold piece', item)), x=x[:140]))
        if highlight:
            for m in NAMEACT.finditer(x):
                who, act, art, item = m.group(1), m.group(2), m.group(3), m.group(4)
                if who in ('The', 'This', 'You', 'Your') or not re.search(CONT_W, item): continue
                P = pet_cell(r, who, highlight, shops) if shops else None
                if not P and not any(c[3] == 'r' for c in r['pets']): continue
                ps = shop_of(P, shops) if (P and shops) else None
                ev.append(dict(base, ev='pet_pick' if act == 'picks up' else 'pet_drop', who=who, item=item, c=cname(item), cb=cbase(item),
                               pet_shop=ps, pet_cell=P, hero_shop=hs, fp=bool(shops), gold=False, x=x[:140]))
        # credit messages and the drop that caused them
        xs = re.sub(r'\s+', '', x)
        ca = CRADD.search(xs); es = ESTAB.search(xs)
        if not (ca or es):
            tm = DROPTRUNC.search(xs)   # row cut after the amount: 'You drop a bag ... items.  3366 zorkmi'
            if tm:
                class _M:  # minimal stand-in so the code below treats it as a credit-add without a total
                    def __init__(self, a): self.a = a
                    def group(self, i): return self.a if i == 1 else None
                ca = _M(tm.group(1))
        if ca or es:
            A = int(ca.group(1)) if ca else int(es.group(1)); T = int(ca.group(2)) if (ca and ca.group(2)) else (A if es else None)
            xc = ' '.join([q for tt, q in ctx if tt == t] + [x])   # same turn: 'You drop a bag...' then 'N zorkmids added to your credit'
            dm = DROPC.search(xc); pm = PUTG.search(xc); gm = DROPG.search(xc)
            cont = cname(dm.group(2)) if dm else (cname(pm.group(2)) if pm else None)
            ev.append(dict(base, ev='credit_add', A=A, total=T, first=bool(es), cont=cont, cb=cbase(cont) if cont else None,
                           via='drop_container' if dm else 'put_gold' if pm else 'drop_gold' if gm else '?', shop=hs or last_greet,
                           hero_shop=hs, x=x[:150]))
        else:
            dm = DROPC.search(x)
            if dm: ev.append(dict(base, ev='drop_container', cont=cname(dm.group(2)), cb=cbase(dm.group(2)), hero_shop=hs, item=dm.group(2), x=x[:140]))
        for m in CRRED.finditer(xs):
            ev.append(dict(base, ev='credit_red', A=int(m.group(1)) if m.group(1) else None, erased=m.group(1) is None, x=x[:140]))
        hm = HAVE.search(xs)
        if hm: ev.append(dict(base, ev='credit_have', A=int(hm.group(1))))
        for m in HPICK.finditer(x):
            ev.append(dict(base, ev='hero_pick', c=cname(m.group(3)), cb=cbase(m.group(3)), hero_shop=hs, fp=bool(shops), item=m.group(3), x=x[:140]))
        for m in SOLD.finditer(x): ev.append(dict(base, ev='sold', A=int(m.group(2)), what=m.group(1)[:60]))
        for m in OFFER.finditer(x): ev.append(dict(base, ev='offer', A=int(m.group(2))))
        for m in BOUGHT.finditer(x): ev.append(dict(base, ev='bought', A=int(m.group(2)), what=m.group(1)[:60]))
        if UNINT.search(x): ev.append(dict(base, ev='shk_dry', x=x[:100]))
        ctx = (ctx + [(t, x)])[-2:]
    return ev, highlight


def dedupe(ev):
    out = []; seen = set()
    for e in ev:
        k = (e['ev'], e['t'], e.get('A'), e.get('item') or e.get('c') or e.get('what') or '', e.get('who') or '')
        if k in seen: continue
        seen.add(k); out.append(e)
    return out


def rounds(ev, window=250):
    """one round per container drop / gold put that produced a credit-add (donate_gold).

    credit_red = the matching 'Your credit is reduced by A' that costly_gold prints when the hero picks the container up
    INSIDE the shop.  No reduction + a pet move of that container + the hero leaving and re-entering (or the pet dropping
    it outside) = the container left the shop with the gold still inside: credit minted (CLONE)."""
    ev = dedupe(ev); out = []
    adds = [i for i, e in enumerate(ev) if e['ev'] == 'credit_add' and e['A'] and e['via'] in ('drop_container', 'put_gold', 'drop_gold', '?')]
    for k, i in enumerate(adds):
        e = ev[i]; t0 = e['t']; A = e['A']; cb = e.get('cb')
        nxt_t = t0 + window; nxt = None
        for j in range(i + 1, len(ev)):
            f = ev[j]
            if f['t'] > nxt_t: break
            if f['ev'] in ('credit_add', 'drop_container') and f['d'] == e['d'] and f['loc'] == e['loc'] and (cb is None or f.get('cb') in (cb, None)) and f['t'] >= t0 and j != i:
                nxt_t = f['t']; nxt = f if f['ev'] == 'credit_add' else None; break
        win = [f for f in ev[i + 1:] if t0 <= f['t'] <= nxt_t and f['loc'] == e['loc'] and f['d'] == e['d']]
        same = lambda f: cb is None or f['cb'] == cb
        pk = [f for f in win if f['ev'] == 'pet_pick' and same(f)]
        dr = [f for f in win if f['ev'] == 'pet_drop' and same(f)]
        pet_ev = sorted(pk + dr, key=lambda f: f['t'])
        red = [f for f in win if f['ev'] == 'credit_red' and (f.get('erased') or (f['A'] is not None and abs(f['A'] - A) <= max(2, A * 0.02)))]
        reenter = [f for f in win if f['ev'] == 'greet' and f['again'] and (not pet_ev or f['t'] >= pet_ev[0]['t'])]
        hpick_out = [f for f in win if f['ev'] == 'hero_pick' and same(f) and f['hero_shop'] is None and f['fp']]
        pet_out = [f for f in dr if f['pet_shop'] is None and f['fp']]
        carried_out = bool(pet_ev) and bool(pet_out or hpick_out or reenter)
        base = (e['total'] - A) if e.get('total') is not None else None
        nbase = (nxt['total'] - nxt['A']) if (nxt and nxt.get('total') is not None) else None
        r = dict(t=t0, d=e['d'], loc=e['loc'], shop=e.get('shop'), cont=e.get('cont'), via=e['via'], A=A, total=e['total'], first=e['first'],
                 pet_pick_t=pk[0]['t'] if pk else None, pet=(pet_ev[0]['who'] if pet_ev else None), pet_drop_t=dr[0]['t'] if dr else None,
                 pet_dropped_outside=bool(pet_out), hero_pick_outside_t=hpick_out[0]['t'] if hpick_out else None,
                 reduced_t=red[0]['t'] if red else None, reentered=bool(reenter), carried_out=carried_out, g=e['g'], xl=e['xl'],
                 base=base, next_base=nbase, base_delta=(nbase - base) if (base is not None and nbase is not None) else None, next_t=nxt['t'] if nxt else None)
        if not red and pet_ev and carried_out: r['outcome'] = 'CLONE'
        elif not red and pet_ev: r['outcome'] = 'CLONE_UNRESOLVED'
        elif not red and reenter and e['via'] == 'drop_container': r['outcome'] = 'CLONE_INFERRED'
        elif red and pet_ev: r['outcome'] = 'PET_INSIDE'
        elif red: r['outcome'] = 'NO_PET'
        else: r['outcome'] = 'OPEN'
        out.append(r)
    return out


def analyse(path):
    ev, highlight = events(path)
    ev = dedupe(ev)
    rs = rounds(ev)
    petc = [e for e in ev if e['ev'] in ('pet_pick', 'pet_drop')]
    return {'file': os.path.basename(path), 'highlight': highlight, 'rounds': rs,
            'pet_container_events': [{k: v for k, v in e.items() if k not in ('map',)} for e in petc],
            'ev': ev}


if __name__ == '__main__':
    out = sys.argv[1]; res = []
    for p in sys.argv[2:]:
        try: res.append(analyse(p))
        except Exception as ex: print('ERR', p, repr(ex)); continue
    json.dump(res, open(out, 'w'), default=str)
    import collections
    c = collections.Counter(r['outcome'] for p in res for r in p['rounds'])
    print(len(res), 'pieces', dict(c))
