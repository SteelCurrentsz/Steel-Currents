// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Owari, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-owari-hull.mjs
//
// Writes client/js/render/owariHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Owari', id: 'owari', src: 'assets/models/IJN-Owari-blender.glb',
  credit: 'IJN Owari, made for Steel Currents', loa: 215.8, draught: 9.2, deckFallback: 6.4, deckFromAbove: true,
  // Her high-angle guns are the finer ones first drawn for the Shinano, in their riveted shields.
  budgets: { ha: { tris: 13000, barrelTris: 3600 } },
});
