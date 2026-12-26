// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Nevada (BB-36) as she fought in 1944, raised at Pearl Harbor and rebuilt: ten 14-inch
// in a triple and a twin at either end, sixteen 5-inch/38 in eight twins, eight quadruple
// Bofors and her Oerlikons, one funnel between two tripods, a catapult and a crane aft.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the Navy's
// booklet of general plans of her as rebuilt and her photographs of 1944 (build/ships/),
// cut for the game by build/prepare-nevada-hull.mjs, and are put together by krissShip.js
// with her armour and her insides.
import * as D from './nevadaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'nevada', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-58, 56], deck: 3.4, foot: -3.4, inset: 0.9, barbette: 4.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const nevadaSurfaceY = SHIP.surfaceY;
export const buildNevada = () => SHIP.build();
export const nevadaParts = SHIP.parts;
