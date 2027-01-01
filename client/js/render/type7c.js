// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Type VIIC, the workhorse of the Battle of the Atlantic: sixty-seven metres of her, two hulls -- a pressure
// hull and the free-flooding casing and saddle tanks round it -- a tower with the Wintergarten abaft it, four bow
// tubes and one stern tube. She stands as she was late in the war, her deck gun landed, a 2 cm on her Wintergarten.
//
// Her hull, her casing, her tower and her gun were modelled in Blender (build/ships/type7c.py, type7.py), cut for the
// game by build/prepare-type7c-hull.mjs, and are put together by krissShip.js. Her tubes are in her hull; she dives as
// every boat here does (see scene.js), and her periscopes come up out of her tower (scopemasts.js).
import * as D from './type7cHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'type7c', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-26, 24], deck: 0.6, foot: -3.6, inset: 0.5, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const type7cSurfaceY = SHIP.surfaceY;
export const buildType7c = () => SHIP.build();
export const type7cParts = SHIP.parts;
