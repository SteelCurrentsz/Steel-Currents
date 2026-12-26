// DONOTREDO: the Brooklyn is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// USS Brooklyn, drawn from the owner's model of her.
//
// The first of the American "six-inch cruisers", laid down under the London
// Treaty's tonnage when the Mogamis' fifteen 6.1 in guns had to be answered:
// a hundred and eighty-five metres, fifteen 6"/47 in five triple turrets --
// three forward, No.2 superfiring over No.1 and No.3 down on her main deck
// abaft it, stowed facing astern; No.4 superfiring over No.5 aft -- a flush
// deck, a hangar under her quarterdeck, and thirty-two and a half knots. She
// fought from the North Atlantic convoys to Sicily, Salerno, Anzio and the
// landings in southern France.
//
// Her hull, her bridge, her funnels, her masts, her hangar, her crane, her
// turrets, her Bofors quads and twelve of her Oerlikons are the model --
// "USS Brooklyn" by kriss50 (https://skfb.ly/ptOVJ), under Creative Commons
// Attribution 4.0 -- cut by build/prepare-brooklyn-hull.mjs (see
// build/kriss-hull.mjs) and put together by krissShip.js with her armour and
// her insides, in the Satsuma's colours and look. Her eight open 5"/25s are
// the Indianapolis's, planted where the model drew her rebuilt sisters'
// twin 5"/38s; her two twin Bofors and the six Oerlikons the model leaves
// off are built (`build`, `copy` in her datasheet); her two catapults on her
// fantail are seaplaneFits.js's.
import * as D from './brooklynHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'brooklyn', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt and her armour deck over her machinery and her magazines, and
  // the barbettes of her turrets.
  armour: { citadel: [-60, 62], deck: 3.0, foot: -2.0, inset: 0.4, barbette: 3.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const brooklynSurfaceY = SHIP.surfaceY;
export const buildBrooklyn = () => SHIP.build();
export const brooklynParts = SHIP.parts;
