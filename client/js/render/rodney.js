// DONOTREDO: the Rodney is remade (Dec 2026 remake pass): her own model in
// the Satsuma's colours and look, the model's game traces and strays taken
// off, and checked (no holes, no misshapes, nothing extra; every mounting
// trains about its own seat). Leave her model and this file as they are.
//
// HMS Rodney off KojfDiscord's model of the Nelson class (CC BY 4.0, credited
// on the Credits screen), cut by build/prepare-rodney-hull.mjs, in her
// 1944-45 fit: her three 16-inch triples, six twin 6-inch, six 4.7-inch HA,
// five quadruple pom-poms and fifty-nine Oerlikons are the model's own. Her
// two 24.5-inch tubes are in her bow, under the water.
import * as D from './rodneyHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const RODNEY = krissShip({
  id: 'rodney', data: D,
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her short citadel from A's barbette to abaft her tower, her armour deck
  // over it and the barbettes of her three turrets.
  armour: { citadel: [-30, 50], deck: 4.0, foot: -2.6, inset: 0.6, barbette: 5.8 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = RODNEY;
export const rodneySurfaceY = RODNEY.surfaceY;
export const buildRodney = () => RODNEY.build();
/** Every piece of her and where it sits, for the tests. */
export const rodneyParts = () => RODNEY.parts();
