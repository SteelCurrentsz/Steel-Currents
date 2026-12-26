// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Tone, the scouting cruiser of 1938, as she was in 1944 and 1945: all four of her twin
// 20.3 cm turrets ahead of her bridge, the whole of her after part a deck for her aeroplanes
// with a catapult at either side, four twin 12.7 cm on sponsons, four triple banks of Long
// Lances behind the openings in her side, sixty-two barrels of 25 mm.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the photograph
// of her at anchor in 1942, the one of her taking in oil in 1944, the US Navy's of her sunk
// at Kure in 1945, and her published sizes (build/ships/tone.py), cut for the game by
// build/prepare-tone-hull.mjs, and are put together by krissShip.js with her armour and her
// insides.
import * as D from './toneHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tone', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-52, 72], deck: 2.6, foot: -2.6, inset: 0.4, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const toneSurfaceY = SHIP.surfaceY;
export const buildTone = () => SHIP.build();
export const toneParts = SHIP.parts;
