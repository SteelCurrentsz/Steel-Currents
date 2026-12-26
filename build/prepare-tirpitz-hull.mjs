// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// KMS Tirpitz, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-tirpitz-hull.mjs
//
// Writes client/js/render/tirpitzHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Tirpitz', id: 'tirpitz', src: 'assets/models/KMS-Tirpitz-blender.glb', out: 'client/js/render/tirpitzHull.data.js',
  credit: 'KMS Tirpitz, made for Steel Currents', loa: 250.5, draught: 9.3, deckFallback: 5.7, deckFromAbove: true,
});
