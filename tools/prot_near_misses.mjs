import fs from 'node:fs';
const rows = fs.readFileSync('outcomes-rh.out','utf8').split('\n').filter(l => l.startsWith('{"seed"')).map(JSON.parse);
const key = {Valkyrie:'val', Monk:'mon'};
for (const n of rows) {
    const k = key[n.role];
    const trace = fs.readFileSync(`out2/${k}/${n.seed}.log`,'utf8');
    const g = fs.readFileSync(`cleaver-prot/${k}.jsonl`,'utf8').split('\n').filter(Boolean).map(JSON.parse).find(g => g.seed === n.seed);
    const f = g.heroTrajectory.fields, ix = x => f.indexOf(x);
    const ev = re => [...new Set([...trace.matchAll(re)].map(m => Number(m[1])))].sort((a,b)=>a-b);
    const heard = ev(/^n (\d+) message .*(?:footsteps of a guard|counting money|Scrooge)/gm);
    const inside = ev(/^vault-(?:collect|pickup|walk-out|dig-down|teleport-out) (\d+)/gm);
    const guard = ev(/^n (\d+) message .*(?:Hello stranger|Follow me)/gm);
    const gg = ev(/^guard-gold (\d+)/gm);
    const before = a => a.filter(t => t <= n.turn + 25);
    const S = g.heroTrajectory.samples;
    const funded = S.filter(s => s[ix('gold')] >= 400*Math.max(s[ix('xpLevel')],1) && s[ix('xpLevel')]>=4 && s[ix('hpMax')]>=45 && s[ix('ac')]<=5);
    const inMines = funded.filter(s => s[ix('dnum')] === 2).length;
    const greetedFunded = n.greeted.filter(t => t >= n.turn && t <= n.last + 25);
    console.log(`| ${n.seed} | ${n.role} | ${n.turn} | ${n.gold} | ${n.xl} | ${Math.floor(n.gold/n.xl)} | ${n.where.replace('d0:','Dlvl ')} | ${n.samples} (to T${n.last}) | ${before(heard).length} (first T${heard[0] ?? '-'}) | ${before(inside).at(-1) ?? '-'} | ${before(guard).at(-1) ?? '-'} | ${gg.filter(t => t >= n.turn && t <= n.last + 50).join(', ') || '-'} | ${n.greeted.length}${greetedFunded.length ? ' (' + greetedFunded.length + ' while funded)' : ''} | ${n.end.how} T${n.end.turn} |`);
}
