// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Iron Duke (Remodeled), her upperworks drawn afresh as she might have been rebuilt
// between the wars: one broad funnel, a closed top on her foremast, light guns on the roofs
// of B and X turrets. The hull under them is the one she had at the end of the Great War, Jellicoe's flagship at Jutland:
// ten 13.5-inch in five twins on her centreline, twelve 6-inch, ten of them in ports
// under her forecastle deck, two 3-inch high-angle guns on her after superstructure.
// Her four 21-inch tubes are under the water.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/ironduke.py), cut for it by build/prepare-ironduke-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './irondukeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'ironduke', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her bottom is cut up abaft her deadwood, over her rudders and her shafts: her insides
  // are held inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-60, 54], deck: 2.6, foot: -2.6, inset: 0.6, barbette: 4.3 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const irondukeSurfaceY = SHIP.surfaceY;
export const buildIronDuke = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const irondukeParts = () => SHIP.parts();
