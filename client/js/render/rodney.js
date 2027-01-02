// Rodney (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// HMS Rodney as she was late in the war, the second of the two Nelsons: nine 16-inch in three
// triples, every one of them forward of her tower, twelve 6-inch in six twins round her
// after superstructure, six 4.7-inch, six eight-barrelled pom-poms and forty-one
// Oerlikons. Her two 24.5-inch tubes are in her bow, under the water.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/rodney.py, rodney_up.py, January 2027), cut for it by build/prepare-rodney-hull.mjs, and are put
// together by krissShip.js with her armour and her insides.
import * as D from './rodneyHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const RODNEY = krissShip({
  id: 'rodney', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudder and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her short citadel from A's barbette to abaft her tower, her armour deck
  // over it and the barbettes of her three turrets.
  armour: { citadel: [-30, 50], deck: 4.0, foot: -2.6, inset: 0.6, barbette: 5.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = RODNEY;
export const rodneySurfaceY = RODNEY.surfaceY;
export const buildRodney = () => RODNEY.build();
/** Every piece of her and where it sits, for the tests. */
export const rodneyParts = () => RODNEY.parts();
