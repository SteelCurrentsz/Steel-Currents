// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Frithjof, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-frithjof-hull.mjs
//
// Writes client/js/render/frithjofHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Frithjof', id: 'frithjof', src: 'assets/models/KMS-Frithjof-blender.glb',
  credit: 'KMS Frithjof, made for Steel Currents', loa: 240, draught: 10.5, deckFallback: 4.0, deckFromAbove: true,
});
