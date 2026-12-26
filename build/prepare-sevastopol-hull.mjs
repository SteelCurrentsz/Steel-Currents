// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Sevastopol, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-sevastopol-hull.mjs
//
// Writes client/js/render/sevastopolHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Sevastopol', id: 'sevastopol', src: 'assets/models/Sevastopol-blender.glb',
  credit: 'Sevastopol, made for Steel Currents', loa: 250.5, draught: 9.45, deckFallback: 4.6, deckFromAbove: true,
});
