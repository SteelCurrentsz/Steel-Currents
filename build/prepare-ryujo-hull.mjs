// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Ryujo, made for the game in Blender (build/ships/), cut for it: her flight deck's
// plates taken up and their outline kept, for carrier.js to lay her planking over, with her two
// lifts cut through.
//
//   node build/prepare-ryujo-hull.mjs
//
// Writes client/js/render/ryujoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Ryujo', id: 'ryujo', src: 'assets/models/IJN-Ryujo-blender.glb',
  credit: 'IJN Ryujo, made for Steel Currents', loa: 179.9, draught: 5.72, asMade: true, deckFallback: 3.6,
  // Level from end to end; the striped slope abaft it is her own plating.
  carrier: { deck: 'Flight_Deck', minY: 14.9, profile: [[-91, 15.7], [71, 15.7]], tol: 0.02, island: { x0: 900, x1: 901, z0: 900, z1: 901, face: 900 } },
});
