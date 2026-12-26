// DONOTREDO: the Guangzhou is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's strays taken off, and checked (no
// holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The PLA Navy destroyer Guangzhou, drawn from the owner's model of her.
//
// A destroyer of the missile age armed as the owner asked: a twin AK-130
// 130 mm gun forward and another aft, for surface fire only; two PJ-26 76 mm
// dual-purpose singles superfiring over them; four AK-630 six-barrelled
// close-in guns, two a side amidships; four RBU-1200 rocket launchers, two
// on her forecastle and two on her quarterdeck, which throw their bombs at
// ships, at submarines and at torpedoes coming at her; and six fixed tubes for
// homing torpedoes, three a side.
//
// Her hull, her superstructure and every gun, launcher and tube of hers are
// the model -- "Chinese PLANavy Guangzhou Ship（中国人民解放军海军广州舰）" by
// 全斗焕 (https://skfb.ly/oFMxF), under Creative Commons Attribution 4.0 --
// cut by build/prepare-guangzhou-hull.mjs (see build/kriss-hull.mjs) and put
// together by krissShip.js with her armour and her insides, in the Satsuma's
// colours and look.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as D from './guangzhouHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';

const SHIP = krissShip({
  id: 'guangzhou', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Splinter plating over her machinery and her magazines, and her AK-130s'
  // barbettes.
  armour: { citadel: [-44, 44], deck: 2.0, foot: -1.5, inset: 1.0, barbette: 2.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const DRAFT = SHIP_CLASSES.guangzhou.hull.draft;
export const guangzhouSurfaceY = SHIP.surfaceY;
export const buildGuangzhou = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const guangzhouParts = SHIP.parts;
