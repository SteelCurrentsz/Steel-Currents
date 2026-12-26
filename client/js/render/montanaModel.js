// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Montana (BB-67), ordered in 1940 and never laid down: twelve 16-inch in four
// triples, twenty 5-inch/54 in ten twins, eighteen quadruple Bofors and forty Oerlikons,
// two funnels, two catapults and the crane at her stern.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the Navy's
// general arrangement of her class, drawn in 1941 (build/ships/), cut for the game by
// build/prepare-montana-hull.mjs, and are put together by krissShip.js with her armour
// and her insides.
import * as D from './montanaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'montana', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skegs stand down where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her belt from her first barbette to her last, her armour deck over it, and her barbettes.
  armour: { citadel: [-82, 74], deck: 3.4, foot: -4.8, inset: 1.6, barbette: 6.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const montanaSurfaceY = SHIP.surfaceY;
export const buildMontanaModel = () => SHIP.build();
export const montanaParts = SHIP.parts;
