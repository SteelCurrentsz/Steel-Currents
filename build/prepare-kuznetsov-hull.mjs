// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Admiral Kuznetsov, made for the game in Blender (build/ships/), cut for it: her
// flight deck's plate taken up and its outline and her ramp's rise kept, for supercarrier.js to lay
// her painted deck (build/ships/kuznetsov_deck.py) with her two lifts in it.
//
//   node --max-old-space-size=8000 build/prepare-kuznetsov-hull.mjs
//
// Writes client/js/render/kuznetsovHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Admiral Kuznetsov', id: 'kuznetsov', src: 'assets/models/Admiral-Kuznetsov-blender.glb',
  credit: 'Admiral Kuznetsov, made for Steel Currents', loa: 301, draught: 10.5, asMade: true, deckFallback: 11.8,
  // Level, and curving up from a hundred metres forward of amidships to fourteen degrees at the lip of her ramp.
  carrier: { deck: 'Flight_Deck', minY: 14.6, profile: [[-151, 15.3], [100, 15.3], [102, 15.309], [104, 15.335], [106, 15.379], [108, 15.441], [110, 15.52], [112, 15.617], [114, 15.731], [116, 15.863], [118, 16.013], [120, 16.18], [122, 16.365], [124, 16.567], [126, 16.787], [128, 17.025], [130, 17.28], [132, 17.553], [134, 17.843], [136, 18.151], [138, 18.477], [140, 18.82], [142, 19.181], [144, 19.559], [146, 19.955], [148, 20.369], [150, 20.8]], tol: 0.03, island: { x0: -37, x1: -19.4, z0: -73, z1: 4.6, face: -19.5, snug: true } },
});
