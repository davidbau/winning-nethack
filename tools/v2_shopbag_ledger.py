#!/usr/bin/env python3
# v2 copy of shopbag_ledger.py for the rerun on rawN: only the paths differ (tools/v2_mk.py)
"""Reconstruct the contents of 'You bought the contents of your bag' / 'X and its contents' shop purchases.

Runs on quadro over ~/nao/events/raw/*.jsonl (per-message records from events_extract.py) and the
gold ledger game list (~/nao/events/gold/games/*.json) for the ascender / near-ascender classification.
Writes ~/nao/events/shopbag/baskets.json and purchases.json.

Messages used (all verified in nethack-c/upstream/src):
  pickup.c in_container:   "You put <doname(obj)> into <the container>."   doname adds " (unpaid, N zorkmids)"
                           for shop goods (objnam.c: unpaid_cost, total price for the stack)
  shk.c buy_container:     "You bought <the contents of your bag | a box and its contents> for N gold pieces."
  shk.c dopayobj:          "You bought <item> for N gold pieces."
"""
import glob, json, os, re, sys, collections

RAW = os.path.expanduser('~/nao/events/v2/rawNs')
GAMES = os.path.expanduser('~/nao/events/v2/gold/games')
OUT = os.path.expanduser('~/nao/events/v2/shopbag'); os.makedirs(OUT, exist_ok=True)

BOUGHT = re.compile(r'You bought (.+?) for (\d+) gold piece')
BAG_BUY = re.compile(r'the contents of |and its contents')
PUT = re.compile(r'You put (.+?) into (?:the |your |an? )?([^.]*?)\.(?=\s|$|-)')
PRICE = re.compile(r'\s*\((unpaid|contents), (\d+) zorkmids?\)?')
TAKEN = re.compile(r'^([a-zA-Z]) - (.+?)\.?$')
GREET = re.compile(r"[Ww]elcome(?: again)? to ([A-Z][^!]*?'s [^!]*?)!")
NOTSHOP = re.compile(r'treasure zoo|temple|vault|Delphi|Fort|graveyard|beehive|barracks|throne|court|swamp|morgue|zoo', re.I)
SOLD = re.compile(r'You sold (.+?) for (\d+) gold piece')
OFFER = re.compile(r'offers (\d+) gold pieces? for your (.+?)\.')
CREDIT = re.compile(r'(\d+) zorkmids added to your credit|Your credit is reduced by (\d+)')
THANKS = re.compile(r'(?:for shopping in|shopping in) ([^!]+?)!')
LISTPRICE = re.compile(r'(?:list price of the [^.]*? is|only) (\d+) zorkmid')
CONTAIN = re.compile(r'containing (\d+) items?')
ITEMS = [('scroll', r'\bscrolls?\b'), ('potion', r'\bpotions?\b'), ('spellbook', r'\bspellbooks?\b'), ('wand', r'\bwands?\b'),
         ('ring', r'\brings?\b'), ('amulet', r'\bamulets?\b'),
         ('armor', r'armor|\bmail\b|helm|helmet|boots|gloves|gauntlets|cloak|shield|shirt|robe|\bcap\b|\bhat\b|jacket|shoes|bracers|mithril|dragon scales'),
         ('weapon', r'sword|dagger|\baxe\b|mace|spear|\bbow\b|arrows?|crossbow|bolts?|pick-axe|whip|club|hammer|flail|knife|lance|dart|sling|scimitar|katana|saber|trident|halberd|pike|polearm|glaive|bardiche|voulge|\bboomerang'),
         ('tool', r'\bbag\b|sack|lamp|lantern|candle|horn|whistle|lock pick|\bkey\b|towel|blindfold|mirror|stethoscope|\bkit\b|marker|camera|drum|flute|harp|\bbell\b|tin opener|saddle|leash|crystal ball|figurine|beartrap|land mine|\bchest\b|\bbox\b|tinning|unicorn|pick-axe|grappling|tool|lens|candelabrum|can of|expensive camera'),
         ('food', r'food|ration|cram|lembas|\btins?\b|\beggs?\b|corpse|apple|orange|banana|melon|carrot|pancake|candy|cookie|\bpears?\b|fortune|slime mold|\bmeat|tripe|lump|\bpear\b|gunyoki|wafer|kelp|garlic|sprig|clove'),
         ('gem', r'\bgems?\b|ruby|diamond|emerald|sapphire|opal|garnet|amethyst|jade|topaz|agate|\bjet\b|turquoise|zircon|citrine|aquamarine|\bstones?\b|worthless|\brocks?\b|glass|bloodstone|chrysoberyl|fluorite|jasper|obsidian|moonstone|onyx|sardonyx|lapis')]
ITEMRX = [(c, re.compile(p, re.I)) for c, p in ITEMS]

