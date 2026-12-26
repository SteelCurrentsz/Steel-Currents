// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Yugumo, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-yugumo-hull.mjs
//
// Writes client/js/render/yugumoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Yugumo', id: 'yugumo', src: 'assets/models/IJN-Yugumo-blender.glb',
  credit: 'IJN Yugumo, made for Steel Currents', loa: 119.15, draught: 3.76, deckFallback: 2.75, deckFromAbove: true, asMade: true,
});
