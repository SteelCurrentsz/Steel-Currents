// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The PT boat, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-pt-hull.mjs
//
// Writes client/js/render/ptHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'PT boat', id: 'pt', src: 'assets/models/Elco-PT-blender.glb',
  credit: 'Elco 80-foot PT boat, made for Steel Currents', loa: 24.46, draught: 1.6, deckFallback: 1.5, deckFromAbove: true,
  // A small boat: sealed along her bottom alone, and finer.
  edgeSeal: { y: [-2, 0.4], tol: 0.012, snap: 0.006 },
});
