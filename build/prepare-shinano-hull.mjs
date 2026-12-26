// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Shinano, made for the game in Blender (build/ships/), cut for it: her flight deck's
// plates taken up and their outline kept, for carrier.js to lay her planking over up to the
// foot of her island, with her two lifts cut through.
//
//   node build/prepare-shinano-hull.mjs
//
// Writes client/js/render/shinanoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Shinano', id: 'shinano', src: 'assets/models/IJN-Shinano-blender.glb',
  credit: 'IJN Shinano, made for Steel Currents', loa: 266, draught: 10.31, asMade: true, deckFallback: 7.8,
  // Her mounts are the finer ones (build/ships/ijn_fine.py).
  budgets: { main: { tris: 21000, barrelTris: 6200 }, aa: { tris: 11000, barrelTris: 4400 }, aa25s: { tris: 1600, barrelTris: 2300 }, rk: { tris: 5200, barrelTris: 4000 } },
  // Level for nearly all of her, eased down over her stern.
  carrier: { deck: 'Flight_Deck', minY: 13.5, profile: [[-130.70, 14.300], [-129.70, 14.343], [-129.19, 14.421], [-128.67, 14.497], [-128.16, 14.563], [-127.65, 14.615], [-127.13, 14.663], [-126.62, 14.704], [-126.11, 14.735], [-125.59, 14.758], [-125.08, 14.778], [-124.57, 14.793], [-124.05, 14.800], [-123.54, 14.800], [-123.03, 14.800], [-122.51, 14.800], [-122.00, 14.800], [-60.00, 14.800], [128.00, 14.800]], tol: 0.02, island: { x0: -32, x1: -17.6, z0: -24, z1: 26, face: -18, snug: true } },
});
