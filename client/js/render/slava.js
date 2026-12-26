// DONOTREDO: the Slava is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The Project 1164 missile cruiser Slava, drawn from the owner's model of her.
//
// A big gun-and-missile cruiser of the 1980s: sixteen P-1000 Vulcans in eight
// twin tubes along her forecastle, cocked up and pointing forward; sixty-four
// S-300Fs in eight revolving launchers under hatches abaft her funnel; two
// OSA-M launchers either side of her hangar; one twin AK-130 on her
// forecastle; six AK-630s; two RBU-6000s ahead of her bridge; and a Ka-27 on
// her pad aft.
//
// Her hull, her superstructure and every gun of hers are the model -- "Project
// 1164" by KlyushnikovAI, under Creative Commons Attribution 4.0 -- cut by
// build/prepare-slava-hull.mjs (see build/kriss-hull.mjs) and put together by
// krissShip.js with her armour and her insides, in the Satsuma's colours and
// look. Her AK-630s are the owner's own model of one (ak630.data.js), on the
// pedestals the model stands them on.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as D from './slavaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { fitHelipad } from './helipad.js';
import { AK630 } from './ak630.data.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';

const SHIP = krissShip({
  id: 'slava', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // The owner's AK-630 on the seats the model's own stood on.
  pieces: { ciws: AK630 },
  // Splinter plating over her machinery and her magazines, from abaft her
  // AK-130's ring to her OSA-M magazines, and her AK-130's barbette.
  armour: { citadel: [-66, 58], deck: 2.4, foot: -1.5, inset: 1.0, barbette: 2.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const slavaSurfaceY = SHIP.surfaceY;
export function buildSlava() {
  const built = SHIP.build();
  // Her helicopter, on her pad (see helipad.js).
  const P = SHIP_CLASSES.slava.planes;
  fitHelipad(built.group, { pad: P.helipad, kind: P.type });
  return built;
}
/** Every piece of her and where it sits, for the tests. */
export const slavaParts = SHIP.parts;
