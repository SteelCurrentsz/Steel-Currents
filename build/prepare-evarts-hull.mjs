// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Evarts, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-evarts-hull.mjs
//
// Writes client/js/render/evartsHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Evarts', id: 'evarts', src: 'assets/models/USS-Evarts-blender.glb',
  credit: 'USS Evarts, made for Steel Currents', loa: 88.2, draught: 2.9, deckFallback: 2.4, deckFromAbove: true, asMade: true,
});
