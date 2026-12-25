// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Wichita (CA-45), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-wichita-hull.mjs
//
// Writes client/js/render/wichitaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Wichita', id: 'wichita', src: 'assets/models/USS-Wichita-blender.glb',
  credit: 'USS Wichita, made for Steel Currents', loa: 185.42, draught: 7.24, deckFallback: 5.6, deckFromAbove: true,
});
