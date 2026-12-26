// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// RN Trento, Italy's first treaty cruiser, as she fought in 1940 and 1941: eight 203 mm in
// four twins and twelve 100 mm on a fast, lightly protected hull. Lost to a submarine's
// torpedoes on 15 June 1942.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the US Navy's
// recognition plate of her sister the Trieste and photographs of the two of them
// (build/ships/trento.py), cut for the game by build/prepare-trento-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './trentoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'trento', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from her after turret to her fore one, her armour deck over it, and her barbettes.
  armour: { citadel: [-59, 54], deck: 3.4, foot: -1.7, inset: 0.5, barbette: 2.5 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const trentoSurfaceY = SHIP.surfaceY;
export const buildTrento = () => SHIP.build();
export const trentoParts = SHIP.parts;
