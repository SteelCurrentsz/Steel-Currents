// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// The anti-aircraft light cruiser USS Ticonderoga.
//
// A light cruiser armed as the owner asked: six single Mk 71 203 mm guns,
// three forward and three aft, each three superfiring one over the next; six
// 76 mm dual-purpose singles, three a side, the gun the Leviathan carries; one
// Phalanx close-in weapon system on her centreline before her bridge; and a
// quintuple torpedo launcher a side abreast her after superstructure.
//
// Her hull, her upperworks and every gun and launcher of hers were modelled in
// Blender (build/ships/ticonderoga.py, usn_modern.py), cut for the game by
// build/prepare-ticonderoga-hull.mjs, and are put together by krissShip.js with
// her armour and her insides.
import * as D from './ticonderogaHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'ticonderoga', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-60, 62], deck: 3.0, foot: -2.0, inset: 0.4, barbette: 2.2 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const ticonderogaSurfaceY = SHIP.surfaceY;
export const buildTiconderoga = () => SHIP.build();
export const ticonderogaParts = SHIP.parts;
