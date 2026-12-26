// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Cesare Borgia, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-borgia-hull.mjs
//
// Writes client/js/render/borgiaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Borgia', id: 'borgia', src: 'assets/models/RN-Cesare-Borgia-blender.glb',
  credit: 'RN Cesare Borgia, made for Steel Currents', loa: 215, draught: 6.9, deckFallback: 7.2, deckFromAbove: true,
});
