// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Hannover (Remodeled), the H-class battleship the Kriegsmarine never finished: eight 50.8 cm in
// four twins and sixteen twin 12.8 cm dual-purpose turrets, drawn afresh
// off her owner's pictures of her, with her two funnels.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/hannover.py), cut for it by build/prepare-hannover-hull.mjs, and are put
// together by krissShip.js with her armour and her insides. Her Arados are thrown off the
// catapult across her waist (seaplaneFits.js).
import * as D from './hannoverHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'hannover', data: D,
  // In the Satsuma's colours and her look with no weather on it (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudders and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-88, 78], deck: 4.6, foot: -4.2, inset: 0.5, barbette: 6.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hannoverSurfaceY = SHIP.surfaceY;
export const buildHannover = () => SHIP.build();
export const hannoverParts = SHIP.parts;
