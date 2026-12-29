// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Nagato, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-nagato-hull.mjs
//
// Writes client/js/render/nagatoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Nagato', id: 'nagato', src: 'assets/models/IJN-Nagato-blender.glb',
  credit: 'IJN Nagato, made for Steel Currents', loa: 224.94, draught: 9.5, deckFallback: 6.4, deckFromAbove: true,
  // Her light and high-angle guns are the finer ones first drawn for the Shinano.
  budgets: { ha: { tris: 13000, barrelTris: 3600 } },
});
