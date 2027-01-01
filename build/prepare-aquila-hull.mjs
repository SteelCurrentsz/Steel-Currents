// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Aquila, made for the game in Blender (build/ships/), cut for it: her
// flight deck's plate taken up and its outline and slope kept, for carrier.js to lay her planking
// over with her two lifts cut through it.
//
//   node build/prepare-aquila-hull.mjs
//
// Writes client/js/render/aquilaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Aquila', id: 'aquila', src: 'assets/models/RN-Aquila-blender.glb',
  credit: 'RN Aquila, made for Steel Currents', loa: 231.5, draught: 7.3, asMade: true, deckFallback: 12.2,
  // Level, and rounded down over her last fifteen metres aft.
  carrier: { deck: 'Flight_Deck', minY: 14.6, profile: [[-115.75, 16.600], [-112.60, 16.990], [-109.45, 17.326], [-106.30, 17.600], [-103.15, 17.801], [-100.00, 17.900], [100.20, 17.900]], tol: 0.02, island: { x0: -23, x1: -12.62, z0: -27.1, z1: 33.1, face: -12.63, snug: true } },
});
