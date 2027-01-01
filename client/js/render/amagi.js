// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Amagi, the battlecruiser the Washington Treaty and the Great Kanto earthquake between them
// kept from the sea, as she might have been finished and rebuilt: ten 41 cm/45 in five twins, two
// forward, one abaft her mainmast and two aft, sixteen 14 cm in casemates in her side, eight twin
// 12.7 cm about her bridge and her one swept funnel, and a tower bridge round a thick mast and its legs.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off her design's
// figures, her sister's hull and pictures of models others have made of her
// (build/ships/amagi.py, amagi_bridge.py, amagi_works.py), cut for the game by build/prepare-amagi-hull.mjs, and
// are put together by krissShip.js with her armour and her insides.
import * as D from './amagiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'amagi', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from forward of No.1's barbette to abaft No.5's, her armour deck
  // over it, and the barbettes of her five turrets.
  armour: { citadel: [-75, 71], deck: 2.6, foot: -3.2, inset: 0.6, barbette: 4.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const amagiSurfaceY = SHIP.surfaceY;
export const buildAmagi = () => SHIP.build();
export const amagiParts = SHIP.parts;
