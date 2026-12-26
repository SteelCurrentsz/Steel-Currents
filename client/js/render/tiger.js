// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Tiger as she might have stood in 1943, had she been kept and rebuilt as the Warspite was:
// eight 13.5-inch in four twins, twelve 6-inch in casemates, twelve 4-inch in six twins, four
// eight-barrelled pom-poms and twenty-two Oerlikons, the Warspite's bridge and one long funnel.
//
// She was modelled in Blender for the game (build/ships/tiger.py) on the length, breadth and
// draught of the ship of 1914, her bridge on measurements of the game's old Warspite (KojfDiscord's).
// She is cut for it by build/prepare-tiger-hull.mjs and put together by krissShip.js with her
// armour and her insides. The Oerlikons on the roofs of B and X ride round with them.
import * as D from './tigerHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tiger', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from abaft X's barbette to forward of A's, her armour deck over
  // it, and her barbettes.
  armour: { citadel: [-79, 58], deck: 3.0, foot: -3.6, inset: 0.8, barbette: 4.42 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tigerSurfaceY = SHIP.surfaceY;
export const buildTiger = () => SHIP.build();
export const tigerParts = SHIP.parts;
