// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS U-class III, one of the Royal Navy's small boats of the third group: fifty-eight metres, a bluff round bow with
// four tubes inside her pressure hull, her tower aft of her middle with the shafts of her periscopes standing in it,
// the 3-inch on its flared bandstand before it, and diesel-electric drive that made her nearly as quick under the sea
// as on it.
//
// Her hull, her casing, her tower and her gun were modelled in Blender (build/ships/uclass3.py, type7.py), cut for the
// game by build/prepare-uclass3-hull.mjs, and are put together by krissShip.js. Her tubes are in her hull; she dives as
// every boat here does (see scene.js), and her periscopes come up out of her tower (scopemasts.js).
import * as D from './uclass3Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'uclass3', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-22, 22], deck: 0.6, foot: -3.6, inset: 0.5, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const uclass3SurfaceY = SHIP.surfaceY;
export const buildUclass3 = () => SHIP.build();
export const uclass3Parts = SHIP.parts;
