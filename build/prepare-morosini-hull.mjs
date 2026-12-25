// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Morosini, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-morosini-hull.mjs
//
// Writes client/js/render/morosiniHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Morosini', id: 'morosini', src: 'assets/models/RN-Morosini-blender.glb',
  credit: 'RN Morosini, made for Steel Currents', loa: 212, draught: 9.2, deckFallback: 7, deckFromAbove: true,
});
