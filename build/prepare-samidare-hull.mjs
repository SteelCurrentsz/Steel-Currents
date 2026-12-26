// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Samidare, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-samidare-hull.mjs
//
// Writes client/js/render/samidareHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Samidare', id: 'samidare', src: 'assets/models/IJN-Samidare-blender.glb',
  credit: 'IJN Samidare, made for Steel Currents', loa: 111, draught: 3.5, deckFallback: 2.5, deckFromAbove: true, asMade: true,
});
