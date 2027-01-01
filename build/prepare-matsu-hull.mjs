// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Matsu, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-matsu-hull.mjs
//
// Writes client/js/render/matsuHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Matsu', id: 'matsu', src: 'assets/models/IJN-Matsu-blender.glb',
  credit: 'IJN Matsu, made for Steel Currents', loa: 100, draught: 3.3, deckFallback: 2, deckFromAbove: true, asMade: true,
});
