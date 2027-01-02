// FS Charles de Gaulle (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Charles de Gaulle, made for the game in Blender (build/ships/), cut for
// it: her flight deck's plate taken up and its outline kept, for
// supercarrier.js to lay her painted deck (build/ships/cdg_deck.py) with her
// two lifts in it.
//
//   node --max-old-space-size=8000 build/prepare-cdg-hull.mjs
//
// Writes client/js/render/cdgHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Charles de Gaulle', id: 'cdg', src: 'assets/models/FS-Charles-de-Gaulle-blender.glb',
  credit: 'FS Charles de Gaulle, made for Steel Currents', loa: 261.5, draught: 9.4, asMade: true, deckFallback: 12.6, seaLit: { ny: -0.12, y: [0.4, 17], out: 4 },
  carrier: { deck: 'Flight_Deck', minY: 17.9, tol: 0.03, island: { x0: -27, x1: -10.5, z0: 8, z1: 57.5, face: -10.9, snug: true } },
});
