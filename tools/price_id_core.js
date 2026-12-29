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
    t = scale(t, m, d);
    /* an angry shopkeeper's surcharge is added after the rest (shk.c get_cost) */
    return o.angry ? t + Math.floor((t + 2) / 3) : t;
  }
  /* get_cost() for worthless glass: the price of a real gem, no id surcharge */
  function glassQuote(realCost, o) { return buyQuote(realCost, { sucker: false, extra: o.extra, cha: o.cha, angry: o.angry }); }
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
        if (!desc) return;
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

  /* ---- one row per item type and enchantment: what it would cost, what it would fetch, how likely it fits ---- */
  /* chance that a generated armor or weapon has a positive enchantment, then rne(3) (ulevel < 15: 1 to 5, 2/3 per step) */
  var RNE = [54 / 81, 18 / 81, 6 / 81, 2 / 81, 1 / 81];
  var CURSED_ARMOR = { 'fumble boots': 1, 'levitation boots': 1, 'helm of opposite alignment': 1, 'gauntlets of fumbling': 1 };
  function spePmf(ck, name) {
    var pos = ck === 'weapon' ? 1 / 11 : ck === 'armor' ? (CURSED_ARMOR[name] ? 1 / 100 : 101 / 1100) : 0, out = [[0, 1 - pos]];
    if (pos) RNE.forEach(function (r, i) { out.push([i + 1, pos * r]); });
    return out;
  }
  var NOUN = { potion: ' potion', wand: ' wand', ring: ' ring', amulet: ' amulet', spellbook: ' spellbook' };
  function lookStr(ck, d, mat) {
    if (!d) return '';
    if (ck === 'scroll') return 'scroll labeled ' + d;
    if (ck === 'gem') return d + (mat === 'mineral' ? ' stone' : ' gem');
    return d + (NOUN[ck] || '');
  }
  var QUAL = { scroll: 1, potion: 1, wand: 1, ring: 1, spellbook: 1 };
  function fullName(ck, name) { return QUAL[ck] ? ck + ' of ' + name : name; }
  /* every item type that could be on sale, with its price and offer distributions at these settings.
     q: {mode, cls, cha, extra, qty, lev}.  Each entry: {cls, name, look, looks, spe, w, ask:[{price,prob}], offer:[{price,prob,text}], hint} */
  function entries(D, q) {
    var out = [], classes = q.cls === 'any' ? Object.keys(D.classes) : [q.cls], qty = q.qty || 1;
    classes.forEach(function (ck) {
      var C = D.classes[ck], cw = q.cls === 'any' ? D.classProb[ck] / 100 : 1, gp = ck === 'gem' ? gemProbs(D, q.lev) : null, tot = C.total;
      if (gp) { tot = 0; D.gems.items.forEach(function (it) { tot += gp[it[4]]; }); }
      C.items.forEach(function (it) {
        var name = it[0], desc = it[1], prob = it[2], cost = it[3], otyp = it[4], mat = it[5], pool = it[7], hint = it[8], hid = it[9] || [], w, own = lookStr(ck, desc, mat);
        if (gp) prob = gp[otyp];
        var never = !prob;   /* never stocked by a shop, but you can still sell or hold one */
        w = never ? 0 : cw * prob / tot;
        var looks = pool ? D.pools[pool].map(function (d) { return lookStr(ck, d, mat); }) : [own];
        function ask(base, sucker) { return buyQuote(base, { sucker: sucker, extra: q.extra, cha: q.cha, angry: q.angry }); }
        function plainAsk(base) { return [{ price: ask(base, false), prob: 3 / 4 }, { price: ask(base, true), prob: 1 / 4 }]; }
        function push(nm, wt, spe, askv, offerv, look) {
          /* a shopkeeper with no cash offers credit instead: nine tenths, at least 1 (shk.c sellobj) */
          if (q.credit) offerv = offerv.map(function (v) { return { price: v.price > 0 ? Math.floor(v.price * 9 / 10) + (v.price <= 1 ? 1 : 0) : 0, prob: v.prob, text: v.text }; });
          out.push({ never: never, cls: ck, name: nm, look: look === undefined ? (pool || own === nm ? '' : own) : look, looks: looks, spe: spe, w: wt, minLev: (ck === 'gem' && mat === 'gem' && otyp - D.gems.firstReal < 9) ? 3 * (9 - (otyp - D.gems.firstReal)) : 1, ask: askv, offer: offerv, hint: hint, hid: hid, otyp: otyp });
        }
        if (ck === 'gem' && (mat === 'glass' || mat === 'gem')) {
          var offers = [0, 1, 2].map(function (k) { return { price: gemOffer(otyp, D.gems.firstReal, k, qty), prob: 1 / 3, text: '3 to 8 each' }; });
          if (mat === 'glass') D.glass[otyp].forEach(function (g) {
            push('glass priced as ' + g, w / 2, 0, [{ price: glassQuote(D.byName[g].cost, q), prob: 1 }], offers);
          });
          else push(name, w, 0, plainAsk(cost), offers);
        } else if (ck === 'potion' && name === 'water') {
          push('uncursed water', w * 3 / 4, 0, plainAsk(0), []);
          push('holy or unholy water', w / 4, 0, plainAsk(cost), [{ price: sellOffer(cost, qty, { extra: q.extra, lowball: false }), prob: 3 / 4 }, { price: sellOffer(cost, qty, { extra: q.extra, lowball: true }), prob: 1 / 4 }]);
        } else {
          spePmf(ck, name).forEach(function (sp) {
            var base = cost + 10 * sp[0], known = !desc, plain = sellOffer(base, qty, { extra: q.extra, lowball: false }),
                offerv = [{ price: plain, prob: (ck === 'gem' || known) ? 1 : 3 / 4 }];
            if (ck !== 'gem' && !known) offerv.push({ price: sellOffer(base, qty, { extra: q.extra, lowball: true }), prob: 1 / 4 });
            if (!base) offerv = [];
            /* a type with no unidentified appearance is always known by name: no id surcharge, no three-quarters offer */
            if (sp[1] > 0 && (!never || !sp[0])) push(name, w * sp[1], sp[0], known ? [{ price: ask(base, false), prob: 1 }] : plainAsk(base), offerv);
          });
        }
      });
    });
    return out;
  }
  /* the name or an appearance contains the text */
  function identity(e, sub) {
    var s = sub.toLowerCase();
    return fullName(e.cls, e.name).toLowerCase().indexOf(s) >= 0 || e.looks.some(function (l) { return l.toLowerCase().indexOf(s) >= 0; });
  }
  /* hidden effects (a scroll's Read and Confused lines) are always searched; the clue text only when byHint */
  function matches(e, sub, byHint) {
    if (!sub) return true;
    var s = sub.toLowerCase();
    if (identity(e, s)) return true;
    if ((e.hid || []).join(' ').toLowerCase().indexOf(s) >= 0) return true;
    return !!byHint && (e.hint || '').toLowerCase().indexOf(s) >= 0;
  }
  /* q adds: price (0 or NaN for none), sub (appearance or name fragment).
     returns {rows (fit the price, chance p each), near (closest items when nothing fits), list (price empty: everything matching)} */
  function lookup(D, q) {
    var all = entries(D, q), sub = (q.sub || '').trim(), keys = q.mode === 'buy' ? ['ask'] : q.mode === 'sell' ? ['offer'] : ['ask', 'offer'], price = Math.round(+q.price) || 0, rows = [], sum = 0, res = {};
    function repOf(e) { var k = keys.filter(function (x) { return e[x].length; })[0]; return k ? e[k][0].price : null; }
    /* names and appearances first; the clue text only when they match nothing at all */
    var byHint = !!sub && !all.some(function (e) { return matches(e, sub); }) ;
    var pool = all.filter(function (e) { return matches(e, sub, byHint); });
    if (price > 0) {
      pool.forEach(function (e) {
        var hit = 0;
        keys.forEach(function (key) { var h = 0; e[key].forEach(function (v) { if (v.price === price) h += v.prob; }); hit = Math.max(hit, h); });
        if (hit > 0) { rows.push(e); e.p = e.w * hit; sum += e.p; }
      });
      rows.forEach(function (e) { e.p = sum ? e.p / sum : 0; });
      rows.sort(function (a, b) { return b.p - a.p; });
      res.rows = rows;
      if (!rows.length && sub) {
        var seen = {}, near = [], every = entries(D, { mode: q.mode, cls: 'any', cha: q.cha, extra: q.extra, qty: q.qty, lev: 30 });
        every.filter(function (e) { return matches(e, sub, byHint) && repOf(e) !== null; }).forEach(function (e) {
          var k = e.cls + '|' + e.name + '|' + e.spe; if (seen[k] || e.spe) return; seen[k] = 1; e.rep = repOf(e); near.push(e);
        });
        near.sort(function (a, b) { return Math.abs(a.rep - price) - Math.abs(b.rep - price) || b.rep - a.rep; });
        res.near = near.slice(0, 3); res.nearTotal = near.length;
      }
    } else if (sub) {
      var seen2 = {}, list = [];
      pool.forEach(function (e) {
        var k = e.cls + '|' + e.name + '|' + e.spe; if (seen2[k] || e.spe || repOf(e) === null) return; seen2[k] = 1; e.rep = repOf(e); list.push(e);
      });
      var ls = 0; list.forEach(function (e) { ls += e.w; }); list.forEach(function (e) { e.p = ls ? e.w / ls : 0; });
      list.sort(function (a, b) { return b.p - a.p; });
      res.list = list;
    }
    return res;
  }
  /* real gems that would fit but are not on sale at this shop level, with the shallowest level that stocks them */
  function gemLevels(D, q, sub, price, rows) {
    var have = {}, need = {}, key = q.mode === 'buy' ? 'ask' : 'offer';
    rows.forEach(function (r) { if (r.cls === 'gem') have[r.name] = 1; });
    for (var lev = 1; lev <= 30; lev++) {
      entries(D, { mode: q.mode, cls: 'gem', cha: q.cha, extra: q.extra, qty: q.qty, lev: lev }).forEach(function (e) {
        if (have[e.name] || need[e.name] || e.name.indexOf('glass') >= 0 || !matches(e, sub)) return;
        if (e[key].some(function (v) { return v.price === price; })) need[e.name] = lev;
      });
    }
    return Object.keys(need).map(function (n) { return { name: n, lev: need[n] }; });
  }
  return { identity: identity, entries: entries, lookup: lookup, fullName: fullName, spePmf: spePmf, scale: scale, chaFactor: chaFactor, buyQuote: buyQuote, sellOffer: sellOffer, gemOffer: gemOffer, glassQuote: glassQuote, candidates: candidates, gemProbs: gemProbs };
})();
if (typeof module !== 'undefined') module.exports = PriceId;
