// Stalingrad (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Stalingrad, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-stalingrad-hull.mjs
//
// Writes client/js/render/stalingradHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Stalingrad', id: 'stalingrad', src: 'assets/models/Stalingrad-blender.glb',
  credit: 'Stalingrad, made for Steel Currents', loa: 273.6, draught: 9.2, deckFallback: 6.0, deckFromAbove: true,
});
