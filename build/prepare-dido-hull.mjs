// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Dido, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-dido-hull.mjs
//
// Writes client/js/render/didoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Dido', id: 'dido', src: 'assets/models/HMS-Dido-blender.glb',
  credit: 'HMS Dido, made for Steel Currents', loa: 156.1, draught: 5.1, deckFallback: 4.0, deckFromAbove: true,
});
