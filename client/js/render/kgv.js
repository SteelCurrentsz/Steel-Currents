// King George V (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS King George V as she was in 1943, the first of the five of her class and the Home
// Fleet's flagship when it caught Bismarck: ten 14-inch in two quadruples and a twin,
// eight 5.25-inch twins, eight eight-barrelled pom-poms, single Oerlikons, and her
// Walruses on the catapult between her funnels.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/kgv.py), cut for it by build/prepare-kgv-hull.mjs, and are put together by
// krissShip.js with her armour and her insides.
import * as D from './kgvHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'kgv', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudder and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her belt from abaft Y's barbette to forward of A's, her armour deck over
  // it, and her barbettes.
  armour: { citadel: [-69, 58], deck: 3.4, foot: -3.6, inset: 0.6, barbette: 5.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kgvSurfaceY = SHIP.surfaceY;
export const buildKgv = () => SHIP.build();
export const kgvParts = SHIP.parts;
