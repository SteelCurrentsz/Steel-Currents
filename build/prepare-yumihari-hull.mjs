// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Yumihari, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-yumihari-hull.mjs
//
// Writes client/js/render/yumihariHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Yumihari', id: 'yumihari', src: 'assets/models/IJN-Yumihari-blender.glb',
  credit: 'IJN Yumihari, made for Steel Currents', loa: 250.05, draught: 9.7, deckFallback: 6.4, deckFromAbove: true,
  // Her high-angle guns are the finer ones first drawn for the Shinano, in their riveted shields.
  budgets: { ha: { tris: 13000, barrelTris: 3600 } },
});
