// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Fiji, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-fiji-hull.mjs
//
// Writes client/js/render/fijiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Fiji', id: 'fiji', src: 'assets/models/HMS-Fiji-blender.glb',
  credit: 'HMS Fiji, made for Steel Currents', loa: 169.3, draught: 5.42, deckFallback: 4.5, deckFromAbove: true,
});
