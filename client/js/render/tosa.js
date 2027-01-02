// Tosa (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Tosa, the second Kaga: ten 41 cm in five twin turrets and twenty 14 cm in casemates on two
// decks, launched in 1921, stopped by the Washington Treaty and sunk as a target in 1925. She is
// here as she would have been finished, with one tall funnel and a fore mast on seven legs.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off her published
// figures, photographs and pictures of models of her class (build/ships/tosa.py, tosa_bridge.py),
// cut for the game by build/prepare-tosa-hull.mjs, and are put together by krissShip.js with her
// armour and her insides.
import * as D from './tosaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tosa', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it, and her barbettes.
  armour: { citadel: [-70, 59], deck: 2.6, foot: -3.2, inset: 0.6, barbette: 4.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tosaSurfaceY = SHIP.surfaceY;
export const buildTosa = () => SHIP.build();
export const tosaParts = SHIP.parts;
