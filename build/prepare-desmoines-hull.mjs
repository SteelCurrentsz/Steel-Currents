// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Des Moines, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-desmoines-hull.mjs
//
// Writes client/js/render/desmoinesHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Des Moines', id: 'desmoines', src: 'assets/models/USS-Des-Moines-blender.glb',
  credit: 'USS Des Moines, made for Steel Currents', loa: 218.4, draught: 7.0, deckFallback: 7.2,
});
