// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The H-Class, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-hclass-hull.mjs
//
// Writes client/js/render/hclassHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'H-Class', id: 'hclass', src: 'assets/models/HMS-Harvester-blender.glb',
  credit: 'HMS H-Class, made for Steel Currents', loa: 98.45, draught: 3.78, deckFallback: 2.45, deckFromAbove: true,
});
