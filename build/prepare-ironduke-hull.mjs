// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Iron Duke (Remodeled), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-ironduke-hull.mjs
//
// Writes client/js/render/irondukeHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Iron Duke', id: 'ironduke', src: 'assets/models/HMS-Iron-Duke-blender.glb',
  credit: 'HMS Iron Duke, made for Steel Currents', loa: 188.1, draught: 8.69, deckFallback: 5.0, deckFromAbove: true, asMade: true, as: { qf4: 'dp' },
});
