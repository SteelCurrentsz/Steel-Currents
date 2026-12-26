// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Kitakami, the torpedo cruiser: a 5,500-ton cruiser of 1920 rebuilt in 1941 with sponsons along
// sixty metres of either side and forty 61 cm tubes on them.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/kitakami.py,
// old_cruiser.py, kuma_lines.py), cut for the game by build/prepare-kitakami-hull.mjs, and are put
// together by krissShip.js with her insides.
import * as D from './kitakamiHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'kitakami', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-46, 40], deck: 2.6, foot: -2.6, inset: 0.5 },
  // Her deadwood thins under her where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kitakamiSurfaceY = SHIP.surfaceY;
export const buildKitakami = () => SHIP.build();
export const kitakamiParts = SHIP.parts;
