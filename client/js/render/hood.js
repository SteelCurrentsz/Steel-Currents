// DONOTREDO: the Hood is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// HMS Hood off KojfDiscord's model of her (CC BY 4.0, credited on the
// Credits screen), cut by build/prepare-hood-hull.mjs, as she sailed in May
// 1941: her four 15-inch twins, her seven twin 4-inch and her three
// eight-barrelled pom-poms are the model's own. Her two submerged 21-inch
// tubes are in her bow, under the water.
import * as D from './hoodHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const HOOD = krissShip({
  id: 'hood', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her twelve-inch belt from Y's barbette to A's, her armour deck over it
  // and the barbettes of her four turrets.
  armour: { citadel: [-94, 81], deck: 3.2, foot: -2.6, inset: 0.6, barbette: 4.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = HOOD;
export const hoodSurfaceY = HOOD.surfaceY;
export const buildHood = () => HOOD.build();
/** Every piece of her and where it sits, for the tests. */
export const hoodParts = () => HOOD.parts();
