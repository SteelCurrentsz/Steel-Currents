// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Missouri, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-missouri-hull.mjs
//
// Writes client/js/render/missouriHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Missouri', id: 'missouri', src: 'assets/models/USS-Missouri-blender.glb',
  credit: 'USS Missouri, made for Steel Currents', loa: 270.42, draught: 11.0, deckFallback: 6.0, deckFromAbove: true,
});
