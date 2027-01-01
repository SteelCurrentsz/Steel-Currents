// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Pennsylvania, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-pennsylvania-hull.mjs
//
// Writes client/js/render/pennsylvaniaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Pennsylvania', id: 'pennsylvania', src: 'assets/models/USS-Pennsylvania-blender.glb',
  credit: 'USS Pennsylvania, made for Steel Currents', loa: 185.4, draught: 8.8, deckFallback: 5.2,
});
