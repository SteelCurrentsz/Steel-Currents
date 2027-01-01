// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Liberty, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-liberty-hull.mjs
//
// Writes client/js/render/libertyHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Liberty', id: 'liberty', src: 'assets/models/SS-Liberty-blender.glb',
  credit: 'SS Liberty, made for Steel Currents', loa: 134.57, draught: 8.46, deckFallback: 3, deckFromAbove: true, asMade: true,
});
