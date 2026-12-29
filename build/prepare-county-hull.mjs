// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The County, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-county-hull.mjs
//
// Writes client/js/render/countyHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'County', id: 'county', src: 'assets/models/HMS-Sussex-blender.glb',
  credit: 'HMS County, made for Steel Currents', loa: 192.9, draught: 6.2, deckFallback: 7.5, deckFromAbove: true,
});
