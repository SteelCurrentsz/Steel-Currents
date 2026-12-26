// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Mutsu, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-mutsu-hull.mjs
//
// Writes client/js/render/mutsuHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Mutsu', id: 'mutsu', src: 'assets/models/IJN-Mutsu-blender.glb',
  credit: 'IJN Mutsu, made for Steel Currents', loa: 215.8, draught: 9.1, deckFallback: 6.4, deckFromAbove: true,
  // Her high-angle guns are the finer ones first drawn for the Shinano, in their riveted shields.
  budgets: { ha: { tris: 13000, barrelTris: 3600 } },
});
