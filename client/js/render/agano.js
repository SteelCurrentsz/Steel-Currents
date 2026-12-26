// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Agano, first of the four light cruisers built to lead the destroyer flotillas: six 15.2 cm in three
// twins, two twin 7.6 cm high-angle, eight 61 cm tubes on her centreline and, by 1944, her decks crowded
// with 25 mm. Torpedoed by the submarine Skate north of Truk in February 1944.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/agano.py,
// agano_bridge.py), cut for the game by build/prepare-agano-hull.mjs, and are put together by
// krissShip.js with her armour and her insides.
import * as D from './aganoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'agano', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-50, 48], deck: 1.6, foot: -2.2, inset: 0.4, barbette: 2.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const aganoSurfaceY = SHIP.surfaceY;
export const buildAgano = () => SHIP.build();
export const aganoParts = SHIP.parts;
