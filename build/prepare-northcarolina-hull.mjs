// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS North Carolina (BB-55), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-northcarolina-hull.mjs
//
// Writes client/js/render/northcarolinaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'North Carolina', id: 'northcarolina', src: 'assets/models/USS-North-Carolina-blender.glb',
  credit: 'USS North Carolina, made for Steel Currents', loa: 222.1, draught: 9.62, deckFallback: 6.0, deckFromAbove: true,
});
