// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// The Type VIIC/41, made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-type7c41-hull.mjs
//
// Writes client/js/render/type7c41Hull.data.js, which is committed.
import { cutShip, PAINTS } from './ships/prepare.mjs';

// Her sides in the Satsuma's greys, and what an aeroplane could look down on all but black, as the boats' own were.
const paints = { ...PAINTS, deck: 0x34373b, slate: 0x3a3d42 };

await cutShip({
  name: 'Type VIIC/41', id: 'type7c41', src: 'assets/models/KMS-Type-VIIC41-blender.glb',
  credit: 'KMS Type VIIC/41, made for Steel Currents', loa: 67.0, draught: 4.74, deckFallback: 1.6, deckFromAbove: true,
  paints, mats: { slate: 'slate' },
  // Her shell is one piece up to her deck: the search for open edges stops short of her casing's slats.
  edgeSeal: { y: [-14, 0.4] },
});
