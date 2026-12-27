// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Victory, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-victory-hull.mjs
//
// Writes client/js/render/victoryHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Victory', id: 'victory', src: 'assets/models/SS-Victory-blender.glb',
  credit: 'SS Victory, made for Steel Currents', loa: 138.8, draught: 8.7, deckFallback: 4.3, deckFromAbove: true, asMade: true,
});
