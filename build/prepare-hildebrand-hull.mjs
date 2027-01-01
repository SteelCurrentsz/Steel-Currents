// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Hildebrand, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-hildebrand-hull.mjs
//
// Writes client/js/render/hildebrandHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Hildebrand', id: 'hildebrand', src: 'assets/models/KMS-Hildebrand-blender.glb',
  credit: 'KMS Hildebrand, made for Steel Currents', loa: 252, draught: 9, deckFallback: 4.6, deckFromAbove: true,
});
