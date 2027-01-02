// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Yūbari: a light cruiser's broadside on three thousand tons, all her fires led up one swept funnel, her bridge
// heaped on a tripod.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/yubari.py,
// old_cruiser.py, kuma_lines.py), cut for the game by build/prepare-yubari-hull.mjs, and are put
// together by krissShip.js with her insides.
import * as D from './yubariHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'yubari', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-42, 38], deck: 2.2, foot: -2.0, inset: 0.5 },
  // Her deadwood thins under her where her bottom rises aft: her insides are held inside her plating.
  holdBottom: true,
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const yubariSurfaceY = SHIP.surfaceY;
export const buildYubari = () => SHIP.build();
export const yubariParts = SHIP.parts;
