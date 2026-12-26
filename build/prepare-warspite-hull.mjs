// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// HMS Warspite, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-warspite-hull.mjs
//
// Writes client/js/render/warspiteHull.data.js, which is committed.
import { cutShip } from './ships/prepare.mjs';

await cutShip({
  name: 'Warspite', id: 'warspite', src: 'assets/models/HMS-Warspite-blender.glb',
  credit: 'HMS Warspite, made for Steel Currents', loa: 195.0, draught: 9.1, deckFallback: 5.0, deckFromAbove: true, asMade: true,
  as: { qf4: 'dp' },
});
