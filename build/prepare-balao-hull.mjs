// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// USS Balao (SS-285), made for the game in Blender (build/ships/), cut for it.
//
//   node build/prepare-balao-hull.mjs
//
// Writes client/js/render/balaoHull.data.js, which is committed.
import { cutShip, PAINTS } from './ships/prepare.mjs';

// The fleet boats' Measure 32/3SS-B: her sides in the Satsuma's greys, and everything a
// patrol plane could look down on all but black.
const paints = { ...PAINTS, deck: 0x34373b, slate: 0x3a3d42 };

await cutShip({
  name: 'Balao', id: 'balao', src: 'assets/models/USS-Balao-blender.glb',
  credit: 'USS Balao, made for Steel Currents', loa: 95.0, draught: 5.1, deckFallback: 2.0, deckFromAbove: true,
  paints, mats: { slate: 'slate' },
  // Her shell is one piece up to her deck: the search for open edges stops short of her planking's slats.
  edgeSeal: { y: [-14, 1.2] },
});
