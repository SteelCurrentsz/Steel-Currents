// KMS Bismarck (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Bismarck as she sailed in May 1941, when she sank the Hood: eight 38 cm in four twin
// turrets, Anton and Bruno forward, Caesar and Dora aft, twelve 15 cm in six twins on her
// beam, sixteen 10.5 cm in eight twin mountings over them, eight twin 3.7 cm, and her 2 cm
// single and fourfold, on a hull two hundred and fifty metres long and thirty-six across.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/bismarck41.py and bismarck_up.py, drawn afresh on 2 January 2027 over pictures the
// owner supplied), cut for it by build/prepare-bismarck-hull.mjs, and are put together by krissShip.js with her armour and her insides. Her Arados are thrown off the
// catapult athwart her abaft her funnel (seaplaneFits.js).
import * as D from './bismarckHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'bismarck', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudders and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her belt from abaft Dora's barbette to forward of Anton's, her armour deck over it,
  // and the barbettes of her four turrets.
  armour: { citadel: [-80, 76], deck: 3.0, foot: -2.6, inset: 0.5, barbette: 4.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const bismarckSurfaceY = SHIP.surfaceY;
export const buildBismarck = () => SHIP.build();
/** Every piece of hers and where it sits, for the tests. */
export const bismarckParts = SHIP.parts;
