// (Remodeled) 2 Jan 2027. A mark for these files only, never shown in the game.
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Renown, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-renown-hull.mjs
//
// Writes client/js/render/renownHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Renown', id: 'renown', src: 'assets/models/HMS-Renown-blender.glb',
  credit: 'HMS Renown, made for Steel Currents', loa: 242.2, draught: 8.2, deckFallback: 5.0, deckFromAbove: true, mats: { lino: 'strip' }, asMade: true,
  as: { qf45: 'sec' },
});
