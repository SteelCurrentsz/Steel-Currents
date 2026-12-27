// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Maine, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-maine-hull.mjs
//
// Writes client/js/render/maineHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Maine', id: 'maine', src: 'assets/models/USS-Maine-blender.glb',
  credit: 'USS Maine, made for Steel Currents', loa: 280.8, draught: 11, deckFallback: 5.9,
});
