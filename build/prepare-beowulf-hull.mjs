// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// (Remodeled) The Beowulf, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-beowulf-hull.mjs
//
// Writes client/js/render/beowulfHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Beowulf', id: 'beowulf', src: 'assets/models/KMS-Beowulf-blender.glb',
  credit: 'KMS Beowulf, made for Steel Currents', loa: 238, draught: 9.8, deckFallback: 6.15, deckFromAbove: true,
});
