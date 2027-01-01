// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Mogami, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-mogami-hull.mjs
//
// Writes client/js/render/mogamiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Mogami', id: 'mogami', src: 'assets/models/IJN-Mogami-blender.glb',
  credit: 'IJN Mogami, made for Steel Currents', loa: 200.6, draught: 6.15, deckFallback: 5, deckFromAbove: true,
});
