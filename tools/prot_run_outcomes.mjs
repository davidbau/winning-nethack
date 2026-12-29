// Lane runner (not in the repo): the outcomes library over the four RH control panels,
// and the near-miss heroes (funded, every sampled guard passes, no trip) with vault evidence.
import fs from 'node:fs';
import {protectionOutcomes, protectionOutcomeSummary} from '/scratch/cleaver/tactics/wtdoc/scripts/lib/ybc-protection-outcomes.mjs';
const roles = {val:'Valkyrie', arc:'Archeologist', mon:'Monk', wiz:'Wizard'};
const all = [], near = [];
for (const [k, role] of Object.entries(roles)) {
    const games = [];
    for (const line of fs.readFileSync(`cleaver-prot/${k}.jsonl`, 'utf8').split('\n').filter(Boolean)) {
        const g = JSON.parse(line);
        const trace = fs.readFileSync(`out2/${k}/${g.seed}.log`, 'utf8');
        const o = protectionOutcomes(trace, g);
        games.push(o); all.push(o);
        // near-miss: first sample with gold >= 400 x XL, XL >= 4, max HP >= 45, AC <= 5, range guards
        const f = g.heroTrajectory.fields, ix = n => f.indexOf(n);
        const townT = (g.analysis?.milestones ?? []).find(m => /minetown/i.test(JSON.stringify(m)));
        if (o.trips.length) continue;
        const pass = g.heroTrajectory.samples.filter(s => s[ix('gold')] >= 400 * Math.max(s[ix('xpLevel')], 1)
            && s[ix('xpLevel')] >= 4 && s[ix('hpMax')] >= 45 && s[ix('ac')] <= 5);
        if (!pass.length) continue;
        const ev = (re) => [...trace.matchAll(re)].map(m => Number(m[1]));
        const heard = ev(/^n (\d+) message .*(?:footsteps of a guard|counting money|Scrooge)/gm);
        const entered = ev(/^n (\d+) message .*(?:Hello stranger|Follow me)/gm).concat(ev(/^vault-(?:collect|pickup|walk-out|dig-down|teleport-out) (\d+)/gm));
        const guardGold = ev(/^guard-gold (\d+)/gm);
        const s0 = pass[0], t0 = s0[ix('turn')];
        const u = a => [...new Set(a)].sort((x, y) => x - y);
        near.push({seed:g.seed, role, samples:pass.length, turn:t0, last:pass.at(-1)[ix('turn')], gold:s0[ix('gold')], xl:s0[ix('xpLevel')], ac:s0[ix('ac')], hpMax:s0[ix('hpMax')],
            where:`d${s0[ix('dnum')]}:${s0[ix('dlevel')]}`, greeted:o.greetings.map(x => x.turn),
            heardBefore:u(heard).filter(t => t <= t0).length, heardFirst:u(heard)[0] ?? null,
            entered:u(entered).slice(0, 3), enteredN:u(entered).length, guardGold:u(guardGold), end:o.end});
    }
    console.log(role, JSON.stringify(protectionOutcomeSummary(games)));
}
console.log('all', JSON.stringify(protectionOutcomeSummary(all), null, 1));
for (const n of near) console.log(JSON.stringify(n));
