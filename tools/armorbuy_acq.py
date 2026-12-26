#!/usr/bin/env python3
"""Armor acquisitions (bought, pet-stolen, sold) linked to what was worn and kept.
usage: armorbuy_acq.py EVDIR SLOTS.json PLAIN.json THEFTS.json OUT.json
EVDIR: per-game armor events from armorbuy_extract.py; SLOTS.json: armor_ledger.py output (stints with inventory letters);
PLAIN.json: ordinary shop purchases (shopbag); THEFTS.json: pet theft rows (petshop)."""
import sys, os, json, glob, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armorbuy_lib as L
EVDIR, SLOTS, PLAIN, THEFTS, OUT = sys.argv[1:6]
KEEP = 300
ev = {}
for f in glob.glob(EVDIR + '/*.json'):
    d = json.load(open(f)); ev[(d['name'], d['start'])] = d
led = {}
for g in json.load(open(SLOTS)):
    if g.get('slots'): led[(g['name'], str(g['start']))] = g
plain = [p for p in json.load(open(PLAIN)) if L.is_armor(p['item'])]
thefts = [t for t in json.load(open(THEFTS)) if t.get('theft') and L.is_armor(t['item'])]
def picks(g):
    return [e for e in ev[g]['events'] if e['ev'] == 'pick' and not e.get('worn')]
def link_pick(g, t_acq, item, price, slot, lo, hi):
    """latest hero pick line of the item (same stem; else same slot with matching unpaid price) in [t_acq-lo, t_acq+hi]"""
    st = L.stem(item); best = None
    for e in ev[g]['events']:
        if e['ev'] != 'pick' or not (t_acq - lo <= e['t'] <= t_acq + hi): continue
        if L.stem(e['item']) == st or (slot and L.slot_of(e['item']) == slot and e.get('unpaid') and price and re.search(r'unpaid, %d zorkmid' % price, e['item'])):
            if best is None or abs(e['t'] - t_acq) <= abs(best['t'] - t_acq): best = e
    return best
def stints_for(g, slot, letter, t0, t1):
    G = led.get(g)
    if not G or not letter: return []
    return [s for s in G['slots'].get(slot, []) if s['L'] == letter and t0 <= s['t_first'] <= t1]
def wears(g, slot, stm, t0, t1):
    return [e for e in ev[g]['events'] if e['ev'] == 'wear' and t0 <= e['t'] <= t1 and L.slot_of(e['item']) == slot and (L.stem(e['item']) == stm)]
def coverage_ok(g, t):
    G = led.get(g)
    if not G: return False
    return G['first_T'] - 50 <= t <= G['last_T'] + 50
rows = []
def acquire(kind, g, cls, t, d, xl, item, shop, price, extra=None):
    slot = L.slot_of(item); stm = L.stem(item)
    r = {'route': kind, 'game': '|'.join(g), 'name': g[0], 'cls': cls, 'asc': cls == 'ascended', 't': t, 'd': d, 'xl': xl, 'item': L.clean(item)[:80], 'stem': stm, 'slot': slot,
         'shop': shop, 'price': price, 'ledger_game': g in led}
    if extra: r.update(extra)
    pk = None
    if g in ev:
        if kind == 'buy': pk = link_pick(g, t, item, price, slot, 600, 3)
        elif kind == 'theft': pk = link_pick(g, extra.get('retrieve_t') or t, item, None, slot, 3, 12)
    if pk:
        r['letter'] = pk['letter']; r['t_pick'] = pk['t']; r['pick_text'] = pk['item'][:90]
        r['picked_unpaid'] = bool(pk.get('unpaid'))
        r['quote_bef'] = sum(1 for e in ev[g]['events'] if e['ev'] == 'quote' and L.stem(e['item']) == stm and pk['t'] - 1500 <= e['t'] <= pk['t'])
    t0 = r.get('t_pick', t) - 3
    # message-level wear evidence (verbose only)
    if g in ev:
        w = wears(g, slot, stm, t0, t0 + 6000)
        r['wear_msgs'] = len(w); r['first_wear_msg'] = w[0]['t'] if w else None
        r['wear_before_buy'] = bool(w and kind == 'buy' and w[0]['t'] <= t)
        offers = [e for e in ev[g]['events'] if e['ev'] == 'offer' and L.stem(e['item']) == stm and t0 - 5 <= e['t'] <= t0 + 3000]
        r['sell_offers_seen'] = len(offers)
    # ledger evidence
    st = stints_for(g, slot, r.get('letter'), t0, t0 + 6000) if r.get('letter') else []
    r['ledger_stints'] = len(st)
    if st:
        s0 = st[0]
        r['ledger_first_on'] = s0['t_on']; r['ledger_name'] = s0['name']; r['ledger_raw'] = s0['raw'][:70]
        r['ledger_kept'] = any(x['kept'] for x in st); r['ledger_tryon'] = all(x['tryon'] for x in st)
        r['ledger_replaced'] = s0.get('replaced'); r['ledger_ench'] = s0.get('ench0'); r['ledger_d'] = s0['d']
        r['ledger_names'] = sorted({x['name'] for x in st})
    r['worn_any'] = bool(r.get('wear_msgs')) or bool(st)
    if r['worn_any']:
        tw = [x for x in (r.get('first_wear_msg'), r.get('ledger_first_on')) if x is not None]
        r['wear_delay'] = (min(tw) - r.get('t_pick', t)) if tw else None
    ident = None
    for nm in (r.get('ledger_names') or []):
        if L.is_identified_type(nm): ident = nm
    r['identified_as'] = ident
    r['special'] = L.special_kind(ident or stm)
    rows.append(r)
for p in plain:
    g = (p['game'], str(p['start']))
    if g not in ev: continue
    acquire('buy', g, p['kind'], p['t'], p['d'], p['xl'], p['item'], p.get('shop'), p['amount'])
for th in thefts:
    g = (th['name'], th['game'].split('|')[1])
    if g not in ev: continue
    acquire('theft', g, th['kind'], th['t'], th['d'], th['xl'], th['item'], th.get('shop'), th.get('price'),
            {'retrieve_t': th.get('retrieve_t'), 'drop_t': th.get('drop_t'), 'hero_outside': th.get('hero_outside_at_pick'), 'outcome': th.get('outcome'), 'buc_known': th.get('buc_known'), 'hero_item': th.get('hero_item')})
# sales
for g, d in ev.items():
    for e in d['events']:
        if e['ev'] == 'sold' and L.is_armor(e['item']):
            acquire('sell', g, d['kind'], e['t'], e['d'], e['xl'], e['item'], None, e['amt'])
json.dump(rows, open(OUT, 'w'))
c = collections.Counter((r['route'], r['cls']) for r in rows); print(c)
