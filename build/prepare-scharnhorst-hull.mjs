// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// KMS Scharnhorst, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-scharnhorst-hull.mjs
//
// Writes client/js/render/scharnhorstHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Scharnhorst', id: 'scharnhorst', src: 'assets/models/KMS-Scharnhorst-blender.glb',
  credit: 'KMS Scharnhorst, made for Steel Currents', loa: 234.9, draught: 9.1, deckFallback: 5.3, deckFromAbove: true,
});
