// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Baltimore (CA-68), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-baltimore-hull.mjs
//
// Writes client/js/render/baltimoreHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Baltimore', id: 'baltimore', src: 'assets/models/USS-Baltimore-blender.glb',
  credit: 'USS Baltimore, made for Steel Currents', loa: 205.34, draught: 7.3, deckFallback: 6.0, deckFromAbove: true,
});
