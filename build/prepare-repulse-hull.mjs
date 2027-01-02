// HMS Repulse (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Repulse, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-repulse-hull.mjs
//
// Writes client/js/render/repulseHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Repulse', id: 'repulse', src: 'assets/models/HMS-Repulse-blender.glb',
  credit: 'HMS Repulse, made for Steel Currents', loa: 242.2, draught: 8.2, deckFallback: 5.0, deckFromAbove: true, asMade: true,
  mats: { canvas: 'lit' },        // her canvas screens are a pale grey in the pictures
});
