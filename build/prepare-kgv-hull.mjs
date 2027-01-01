// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS King George V, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-kgv-hull.mjs
//
// Writes client/js/render/kgvHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'King George V', id: 'kgv', src: 'assets/models/HMS-King-George-V-blender.glb',
  credit: 'HMS King George V, made for Steel Currents', loa: 227.1, draught: 9.9, deckFallback: 6.0, deckFromAbove: true,
});
