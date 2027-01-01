// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Ōyodo, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-oyodo-hull.mjs
//
// Writes client/js/render/oyodoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Oyodo', id: 'oyodo', src: 'assets/models/IJN-Oyodo-blender.glb',
  credit: 'IJN Ōyodo, made for Steel Currents', loa: 192.1, draught: 5.95, deckFallback: 5, deckFromAbove: true,
});
