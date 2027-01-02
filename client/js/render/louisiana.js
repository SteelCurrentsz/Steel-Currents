// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Louisiana (BB-71), the last of the Montanas, ordered in 1940 and never laid down, as
// the end of the 1940s might have finished her: eight 16-inch in four twins, twenty
// 5-inch/54 in ten, eighteen shielded twin 3-inch and forty Oerlikons, a closed bridge, the
// later radars, two catapults and the crane at her stern.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/):
// what she shares with her class off the Navy's general arrangement of it, drawn in 1941.
// She is cut for the game by build/prepare-louisiana-hull.mjs, and put together by
// krissShip.js with her armour and her insides.
import * as D from './louisianaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'louisiana', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skegs stand down where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her belt from her first barbette to her last, her armour deck over it, and her barbettes.
  armour: { citadel: [-82, 74], deck: 3.4, foot: -4.8, inset: 1.6, barbette: 5.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const louisianaSurfaceY = SHIP.surfaceY;
export const buildLouisiana = () => SHIP.build();
export const louisianaParts = SHIP.parts;
