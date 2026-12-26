// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS North Carolina (BB-55) as she left Puget Sound in September 1944: nine 16-inch/45 in
// three triples, twenty 5-inch in ten twins, fifteen quadruple Bofors, one of them on No.3's
// roof, and thirty-six Oerlikons, her tower and two funnels, two catapults on her quarterdeck
// and the crane at her stern.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the Navy's
// outboard profile of her class, a plan of her and her own photographs of 1942 to 1946
// (build/ships/), cut for the game by build/prepare-northcarolina-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './northcarolinaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'northcarolina', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // An all-or-nothing citadel from No.1 barbette to No.3: twelve inches of
  // belt down under her waterline, five and a half of armour deck over it,
  // and the barbettes of her turrets.
  armour: { citadel: [-66, 63], deck: 2.6, foot: -6.0, inset: 0.6, barbette: 5.5 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const northCarolinaSurfaceY = SHIP.surfaceY;
export const buildNorthCarolina = () => SHIP.build();
export const northCarolinaParts = SHIP.parts;
