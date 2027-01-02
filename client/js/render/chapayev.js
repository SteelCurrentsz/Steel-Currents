// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// Chapayev, the lead ship of the Soviet Union's Project 68, as she was commissioned in 1950.
// Twelve 152 mm in four triples, eight 100 mm in four stabilised twins on a gallery deck abaft
// her break, fourteen 37 mm twins, a round tower and two hooded funnels.
//
// She was modelled in Blender for the game (build/ships/chapayev.py) from photographs of her
// sisters and a small published side view, and nothing of anybody's model is in her. She is cut
// for it by build/prepare-chapayev-hull.mjs and put together by krissShip.js with her armour
// and her insides.
import * as D from './chapayevHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'chapayev', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her skeg stands down under her bottom where it rises aft: her insides are held inside her plating.
  holdBottom: true,
  // Her 100 mm belt over her machinery and her magazines, her armour deck over
  // it, and her barbettes.
  armour: { citadel: [-66, 67], deck: 4.0, foot: -1.4, inset: 0.5, barbette: 3.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const chapayevSurfaceY = SHIP.surfaceY;
export const buildChapayev = () => SHIP.build();
export const chapayevParts = SHIP.parts;
