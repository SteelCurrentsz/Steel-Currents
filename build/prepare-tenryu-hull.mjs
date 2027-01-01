// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Tenryu, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-tenryu-hull.mjs
//
// Writes client/js/render/tenryuHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Tenryu', id: 'tenryu', src: 'assets/models/IJN-Tenryu-blender.glb',
  credit: 'IJN Tenryu, made for Steel Currents', loa: 142.9, draught: 4, deckFallback: 3.6, deckFromAbove: true, asMade: true,
});
