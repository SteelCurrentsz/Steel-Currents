// DONOTREDO: the Fuso is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// IJN Fuso as she was in 1944, off KojfDiscord's model of her (CC BY 4.0,
// credited on the Credits screen), cut by build/prepare-fuso-hull.mjs: her six
// 35.6 cm twins, her fourteen 15.2 cm in their casemates, her four 12.7 cm
// twins and her 25 mm, singles and triples, are the model's own. The 25 mm on
// the roofs of No.2, No.3, No.4 and No.5 ride round with them (`turret` on
// their mounts in ships.js). Her catapult is seaplaneFits.js's, where the
// model's stood.
import * as D from './fusoHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const FUSO = krissShip({
  id: 'fuso', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.6's barbette to No.1's, her armour deck over it under
  // her quarterdeck, and the barbettes of her six turrets.
  armour: { citadel: [-72, 66], deck: 3.2, foot: -3.0, inset: 0.6, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = FUSO;
export const fusoSurfaceY = FUSO.surfaceY;
export const buildFuso = () => FUSO.build();
/** Every piece of her and where it sits, for the tests. */
export const fusoParts = () => FUSO.parts();
