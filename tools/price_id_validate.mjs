// Replays shop quotes from the recordings (data/priceid-scan.json, from tools/price_id_scan.py) through the widget core
// and checks that the true base price (and type) is among the candidates.
import { createRequire } from 'module';
import fs from 'fs';
const require = createRequire(import.meta.url);
const P = require('./price_id_core.js');
const D = JSON.parse(fs.readFileSync('data/price-id-data.json'));
const S = JSON.parse(fs.readFileSync('data/priceid-scan.json'));
const REP = [5, 7, 10, 13, 17, 18, 22];  // one Charisma per factor class
function run(r, cha, extra) {
  let best = null;
  for (const spe of (r.cls === 'armor' ? [0, 1, 2, 3] : [0])) {
    const c = P.candidates(D, { mode: 'buy', cls: r.cls, price: r.price, cha, extra, spe, qty: 1, lev: 5 });
    for (const g of c.groups) for (const it of g.items) if (it.name === r.type || (r.type === 'water' && /water/.test(it.name))) { const x = { p: it.p, rank: c.groups.indexOf(g) + 1, n: c.groups.length }; if (!best || x.p > best.p) best = x; }
  }
  return best;
}
// Charisma and extra-third settings that explain the known-type quotes (no surcharge applies to identified types) near the quote
function calibrate(r, tour) {
  if (!r.calib.length) return null;
  const combos = [];
  for (const c of REP) for (const e of (tour ? [true] : [false, true])) {
    let n = 0;
    for (const k of r.calib) { const b = k[5]; if ([0, 10, 20].some(sp => P.buyQuote(b + sp, { sucker: false, extra: e, cha: c }) === k[4])) n++; }
    combos.push({ c, e, n });
  }
  const m = Math.max(...combos.map(x => x.n));
  return m ? combos.filter(x => x.n === m) : null;
}
const rows = [];
for (const r of S) {
  const tour = /^Tou/.test(r.role) && r.xl < 15;
  const strict = r.cha_final ? run(r, r.cha_final, tour) : undefined;
  const strictX = r.cha_final ? run(r, r.cha_final, true) : undefined;
  let anyCha = null;
  for (const c of REP) for (const e of [tour, !tour]) { const x = run(r, c, e); if (x && (!anyCha || x.p > anyCha.p)) anyCha = x; }
  const cal = calibrate(r, tour);
  let calOK;
  if (cal) { calOK = cal.some(x => run(r, x.c, x.e)); }
  let base = null;
  if (cal) {   // chance level: how often is some other (wrong) type of the same class among the candidates?
    const others = D.classes[r.cls].items.filter(it => it[0] !== r.type && it[2]);
    let hit = 0;
    for (const it of others) hit += cal.some(x => { const rr = { ...r, type: it[0] }; return run(rr, x.c, x.e); }) ? 1 : 0;
    base = hit / others.length;
  }
  rows.push({ base, r, strict, strictX, anyCha, tour, calOK, nCal: cal ? cal.length : 0 });
}
function rate(f, set) { const a = set.filter(x => f(x) !== undefined); return [a.filter(f).length, a.length]; }
function line(name, set) {
  const s = rate(x => !!x.strict, set), s2 = rate(x => !!(x.strict || x.strictX), set), a = rate(x => !!x.anyCha, set);
  console.log(name.padEnd(34), 'strict', s.join('/'), (100 * s[0] / (s[1] || 1)).toFixed(0) + '%', ' strict or extra third', s2.join('/'), (100 * s2[0] / (s2[1] || 1)).toFixed(0) + '%', ' any Charisma class', a.join('/'), (100 * a[0] / set.length).toFixed(0) + '%');
}
line('all linked quotes', rows);
{ const c = rows.filter(x => x.calOK !== undefined); console.log('Charisma inferred from known-type quotes within 2,000 turns:', c.filter(x => x.calOK).length + '/' + c.length, 'pass (mean ' + (c.reduce((a, x) => a + x.nCal, 0) / c.length).toFixed(1) + ' settings tie)'); const b = c.filter(x => x.r.bought); { const c = rows.filter(x => x.base !== null); console.log('   chance level (a different type of the same class is among the candidates):', (100 * c.reduce((a, x) => a + x.base, 0) / c.length).toFixed(0) + '%'); }
console.log('   confirmed purchases only:', b.filter(x => x.calOK).length + '/' + b.length); }
line('confirmed purchases', rows.filter(x => x.r.bought));
for (const ck of ['scroll', 'potion', 'wand', 'ring', 'amulet', 'spellbook', 'armor']) { const s = rows.filter(x => x.r.cls == ck); if (s.length) line(ck, s); }
const pr = rows.filter(x => x.strict || x.strictX);
const top = pr.filter(x => (x.strict || x.strictX).rank == 1).length;
console.log('true base is the most likely group in', top, 'of', pr.length, ';  mean probability given to the true type', (pr.reduce((a, x) => a + (x.strict || x.strictX).p, 0) / pr.length).toFixed(2));
console.log('\nstrict failures:');
rows.filter(x => x.strict === null && x.r.cha_final).forEach(x => console.log(JSON.stringify(x.r), x.strictX ? 'ok with extra third' : x.anyCha ? 'ok with other Charisma class' : 'no setting fits'));
if (process.argv[2] == '--csv') fs.writeFileSync('data/priceid-validation.json', JSON.stringify(rows.map(x => ({ ...x.r, strict: !!x.strict, strictX: !!x.strictX, anyCha: !!x.anyCha, calOK: x.calOK })), null, 0));