def cls(t):
    for c, p in ITEMRX:
        if p.search(t): return c
    return 'other'

def load_game(name, start):
    pieces = []
    for f in glob.glob('%s/%s-%s*.jsonl' % (RAW, name, start)):
        hdr = None; M = []
        for l in open(f):
            try: r = json.loads(l)
            except Exception: continue
            if r.get('k') == 'H': hdr = r
            elif r.get('k') == 'm' and r.get('t') is not None: M.append(r)
        pieces.append(((hdr or {}).get('first_T') or 0, M))
    pieces.sort(key=lambda z: z[0])
    return [m for _, M in pieces for m in M]

def main():
    kinds = {}
    for f in glob.glob(GAMES + '/*.json'):
        d = json.load(open(f)); kinds[(d['name'], str(d['start']))] = d['kind']
    baskets = []; plain = []
    for (name, start), kind in sorted(kinds.items()):
        k = 'ascended' if kind in ('asc', 'ascended') else 'near'
        M = load_game(name, start)
        if not M: continue
        # dedupe screen-redraw duplicates: same turn and same first 60 chars
        seen = set(); D = []
        for m in M:
            key = (m['t'], m['x'][:60])
            if key in seen: continue
            seen.add(key); D.append(m)
        last_bag = -1
        shop = None; shopd = None; bag_hits = []
        for i, m in enumerate(D):
            x = m['x']
            g = GREET.search(x)
            if g and not NOTSHOP.search(g.group(1)): shop = g.group(1); shopd = m['d']
            for b in BOUGHT.finditer(x):
              item, amt = b.group(1), int(b.group(2))
              rec = dict(game=name, start=start, kind=k, t=m['t'], d=m['d'], xl=m['xl'], item=item, amount=amt, shop=shop if shopd == m['d'] else None)
              if not BAG_BUY.search(x[b.start():b.end() + 30]):
                  plain.append(rec); continue
              bag_hits.append((i, rec))
        dd = set(); hits2 = []
        for i, rec in bag_hits:
            kk = (rec['t'], rec['amount'])
            if kk in dd: continue
            dd.add(kk); hits2.append((i, rec))
        for i, rec in hits2:
            m = D[i]
            # look back for the put-in ledger since the previous bag purchase, within 600 turns and same level
            lo = max(last_bag, 0); j = i - 1
            win = []
            while j >= lo and i - j < 800 and m['t'] - D[j]['t'] <= 600 and D[j]['d'] == m['d']:
                win.append(D[j]); j -= 1
            win.reverse()
            puts = []; own = []; boxprice = None; contain = None; looked = []
            seenput = set()
            for w in win:
                wx = w['x']
                for p in PUT.finditer(wx):
                    txt = p.group(1); cont = p.group(2)
                    if (w['t'], txt) in seenput: continue
                    seenput.add((w['t'], txt))
                    pr = PRICE.search(txt)
                    entry = dict(t=w['t'], item=PRICE.sub('', txt).strip(), container=cont)
                    if pr: entry['price'] = int(pr.group(2)); puts.append(entry)
                    else: own.append(entry)
                lp = LISTPRICE.search(wx)
                if lp: boxprice = int(lp.group(1))
                ct = CONTAIN.search(wx)
                if ct: contain = int(ct.group(1))
            # items taken back out: inventory lines 'x - item (unpaid, N zorkmids)' right after 'Take out' menu
            outs = []
            for a, w in enumerate(win):
                if re.search(r'Take out|Do what with', w['x']):
                    for w2 in win[a + 1:a + 6]:
                        t2 = TAKEN.match(w2['x'])
                        if t2 and PRICE.search(t2.group(2)): outs.append(PRICE.sub('', t2.group(2)).strip())
            sold = []; credit = 0
            for w in win:
                if m['t'] - w['t'] > 40: continue
                for q in SOLD.finditer(w['x']):
                    if 'contents' in q.group(1) or 'bag' in q.group(1) or 'sack' in q.group(1) or 'box' in q.group(1):
                        sold.append((w['t'], q.group(1)[:60], int(q.group(2))))
                for q in CREDIT.finditer(w['x']): credit += 1
            s = sum(p['price'] for p in puts)
            rec['sold'] = sold; rec['credit_lines'] = credit
            rec.update(puts=puts, own=own, outs=outs, put_sum=s, boxprice=boxprice, contain=contain, shopname=shop)
            baskets.append(rec); last_bag = i
    pl = {}; 
    for r in plain: pl.setdefault((r['game'], r['start'], r['t'], r['amount']), r)
    plain = list(pl.values())
    json.dump(baskets, open(OUT + '/baskets.json', 'w')); json.dump(plain, open(OUT + '/plain.json', 'w'))
    print(len(baskets), 'bag purchases', len(plain), 'plain purchases')

if __name__ == '__main__':
    main()
