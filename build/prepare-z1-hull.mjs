// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Z1, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-z1-hull.mjs
//
// Writes client/js/render/z1Hull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Z1', id: 'z1', src: 'assets/models/KMS-Z1-blender.glb',
  credit: 'KMS Z1, made for Steel Currents', loa: 119, draught: 4.23, deckFallback: 2.4, deckFromAbove: true,
});
