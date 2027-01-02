// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// KMS Hagen (Remodeled), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-hagen-hull.mjs
//
// Writes client/js/render/hagenHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Hagen', id: 'hagen', src: 'assets/models/KMS-Hagen-blender.glb',
  credit: 'KMS Hagen, made for Steel Currents', loa: 256.4, draught: 8.95, deckFallback: 5.8, deckFromAbove: true, asMade: true, mats: { green: 'canvas', sail: 'canvas' },
});
