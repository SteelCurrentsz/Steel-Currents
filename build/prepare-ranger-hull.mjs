// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Ranger (CV-4), made for the game in Blender (build/ships/), cut for it: her flight
// deck's plates taken up and their outline kept, for carrier.js to lay her planking over
// with her three lifts cut through it.
//
//   node build/prepare-ranger-hull.mjs
//
// Writes client/js/render/rangerHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Ranger', id: 'ranger', src: 'assets/models/USS-Ranger-blender.glb',
  credit: 'USS Ranger, made for Steel Currents', loa: 234.4, draught: 6.274, asMade: true, deckFallback: 9.27,
  carrier: { deck: 'Flight_Deck', minY: 15.4, profile: [[-120, 17.348], [120, 17.348]], tol: 0.02, island: { x0: -20, x1: -5.6, z0: -23.9, z1: 14.6, face: -10.15, snug: true } },
});
