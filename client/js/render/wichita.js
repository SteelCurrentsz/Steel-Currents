// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Wichita (CA-45) as she fought in the Pacific in 1944 and 1945: nine 8-inch in three
// triples, eight 5-inch/38 in single mounts, four of them shut in and four open in her waist,
// four quadruple Bofors, four twins and her Oerlikons, two round funnels, her catapults and
// her hangar aft.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the Navy's
// booklet of general plans of USS Phoenix, whose hull she shares, and her own photographs of
// 1940 to 1944 (build/ships/), cut for the game by build/prepare-wichita-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './wichitaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'wichita', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-50, 48], deck: 2.4, foot: -1.6, inset: 0.6, barbette: 3.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const wichitaSurfaceY = SHIP.surfaceY;
export const buildWichita = () => SHIP.build();
export const wichitaParts = SHIP.parts;
