// Make every drill many times: node tools/al/stressdrills.js [n] [topic...]. Catches hangs, crashes, bad values and too little variety.
const { spawnSync } = require('child_process'), fs = require('fs'), path = require('path'); const dir = path.join(__dirname, '../../content/al/drills');
if (process.argv[2] === '--one') {
  const [, , , f, n] = process.argv, r = { int: (a, b) => a + Math.floor(Math.random() * (b - a + 1)), nz: (a, b) => { let v; do v = r.int(a, b); while (!v); return v; }, pick: a => a[r.int(0, a.length - 1)] };
  for (const d of require(f)) { const seen = new Set(); let bad = 0, err = '', slow = 0; fs.writeSync(1, `@${d.id}\n`);
    for (let i = 0; i < +n; i++) { const t = process.hrtime.bigint(); try { const o = d.make(r), s = JSON.stringify(o); seen.add(o.q); if (/NaN|undefined|Infinity|:null|\bnull[,}\]]/.test(s)) { bad++; err = s.slice(0, 160); } } catch (e) { bad++; err = e.message; } slow = Math.max(slow, Number(process.hrtime.bigint() - t) / 1e6); }
    if (bad || seen.size < 8 || slow > 200) fs.writeSync(1, `!${d.id}: ${bad} bad of ${n}, ${seen.size} different, slowest ${slow.toFixed(0)} ms ${err}\n`); }
} else { const n = process.argv[2] || 2000, T = process.argv.slice(3), F = T.length ? T : fs.readdirSync(dir).map(f => f.replace('.js', '')); let fail = 0;
  for (const t of F) { const o = spawnSync('node', [__filename, '--one', path.join(dir, t + '.js'), n], { timeout: 20000, encoding: 'utf8' }), L = o.stdout.split('\n'), B = L.filter(l => l[0] === '!'); if (o.error) B.push('HANGS in ' + L.filter(l => l[0] === '@').pop()); else if (o.status) B.push(o.stderr.slice(0, 200)); if (B.length) fail = 1; console.log(B.length ? 'FIX' : 'OK ', t, B.join('\n     ')); } process.exit(fail); }
