// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The U-class III, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-uclass3-hull.mjs
//
// Writes client/js/render/uclass3Hull.data.js, which is committed.
import { cutShip, PAINTS } from './ships/prepare.mjs';

// Her sides in the Satsuma's greys, and what an aeroplane could look down on all but black, as the boats' own were.
const paints = { ...PAINTS, deck: 0x34373b, slate: 0x3a3d42 };

await cutShip({
  name: 'U-class III', id: 'uclass3', src: 'assets/models/HMS-U-class-III-blender.glb',
  credit: 'HMS U-class III, made for Steel Currents', loa: 58.2, draught: 4.6, deckFallback: 1.5, deckFromAbove: true,
  paints, mats: { slate: 'slate' },
  edgeSeal: { y: [-14, 0.4] },
});
