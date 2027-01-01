// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Admiral Scheer, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-scheer-hull.mjs
//
// Writes client/js/render/scheerHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Admiral Scheer', id: 'scheer', src: 'assets/models/KMS-Admiral-Scheer-blender.glb',
  credit: 'KMS Admiral Scheer, made for Steel Currents', loa: 186, draught: 7.0, deckFallback: 5.7, deckFromAbove: true,
});
