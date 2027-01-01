// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Takao, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-takao-hull.mjs
//
// Writes client/js/render/takaoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Takao', id: 'takao', src: 'assets/models/IJN-Takao-blender.glb',
  credit: 'IJN Takao, made for Steel Currents', loa: 203.76, draught: 6.32, deckFallback: 5, deckFromAbove: true,
  // Her light guns are the finer ones first drawn for the Shinano.
  budgets: { ha: { tris: 9500, barrelTris: 2600 }, aa: { tris: 7200, barrelTris: 4400 }, aa25s: { tris: 1600, barrelTris: 2300 } },
});
