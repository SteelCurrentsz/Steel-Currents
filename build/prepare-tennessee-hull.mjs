// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The California, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-tennessee-hull.mjs
//
// Writes client/js/render/tennesseeHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'California', id: 'tennessee', src: 'assets/models/USS-California-blender.glb',
  credit: 'USS California, made for Steel Currents', loa: 190.3, draught: 9.2, deckFallback: 5.4,
});
