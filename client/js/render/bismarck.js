// DONOTREDO: the Bismarck is remade (Dec 2026 remake pass), the Tirpitz with her:
// their own model in the Satsuma's colours and look, the model's game traces
// and strays taken off, and checked (no holes, no misshapes, nothing extra;
// every mounting trains about its own seat). Leave her model and this file as
// they are.
//
// KMS Bismarck and her sister Tirpitz, drawn from the owner's model of her.
//
// Two hundred and fifty-one metres, fifty thousand tonnes at full load, eight
// 38 cm in four twin turrets -- Anton and Bruno forward, Caesar and Dora aft
// -- twelve 15 cm in six twin turrets on her beam, sixteen 10.5 cm in eight
// twin mountings over them, on a hull thirty-six metres across. As she was
// in May 1941, when she sank Hood.
//
// Her hull, her superstructure, her masts, her catapult, her boats and every
// gun of hers are the model -- "Bismarck (War Thunder) Leviathans" by
// KojfDiscord (https://sketchfab.com/3d-models/bismarck-war-thunder-leviathans-8b83a0b3b8104718be3b6c1d6f952b54),
// under Creative Commons Attribution 4.0 -- cut by
// build/prepare-bismarck2-hull.mjs (see build/kriss-hull.mjs) and put
// together by krissShip.js with her armour and her insides, in the
// Satsuma's colours and look. Her Arado is thrown off the model's own
// catapult (seaplaneFits.js).
//
// The Tirpitz is the same ship, with the two banks of four 53.3 cm tubes she
// was given in 1942 on her upper deck either side, abaft her catapult: the
// Admiral Hipper's banks, planted there at build time. Only her datasheet
// has tubes, so only she shows them.
import * as D from './bismarck2Hull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const opts = {
  data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from abaft Dora's barbette to forward of Anton's, her armour
  // deck over it, and the barbettes of her four turrets.
  armour: { citadel: [-80, 76], deck: 3.0, foot: -2.6, inset: 0.5, barbette: 5.0 },
};
const BISMARCK = krissShip({ id: 'bismarck', ...opts });
const TIRPITZ = krissShip({ id: 'tirpitz', ...opts });

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = BISMARCK;
export const bismarckSurfaceY = BISMARCK.surfaceY;
export const buildBismarck = () => BISMARCK.build();
export const buildTirpitz = () => TIRPITZ.build();
/** Every piece of one of the two and where it sits, for the tests. */
export const bismarckParts = (id = 'bismarck') => (id === 'tirpitz' ? TIRPITZ : BISMARCK).parts();
