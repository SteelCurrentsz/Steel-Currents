// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Fletcher (DD-445), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-fletcher-hull.mjs
//
// Writes client/js/render/fletcherHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Fletcher', id: 'fletcher', src: 'assets/models/USS-Fletcher-blender.glb',
  credit: 'USS Fletcher, made for Steel Currents', loa: 114.862, draught: 4.86, deckFallback: 4.1, deckFromAbove: true,
});
