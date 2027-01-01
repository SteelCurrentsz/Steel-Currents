// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Alaska, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-alaska-hull.mjs
//
// Writes client/js/render/alaskaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Alaska', id: 'alaska', src: 'assets/models/USS-Alaska-blender.glb',
  credit: 'USS Alaska, made for Steel Currents', loa: 246.4, draught: 9.0, deckFallback: 6,
});
