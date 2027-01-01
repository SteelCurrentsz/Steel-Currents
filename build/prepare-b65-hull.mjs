// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The B-65, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-b65-hull.mjs
//
// Writes client/js/render/b65Hull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'B-65', id: 'b65', src: 'assets/models/IJN-B65-blender.glb',
  credit: 'IJN B-65, made for Steel Currents', loa: 240, draught: 8.8, deckFallback: 7.2, deckFromAbove: true,
  // Her 10 cm are her second battery; her open triples are apart from her hooded ones.
  as: { t100s: 'sec', aa25t: 'aa25' },
});
