// Kirov (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// Kirov, the first Soviet cruiser of her own design, to Italian lines, as she stood after the
// war: nine 180 mm in three triples, six shielded 100 mm abreast her after funnel, ten 37 mm
// twins, a closed bridge under a round fore top on its tripod, and her big main battery
// director over that with three rangefinders in it.
//
// She was modelled in Blender for the game (build/ships/kirov.py), laid out over pictures the
// owner supplied, and nothing of anybody's model is in her. She is cut for it by
// build/prepare-kirov-hull.mjs and put together by krissShip.js with her armour and her insides.
import * as D from './kirovHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'kirov', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skeg stands down under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes.
  armour: { citadel: [-62, 68], deck: 4.0, foot: -1.8, inset: 0.5, barbette: 4.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kirovSurfaceY = SHIP.surfaceY;
export const buildKirov = () => SHIP.build();
export const kirovParts = SHIP.parts;
