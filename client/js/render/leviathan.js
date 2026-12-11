// DONOTREDO: the Leviathan is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// The super heavy cruiser HMS Leviathan, drawn from the owner's model of her.
//
// A British cruiser built big, armed as the owner asked: sixteen 8 in in four
// quadruple turrets -- A and B forward, B superfiring; X superfiring over Y
// aft -- twelve 6 in dual-purpose in six twins, one superfiring over B, one
// over X and two a side abreast her funnels, eight 76 mm dual-purpose
// singles, four a side, and two quadruple banks of 21 in tubes in the bays
// in her sides abaft her after funnel; seven inches of belt.
//
// Her hull, her upperworks and every gun of hers are the model -- "British
// Super Heavy Cruiser Leviathan" by 全斗焕, under Creative Commons Attribution
// 4.0 -- cut by build/prepare-leviathan-hull.mjs (see build/kriss-hull.mjs),
// and put together by krissShip.js with her armour and her insides.
import * as D from './leviathanHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'leviathan', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Seven inches of belt from A's barbette to Y's, three metres of it under
  // her waterline; her armour deck at the top of it.
  armour: { citadel: [-64, 67], deck: 3.0, foot: -3.0, inset: 0.4, barbette: 4.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = 7.3;
export const leviathanSurfaceY = SHIP.surfaceY;
export const buildLeviathan = () => SHIP.build();
export const leviathanParts = () => SHIP.parts();
export const SHIP_LEVIATHAN = SHIP;
