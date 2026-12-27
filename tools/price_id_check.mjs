// Asserts the worked examples in the header of tools/price_id_core.js, and prints a few candidate lists.
import { createRequire } from 'module';
import fs from 'fs';
const require = createRequire(import.meta.url);
const P = require('./price_id_core.js');
const D = JSON.parse(fs.readFileSync('data/price-id-data.json'));
let bad = 0;
function eq(a, b, m) { if (a !== b) { bad++; console.log('FAIL', m, a, b); } else console.log('ok  ', m, a); }
const B = (b, o) => P.buyQuote(b, o);
eq(B(20, { sucker: false, extra: false, cha: 12 }), 20, '1 identify plain');
eq(B(20, { sucker: true, extra: false, cha: 12 }), 27, '1 identify surcharged');
eq(B(100, { sucker: false, extra: true, cha: 8 }), 178, '2 teleportation tourist cha8');
eq(B(100, { sucker: true, extra: true, cha: 8 }), 237, '2 teleportation tourist cha8 surcharged');
eq(B(300, { sucker: false, extra: false, cha: 18 }), 200, '3 gain ability cha18');
eq(B(300, { sucker: true, extra: false, cha: 18 }), 267, '3 gain ability cha18 surcharged');
eq(B(150, { sucker: false, extra: false, cha: 25 }), 75, '4 digging cha25');
eq(B(150, { sucker: true, extra: false, cha: 25 }), 100, '4 digging cha25 surcharged');
eq(P.sellOffer(80, 1, { extra: false, lowball: false }), 40, '5 sell enchant armor');
eq(P.sellOffer(80, 1, { extra: false, lowball: true }), 30, '5 sell lowball');
eq(P.sellOffer(80, 1, { extra: true, lowball: false }), 27, '5 sell tourist');
eq(P.sellOffer(80, 1, { extra: true, lowball: true }), 20, '5 sell tourist lowball');
const F = D.gems.firstReal;
eq(P.gemOffer(441, F, 0, 1) + '/' + P.gemOffer(441, F, 1, 1) + '/' + P.gemOffer(441, F, 2, 1), '5/5/5', '6 ruby');
eq(P.gemOffer(443, F, 0, 1) + '/' + P.gemOffer(443, F, 1, 1) + '/' + P.gemOffer(443, F, 2, 1), '7/7/3', '6 sapphire');
function show(q) { const r = P.candidates(D, q); console.log(JSON.stringify(q)); r.groups.forEach(g => console.log('  base', g.base, (100*g.p).toFixed(1)+'%', g.items.slice(0,6).map(i => i.name + ' ' + (100*i.p/g.p).toFixed(0)).join(', '))); }
show({ mode: 'buy', cls: 'scroll', price: 27, cha: 12, extra: false, spe: 0, qty: 1, lev: 5 });
show({ mode: 'buy', cls: 'scroll', price: 133, cha: 12, extra: false, spe: 0, qty: 1, lev: 5 });
show({ mode: 'sell', cls: 'scroll', price: 30, cha: 12, extra: false, spe: 0, qty: 1, lev: 5 });
show({ mode: 'buy', cls: 'gem', price: 4000, cha: 12, extra: false, spe: 0, qty: 1, lev: 20 });
console.log(bad ? bad + ' FAILED' : 'all worked examples hold');
