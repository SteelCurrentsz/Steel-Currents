// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Furutaka, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-furutaka-hull.mjs
//
// Writes client/js/render/furutakaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Furutaka', id: 'furutaka', src: 'assets/models/IJN-Furutaka-blender.glb',
  credit: 'IJN Furutaka, made for Steel Currents', loa: 185.17, draught: 5.61, deckFallback: 5, deckFromAbove: true,
});
