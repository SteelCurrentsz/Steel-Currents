// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Dunkerque, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-dunkerque-hull.mjs
//
// Writes client/js/render/dunkerqueHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Dunkerque', id: 'dunkerque', src: 'assets/models/FS-Dunkerque-blender.glb',
  credit: 'FS Dunkerque, made for Steel Currents', loa: 215.14, draught: 8.7, deckFallback: 7.6, deckFromAbove: true,
});
