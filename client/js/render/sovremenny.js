// DONOTREDO: the Sovremenny is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The Russian destroyer Sovremenny, drawn from the owner's model of her.
//
// A destroyer of the missile age armed as the owner asked: a twin AK-130
// 130 mm gun forward and another aft, for surface fire; four AK-630
// six-barrelled close-in guns, two on the sponsons either side of her bridge
// and two abreast her funnel, which stop missiles as well as aeroplanes; two
// RBU-1000 rocket launchers either side of her hangar, which throw their bombs
// at ships, at submarines and at torpedoes coming at her; eight P-270 Moskit
// anti-ship missiles in two quadruple launchers abreast her bridge; two 3S90
// Uragan single-arm launchers for her surface-to-air missiles; two twin
// 533 mm tubes behind her side in her waist for TEST-71ME homing torpedoes;
// and a Ka-27 on her pad.
//
// Her hull, her superstructure and every gun of hers are the model --
// "Sovremenny-class destroyer" by SB-129 (https://skfb.ly/pBN6X), under
// Creative Commons Attribution 4.0 -- cut by build/prepare-sovremenny-hull.mjs
// (see build/kriss-hull.mjs) and put together by krissShip.js with her armour
// and her insides, in the Satsuma's colours and look. Her missiles leave from
// the mouths and rails the model draws (her class's `missiles`).
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as D from './sovremennyHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { fitHelipad } from './helipad.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';

const SHIP = krissShip({
  id: 'sovremenny', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Splinter plating over her machinery and her magazines, from her forward
  // gun's ring to her after one's, and her AK-130s' barbettes.
  armour: { citadel: [-50, 44], deck: 2.0, foot: -1.5, inset: 1.0, barbette: 2.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = SHIP_CLASSES.sovremenny.hull.draft;
export const sovremennySurfaceY = SHIP.surfaceY;
export function buildSovremenny() {
  const built = SHIP.build();
  // Her helicopter, on her pad (see helipad.js).
  const P = SHIP_CLASSES.sovremenny.planes;
  fitHelipad(built.group, { pad: P.helipad, kind: P.type });
  return built;
}
/** Every piece of her and where it sits, for the tests. */
export const sovremennyParts = SHIP.parts;
