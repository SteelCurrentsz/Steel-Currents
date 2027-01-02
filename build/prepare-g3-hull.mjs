// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// (Remodeled) HMS G3, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-g3-hull.mjs
//
// Writes client/js/render/g3Hull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'G3', id: 'g3', src: 'assets/models/HMS-G3-blender.glb',
  credit: 'HMS G3, made for Steel Currents', loa: 258.85, draught: 9.906, deckFallback: 6.3, deckFromAbove: true, asMade: true,
});
