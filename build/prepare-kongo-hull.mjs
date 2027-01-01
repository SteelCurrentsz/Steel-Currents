// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Kongō, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-kongo-hull.mjs
//
// Writes client/js/render/kongoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Kongo', id: 'kongo', src: 'assets/models/IJN-Kongo-blender.glb',
  credit: 'IJN Kongō, made for Steel Currents', loa: 222.05, draught: 9.7, deckFallback: 6.4, deckFromAbove: true, mats: { lino: 'strip' },
  // Her high-angle guns are the finer ones first drawn for the Shinano, in their riveted shields.
  budgets: { ha: { tris: 13000, barrelTris: 3600 } },
});
