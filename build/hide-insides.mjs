// node build/hide-insides.mjs <scan dir> <ship>... : leaves off the insides a scan still saw from outside.
// Run it last, when the gaps that ought to be plated have been (heal-hull,
// patch-hull): what build/deepscan.mjs then still sees of her insides is seen
// through something open by design, and those pieces are not drawn at all.
// VIEW=25 pixels of it in some one view: a glimpse through a slot is only what a ship has inside her, and stays
// Then prune-gaps.mjs, which gives back what no eye could reach.
// Adds to client/js/render/insideGaps.js.   MIN=12 pixels a cluster  RESET=1 forgets a ship's old cells
// MAX=20000 a cluster bigger than this is left: a hangar seen down an open lift well is meant to be
import fs from 'node:fs';
const [, , dir, ...ships] = process.argv, file = new URL('../client/js/render/insideGaps.js', import.meta.url), { INSIDE_GAPS: G } = await import(file), MIN = Number(process.env.MIN || 12), VIEW = Number(process.env.VIEW || 25), MAX = Number(process.env.MAX || 20000);
for (const id of ships) {
  const s = JSON.parse(fs.readFileSync(`${dir}/${id}.json`)), had = new Set(!process.env.RESET && G[id] ? G[id].split(' ') : []), n0 = had.size; let hits = 0;
  for (const c of s.in.list) if (c.n >= MIN && c.n <= MAX && c.best[0][1] >= VIEW) for (const r of c.rays) { hits++; const q = r.slice(3, 6).map((v) => v * 2); for (let x = -1; x <= 1; x++) for (let y = -1; y <= 1; y++) for (let z = -1; z <= 1; z++) had.add([q[0] + x * 0.7, q[1] + y * 0.7, q[2] + z * 0.7].map(Math.floor).join()); }
  if (had.size) G[id] = [...had].sort().join(' '); console.log(`${id}: ${hits} sights of her insides, ${n0} -> ${had.size} cells`);
}
const src = fs.readFileSync(file, 'utf8'), at = src.indexOf('export const');
fs.writeFileSync(file, `${src.slice(0, at)}export const INSIDE_GAPS = {\n${Object.keys(G).sort().map((k) => `  ${k}: '${G[k]}',\n`).join('')}};\n`);
