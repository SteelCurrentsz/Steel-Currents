// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Graf Zeppelin, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-grafzeppelin-hull.mjs
//
// Writes client/js/render/grafzeppelinHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Graf Zeppelin', id: 'grafzeppelin', src: 'assets/models/KMS-Graf-Zeppelin-blender.glb',
  credit: 'KMS Graf Zeppelin, made for Steel Currents', loa: 262.5, draught: 8.57, asMade: true, deckFallback: 8.0,
  // Level, and rounded down over her last eighteen metres.
  carrier: { deck: 'Flight_Deck', minY: 13.6, profile: [[-126.5, 14.2], [-123, 14.65], [-120, 14.981], [-117, 15.259], [-114, 15.479], [-111, 15.632], [-108, 15.7], [113.5, 15.7]], tol: 0.02, island: { x0: -20, x1: -8.2, z0: -4.8, z1: 61.2, face: -8.9, snug: true } },
});
