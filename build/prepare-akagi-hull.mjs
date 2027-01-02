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
  mats: { canvas: 'lit' },
  // Level from her bow to abaft her masts, then falling away to her stern, and bent down at her bow (FDY in build/ships/akagi_up.py).
  carrier: { deck: 'Flight_Deck', minY: 15.5, profile: [[-128.1, 16.0], [-124.111, 16.6639], [-124, 16.68], [-120.122, 17.1862], [-118.7, 17.35], [-116.133, 17.6332], [-115, 17.7515], [-112.144, 18.009], [-112, 18.02], [-108.156, 18.284], [-104.167, 18.493], [-104, 18.5], [-100.178, 18.6435], [-96.189, 18.7675], [-92.2, 18.8749], [-92, 18.88], [-88.211, 18.9739], [-88, 18.9789], [-87, 19.0024], [-84.222, 19.0643], [-83.0, 19.0897], [-80.233, 19.1426], [-76.244, 19.2081], [-72.256, 19.2744], [-70.5, 19.3025], [-68.267, 19.3354], [-67, 19.352], [-64.278, 19.3807], [-60.289, 19.3999], [-60, 19.4], [112, 19.4], [115.222, 19.2911], [116, 19.25], [119.211, 18.9857], [119.5, 18.95], [121.4, 18.4785], [123.2, 17.9], [123.2, 17.9]], tol: 0.02, island: { x0: 11.4, x1: 20, z0: -5.5, z1: 21, face: 12.25, snug: true, port: true } },
});
