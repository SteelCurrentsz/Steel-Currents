// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Fiji as she was in the spring of 1941, the name ship of the Colony class: twelve
// 6-inch in four triples, eight 4-inch in four twins, two eight-barrelled pom-poms on her
// hangars' roofs, six 21-inch tubes under the overhang of her forecastle deck, and her
// Walruses. The Luftwaffe sank her off Crete that May.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/fiji.py), cut for it by build/prepare-fiji-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './fijiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'fiji', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her rudder and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it.
  armour: { citadel: [-52, 50], deck: 2.6, foot: -1.5, inset: 0.4, barbette: 3.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const fijiSurfaceY = SHIP.surfaceY;
export const buildFiji = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const fijiParts = () => SHIP.parts();
