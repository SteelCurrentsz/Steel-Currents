// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Lion, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-lion-hull.mjs
//
// Writes client/js/render/lionHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Lion', id: 'lion', src: 'assets/models/HMS-Lion-blender.glb',
  credit: 'HMS Lion, made for Steel Currents', loa: 239.27, draught: 9.144, deckFallback: 6.8, deckFromAbove: true, asMade: true,
});
