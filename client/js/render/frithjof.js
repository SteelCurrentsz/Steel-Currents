// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// (Remodeled) KMS Frithjof, a large cruiser that was only ever talked of, off five pictures the owner chose: three
// triple 28 cm, a twin 5.5 cm in a tub on the roofs of Bruno and Caesar, a fourfold 3 cm on each 15 cm turret, a tall
// flat-walled block before a smooth oval tower, ball directors on stalks, one funnel under a slanted cap, a long
// hangar with her catapult on its barrel roof, and a tripod mainmast.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/frithjof.py), cut for the
// game by build/prepare-frithjof-hull.mjs and put together by krissShip.js. Her Arado is thrown off her catapult
// (seaplaneFits.js).
import * as D from './frithjofHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'frithjof', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  armour: { citadel: [-76, 70], deck: 2.8, foot: -2.6, inset: 0.5, barbette: 5.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const frithjofSurfaceY = SHIP.surfaceY;
export const buildFrithjof = () => SHIP.build();
export const frithjofParts = SHIP.parts;
