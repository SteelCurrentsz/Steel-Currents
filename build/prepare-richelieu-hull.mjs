// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Richelieu, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-richelieu-hull.mjs
//
// Writes client/js/render/richelieuHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Richelieu', id: 'richelieu', src: 'assets/models/FS-Richelieu-blender.glb',
  credit: 'FS Richelieu, made for Steel Currents', loa: 247.85, draught: 9.7, deckFallback: 8.4, deckFromAbove: true,
});
