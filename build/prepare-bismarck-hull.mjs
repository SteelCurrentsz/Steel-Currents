// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// KMS Bismarck, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-bismarck-hull.mjs
//
// Writes client/js/render/bismarckHull.data.js, which is committed.
import { cutShip, GERMAN } from './ships/prepare.mjs';

await cutShip({
  name: 'Bismarck', id: 'bismarck', src: 'assets/models/KMS-Bismarck-blender.glb', out: 'client/js/render/bismarckHull.data.js',
  credit: 'KMS Bismarck, made for Steel Currents', loa: 250.5, draught: 9.3, deckFallback: 5.7, deckFromAbove: true, colours: GERMAN,
});
