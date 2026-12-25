// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Enterprise (CV-6), made for the game in Blender (build/ships/), cut for it: her
// flight deck's plates taken up and their outline kept, for carrier.js to lay her
// planking over with her three lifts cut through it.
//
//   node build/prepare-enterprise-hull.mjs
//
// Writes client/js/render/enterpriseHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Enterprise', id: 'enterprise', src: 'assets/models/USS-Enterprise-blender.glb',
  credit: 'USS Enterprise, made for Steel Currents', loa: 251.4, draught: 8.35, asMade: true, deckFallback: 7.65,
  carrier: { deck: 'Flight_Deck', minY: 14, profile: [[-130, 16.125], [130, 16.125]], tol: 0.02, island: { x0: -20, x1: -6.6, z0: -24.6, z1: 50.3, face: -8.9, snug: true } },
});
