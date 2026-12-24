// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Fletcher (DD-445), as she was built in 1942: the first of the hundred and
// seventy-five. A flush-decked hull of a hundred and fifteen metres, a round bridge
// under a tall director, five single 5"/38s in enclosed base-ring mounts -- 51 and 52
// forward, 53 on her after deckhouse, 54 superfiring over 55 aft -- two quintuple
// banks of 21-inch tubes on her centreline, thirty-six and a half knots, and the depth
// charge tracks and K-guns that made her as much a submarine killer as a fleet destroyer.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off the
// Navy's own general plans of the class (build/ships/), cut for the game by
// build/prepare-fletcher-hull.mjs, and are put together by krissShip.js with her
// splinter plating and her insides.
import * as D from './fletcherHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'fletcher', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skeg runs on under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  armour: { citadel: [-24, 22], deck: 1.2, foot: -2.6, inset: 0.3 },
  // Her racks and her K-guns are the model's own, where her datasheet stands them.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, MOUNT_SEATS } = SHIP;
export const FLETCHER_LOA = LOA;
export const FLETCHER_BEAM = BEAM;
export const DRAFT = SHIP.CLS.hull.draft;
export const FLETCHER_DRAFT = DRAFT;
/** Her weather deck at z, a metre in from her side: under her guns, her tubes and her deckhouses. */
export const deckAt = (z) => {
  const t = (2 * z) / LOA;
  return SHIP.surfaceY(Math.max(0.5, shellAt(t, deckOver(t) - 0.3) - 1.0), z);
};
/** The deck over her insides at station t (bow +1). */
export const sheer = deckOver;
/** How far out from her centreline her side is at z, at her deck. */
export const halfDeck = (z) => shellAt((2 * z) / LOA, deckOver((2 * z) / LOA) - 0.3);
export const fletcherSurfaceY = SHIP.surfaceY;
export const buildFletcher = () => SHIP.build();
export const fletcherParts = SHIP.parts;
export const fletcherCharges = SHIP.charges;
