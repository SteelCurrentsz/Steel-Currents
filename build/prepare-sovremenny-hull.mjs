// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Sovremenny, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-sovremenny-hull.mjs
//
// Writes client/js/render/sovremennyHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Sovremenny', id: 'sovremenny', src: 'assets/models/Sovremenny-blender.glb',
  credit: 'Sovremenny, made for Steel Currents', loa: 156.5, draught: 8.25, deckFallback: 5, deckFromAbove: true, asMade: true,
});
