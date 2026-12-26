// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Fargo (CL-106), as she ran in May 1946. Twelve 6-inch in four triples and twelve
// 5-inch/38 in six twins, six quadruple Bofors on towers down her sides, one trunked
// funnel, two catapults and the crane at her stern.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender, her hull and
// her decks off the Navy's own general plans of the Miami, built on the same lines, her
// upperworks off photographs of her and of her sister Huntington (build/ships/), cut for
// the game by build/prepare-fargo-hull.mjs, and are put together by krissShip.js with her
// armour and her insides.
import * as D from './fargoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'fargo', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skeg stands down under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her five-inch belt over her machinery and her magazines, her armour deck
  // over it, and her barbettes.
  armour: { citadel: [-52, 54], deck: 3.2, foot: -2.4, inset: 0.5, barbette: 3.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const fargoSurfaceY = SHIP.surfaceY;
export const buildFargo = () => SHIP.build();
export const fargoParts = SHIP.parts;
