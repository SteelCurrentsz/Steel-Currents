// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Hagen, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-hagen-hull.mjs
//
// Writes client/js/render/hagenHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Hagen', id: 'hagen', src: 'assets/models/KMS-Hagen-blender.glb',
  credit: 'KMS Hagen, made for Steel Currents', loa: 256.4, draught: 8.2, deckFallback: 6.5, deckFromAbove: true,
});
