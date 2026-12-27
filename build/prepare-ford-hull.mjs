// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Gerald R. Ford, made for the game in Blender (build/ships/), cut for it: her
// flight deck's plate taken up and its outline kept, for supercarrier.js to lay
// her painted deck (build/ships/ford_deck.py) with her three lifts in it.
//
//   node --max-old-space-size=8000 build/prepare-ford-hull.mjs
//
// Writes client/js/render/fordHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Gerald R. Ford', id: 'ford', src: 'assets/models/USS-Gerald-R-Ford-blender.glb',
  credit: 'USS Gerald R. Ford, made for Steel Currents', loa: 337, draught: 12, asMade: true, deckFallback: 12.0, seaLit: { ny: -0.12, y: [0.4, 17.6], out: 4 },
  carrier: { deck: 'Flight_Deck', minY: 18.0, tol: 0.03, island: { x0: -42.4, x1: -17.6, z0: -114.2, z1: -78.8, face: -18.2, snug: true } },
});
