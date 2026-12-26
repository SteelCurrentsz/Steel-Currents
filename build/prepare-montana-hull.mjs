// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Montana (BB-67), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-montana-hull.mjs
//
// Writes client/js/render/montanaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Montana', id: 'montana', src: 'assets/models/USS-Montana-blender.glb',
  credit: 'USS Montana, made for Steel Currents', loa: 280.78, draught: 10.98, deckFallback: 6.0, deckFromAbove: true,
});
