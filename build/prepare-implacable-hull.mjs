// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Implacable, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-implacable-hull.mjs
//
// Writes client/js/render/implacableHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Implacable', id: 'implacable', src: 'assets/models/HMS-Implacable-blender.glb',
  credit: 'HMS Implacable, made for Steel Currents', loa: 233.5, draught: 8.94, asMade: true, deckFallback: 8.0,
  // Level at 12.91 m, rounded over at her square bow and rounded down over her last seventy feet.
  carrier: { deck: 'Flight_Deck', minY: 11.0, profile: [[-116.2, 11.45], [-111.7, 12.03], [-108.0, 12.37], [-104.0, 12.64], [-99.4, 12.84], [-94.1, 12.91], [109.2, 12.91], [112.3, 12.84], [114.8, 12.64], [116.7, 12.32]], tol: 0.02, island: { x0: -20, x1: -9.3, z0: -9.2, z1: 33.2, face: -9.45, snug: true } },
});
