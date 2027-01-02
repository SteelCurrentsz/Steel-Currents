// Sovetsky Soyuz (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Sovetsky Soyuz, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-soyuz-hull.mjs
//
// Writes client/js/render/soyuzHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Soyuz', id: 'soyuz', src: 'assets/models/SovetskySoyuz-blender.glb',
  credit: 'Sovetsky Soyuz, made for Steel Currents', loa: 269.4, draught: 10.3, deckFallback: 6.3, deckFromAbove: true,
});
