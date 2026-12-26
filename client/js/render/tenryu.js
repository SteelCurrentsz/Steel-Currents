// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Tenryū: the Imperial Navy's first light cruiser, four 14 cm and two triple banks of tubes on her
// centreline. At Savo Island with Mikawa.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/tenryu.py,
// old_cruiser.py, kuma_lines.py), cut for the game by build/prepare-tenryu-hull.mjs, and are put
// together by krissShip.js with her insides.
import * as D from './tenryuHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tenryu', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-38, 38], deck: 2.4, foot: -2.2, inset: 0.5 },
  // Her deadwood thins under her where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tenryuSurfaceY = SHIP.surfaceY;
export const buildTenryu = () => SHIP.build();
export const tenryuParts = SHIP.parts;
