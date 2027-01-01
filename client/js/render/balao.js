// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Balao (SS-285), the name boat of the largest class of American submarines: ninety-five
// metres, a pressure hull of thicker steel than the Gatos' for four hundred feet, six tubes
// forward and four aft, and the patrols that emptied Japan's sea lanes. She is drawn as she
// came home from them early in 1945: her fairwater cut down to an open bridge between two
// round gun platforms, a 5-inch on her casing forward of it and an Oerlikon at each end.
//
// Her hull, her casing, her fairwater and every gun of hers were modelled in Blender off the
// Navy's booklets of general plans of two of her sisters and her own photographs of 1944 and
// 1945 (build/ships/balao.py), cut for the game by build/prepare-balao-hull.mjs, and are put
// together by krissShip.js. Her tubes are in her hull; she dives as every boat here does (see
// scene.js), and her periscopes come up out of her shears (scopemasts.js).
import * as D from './balaoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'balao', data: D,
  // In the Satsuma's greys and her look at full strength (satsumaLook.js); her deck near black.
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her pressure hull, from her forward torpedo room to her after one.
  armour: { citadel: [-38, 36], deck: 0.8, foot: -4.2, inset: 0.6, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const balaoSurfaceY = SHIP.surfaceY;
export const buildBalao = () => SHIP.build();
export const balaoParts = SHIP.parts;
