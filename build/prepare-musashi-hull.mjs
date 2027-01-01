// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Musashi, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-musashi-hull.mjs
//
// Writes client/js/render/musashiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Musashi', id: 'musashi', src: 'assets/models/IJN-Musashi-blender.glb',
  credit: 'IJN Musashi, made for Steel Currents', loa: 263, draught: 10.4, deckFallback: 8.4, deckFromAbove: true, mats: { lino: 'strip' }, as: { t155m: 'sec' },
});
