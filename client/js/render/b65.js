// B-65 (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN B-65, the super cruiser the Imperial Navy designed in 1941 and never laid down: nine 31 cm in
// three triples, sixteen 10 cm/65 in eight twins, twenty-two triple 25 mm and eight singles.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender (build/ships/b65.py,
// b65_up.py, traced off the owner's pictures of her), cut for the game by build/prepare-b65-hull.mjs, and are put together by
// krissShip.js with her armour and her insides.
import * as D from './b65Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'b65', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  armour: { citadel: [-64, 70], deck: 2.8, foot: -3.2, inset: 0.6, barbette: 4.6 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const b65SurfaceY = SHIP.surfaceY;
export const buildB65 = () => SHIP.build();
export const b65Parts = SHIP.parts;
