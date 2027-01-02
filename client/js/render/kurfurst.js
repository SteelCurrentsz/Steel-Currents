// Großer Kurfürst (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Großer Kurfürst, the last and largest of the H-class studies that could have been
// built, the H-41: twelve 42 cm in four triple turrets on two hundred and eighty-two metres,
// a battleship Germany drew and never laid down.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/kurfurst.py) off the design of 1939, cut for it by
// build/prepare-kurfurst-hull.mjs, and are put together by krissShip.js with her armour and
// her insides. Her Arados are thrown off the catapult abaft her after turret (seaplaneFits.js).
import * as D from './kurfurstHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'kurfurst', data: D,
  // In the Satsuma's colours and her look, clean plate (the owner's word).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudders and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-92, 80], deck: 5.5, foot: -4.6, inset: 0.5, barbette: 6.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kurfurstSurfaceY = SHIP.surfaceY;
export const buildKurfurst = () => SHIP.build();
export const kurfurstParts = SHIP.parts;
