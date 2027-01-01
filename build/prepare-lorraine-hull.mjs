// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Lorraine, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-lorraine-hull.mjs
//
// Writes client/js/render/lorraineHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Lorraine', id: 'lorraine', src: 'assets/models/FS-Lorraine-blender.glb',
  credit: 'FS Lorraine, made for Steel Currents', loa: 252.0, draught: 9.6, deckFallback: 6.0, deckFromAbove: true,
});
