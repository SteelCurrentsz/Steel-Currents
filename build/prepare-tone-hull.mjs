// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Tone, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-tone-hull.mjs
//
// Writes client/js/render/toneHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Tone', id: 'tone', src: 'assets/models/IJN-Tone-blender.glb',
  credit: 'IJN Tone, made for Steel Currents', loa: 201.6, draught: 6.23, deckFallback: 5, deckFromAbove: true,
});
