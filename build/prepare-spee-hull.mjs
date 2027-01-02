// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Admiral Graf Spee, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-spee-hull.mjs
//
// Writes client/js/render/speeHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Admiral Graf Spee', id: 'spee', src: 'assets/models/KMS-Admiral-Graf-Spee-blender.glb',
  credit: 'KMS Admiral Graf Spee, made for Steel Currents', loa: 186, draught: 7.95, deckFallback: 4.9, deckFromAbove: true,
});
