// DONOTREDO: the Des Moines is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Des Moines, drawn from the owner's model of her sister Salem.
//
// The last all-gun heavy cruisers the United States built, and the fastest
// firing: two hundred and eighteen metres, nine 8 in/55 Mk 16 in three triple
// turrets -- A and B forward, B superfiring; C aft -- that loaded their own
// cased rounds at any elevation and fired ten a minute a gun, three times what
// any 8 in before them could. Des Moines was completed in 1948, Salem in
// 1949; both served out the 1950s as flagships of the Sixth Fleet.
//
// Her hull, her bridge, her funnels, her masts, her boats and every gun of
// hers as the class was completed are the model -- "USS Salem (CA-139)" by
// kriss50 (https://skfb.ly/ptKUo), under Creative Commons Attribution 4.0 --
// cut by build/prepare-desmoines-hull.mjs (see build/kriss-hull.mjs) and put
// together by krissShip.js with her armour and her insides, in the Satsuma's
// colours and look.
import * as D from './desmoinesHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'desmoines', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Six inches of belt over her machinery and her magazines, three and a
  // half of armour deck over it, and the barbettes of her turrets.
  armour: { citadel: [-64, 66], deck: 3.4, foot: -2.0, inset: 0.4, barbette: 3.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const desMoinesSurfaceY = SHIP.surfaceY;
export const buildDesMoines = () => SHIP.build();
export const desMoinesParts = SHIP.parts;
