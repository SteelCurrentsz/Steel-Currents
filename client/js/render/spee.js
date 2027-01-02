// Admiral Graf Spee (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Admiral Graf Spee as she sailed in August 1939, the Panzerschiff of the River Plate: two triple 28 cm,
// eight 15 cm in shields, her flat-sided tower with its wings and the hood of her great rangefinder on top,
// her lamps on the platform round her funnel, her catapult abaft it.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/panzer.py), cut for the
// game by build/prepare-spee-hull.mjs and put together by krissShip.js. Her Arado is thrown off her catapult
// (seaplaneFits.js). Her sister the Admiral Scheer, with turrets and flak of her own, is scheer.js.
import * as D from './speeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'spee', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-48, 54], deck: 2.6, foot: -2.6, inset: 0.4, barbette: 4.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const speeSurfaceY = SHIP.surfaceY;
export const buildSpee = () => SHIP.build();
export const speeParts = SHIP.parts;
