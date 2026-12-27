// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Brooklyn, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-brooklyn-hull.mjs
//
// Writes client/js/render/brooklynHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Brooklyn', id: 'brooklyn', src: 'assets/models/USS-Brooklyn-blender.glb',
  credit: 'USS Brooklyn, made for Steel Currents', loa: 185.4, draught: 7.2, deckFallback: 5.5,
});
