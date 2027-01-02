// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS H-Class, drawn as the Harvester: the last of the Royal Navy's interwar standard destroyers. Four single
// 4.7-inch, two quadruple banks of 21-inch tubes with her searchlight's tower between them, two quadruple
// 0.5-inch machine guns on the platform between her funnels, and the wheelhouse with a sloped, bullet-proof front
// that every British destroyer after her had.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/hclass.py, rndd.py), cut
// for the game by build/prepare-hclass-hull.mjs, and are put together by krissShip.js with her splinter plating
// and her insides.
import * as D from './hclassHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'hclass', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-20, 18], deck: 1.4, foot: -2.2, inset: 0.3 },
  // Her depth charge gear is the model's own.
  gear: { model: true },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const hclassSurfaceY = SHIP.surfaceY;
export const buildHClass = () => SHIP.build();
export const hclassParts = SHIP.parts;
export const hclassCharges = SHIP.charges;
