// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Arleigh Burke, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-burke-hull.mjs
//
// Writes client/js/render/burkeHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Arleigh Burke', id: 'burke', src: 'assets/models/USS-Arleigh-Burke-blender.glb',
  credit: 'USS Arleigh Burke, made for Steel Currents', loa: 153.8, draught: 9.4, deckFallback: 4.2, deckFromAbove: true,
});
