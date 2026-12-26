// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Aoba, Mikawa's flagship at Savo Island, as she came back to sea in 1944: six 20.3 cm in
// three twins, four 12 cm high-angle singles on the shelves in her sides, two quadruple banks
// of Long Lances under her aircraft deck, thirty-five barrels of 25 mm, and her air and
// surface search sets on a foremast of three legs.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the US Navy's
// photographs of her lying at Kure in October 1945, a wartime picture of her under way, the
// US Navy's plate of her of 1942 and her published sizes (build/ships/aoba.py), cut for the
// game by build/prepare-aoba-hull.mjs, and are put together by krissShip.js with her armour
// and her insides.
import * as D from './aobaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'aoba', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-59, 62], deck: 2.6, foot: -2.4, inset: 0.5, barbette: 2.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const aobaSurfaceY = SHIP.surfaceY;
export const buildAoba = () => SHIP.build();
export const aobaParts = SHIP.parts;
