// Scharnhorst (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Scharnhorst as she was in the autumn of 1943, the last of her: nine 28 cm in three
// triples, twelve 15 cm in four twins and four shielded singles, fourteen 10.5 cm in seven
// twins, sixteen 3.7 cm, seven fourfold 2 cm and ten single, and a triple bank of 53.3 cm
// tubes either side of her on her upper deck.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/scharnhorst.py), cut for it by build/prepare-scharnhorst-hull.mjs, and are put
// together by krissShip.js with her armour and her insides. Her Arado is thrown off the
// catapult on her hangar's roof (seaplaneFits.js).
import * as D from './scharnhorstHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SCHARNHORST = krissShip({
  id: 'scharnhorst', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudders and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her belt from abaft Caesar's barbette to forward of Anton's, her armour
  // deck over it, and the barbettes of her three turrets.
  armour: { citadel: [-72, 68], deck: 2.6, foot: -2.4, inset: 0.5, barbette: 4.9 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SCHARNHORST;
export const scharnhorstSurfaceY = SCHARNHORST.surfaceY;
export const buildScharnhorst = () => SCHARNHORST.build();
/** Every piece of her and where it sits, for the tests. */
export const scharnhorstParts = () => SCHARNHORST.parts();
