// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Aki, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-aki-hull.mjs
//
// Writes client/js/render/akiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Aki', id: 'aki', src: 'assets/models/IJN-Aki-blender.glb',
  credit: 'IJN Aki, made for Steel Currents', loa: 263, draught: 10.4, deckFallback: 8.4, deckFromAbove: true,
  // Her 10 cm are light guns of hers, not her main battery as the Akizuki's are; her open triples are apart from her shielded ones.
  as: { t100: 'ha100', aa25t: 'aa25' },
});
