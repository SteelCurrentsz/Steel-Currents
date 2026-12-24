// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Puerto Rico (CB-5), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-puertorico-hull.mjs
//
// Writes client/js/render/puertoricoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Puerto Rico', id: 'puertorico', src: 'assets/models/USS-Puerto-Rico-blender.glb',
  credit: 'USS Puerto Rico, made for Steel Currents', loa: 263.82, draught: 9.525, deckFallback: 6.0, deckFromAbove: true,
});
