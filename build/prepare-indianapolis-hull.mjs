// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Indianapolis, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-indianapolis-hull.mjs
//
// Writes client/js/render/indianapolisHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Indianapolis', id: 'indianapolis', src: 'assets/models/USS-Indianapolis-blender.glb',
  credit: 'USS Indianapolis, made for Steel Currents', loa: 185.9, draught: 6.4, deckFallback: 5.6,
});
