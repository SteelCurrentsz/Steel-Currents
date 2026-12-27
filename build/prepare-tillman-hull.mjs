// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Tillman, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-tillman-hull.mjs
//
// Writes client/js/render/tillmanHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Tillman', id: 'tillman', src: 'assets/models/USS-Tillman-blender.glb',
  credit: 'USS Tillman, made for Steel Currents', loa: 300, draught: 12.1, deckFallback: 5.6,
});
