// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Illustrious, made for the game in Blender (build/ships/), cut for it: her
// flight deck's plates taken up and their outline kept, for carrier.js to lay her
// armoured deck over with her two lifts cut through it.
//
//   node build/prepare-illustrious-hull.mjs
//
// Writes client/js/render/illustriousHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Illustrious', id: 'illustrious', src: 'assets/models/HMS-Illustrious-blender.glb',
  credit: 'HMS Illustrious, made for Steel Currents', loa: 229.5, draught: 7.99, asMade: true, deckFallback: 5.48,
  carrier: { deck: 'Flight_Deck', minY: 10.4,
    // Level at 12.34 m, and rounded down at both her ends.
    profile: [[-114.483, 10.912], [-109.911, 11.46], [-106.253, 11.796], [-102.291, 12.07], [-97.719, 12.268], [-92.537, 12.344], [94.915, 12.344], [101.62, 12.162], [108.5, 11.933], [116, 11.887]],
    tol: 0.02, island: { x0: -20, x1: -7.2, z0: -15.4, z1: 53.0, face: -9.45, snug: true } },
});
