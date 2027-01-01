// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Yubari, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-yubari-hull.mjs
//
// Writes client/js/render/yubariHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Yubari', id: 'yubari', src: 'assets/models/IJN-Yubari-blender.glb',
  credit: 'IJN Yubari, made for Steel Currents', loa: 139.5, draught: 3.6, deckFallback: 3.6, deckFromAbove: true, asMade: true,
});
