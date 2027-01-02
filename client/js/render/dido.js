// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Dido, name ship of the Royal Navy's anti-aircraft cruisers, as her class was in 1942: ten 5.25-inch in
// five twin turrets, three stepped up before her flat-fronted bridge and two aft, her platforms swept back over
// her waist, two raking funnels between two raking tripods, two quadruple pom-poms and two triple banks of tubes.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/dido.py, royalnavy.py), cut
// for the game by build/prepare-dido-hull.mjs, and are put together by krissShip.js with her armour -- three inches
// of belt over her machinery and her magazines, and her deck over it -- and her insides.
import * as D from './didoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'dido', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  main: 'sec', paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-44, 32], deck: 2.6, foot: -2.4, inset: 0.4, barbette: 2.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const didoSurfaceY = SHIP.surfaceY;
export const buildDido = () => SHIP.build();
export const didoParts = SHIP.parts;
