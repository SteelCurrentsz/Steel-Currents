// RM Littorio (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Littorio (`roma` in the files, as load outs know her), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-roma-hull.mjs
//
// Writes client/js/render/romaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Littorio', id: 'roma', src: 'assets/models/RN-Littorio-blender.glb',
  credit: 'RN Littorio, made for Steel Currents', loa: 240.7, draught: 9.6, deckFallback: 7.4, deckFromAbove: true,
});
