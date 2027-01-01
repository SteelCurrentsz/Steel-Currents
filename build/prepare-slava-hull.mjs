// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Slava, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-slava-hull.mjs
//
// Writes client/js/render/slavaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Slava', id: 'slava', src: 'assets/models/Slava-blender.glb',
  credit: 'Slava, made for Steel Currents', loa: 186.4, draught: 7.95, deckFallback: 7, deckFromAbove: true, asMade: true,
});
