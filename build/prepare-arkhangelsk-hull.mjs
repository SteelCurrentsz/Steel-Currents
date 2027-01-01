// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Arkhangelsk, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-arkhangelsk-hull.mjs
//
// Writes client/js/render/arkhangelskHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Arkhangelsk', id: 'arkhangelsk', src: 'assets/models/Arkhangelsk-blender.glb',
  credit: 'Arkhangelsk, made for Steel Currents', loa: 189.2, draught: 9, deckFallback: 5, deckFromAbove: true,
});
