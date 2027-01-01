// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// Béarn, made for the game in Blender (build/ships/), cut for it: her flight deck's plates
// taken up and their outline and slope kept, for carrier.js to lay her planking over with
// her three lifts cut through it.
//
//   node build/prepare-bearn-hull.mjs
//
// Writes client/js/render/bearnHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Bearn', id: 'bearn', src: 'assets/models/Bearn-blender.glb',
  credit: 'Béarn, made for Steel Currents', loa: 182.6, draught: 9.30, asMade: true, deckFallback: 7.70,
  // Level amidships, and sloping down four and a half degrees to either end.
  carrier: { deck: 'Flight_Deck', minY: 12.5, profile: [[-90.80, 14.802], [-70.50, 16.400], [69.50, 16.400], [90.80, 14.724]], tol: 0.02, island: { x0: -23, x1: -13.31, z0: -8.3, z1: 25.7, face: -13.32, snug: true } },
});
