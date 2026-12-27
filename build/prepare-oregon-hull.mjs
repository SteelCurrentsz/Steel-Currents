// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Oregon, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-oregon-hull.mjs
//
// Writes client/js/render/oregonHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Oregon', id: 'oregon', src: 'assets/models/USS-Oregon-blender.glb',
  credit: 'USS Oregon, made for Steel Currents', loa: 300, draught: 10.5, deckFallback: 6.7,
});
