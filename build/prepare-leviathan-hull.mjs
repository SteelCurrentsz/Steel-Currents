// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Leviathan, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-leviathan-hull.mjs
//
// Writes client/js/render/leviathanHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Leviathan', id: 'leviathan', src: 'assets/models/HMS-Leviathan-blender.glb',
  credit: 'HMS Leviathan, made for Steel Currents', loa: 210, draught: 7.3, deckFallback: 6.3, deckFromAbove: true, asMade: true,
});
