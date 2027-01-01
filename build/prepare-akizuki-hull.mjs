// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// IJN Akizuki, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-akizuki-hull.mjs
//
// Writes client/js/render/akizukiHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Akizuki', id: 'akizuki', src: 'assets/models/IJN-Akizuki-blender.glb',
  credit: 'IJN Akizuki, made for Steel Currents', loa: 134.2, draught: 4.15, deckFallback: 3, deckFromAbove: true, asMade: true,
});
