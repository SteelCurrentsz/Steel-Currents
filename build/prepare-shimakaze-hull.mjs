// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Shimakaze, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-shimakaze-hull.mjs
//
// Writes client/js/render/shimakazeHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Shimakaze', id: 'shimakaze', src: 'assets/models/IJN-Shimakaze-blender.glb',
  credit: 'IJN Shimakaze, made for Steel Currents', loa: 129.5, draught: 4.14, deckFallback: 3.0, deckFromAbove: true, asMade: true,
});
