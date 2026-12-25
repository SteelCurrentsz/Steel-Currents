// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// KMS Großer Kurfürst, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-kurfurst-hull.mjs
//
// Writes client/js/render/kurfurstHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Großer Kurfürst', id: 'kurfurst', src: 'assets/models/KMS-Grosser-Kurfuerst-blender.glb',
  credit: 'KMS Großer Kurfürst, made for Steel Currents', loa: 282, draught: 11.1, deckFallback: 6.2, deckFromAbove: true,
});
