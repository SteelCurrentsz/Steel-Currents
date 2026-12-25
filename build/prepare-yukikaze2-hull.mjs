// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Yukikaze, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-yukikaze2-hull.mjs
//
// Writes client/js/render/yukikaze2Hull.data.js, which is committed. (yukikazeHull.* is the
// owner's older sculpt of her, whose 12.7 cm twin the Satsuma still carries.)
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Yukikaze', id: 'yukikaze', src: 'assets/models/IJN-Yukikaze-blender.glb',
  credit: 'IJN Yukikaze, made for Steel Currents', loa: 118.5, draught: 3.76, deckFallback: 2.8, deckFromAbove: true, asMade: true,
  script: 'build/prepare-yukikaze2-hull.mjs', out: 'client/js/render/yukikaze2Hull.data.js',
});
