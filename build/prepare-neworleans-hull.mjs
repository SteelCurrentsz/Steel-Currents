// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS New Orleans (CA-32), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-neworleans-hull.mjs
//
// Writes client/js/render/neworleansHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'New Orleans', id: 'neworleans', src: 'assets/models/USS-New-Orleans-blender.glb',
  credit: 'USS New Orleans, made for Steel Currents', loa: 179.344, draught: 6.626, deckFallback: 5.6, deckFromAbove: true,
});
