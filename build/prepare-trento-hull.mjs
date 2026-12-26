// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Trento, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-trento-hull.mjs
//
// Writes client/js/render/trentoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Trento', id: 'trento', src: 'assets/models/RN-Trento-blender.glb',
  credit: 'RN Trento, made for Steel Currents', loa: 196.96, draught: 6.8, deckFallback: 5.4, deckFromAbove: true,
});
