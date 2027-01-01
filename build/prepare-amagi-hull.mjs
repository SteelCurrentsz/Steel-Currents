// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Amagi, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-amagi-hull.mjs
//
// Writes client/js/render/amagiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Amagi', id: 'amagi', src: 'assets/models/IJN-Amagi-blender.glb',
  credit: 'IJN Amagi, made for Steel Currents', loa: 252, draught: 9.5, deckFallback: 6.4, deckFromAbove: true,
  // Eight pairs of 10 cm in riveted gunhouses.
  budgets: { ha: { tris: 8000, barrelTris: 1600 } },
});
