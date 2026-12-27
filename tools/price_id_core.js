/* Price identification core: pure functions, no DOM.  D is the data object built by tools/price_id_build.py from
   NetHack 5.0 objects.h, mkobj.c, o_init.c and shk.c.  Used by the widget and by tools/price_id_validate.mjs.

   Worked examples checked by hand against shk.c get_cost() and set_cost() (tools/price_id_validate.mjs asserts them):
   1. Scroll of identify (base 20), Charisma 11 to 15, ordinary hero, object id not a multiple of 4:
      no multiplier, 20.  Object id a multiple of 4 (type unidentified): multiplier 4, divisor 3;
      20*4 = 80; 80*10/3 = 266; 266+5 = 271; 271/10 = 27.  Quote 27.
   2. Scroll of teleportation (100), Charisma 8, Tourist at XL 3, not a multiple of 4:
      tourist 4/3, Charisma 8 to 10 gives 4/3 again; multiplier 16, divisor 9; 100*16 = 1600; 16000/9 = 1777;
      1782/10 = 178.  Quote 178.  With a multiple-of-4 object id: multiplier 64, divisor 27; 6400*10/27 = 2370;
      2375/10 = 237.  Quote 237.
   3. Potion of gain ability (300), Charisma 18, ordinary hero, plain object id: multiplier 2, divisor 3;
      600*10/3 = 2000; 2005/10 = 200.  Quote 200.  Surcharged: multiplier 8, divisor 9; 2400*10/9 = 2666;
      2671/10 = 267.  Quote 267 (this is the "smoky potion (unpaid, 267 zorkmids)" in the recordings).
   4. Wand of digging (150), Charisma 25 (above 18: divisor 2), plain: 150*10/2 = 750; 755/10 = 75.
      Surcharged: multiplier 4, divisor 6; 600*10/6 = 1000; 1005/10 = 100.  Quotes 75 or 100.
   5. Selling a scroll of enchant armor (80), ordinary hero, shopkeeper whose monster id is not a multiple of 4:
      divisor 2; 80*10/2 = 400; 405/10 = 40.  Offer 40.  Shopkeeper with id a multiple of 4: multiplier 3,
      divisor 8; 240*10/8 = 300; 305/10 = 30.  Offer 30.  A Tourist at XL 3 gets divisor 3 (27) or 12 (20).
   6. Selling an unidentified ruby (otyp 441, first real gem 439): (441-439) % (6 - m_id%3) + 3 = 5, 5 or 5;
      for a diamond (440): 1 % 6 + 3 = 4, 1 % 5 + 3 = 4, 1 % 4 + 3 = 4;  for a sapphire (443): 4 % 6 + 3 = 7,
      4 % 5 + 3 = 7, 4 % 4 + 3 = 3.  Gems are offered 3 to 8 each whatever they are worth.
*/
var PriceId = (function () {
  'use strict';
  /* the shop.c arithmetic: tmp = tmp*mult/div with rounding, minimum 1 */
  function scale(tmp, mult, div) {
    tmp *= mult;
    if (div > 1) { tmp = Math.floor(tmp * 10 / div); tmp += 5; tmp = Math.floor(tmp / 10); }
    return tmp <= 0 ? 1 : tmp;
  }
  /* Charisma factor as [multiplier, divisor] */
  function chaFactor(cha) {
    if (cha > 18) return [1, 2];
    if (cha === 18) return [2, 3];
    if (cha >= 16) return [3, 4];
    if (cha <= 5) return [2, 1];
    if (cha <= 7) return [3, 2];
    if (cha <= 10) return [4, 3];
    return [1, 1];
  }
  /* get_cost(): what the shopkeeper asks for one object of base price `base` (already including enchantment) */
  function buyQuote(base, o) {
    var t = base || 5, m = 1, d = 1, f;
    if (o.sucker) { m *= 4; d *= 3; }
    if (o.extra) { m *= 4; d *= 3; }
    f = chaFactor(o.cha); m *= f[0]; d *= f[1];
    return scale(t, m, d);
  }
  /* get_cost() for worthless glass: the price of a real gem, no id surcharge */
  function glassQuote(realCost, o) { return buyQuote(realCost, { sucker: false, extra: o.extra, cha: o.cha }); }
  /* set_cost(): what the shopkeeper offers for qty objects of unit price `unit` (not a gem of value) */
  function sellOffer(unit, qty, o) {
    var tmp = unit * qty, m = 1, d = o.extra ? 3 : 2;
    if (tmp > 1 && o.lowball) { m *= 3; d *= 4; }
    return tmp >= 1 ? scale(tmp, m, d) : tmp;
  }
  /* set_cost() for an unidentified gem or glass: 3 to 8 per stone, from the stone's type and the shopkeeper */
  function gemOffer(otyp, firstRealGem, mid3, qty) { return ((otyp - firstRealGem) % (6 - mid3) + 3) * qty; }

  /* probabilities of gem types at shop depth lev (o_init.c setgemprobs) */
  function gemProbs(D, lev) {
    var g = D.gems, p = {}, i, zero = 9 - Math.floor(lev / 3), first = g.firstReal + zero, n = g.lastReal + 1 - first;
    g.items.forEach(function (it) { p[it[4]] = it[2]; });
    for (i = g.firstReal; i < first; i++) p[i] = 0;
    for (i = first; i <= g.lastReal; i++) p[i] = Math.floor((171 + i - first) / n);
    return p;
  }

  /* candidate list.  q: {mode:'buy'|'sell', cls:class key or 'any', price, cha, extra, spe, qty, lev, color}
     returns {groups:[{base, p, label, items:[{name, p, how}]}], total}.
     Each item carries p (weight, normalised so that groups sum to 1) and how (a short derivation). */
  function candidates(D, q) {
    var rows = [], classes = q.cls === 'any' ? Object.keys(D.classes) : [q.cls];
    classes.forEach(function (ck) {
      var C = D.classes[ck], cw = q.cls === 'any' ? D.classProb[ck] / 100 : 1, gp = ck === 'gem' ? gemProbs(D, q.lev) : null, tot = C.total;
      if (gp) { tot = 0; D.gems.items.forEach(function (it) { tot += gp[it[4]]; }); }
      C.items.forEach(function (it) {
        var name = it[0], desc = it[1], prob = it[2], cost = it[3], otyp = it[4], mat = it[5], w, quotes = [];
        if (gp) prob = gp[otyp];
        if (!prob) return;
        if (q.color && ck === 'gem' && desc !== q.color) return;
        w = cw * prob / tot;
        var base = cost + ((ck === 'armor') ? 10 * q.spe : 0);
        if (q.mode === 'buy') {
          if (ck === 'gem' && mat === 'glass') {
            D.glass[otyp].forEach(function (g) {
              var gc = D.byName[g].cost;
              quotes.push({ price: glassQuote(gc, q), w: w / 2, base: gc, name: 'glass, priced as ' + g, how: 'glass is quoted as ' + g + ' (' + gc + ')' });
            });
          } else {
            /* getprice(): uncursed water is priced 0 and so quoted as 5; blessed or cursed water costs 100 (mkobj: one potion in four is not uncursed) */
            (ck === 'potion' && name === 'water' ? [['uncursed water', 0, 3 / 4], ['holy or unholy water', base, 1 / 4]] : [[name, base, 1]]).forEach(function (v) {
              quotes.push({ price: buyQuote(v[1], { sucker: false, extra: q.extra, cha: q.cha }), w: w * v[2] * 3 / 4, base: v[1] || 5, name: v[0], how: 'plain' });
              quotes.push({ price: buyQuote(v[1], { sucker: true, extra: q.extra, cha: q.cha }), w: w * v[2] / 4, base: v[1] || 5, name: v[0], how: 'a third more' });
            });
          }
        } else if (ck === 'gem' && (mat === 'glass' || mat === 'gem')) {
          [0, 1, 2].forEach(function (k) {
            quotes.push({ price: gemOffer(otyp, D.gems.firstReal, k, q.qty), w: w / 3, base: cost, name: name, how: 'unidentified gem' });
          });
        } else {
          quotes.push({ price: sellOffer(base, q.qty, { extra: q.extra, lowball: false }), w: w * 3 / 4, base: base, name: name, how: 'plain' });
          if (ck !== 'gem') quotes.push({ price: sellOffer(base, q.qty, { extra: q.extra, lowball: true }), w: w / 4, base: base, name: name, how: 'three quarters' });
          else quotes[0].w = w;
        }
        quotes.forEach(function (x) { if (x.price === q.price) rows.push({ cls: ck, name: x.name, base: x.base, how: x.how, w: x.w, desc: desc }); });
      });
    });
    var sum = 0, byKey = {}, groups = [];
    rows.forEach(function (r) { sum += r.w; });
    rows.forEach(function (r) {
      var key = r.how === 'unidentified gem' ? 'gem' : r.base, G = byKey[key];
      if (!G) { G = byKey[key] = { base: r.base, label: r.how === 'unidentified gem' ? 'unidentified gem or glass' : null, p: 0, items: [] }; groups.push(G); }
      var it = G.items.filter(function (x) { return x.name === r.name && x.cls === r.cls; })[0];
      if (!it) { it = { name: r.name, cls: r.cls, p: 0, hows: {} }; G.items.push(it); }
      it.p += r.w / sum; G.p += r.w / sum; it.hows[r.how] = (it.hows[r.how] || 0) + r.w / sum;
    });
    groups.forEach(function (G) { G.items.sort(function (a, b) { return b.p - a.p; }); });
    groups.sort(function (a, b) { return b.p - a.p; });
    return { groups: groups, total: sum };
  }
  return { scale: scale, chaFactor: chaFactor, buyQuote: buyQuote, sellOffer: sellOffer, gemOffer: gemOffer, glassQuote: glassQuote, candidates: candidates, gemProbs: gemProbs };
})();
if (typeof module !== 'undefined') module.exports = PriceId;
