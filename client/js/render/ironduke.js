// DONOTREDO: the Iron Duke is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// HMS Iron Duke, Jellicoe's flagship at Jutland, drawn from the owner's
// model of her.
//
// Ten 13.5-inch in five twin turrets on her centreline, twelve 6-inch in
// casemates in her side and two 3-inch high-angle guns.
//
// Her hull, her upperworks and her mountings are the model -- "HMS Iron Duke
// (War Thunder)" by KojfDiscord, under Creative Commons Attribution 4.0 --
// cut by build/prepare-ironduke-hull.mjs (see build/kriss-hull.mjs), and put
// together by krissShip.js with her armour and her insides.
import * as D from './irondukeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'ironduke', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-66, 56], deck: 5.5, foot: -3.0, inset: 0.5, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const irondukeSurfaceY = SHIP.surfaceY;
export const buildIronDuke = () => SHIP.build();
export const irondukeParts = SHIP.parts;
