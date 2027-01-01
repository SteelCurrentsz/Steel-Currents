// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Suzuya, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-suzuya-hull.mjs
//
// Writes client/js/render/suzuyaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Suzuya', id: 'suzuya', src: 'assets/models/IJN-Suzuya-blender.glb',
  credit: 'IJN Suzuya, made for Steel Currents', loa: 200.6, draught: 6.15, deckFallback: 5, deckFromAbove: true,
});
