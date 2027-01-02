// Admiral Hipper (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Admiral Hipper, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-hipper-hull.mjs
//
// Writes client/js/render/hipperHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Admiral Hipper', id: 'hipper', src: 'assets/models/KMS-Admiral-Hipper-blender.glb',
  credit: 'KMS Admiral Hipper, made for Steel Currents', loa: 205.9, draught: 7.2, deckFallback: 5.6, deckFromAbove: true,
});
