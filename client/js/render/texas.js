// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Texas, the last of the dreadnoughts, as she was in 1945: ten 14-inch in five twins, six 5-inch/51 in the
// sponsons of her casemates, ten 3-inch/50, ten quadruple Bofors and forty-four Oerlikons, one tripod over a stack
// of chevroned bridges, a tall round funnel, the many-windowed control tower abaft it, a catapult on her third turret.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/texas.py,
// usn_std.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-texas-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './texasHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'texas', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-66, 60], deck: 4.6, foot: -2.8, inset: 0.6, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const texasSurfaceY = SHIP.surfaceY;
export const buildTexas = () => SHIP.build();
export const texasParts = SHIP.parts;
