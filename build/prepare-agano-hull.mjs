// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Agano, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-agano-hull.mjs
//
// Writes client/js/render/aganoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Agano', id: 'agano', src: 'assets/models/IJN-Agano-blender.glb',
  credit: 'IJN Agano, made for Steel Currents', loa: 174.5, draught: 5.63, deckFallback: 5, deckFromAbove: true,
  // Her 7.6 cm are her second battery.
  as: { h76: 'sec' },
});
