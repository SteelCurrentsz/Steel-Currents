// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Suzuya, the third of the Mogami class, while she was still a light cruiser: her triple
// 15.5 cm guns, twelve of them here in four turrets as the owner asked, four twin 12.7 cm on
// their shelves, four quadruple banks of Long Lances behind the openings in her side, a deck
// for her aeroplanes abaft her mainmast with a catapult at either side, and the war's fifty-four
// barrels of 25 mm.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the photographs
// of her on her trials in 1935, from the side and from the air, the one of her at anchor in
// 1939, and those of her sisters Mogami and Kumano (build/ships/suzuya.py), cut for the game by
// build/prepare-suzuya-hull.mjs, and are put together by krissShip.js with her armour and her
// insides.
import * as D from './suzuyaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'suzuya', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-65, 62], deck: 2.6, foot: -2.6, inset: 0.4, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const suzuyaSurfaceY = SHIP.surfaceY;
export const buildSuzuya = () => SHIP.build();
export const suzuyaParts = SHIP.parts;
