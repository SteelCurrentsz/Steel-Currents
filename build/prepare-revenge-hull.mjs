// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// (Remodeled) The Revenge, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-revenge-hull.mjs
//
// Writes client/js/render/revengeHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Revenge', id: 'revenge', src: 'assets/models/HMS-Revenge-blender.glb',
  credit: 'HMS Revenge, made for Steel Currents', loa: 190.3, draught: 9.1, deckFallback: 5.2, deckFromAbove: true,
  as: { qf4: 'dp' },
});
