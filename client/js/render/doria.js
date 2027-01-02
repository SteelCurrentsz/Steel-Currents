// Andrea Doria (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// RN Andrea Doria, a dreadnought of 1916 rebuilt from the keel up between 1937 and 1940: ten
// 320 mm in two triples and two twins, twelve 135 mm in four triples round the foot of her
// tower, and ten 90 mm in stabilised houses. She sailed for Malta on 9 September 1943 and served
// until 1956.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the US Navy's
// recognition plate of her class of 1943 and photographs of her and her sister
// (build/ships/doria.py, her upperworks traced off the owner's pictures in doria_up.py), cut for the game by build/prepare-doria-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './doriaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'doria', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her belt from No.4's barbette to No.1's, her armour deck over it, and her barbettes.
  armour: { citadel: [-64, 47], deck: 3.9, foot: -2.0, inset: 0.6, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const doriaSurfaceY = SHIP.surfaceY;
export const buildDoria = () => SHIP.build();
export const doriaParts = SHIP.parts;
