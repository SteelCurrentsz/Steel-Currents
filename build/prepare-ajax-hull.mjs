// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Ajax, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-ajax-hull.mjs
//
// Writes client/js/render/ajaxHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Ajax', id: 'ajax', src: 'assets/models/HMS-Ajax-blender.glb',
  credit: 'HMS Ajax, made for Steel Currents', loa: 169, draught: 5.8, deckFallback: 3.85, deckFromAbove: true,
});
