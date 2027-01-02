// Yumihari (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Yumihari, a battlecruiser of the game's own, of the Amagi's line: eight 41 cm/45 in four
// twins, fourteen 14 cm in casemates in her side, eight twin 12.7 cm, a tower bridge, one trunked
// funnel whose two uptakes stand astride her deck, and an open deck abaft it for her aeroplanes.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender
// (build/ships/yumihari.py, amagi_bridge.py), cut for the game by
// build/prepare-yumihari-hull.mjs, and are put together by krissShip.js with her armour and her
// insides.
import * as D from './yumihariHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'yumihari', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.1's barbette to No.4's, her armour deck over it, and her barbettes.
  armour: { citadel: [-77, 66], deck: 2.6, foot: -3.2, inset: 0.6, barbette: 4.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const yumihariSurfaceY = SHIP.surfaceY;
export const buildYumihari = () => SHIP.build();
export const yumihariParts = SHIP.parts;
