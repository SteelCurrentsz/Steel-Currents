// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// KMS Hannover, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-hannover-hull.mjs
//
// Writes client/js/render/hannoverHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Hannover', id: 'hannover', src: 'assets/models/KMS-Hannover-blender.glb',
  credit: 'KMS Hannover, made for Steel Currents', loa: 277.8, draught: 10.5, deckFallback: 6.2, deckFromAbove: true,
});
