// RM Littorio (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// RN Littorio, the name ship of her class: nine 381 mm/50, twelve 152 mm, twelve 90 mm in
// stabilised houses and Breda's 37s and 20s on a thirty-knot hull. She was the Roma in the game
// till 2 Jan 2027 and keeps that id, as saved load outs know her by it.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender over the owner's three
// pictures, a camera worked out for each (build/ships/roma.py), cut for the game by
// build/prepare-roma-hull.mjs, and are put together by krissShip.js with her armour and her
// insides.
import * as D from './romaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'roma', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.3's barbette to No.1's, her armour deck over it, and her barbettes.
  armour: { citadel: [-70, 61], deck: 4.2, foot: -3.8, inset: 0.8, barbette: 6.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const romaSurfaceY = SHIP.surfaceY;
export const buildRoma = () => SHIP.build();
export const romaParts = SHIP.parts;
