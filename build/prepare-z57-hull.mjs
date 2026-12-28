// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Z57, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-z57-hull.mjs
//
// Writes client/js/render/z57Hull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Z-57', id: 'z57', src: 'assets/models/KMS-Z57-blender.glb',
  credit: 'KMS Z57, made for Steel Currents', loa: 126, draught: 4, deckFallback: 2.65, deckFromAbove: true,
});
