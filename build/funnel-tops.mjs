// How big the mouth of every funnel is, read off each ship's hit shape (which is
// her drawn model cut into columns), for the smoke that comes out of it
// (client/js/render/funnelsmoke.js). Writes client/js/render/funnelTops.js.
// Run it after prepare-hitboxes.mjs when a funnel has moved (hull.funnels):
//   node --max-old-space-size=4000 build/funnel-tops.mjs
import { writeFileSync } from 'node:fs';
import { SHIP_CLASSES } from '../shared/ships.js';
import { setHitboxes, shapeOf, topAt } from '../shared/hitbox.js';
import * as H from '../client/js/render/hitboxes.data.js';

setHitboxes(Object.values(H).find((v) => v && v.iowa) || H.default);
const out = {};
for (const [id, c] of Object.entries(SHIP_CLASSES)) {
  const S = shapeOf(c);
  if (!c.hull.funnels || !S?.hull) continue;
  const g = S.hull.cell, all = c.hull.funnels;
  out[id] = all.map(([x, z, y], me) => {
    // All that joins the middle of it and stands about as high, no nearer another funnel.
    const seen = new Set(), todo = [];
    const high = (i, k) => { const t = topAt(S, x + i * g, z + k * g); return t > y - 2.2 && t < y + 2.5; };
    const mine = (i, k) => all.every(([a, b], o) => o === me || Math.hypot(x + i * g - a, z + k * g - b) >= Math.hypot(i * g, k * g));
    const R = Math.ceil(1.6 / g);
    for (let i = -R; i <= R; i++) for (let k = -R; k <= R; k++) if (high(i, k)) todo.push([i, k]);
    let w = 0, l = 0;
    while (todo.length) {
      const [i, k] = todo.pop(), key = i * 1000 + k;
      if (seen.has(key) || Math.abs(i * g) > 4.5 || Math.abs(k * g) > 6.5 || !high(i, k) || !mine(i, k)) continue;
      seen.add(key);
      w += (i * g) ** 2; l += (k * g) ** 2;
      todo.push([i + 1, k], [i - 1, k], [i, k + 1], [i, k - 1]);
    }
    // Half its breadth and half its length, by how its area lies: a pipe up the side of it hardly tells.
    const n = Math.max(1, seen.size), r = (v, lo, hi) => +Math.min(hi, Math.max(lo, 2 * Math.sqrt(v / n) * 0.88)).toFixed(1);
    const B = c.hull.beam, L = c.hull.length;
    // (Never past what a ship her size has, nor a splinter of one where its rim is all bars.)
    return [r(w, Math.min(2, 0.055 * B), Math.min(4, 0.13 * B)), r(l, Math.min(2.4, 0.06 * B), Math.min(6, 0.026 * L))];
  });
}
writeFileSync(new URL('../client/js/render/funnelTops.js', import.meta.url),
  '// Written by build/funnel-tops.mjs: half the breadth and half the length of each funnel\'s\n// mouth, metres, in the order of hull.funnels.\nexport const FUNNEL_TOPS = {\n'
  + Object.entries(out).map(([k, v]) => `  ${k}: ${JSON.stringify(v)},`).join('\n') + '\n};\n');
console.log(Object.entries(out).map(([k, v]) => k + JSON.stringify(v)).join(' '));
