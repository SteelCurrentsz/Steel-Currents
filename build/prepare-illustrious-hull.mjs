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
  credit: 'HMS Illustrious, made for Steel Currents', loa: 229.5, draught: 8.53, asMade: true, deckFallback: 4.94,
  carrier: { deck: 'Flight_Deck', minY: 9.9,
    // Level at 11.8 m, and rounded down over her last seventy feet.
    profile: [[-116, 10.18], [-114.485, 10.363], [-109.911, 10.912], [-106.253, 11.247], [-102.291, 11.521], [-97.719, 11.72], [-92.537, 11.796], [120, 11.796]],
    tol: 0.02, island: { x0: -20, x1: -7.2, z0: 1.5, z1: 32, face: -9.45, snug: true } },
});
