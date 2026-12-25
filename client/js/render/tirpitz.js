// KMS Tirpitz, the Bismarck's sister, drawn from the owner's model of the Bismarck until
// her own is made in Blender (build/ships/), as the Bismarck's has been.
//
// Two hundred and fifty-one metres, fifty thousand tonnes at full load, eight
// 38 cm in four twin turrets -- Anton and Bruno forward, Caesar and Dora aft
// -- twelve 15 cm in six twin turrets on her beam, sixteen 10.5 cm in eight
// twin mountings over them, on a hull thirty-six metres across.
//
// Her hull, her superstructure, her masts, her catapult, her boats and every
// gun of hers are the model -- "Bismarck (War Thunder) Leviathans" by
// KojfDiscord (https://sketchfab.com/3d-models/bismarck-war-thunder-leviathans-8b83a0b3b8104718be3b6c1d6f952b54),
// under Creative Commons Attribution 4.0 -- cut by
// build/prepare-tirpitz-hull.mjs (see build/kriss-hull.mjs) and put
// together by krissShip.js with her armour and her insides, in the
// Satsuma's colours and look. Her Arado is thrown off the model's own
// catapult (seaplaneFits.js).
//
// The two banks of four 53.3 cm tubes she was given in 1942 stand on her upper
// deck either side, abaft her catapult: the Admiral Hipper's banks, planted
// there at build time.
import * as D from './bismarck2Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const TIRPITZ = krissShip({
  id: 'tirpitz', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from abaft Dora's barbette to forward of Anton's, her armour
  // deck over it, and the barbettes of her four turrets.
  armour: { citadel: [-80, 76], deck: 3.0, foot: -2.6, inset: 0.5, barbette: 5.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = TIRPITZ;
export const tirpitzSurfaceY = TIRPITZ.surfaceY;
export const buildTirpitz = () => TIRPITZ.build();
/** Every piece of hers and where it sits, for the tests. */
export const tirpitzParts = TIRPITZ.parts;
