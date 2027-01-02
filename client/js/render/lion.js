// Lion (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Lion as she was laid down in 1939 and never finished: nine 16-inch in three triples, sixteen
// 5.25-inch in eight twins and six eight-barrelled pom-poms, her two hangars and her catapult between
// her funnels as the King George Vs had them, on a longer hull with a flat stern.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/lion.py), cut for it by build/prepare-lion-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './lionHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'lion', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her bottom is cut up abaft her deadwood, over her rudder and her shafts: her insides
  // are held inside her plating.
  holdBottom: true,
  // Her belt from abaft Y's barbette to forward of A's, her armour deck over it, and her barbettes.
  armour: { citadel: [-74, 57.6], deck: 3.9, foot: -3.8, inset: 0.6, barbette: 5.7 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const lionSurfaceY = SHIP.surfaceY;
export const buildLion = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const lionParts = () => SHIP.parts();
