// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Admiral Nakhimov, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-nakhimov-hull.mjs
//
// Writes client/js/render/nakhimovHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Admiral Nakhimov', id: 'nakhimov', src: 'assets/models/Nakhimov-blender.glb',
  credit: 'Admiral Nakhimov, made for Steel Currents', loa: 252, draught: 10.5, deckFallback: 10, deckFromAbove: true, asMade: true,
});
