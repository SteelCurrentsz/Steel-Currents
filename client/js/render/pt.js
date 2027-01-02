// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// An Elco 80-foot PT boat.
//
// Twenty-four metres of plywood and mahogany on three Packards: four Mark 18 tubes on her deck, two a side,
// a twin .50 in a tub either side of her middle line and a 20 mm on her stern.
//
// Her hull, her cockpit and her guns were modelled in Blender (build/ships/pt.py), cut for the game by
// build/prepare-pt-hull.mjs, and are put together by krissShip.js.
import * as D from './ptHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'pt', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-7, 5], deck: 1.0, foot: -0.6, inset: 0.15, barbette: 0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const ptSurfaceY = SHIP.surfaceY;
export const buildPt = () => SHIP.build();
export const ptParts = SHIP.parts;
