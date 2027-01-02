// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Z-57, a destroyer of the Type 1944 as she would have been finished: four twin 12.8 cm that could look
// up at an aeroplane, a twin 5.5 cm in a drum before her bridge, 3.7 and 3 cm in tubs down both sides, one
// bank of tubes between two broad bare funnels, and a director with a dish aerial at either end of her.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/z57.py,
// zerstoerer.py), cut for the game by build/prepare-z57-hull.mjs, and are put together by krissShip.js
// with her insides.
import * as D from './z57Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'z57', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-26, 22], deck: 1.6, foot: -2.4, inset: 0.3 },
  // Her depth charge gear is the model's own.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const z57SurfaceY = SHIP.surfaceY;
export const buildZ57 = () => SHIP.build();
export const z57Parts = SHIP.parts;
export const z57Charges = SHIP.charges;
