// (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Mogami, the first of her class, as the heavy cruiser she was re-armed to be in 1939:
// five twin 20.3 cm turrets, four twin 10 cm on round tubs abreast her funnel, four quadruple
// banks of Long Lances behind the openings in her side, a deck for her aeroplanes abaft her
// mainmast with a catapult at either side, ten twin 40 mm and twenty-eight single 25 mm.
//
// Her hull and every gun of hers were modelled in Blender, her bridge, funnel, masts and
// superstructure traced off the owner's pictures of her (build/ships/mogami.py, mogami_up.py), cut for the game by build/prepare-mogami-hull.mjs, and are put together by
// krissShip.js with her armour and her insides.
import * as D from './mogamiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'mogami', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-65, 74], deck: 2.6, foot: -2.6, inset: 0.4, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const mogamiSurfaceY = SHIP.surfaceY;
export const buildMogami = () => SHIP.build();
export const mogamiParts = SHIP.parts;
