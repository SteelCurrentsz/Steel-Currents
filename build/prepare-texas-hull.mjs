// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Texas, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-texas-hull.mjs
//
// Writes client/js/render/texasHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Texas', id: 'texas', src: 'assets/models/USS-Texas-blender.glb',
  credit: 'USS Texas, made for Steel Currents', loa: 174.65, draught: 8.7, deckFallback: 6.0,
});
