// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// (Remodeled) HMS Leviathan, a British super heavy cruiser that never was, off five pictures the owner chose:
// sixteen 8-inch in four quadruple turrets, twelve 6-inch in six twins that can shoot at aircraft, eight 3-inch
// singles and two fourfold banks of 21-inch tubes in hollows in her sides; a faceted bridge under a flared
// windbreak, two upright funnels under raked caps, lattice masts, a plated after tower with a boxed aerial on
// its head, and a pad for a helicopter on her quarterdeck.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/leviathan.py), cut for it by build/prepare-leviathan-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './leviathanHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'leviathan', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudder and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it.
  armour: { citadel: [-66, 69], deck: 3.2, foot: -1.4, inset: 0.5, barbette: 4.25 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const leviathanSurfaceY = SHIP.surfaceY;
export const buildLeviathan = () => SHIP.build();
/** Every piece of her and where it sits, for the tests. */
export const leviathanParts = () => SHIP.parts();
