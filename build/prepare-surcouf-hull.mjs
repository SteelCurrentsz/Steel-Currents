// FS Surcouf (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// FS Surcouf, made for the game in Blender (build/ships/surcouf.py), cut for it.
//
//   node build/prepare-surcouf-hull.mjs
//
// Writes client/js/render/surcoufHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Surcouf', id: 'surcouf', src: 'assets/models/FS-Surcouf-blender.glb',
  credit: 'FS Surcouf, made for Steel Currents', loa: 110.0, draught: 7.25, deckFallback: 2.6, deckFromAbove: true,
  // Her shell is one piece up to her casing: the search for open edges stops short of it.
  edgeSeal: { y: [-14, 1.2] },
});
