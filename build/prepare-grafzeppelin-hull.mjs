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
  credit: 'KMS Graf Zeppelin, made for Steel Currents', loa: 262.5, draught: 10.15, asMade: true, deckFallback: 6.0,
  // Level, and rounded down over her last twenty metres. She floats by the blades of her Voith-Schneider units, her lowest point.
  carrier: { deck: 'Flight_Deck', minY: 11.5, profile: [[-127.6, 11.8], [-125, 12.144], [-122, 12.497], [-119, 12.801], [-116, 13.051], [-113, 13.243], [-110, 13.367], [-108, 13.4], [114.2, 13.4]], tol: 0.02, island: { x0: -20, x1: -8.2, z0: -14.6, z1: 67.6, face: -9.7, snug: true } },
});
