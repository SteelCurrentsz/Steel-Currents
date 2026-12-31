// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Tribal, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-tribal-hull.mjs
//
// Writes client/js/render/tribalHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Tribal', id: 'tribal', src: 'assets/models/HMS-Cossack-blender.glb',
  credit: 'HMS Tribal, made for Steel Currents', loa: 114.9, draught: 3.96, deckFallback: 2.55, deckFromAbove: true,
});
