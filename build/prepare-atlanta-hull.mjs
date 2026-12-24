// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Atlanta (CL-51), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-atlanta-hull.mjs
//
// Writes client/js/render/atlantaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Atlanta', id: 'atlanta', src: 'assets/models/USS-Atlanta-blender.glb',
  credit: 'USS Atlanta, made for Steel Currents', loa: 165.09, draught: 6.405, deckFallback: 4.4, deckFromAbove: true,
});
