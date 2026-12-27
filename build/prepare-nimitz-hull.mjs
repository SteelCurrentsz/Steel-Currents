// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Nimitz, made for the game in Blender (build/ships/), cut for it: her
// flight deck's plate taken up and its outline kept, for supercarrier.js to lay
// her painted deck (build/ships/nimitz_deck.py) with her four lifts in it.
//
//   node --max-old-space-size=8000 build/prepare-nimitz-hull.mjs
//
// Writes client/js/render/nimitzHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Nimitz', id: 'nimitz', src: 'assets/models/USS-Nimitz-blender.glb',
  credit: 'USS Nimitz, made for Steel Currents', loa: 332.8, draught: 11.3, asMade: true, deckFallback: 12.6, seaLit: { ny: -0.12, y: [0.4, 19], out: 4 },
  carrier: { deck: 'Flight_Deck', minY: 19.4, tol: 0.03, island: { x0: -40.2, x1: -24.3, z0: -86, z1: -35.6, face: -24.6, snug: true } },
});
