// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Ise as she was from her rebuilding of 1935-37 until her conversion of 1943: twelve 35.6 cm
// in six twin turrets, two forward, two together abaft her funnel and two aft, sixteen 14 cm in
// casemates, four twin 12.7 cm and ten twin 25 mm, a pagoda of a bridge, one funnel.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender off her published
// figures, photographs and pictures of models of her class (build/ships/ise.py, ise_bridge.py),
// cut for the game by build/prepare-ise-hull.mjs, and are put together by krissShip.js with her
// armour and her insides.
import * as D from './iseHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'ise', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from forward of No.1's barbette to abaft No.6's, her armour deck over it, and the
  // barbettes of her six turrets.
  armour: { citadel: [-71, 66], deck: 2.6, foot: -3.2, inset: 0.6, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const iseSurfaceY = SHIP.surfaceY;
export const buildIse = () => SHIP.build();
export const iseParts = SHIP.parts;
