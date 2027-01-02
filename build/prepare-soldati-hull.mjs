// RN Soldati (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// RN Soldati, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-soldati-hull.mjs
//
// Writes client/js/render/soldatiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Soldati', id: 'soldati', src: 'assets/models/RN-Soldati-blender.glb',
  credit: 'RN Soldati, made for Steel Currents', loa: 106.67, draught: 3.62, deckFallback: 2.9, deckFromAbove: true,
});
