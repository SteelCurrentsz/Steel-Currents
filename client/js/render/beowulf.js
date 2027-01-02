// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// (Remodeled) KMS Beowulf, a large cruiser that was only ever talked of, off five pictures the owner chose: two
// turrets of four 30.5 cm with a pair of fourfold 2 cm in tubs on the roof of each, a wedge of a block before a
// flat-fronted tower, a deep faceted top with a tall hood on it, ball directors on stalks, one broad funnel in a pale
// collar with a lamp in an arched berth either side, a long hangar with a barrel roof.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/beowulf.py), cut for the
// game by build/prepare-beowulf-hull.mjs and put together by krissShip.js. Her Arado is thrown off her catapult
// (seaplaneFits.js).
import * as D from './beowulfHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'beowulf', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  armour: { citadel: [-66, 64], deck: 3.4, foot: -3.2, inset: 0.4, barbette: 5.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const beowulfSurfaceY = SHIP.surfaceY;
export const buildBeowulf = () => SHIP.build();
export const beowulfParts = SHIP.parts;
