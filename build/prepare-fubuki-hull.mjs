// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Fubuki, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-fubuki-hull.mjs
//
// Writes client/js/render/fubukiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Fubuki', id: 'fubuki', src: 'assets/models/IJN-Fubuki-blender.glb',
  credit: 'IJN Fubuki, made for Steel Currents', loa: 118.41, draught: 3.2, deckFallback: 2.9, deckFromAbove: true, asMade: true,
});
