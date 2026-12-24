// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Pensacola (CA-24), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-pensacola-hull.mjs
//
// Writes client/js/render/pensacolaHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Pensacola', id: 'pensacola', src: 'assets/models/USS-Pensacola-blender.glb',
  credit: 'USS Pensacola, made for Steel Currents', loa: 178.52, draught: 5.95, deckFallback: 4.9, deckFromAbove: true,
});
