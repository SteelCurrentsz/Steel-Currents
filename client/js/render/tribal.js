// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Tribal, drawn as the Cossack was in 1938: the Royal Navy's answer to the big destroyers of Japan and Italy.
// Four twin 4.7-inch in broad gunhouses, one quadruple bank of 21-inch tubes, a quadruple pom-pom on a platform of
// its own before her tripod mainmast, two quadruple 0.5-inch between her funnels with her searchlight, and a tall
// bridge with her director and her rangefinder stepped up abaft it.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/tribal.py, rndd.py), cut
// for the game by build/prepare-tribal-hull.mjs, and are put together by krissShip.js with her splinter plating
// and her insides.
import * as D from './tribalHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tribal', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-24, 18], deck: 1.5, foot: -2.3, inset: 0.3 },
  // Her depth charge gear is the model's own.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tribalSurfaceY = SHIP.surfaceY;
export const buildTribal = () => SHIP.build();
export const tribalParts = SHIP.parts;
export const tribalCharges = SHIP.charges;
