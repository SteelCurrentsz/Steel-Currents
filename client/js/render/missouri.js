// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// (Remodeled) USS Missouri (BB-63) as she was in 1991.
//
// The last battleship to fire in anger: recommissioned in 1986 with her nine
// 16-inch guns and six of her ten 5-inch twins, her 40 mm and 20 mm landed
// and in their place four Phalanx close-in weapon systems, eight armoured box
// launchers for thirty-two Tomahawks and four quadruple Harpoon canisters.
// She fired twenty-eight Tomahawks and seven hundred and fifty-nine sixteen-
// inch rounds in the Gulf in 1991.
//
// Her hull, her upperworks and every gun and launcher of hers were modelled in
// Blender (build/ships/missouri.py, missouri_up.py, usn_modern.py, iowa.py), cut for the game by
// build/prepare-missouri-hull.mjs, and are put together by krissShip.js with
// her armour and her insides. What is built here is what is hers alone: her
// eight box launchers, each raised on its hinge to fire.
import * as THREE from '../../../vendor/three.module.js';
import * as D from './missouriHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';

/** How far a box is raised to fire, in radians. */
export const ABL_RAISE = 0.6;

/**
 * Her eight armoured box launchers, each on the hinge at its inboard end:
 * stowed flat on her deck, and raised -- the whole box, lid and all -- to
 * fire, its four Tomahawks leaving by its outboard end. `lift` is the box about
 * its hinge; the game raises it off the wire.
 */
function launchers(g, ctx) {
  const seats = ctx.MOUNT_SEATS.abl;
  g.userData.launchers = SHIP_CLASSES.missouri.missiles.boxes.map(([x, y, z, rest, len]) => {
    const i = seats.reduce((b, s, k) => (Math.hypot(s.x - x, s.z - z) < Math.hypot(seats[b].x - x, seats[b].z - z) ? k : b), 0);
    const base = new THREE.Group();
    base.position.set(x, y, z);
    base.rotation.y = rest;
    base.userData.dynamic = true;
    const lift = new THREE.Group();
    lift.userData.dynamic = true;
    const box = ctx.gunPiece('abl', i).house.clone();
    // The build takes a kind drawn whole for a mounting that trains about its middle; hers turns on its hinge.
    lift.add(new THREE.Mesh(box, ctx.materials().sheet));
    base.add(lift);
    g.add(base);
    return { base, lift, len, h: 1.62, raise: 0 };
  });
}

const SHIP = krissShip({
  id: 'missouri', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  armour: { citadel: [-76, 70], deck: 3.2, foot: -5.0, inset: 1.0, barbette: 5.6 },
  own: { after: launchers },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const missouriSurfaceY = SHIP.surfaceY;
export const buildMissouri = () => SHIP.build();
export const missouriParts = SHIP.parts;
