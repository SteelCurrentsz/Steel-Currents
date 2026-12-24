// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Fargo (CL-106), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-fargo-hull.mjs
//
// Writes client/js/render/fargoHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Fargo', id: 'fargo', src: 'assets/models/USS-Fargo-blender.glb',
  credit: 'USS Fargo, made for Steel Currents', loa: 186.17, draught: 7.3, deckFallback: 5.8, deckFromAbove: true,
});
