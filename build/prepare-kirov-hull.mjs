// Kirov (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Kirov, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-kirov-hull.mjs
//
// Writes client/js/render/kirovHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Kirov', id: 'kirov', src: 'assets/models/Kirov-blender.glb',
  credit: 'Kirov, made for Steel Currents', loa: 191.3, draught: 6.3, deckFallback: 4.2, deckFromAbove: true,
});
