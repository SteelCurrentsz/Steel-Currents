// DONOTREDO: the Arleigh Burke is remade (Dec 2026 remake pass): her own model
// in the Satsuma's colours and look, the model's strays taken off, and checked
// (no holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The US Navy destroyer Arleigh Burke (DDG-51), drawn from the model of her.
//
// A destroyer of the Aegis age armed as the owner asked: a single 5-inch
// Mk 45 forward, for surface fire only; two Phalanx close-in guns, one over
// her bridge and one over her after deckhouse; two 25 mm Mk 38 chain guns,
// one a side amidships, dual-purpose; two Mk 32 triple tubes for homing
// torpedoes; eight Harpoon canisters; and two Mk 41 vertical launchers,
// twenty-nine cells forward and sixty-one aft, whose loading is her
// captain's to choose. Her VLS cells and Harpoon canisters are the model's;
// a missile leaves from the cell or the canister mouth the datasheet gives.
//
// Her hull, her superstructure, her masts and every gun and tube of hers are
// the model -- "1:1 Low poly US NAVY DDG-51 USS Arleigh Burke." by Yi Tsung
// Lee (https://skfb.ly/o7TNV), under Creative Commons Attribution 4.0 -- cut
// by build/prepare-burke-hull.mjs (see build/kriss-hull.mjs) and put together
// by krissShip.js with her armour and her insides, in the Satsuma's colours
// and look; her Phalanx are the owner's own model of one (phalanx.js), and
// her MH-60 stands on her pad aft (helipad.js).
import * as D from './burkeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { fitHelipad } from './helipad.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';

const SHIP = krissShip({
  id: 'burke', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Kevlar over her vitals: a thin belt and deck over her machinery and her
  // launchers' magazines.
  armour: { citadel: [-48, 48], deck: 2.0, foot: -1.5, inset: 0.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const burkeSurfaceY = SHIP.surfaceY;
export function buildBurke() {
  const built = SHIP.build();
  // Her helicopter, on her pad (see helipad.js).
  const P = SHIP_CLASSES.burke.planes;
  fitHelipad(built.group, { pad: P.helipad, kind: P.type });
  return built;
}
export const burkeParts = SHIP.parts;
