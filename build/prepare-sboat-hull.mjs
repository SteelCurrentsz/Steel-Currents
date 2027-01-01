// Cuts the S-100 for the game out of the model made of her in Blender (build/ships/sboat.py):
// her hull, bridge and fittings as one mesh, and each of her three guns apart, to turn.
//
//   python3 build/ships/run.py sboat assets/models/S-100-blender.glb
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-sboat-hull.mjs
// Writes client/js/render/sboatHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'S-100', id: 'sboat', src: 'assets/models/S-100-blender.glb',
  credit: 'S-100, made for Steel Currents', loa: 34.94, draught: 1.67, deckFallback: 1.7, deckFromAbove: true,
  // A small boat: sealed along her bottom alone, and finer.
  edgeSeal: { y: [-2, 0.4], tol: 0.012, snap: 0.006 },
});
