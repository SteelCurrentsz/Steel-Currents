// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Puerto Rico (CB-5), ordered with the Alaskas in 1940 and never laid down: twelve
// 12-inch in four triples, sixteen 5-inch/38 in eight twins, eight quadruple Bofors, two
// funnels, two catapults and the crane at her stern.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the General
// Board's preliminary design CA2-D of January 1940, finished as the Alaskas were in 1944
// (build/ships/), cut for the game by build/prepare-puertorico-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './puertoricoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'puertorico', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skegs stand down where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her belt from her first barbette to her last, her armour deck over it, and her barbettes.
  armour: { citadel: [-76, 74], deck: 2.6, foot: -4.0, inset: 1.4, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const puertoricoSurfaceY = SHIP.surfaceY;
export const buildPuertoRico = () => SHIP.build();
export const puertoricoParts = SHIP.parts;
