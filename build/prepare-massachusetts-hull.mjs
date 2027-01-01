// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Massachusetts, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-massachusetts-hull.mjs
//
// Writes client/js/render/massachusettsHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Massachusetts', id: 'massachusetts', src: 'assets/models/USS-Massachusetts-blender.glb',
  credit: 'USS Massachusetts, made for Steel Currents', loa: 207.26, draught: 9.02, deckFallback: 7,
});
