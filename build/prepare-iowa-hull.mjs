// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Iowa (BB-61), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-iowa-hull.mjs
//
// Writes client/js/render/iowaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Iowa', id: 'iowa', src: 'assets/models/USS-Iowa-blender.glb',
  credit: 'USS Iowa, made for Steel Currents', loa: 270.42, draught: 11.0, deckFallback: 6.0, deckFromAbove: true,
});
