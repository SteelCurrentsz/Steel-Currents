// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Kitakami, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-kitakami-hull.mjs
//
// Writes client/js/render/kitakamiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Kitakami', id: 'kitakami', src: 'assets/models/IJN-Kitakami-blender.glb',
  credit: 'IJN Kitakami, made for Steel Currents', loa: 162.15, draught: 4.8, deckFallback: 4.0, deckFromAbove: true, asMade: true,
});
