// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Ushakov, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-ushakov-hull.mjs
//
// Writes client/js/render/ushakovHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Ushakov', id: 'ushakov', src: 'assets/models/Ushakov-blender.glb',
  credit: 'Ushakov, made for Steel Currents', loa: 273.6, draught: 9.2, deckFallback: 6.0, deckFromAbove: true,
});
