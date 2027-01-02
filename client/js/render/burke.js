// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Arleigh Burke (DDG-51).
//
// A destroyer of the Aegis age: a single 5-inch Mk 45 forward, for surface
// fire; two Phalanx close-in guns, one before her bridge and one on her after
// house; two 25 mm Mk 38 chain guns, one a side amidships, dual-purpose; two
// Mk 32 triple tubes for homing torpedoes; eight Harpoon canisters; and two
// Mk 41 vertical launchers, twenty-nine cells forward and sixty-one aft, whose
// loading is her captain's to choose. A missile leaves from the cell or the
// canister mouth the datasheet gives.
//
// Her hull, her upperworks and every gun, tube and launcher of hers were
// modelled in Blender (build/ships/burke.py, usn_modern.py), cut for the game by
// build/prepare-burke-hull.mjs, and are put together by krissShip.js with her
// armour and her insides; her MH-60 stands on her pad aft (helipad.js).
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
