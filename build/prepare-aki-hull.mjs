// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Aki, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-aki-hull.mjs
//
// Writes client/js/render/akiHull.data.js, which is committed.
import { cutShip, PAINTS } from './ships/prepare.mjs';

// The linoleum of her flight deck, as on the Hyuga's.
const paints = { ...PAINTS, tan: 0x7a7360 };

await cutShip({
  name: 'Aki', id: 'aki', src: 'assets/models/IJN-Aki-blender.glb',
  credit: 'IJN Aki, made for Steel Currents', loa: 263, draught: 10.4, deckFallback: 8.4, deckFromAbove: true,
  paints, mats: { tan: 'tan' },
  // Her 10 cm are light guns of hers, not her main battery as the Akizuki's are.
  as: { t100: 'ha100' },
});
