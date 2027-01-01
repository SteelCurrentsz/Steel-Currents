// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Hyuga, the battlecarrier: the Ise's sister as rebuilt in 1943, her two after turrets taken
// off and a hangar and a flight deck built over her quarter in their place, her aircraft thrown off
// two catapults abreast No.4 turret. Eight 35.6 cm in four twins, eight twin 12.7 cm, and 25 mm and
// rocket launchers along galleries either side of her flight deck.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off published accounts,
// photographs and pictures of models of the two sisters (build/ships/hyuga.py, hyuga_bridge.py),
// cut for the game by build/prepare-hyuga-hull.mjs, and are put together by krissShip.js with her
// armour and her insides.
import * as D from './hyugaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'hyuga', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from forward of No.1's barbette to abaft No.4's, her armour deck over it, and the
  // barbettes of her four turrets.
  armour: { citadel: [-30, 66], deck: 2.6, foot: -3.2, inset: 0.6, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hyugaSurfaceY = SHIP.surfaceY;
export const buildHyuga = () => SHIP.build();
export const hyugaParts = SHIP.parts;
