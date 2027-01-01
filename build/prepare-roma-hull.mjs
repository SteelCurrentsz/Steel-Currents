// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Roma, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-roma-hull.mjs
//
// Writes client/js/render/romaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Roma', id: 'roma', src: 'assets/models/RN-Roma-blender.glb',
  credit: 'RN Roma, made for Steel Currents', loa: 240.7, draught: 9.6, deckFallback: 7.4, deckFromAbove: true,
});
