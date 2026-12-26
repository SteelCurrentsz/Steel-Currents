// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Chapayev, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-chapayev-hull.mjs
//
// Writes client/js/render/chapayevHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Chapayev', id: 'chapayev', src: 'assets/models/Chapayev-blender.glb',
  credit: 'Chapayev, made for Steel Currents', loa: 199, draught: 6.9, deckFallback: 4.2, deckFromAbove: true,
});
