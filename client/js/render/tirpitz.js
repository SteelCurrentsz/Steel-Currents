// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// KMS Tirpitz (Remodeled) as she lay in the Altafjord in the winter of 1943-44, the lonely queen of the
// north: her sister's eight 38 cm, twelve 15 cm, sixteen 10.5 cm and sixteen 3.7 cm, with the
// two quadruple banks of 53.3 cm tubes on her upper deck that the Bismarck never had, eight
// fourfold 2 cm and ten single, her four flak directors in their balls, the long cranes
// along her boat deck and the radars' cabins on her foretop.
//
// Her hull, her upperworks and every gun of hers were modelled in Blender for the game
// (build/ships/tirpitz43.py: her upperworks are tirpitz_up.py's, traced off the owner's pictures of her), cut for it by build/prepare-tirpitz-hull.mjs, and are put
// together by krissShip.js with her armour and her insides. Her Arados are thrown off the
// catapult athwart her abaft her funnel (seaplaneFits.js).
import * as D from './tirpitzHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const TIRPITZ = krissShip({
  id: 'tirpitz', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: false, lift: false,
  // Her rudders and shafts stand down where her bottom rises aft: her insides are held
  // inside her plating.
  holdBottom: true,
  // Her belt from abaft Dora's barbette to forward of Anton's, her armour deck over it,
  // and the barbettes of her four turrets.
  armour: { citadel: [-80, 76], deck: 3.0, foot: -2.6, inset: 0.5, barbette: 5.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = TIRPITZ;
export const tirpitzSurfaceY = TIRPITZ.surfaceY;
export const buildTirpitz = () => TIRPITZ.build();
/** Every piece of hers and where it sits, for the tests. */
export const tirpitzParts = TIRPITZ.parts;
