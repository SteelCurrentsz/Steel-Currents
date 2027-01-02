// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// RN Cesare Borgia, a light cruiser her navy never built: twelve 152 mm/55 in four triple
// turrets, twenty 75 mm dual-purpose guns down her sides, fourteen 37 mm Breda twins and two
// quadruple banks of 533 mm tubes on 215 metres, as the studies for the Costanzo Ciano class were
// growing towards.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game out of
// what her navy did build: the Garibaldi off the US Navy's recognition plate of her, and the
// Littorios (build/ships/borgia.py). She is cut for the game by build/prepare-borgia-hull.mjs and
// put together by krissShip.js with her armour and her insides.
import * as D from './borgiaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'borgia', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from Y's barbette to A's, her armour deck over it, and her barbettes.
  armour: { citadel: [-61, 56], deck: 3.0, foot: -2.2, inset: 0.4, barbette: 2.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const borgiaSurfaceY = SHIP.surfaceY;
export const buildBorgia = () => SHIP.build();
export const borgiaParts = () => SHIP.parts();
export const DRAFT = 6.9;
export const SHIP_BORGIA = SHIP;
