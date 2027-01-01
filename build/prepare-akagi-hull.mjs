// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Akagi, made for the game in Blender (build/ships/), cut for it: her flight deck's
// plates taken up and their outline kept, for carrier.js to lay her planking over along the
// slope of it, with her three lifts cut through.
//
//   node build/prepare-akagi-hull.mjs
//
// Writes client/js/render/akagiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Akagi', id: 'akagi', src: 'assets/models/IJN-Akagi-blender.glb',
  credit: 'IJN Akagi, made for Steel Currents', loa: 260.67, draught: 8.71, asMade: true, deckFallback: 8.1,
  // Level to amidships, then falling away to her stern.
  carrier: { deck: 'Flight_Deck', minY: 17.5, profile: [[-127.00, 18.660], [-126.50, 18.687], [-122.52, 18.906], [-118.55, 19.121], [-118.00, 19.150], [-114.57, 19.330], [-110.60, 19.539], [-106.62, 19.743], [-102.64, 19.933], [-100.00, 20.050], [-98.67, 20.107], [-98.00, 20.136], [-94.69, 20.280], [-90.71, 20.439], [-86.74, 20.563], [-85.00, 20.600], [-82.76, 20.640], [-78.79, 20.706], [-74.81, 20.765], [-70.83, 20.816], [-66.86, 20.857], [-62.88, 20.887], [-60.00, 20.900], [-58.90, 20.904], [-54.93, 20.917], [-50.95, 20.929], [-50.00, 20.932], [-46.98, 20.941], [-43.00, 20.952], [-39.02, 20.962], [-35.05, 20.971], [-31.07, 20.979], [-27.10, 20.986], [-23.12, 20.992], [-19.14, 20.996], [-15.17, 20.999], [-11.19, 21.000], [-10.00, 21.000], [-7.21, 21.000], [125.00, 21.000]], tol: 0.02, island: { x0: 11.4, x1: 20, z0: 12.6, z1: 27.9, face: 12.25, snug: true, port: true } },
});
