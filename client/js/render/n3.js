// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// (Remodeled: drawn afresh off the owner's large pictures, 2 Jan 2027.)
//
// The N3, the 18-inch battleship the Admiralty drew beside the G3 in 1921 and never ordered, as she
// might have stood after a modernisation: nine 18-inch in three triples, A and B forward and X abaft
// her tower, sixteen 5.25-inch in eight twins, six single 4.7-inch, seven eight-barrelled
// pom-poms (one on the roof of B and one on X) and fifty-four Oerlikons. Her two 24.5-inch tubes are in her bow, under the water.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/n3.py), cut for it by build/prepare-n3-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './n3Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'n3', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her rudder and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her citadel from A's barbette to abaft her machinery, her armour deck
  // over it and the barbettes of her three turrets.
  armour: { citadel: [-80, 61], deck: 3.6, foot: -1.8, inset: 0.6, barbette: 6.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const n3SurfaceY = SHIP.surfaceY;
export const buildN3 = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const n3Parts = () => SHIP.parts();