// Selling: offers for single objects of a type the player knows by name (data/priceid-sell.json)
if (fs.existsSync('data/priceid-sell.json')) {
  const O = JSON.parse(fs.readFileSync('data/priceid-sell.json'));
  let ok = 0, okLow = 0, n = 0, bad = [];
  for (const [role, xl, cls, name, offer, base] of O) {
    const tour = /^Tou/.test(role) && xl < 15;
    n++;
    // known type: no unidentified-goods cut; enchantment adds 10 per plus on armor and weapons
    const fits = (e) => [0, 1, 2, 3, 4, 5, 6, 7, 8].some(sp => P.sellOffer(base + ((cls == 'armor' || cls == 'weapon') ? 10 * sp : 0), 1, { extra: e, lowball: false }) === offer);
    if (fits(tour)) ok++; else if (fits(!tour)) okLow++; else bad.push([role, xl, name, offer, base]);
  }
  console.log('\nsell offers for known-type single objects:', ok + '/' + n, 'match (tool rule: half base, a third for Tourists below XL 15);', okLow, 'more match with the opposite extra-third setting;', bad.length, 'match neither');
  console.log(bad.slice(0, 12).map(b => JSON.stringify(b)).join('\n'));
}

// Selling unidentified types: is the offer one the tool lists for the class?  (data/priceid-sell-unid.json)
if (fs.existsSync('data/priceid-sell-unid.json')) {
  const U = JSON.parse(fs.readFileSync('data/priceid-sell-unid.json'));
  let ok = 0, n = 0, low = 0; const bad = [];
  const per = {};
  for (const [role, xl, cls, app, offer] of U) {
    const tour = /^Tou/.test(role) && xl < 15; n++;
    const c = P.candidates(D, { mode: 'sell', cls, price: offer, extra: tour, spe: 0, qty: 1, lev: 5, cha: 12 });
    const hit = c.groups.length > 0; per[cls] = per[cls] || [0, 0]; per[cls][1]++;
    if (hit) { ok++; per[cls][0]++; if (c.groups.every(g => g.items.every(i => !i.hows.plain))) low++; } else bad.push([role, xl, cls, app, offer]);
  }
  console.log('\nsell offers for unidentified types:', ok + '/' + n, 'are among the tool candidates;', low, 'of them only as the three-quarters offer;', JSON.stringify(per));
  console.log(bad.slice(0, 10).map(b => JSON.stringify(b)).join('\n'));
}
