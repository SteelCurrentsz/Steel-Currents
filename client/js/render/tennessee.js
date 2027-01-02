// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS California (BB-44), class id 'tennessee' (kept so saved load outs and designs still find her), as she came
// back from Puget Sound in 1944: twelve 14-inch in four triples, sixteen 5-inch/38 in eight twins, ten quadruple
// Bofors and forty-three Oerlikons, a tower and one funnel where her two basket masts had stood.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/tennessee.py,
// usn_std.py, usn_walls.py, usn_decks.py), cut for the game by build/prepare-tennessee-hull.mjs, and are
// put together by krissShip.js with her armour and her insides.
import * as D from './tennesseeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tennessee', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-62, 52], deck: 5.0, foot: -2.8, inset: 0.6, barbette: 4.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tennesseeSurfaceY = SHIP.surfaceY;
export const buildTennessee = () => SHIP.build();
export const tennesseeParts = SHIP.parts;
