// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Ticonderoga, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-ticonderoga-hull.mjs
//
// Writes client/js/render/ticonderogaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Ticonderoga', id: 'ticonderoga', src: 'assets/models/USS-Ticonderoga-blender.glb',
  credit: 'USS Ticonderoga, made for Steel Currents', loa: 180.7, draught: 6.7, deckFallback: 5.0,
});
