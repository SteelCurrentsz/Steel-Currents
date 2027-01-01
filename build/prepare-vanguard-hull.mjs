// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Vanguard, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-vanguard-hull.mjs
//
// Writes client/js/render/vanguardHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Vanguard', id: 'vanguard', src: 'assets/models/HMS-Vanguard-blender.glb',
  credit: 'HMS Vanguard, made for Steel Currents', loa: 248.15, draught: 9.5, deckFallback: 6.5, deckFromAbove: true, asMade: true,
});
