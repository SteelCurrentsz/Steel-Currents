// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Tiger, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-tiger-hull.mjs
//
// Writes client/js/render/tigerHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'HMS Tiger', id: 'tiger', src: 'assets/models/HMS-Tiger-blender.glb',
  credit: 'HMS Tiger, made for Steel Currents', loa: 214.58, draught: 9.88, deckFallback: 5, deckFromAbove: true, asMade: true,
});
