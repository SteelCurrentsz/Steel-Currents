// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The New Mexico, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-newmexico-hull.mjs
//
// Writes client/js/render/newmexicoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'New Mexico', id: 'newmexico', src: 'assets/models/USS-New-Mexico-blender.glb',
  credit: 'USS New Mexico, made for Steel Currents', loa: 190.2, draught: 9.1, deckFallback: 5.4,
});
