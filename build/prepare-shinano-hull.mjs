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
  credit: 'IJN Shinano, made for Steel Currents', loa: 266, draught: 10.31, asMade: true, deckFallback: 7.5,
  // Her mounts are the finer ones (build/ships/ijn_fine.py).
  budgets: { main: { tris: 21000, barrelTris: 6200 }, aa: { tris: 11000, barrelTris: 4400 }, aa25s: { tris: 1600, barrelTris: 2300 }, rk: { tris: 5200, barrelTris: 4000 } },
  // Level for nearly all of her, eased down at both ends.
  carrier: { deck: 'Flight_Deck', minY: 12.9, profile: [[-125.75, 13.3], [-125.5, 13.32], [-123.5, 13.5], [-120, 13.72], [-116, 13.95], [-112, 14.08], [-107, 14.14], [116, 14.14], [120.5, 14.02], [123, 13.85], [124.5, 13.6], [125.2, 13.42], [125.8, 13.2], [126.05, 13.15]], tol: 0.02, island: { x0: -32, x1: -17.9, z0: -31, z1: 33, face: -18.95, snug: true } },
});
