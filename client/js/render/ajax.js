// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Ajax, a Leander-class light cruiser as she was in the middle of the war: eight 6-inch in four twin turrets,
// one great pear-shaped funnel with all her uptakes trunked into it, a tall eight-sided bridge with a glazed
// shelter on its front, pole masts between their legs and a catapult lying along her waist.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/ajax.py, rncr.py), cut for
// the game by build/prepare-ajax-hull.mjs, and are put together by krissShip.js with her armour -- three inches
// of belt over her machinery and boxes round her magazines -- and her insides.
import * as D from './ajaxHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'ajax', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-55, 52], deck: 2.6, foot: -1.5, inset: 0.4, barbette: 2.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const ajaxSurfaceY = SHIP.surfaceY;
export const buildAjax = () => SHIP.build();
export const ajaxParts = SHIP.parts;
export const DRAFT = 5.8;
export const SHIP_AJAX = SHIP;
