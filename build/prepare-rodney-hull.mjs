// (Remodeled) 2 Jan 2027. A mark for these files only, never shown in the game.
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Rodney, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-rodney-hull.mjs
//
// Writes client/js/render/rodneyHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Rodney', id: 'rodney', src: 'assets/models/HMS-Rodney-blender.glb',
  credit: 'HMS Rodney, made for Steel Currents', loa: 216.4, draught: 9.45, deckFallback: 6.0, deckFromAbove: true, mats: { lino: 'strip' },
});
