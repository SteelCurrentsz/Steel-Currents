// What the measuring wants to know of every ship, off her class and her bridge as built:
//   node build/bridges/facts.mjs <work folder>
// writes cls.json, rooms.json (for seats.py) and planes.json (for view.py).
import { writeFileSync } from 'node:fs';
import { SHIP_CLASSES } from '../../shared/ships.js';
import { BRIDGES } from '../../client/js/render/bridgeSpots.js';
import { buildBridge, MODERN_FIT } from '../../client/js/render/bridgeroom.js';
import { loadBridgeKit } from '../../client/js/render/bridgeKit.js';

const dir = process.argv[2];
await loadBridgeKit();
// Wartime wheelhouses, but post-war lights.
const LATE = new Set(['desmoines', 'leviathan', 'chapayev', 'vanguard']);
const cls = {}, planes = {};
for (const [id, c] of Object.entries(SHIP_CLASSES)) {
  if (id === 'monsterone') continue;
  cls[id] = {
    // fb: about her weather deck.
    type: c.type, nation: c.nation, L: c.hull.length, B: c.hull.beam, fb: c.hull.draft * (c.hull.draft > 9 ? 0.95 : 1.15),   // about her weather deck
    modern: MODERN_FIT.has(id) || LATE.has(id),
    ...(c.lampSpots ? { spots: c.lampSpots } : {}),   // she carries none
    fun: (c.hull.funnels || []).map((f) => [...f]),
  };
  const b = buildBridge(c);
  planes[id] = { p: b.planes, s: b.stand, f: b.spot.floor, k: b.kind, fr: b.spot.front, x0: b.spot.x0 || 0 };
  b.dispose();
}
for (const [n, o] of Object.entries({ cls, rooms: BRIDGES, planes })) writeFileSync(`${dir}/${n}.json`, JSON.stringify(o));
