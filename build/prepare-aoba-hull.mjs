// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Aoba, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-aoba-hull.mjs
//
// Writes client/js/render/aobaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Aoba', id: 'aoba', src: 'assets/models/IJN-Aoba-blender.glb',
  credit: 'IJN Aoba, made for Steel Currents', loa: 185.17, draught: 5.66, deckFallback: 5, deckFromAbove: true,
});
