// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Fusō, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-fuso-hull.mjs
//
// Writes client/js/render/fusoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Fuso', id: 'fuso', src: 'assets/models/IJN-Fuso-blender.glb',
  credit: 'IJN Fusō, made for Steel Currents', loa: 212.75, draught: 9.69, deckFallback: 6.4, deckFromAbove: true, mats: { lino: 'strip' },
});
