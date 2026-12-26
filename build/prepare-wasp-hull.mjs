// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Wasp (CV-7), made for the game in Blender (build/ships/), cut for it: her flight
// deck's plates taken up and their outline kept, for carrier.js to lay her planking over
// with her two lifts cut through it.
//
//   node build/prepare-wasp-hull.mjs
//
// Writes client/js/render/waspHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Wasp', id: 'wasp', src: 'assets/models/USS-Wasp-blender.glb',
  credit: 'USS Wasp, made for Steel Currents', loa: 225.9, draught: 6.756, asMade: true, deckFallback: 9.35,
  carrier: { deck: 'Flight_Deck', minY: 15.5, profile: [[-120, 17.673], [120, 17.673]], tol: 0.02, island: { x0: -20, x1: -5.6, z0: -28.2, z1: 33.0, face: -7.45, snug: true } },
});
