// HMS Repulse (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Repulse, traced over the owner's five pictures of her (January 2027): six 15-inch in three twins,
// A and B forward and Y aft, three triple 4-inch, six single 4-inch high-angle guns, three eight-barrelled
// pom-poms, four quadruple half-inch and eight Oerlikons, and eight fixed 21-inch tubes behind doors in
// her side. Her tripod and her stepped conning tower, two flared funnels, and the catapult across her abaft her hangars.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/repulse.py), cut for it by build/prepare-repulse-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './repulseHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'repulse', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her bottom is cut up abaft her deadwood, over her rudder and her shafts: her insides
  // are held inside her plating.
  holdBottom: true,
  // Her belt from abaft Y's barbette to forward of A's, her armour deck over it, and her barbettes.
  armour: { citadel: [-84, 67], deck: 3.0, foot: -2.8, inset: 0.6, barbette: 4.5 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const repulseSurfaceY = SHIP.surfaceY;
export const buildRepulse = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const repulseParts = () => SHIP.parts();
