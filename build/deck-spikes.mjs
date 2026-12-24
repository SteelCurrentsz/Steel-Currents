// A carrier's runway is laid over the outline of her model's flight deck, read
// every half metre (`DECK.port`, `DECK.stbd`). Where a gun's barrel or a post
// stood level with the deck one reading took it for deck, and the runway was
// drawn with a dark triangle sticking out over the gun. This puts such
// readings back in line with their neighbours, in her hull data.
//   DRY=1 node build/deck-spikes.mjs [ship hull names...]   (all, with none)
// One reading can't be a platform; two are, unless they stand out over 1.2 m.
import fs from 'node:fs';
const DIR = new URL('../client/js/render/', import.meta.url).pathname, only = process.argv.slice(2);
for (const f of fs.readdirSync(DIR).filter((q) => /Hull\.data\.js$/.test(q))) {
  if (only.length && !only.includes(f.slice(0, -12))) continue;
  const src = fs.readFileSync(DIR + f, 'utf8'), m = /export const DECK = (\{.*?\});\n/.exec(src);
  if (!m) continue;
  const D = JSON.parse(m[1]), said = [];
  if (!Array.isArray(D.port)) continue;
  for (const side of ['port', 'stbd']) {
    const a = D[side];
    for (let pass = 0; pass < 4; pass++) for (const w of [1, 2]) for (let i = 1; i + w < a.length; i++) {
      const l = a[i - 1], r = a[i + w], run = a.slice(i, i + w);
      if (!(l > 1 && r > 1)) continue;
      const out = Math.min(...run) - Math.max(l, r), into = Math.min(l, r) - Math.max(...run);
      if (!(out > (w === 1 ? 0.35 : 1.2) || (w === 1 && into > 0.35))) continue;
      for (let k = 0; k < w; k++) a[i + k] = +(l + (r - l) * (k + 1) / (w + 1)).toFixed(2);
      said.push(`${side} ${(D.z0 + i * D.dz).toFixed(1)} ${(out > 0 ? out : -into).toFixed(1)}`);
    }
  }
  if (!said.length) continue;
  console.log(f.slice(0, -12), said.length, said.join(', ').slice(0, 300));
  if (!process.env.DRY) fs.writeFileSync(DIR + f, src.replace(m[1], () => JSON.stringify(D)));
}
