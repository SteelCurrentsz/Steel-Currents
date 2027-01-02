// CNS Guangzhou (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Guangzhou, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-guangzhou-hull.mjs
//
// Writes client/js/render/guangzhouHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Guangzhou', id: 'guangzhou', src: 'assets/models/CNS-Guangzhou-blender.glb',
  credit: 'Guangzhou, made for Steel Currents', loa: 154, draught: 6.65, deckFallback: 5, deckFromAbove: true, asMade: true,
});
