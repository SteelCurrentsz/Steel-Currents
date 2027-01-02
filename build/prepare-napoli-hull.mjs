// RN Napoli (Remodeled)
// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// RN Napoli, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-napoli-hull.mjs
//
// Writes client/js/render/napoliHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Napoli', id: 'napoli', src: 'assets/models/RN-Napoli-blender.glb',
  credit: 'RN Napoli, made for Steel Currents', loa: 213, draught: 6.3, deckFallback: 6.2, deckFromAbove: true,
});
