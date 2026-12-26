// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Nevada (BB-36), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-nevada-hull.mjs
//
// Writes client/js/render/nevadaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Nevada', id: 'nevada', src: 'assets/models/USS-Nevada-blender.glb',
  credit: 'USS Nevada, made for Steel Currents', loa: 177.7, draught: 8.69, deckFallback: 5.0, deckFromAbove: true,
});
