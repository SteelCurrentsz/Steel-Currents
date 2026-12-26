// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Yodo, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-yodo-hull.mjs
//
// Writes client/js/render/yodoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Yodo', id: 'yodo', src: 'assets/models/IJN-Yodo-blender.glb',
  credit: 'IJN Yodo, made for Steel Currents', loa: 221, draught: 6.8, deckFallback: 5, deckFromAbove: true,
});
