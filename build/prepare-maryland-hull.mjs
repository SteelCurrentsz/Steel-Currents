// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Maryland, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-maryland-hull.mjs
//
// Writes client/js/render/marylandHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Maryland', id: 'maryland', src: 'assets/models/USS-Maryland-blender.glb',
  credit: 'USS Maryland, made for Steel Currents', loa: 190.2, draught: 9.3, deckFallback: 5.1,
});
