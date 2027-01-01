// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The San Martín, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-sanmartin-hull.mjs
//
// Writes client/js/render/sanmartinHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'San Martin', id: 'sanmartin', src: 'assets/models/ARA-San-Martin-blender.glb',
  credit: 'ARA San Martín, made for Steel Currents', loa: 200, draught: 7, deckFallback: 6.1, deckFromAbove: true,
});
