// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Agincourt (Remodeled), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-agincourt-hull.mjs
//
// Writes client/js/render/agincourtHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Agincourt', id: 'agincourt', src: 'assets/models/HMS-Agincourt-blender.glb',
  credit: 'HMS Agincourt, made for Steel Currents', loa: 204.7, draught: 8.2, deckFallback: 5.6, deckFromAbove: true, asMade: true, mats: { green: 'canvas', sail: 'canvas' },
});
