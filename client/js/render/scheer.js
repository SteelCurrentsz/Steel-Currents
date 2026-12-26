// DONOTREDO: the Admiral Scheer is remade (Dec 2026 remake pass): her own model
// in the Satsuma's colours and look, the model's strays taken off, and checked
// (no holes, no misshapes, nothing extra; every mounting trains about its own
// seat). Leave her model and this file as they are.
//
// The Panzerschiffe Admiral Scheer and Admiral Graf Spee, drawn from the
// owner's model of the Scheer.
//
// The two were sisters, laid down a year apart to the same lines: a cruiser
// hull carrying two triple 28 cm turrets, eight single 15 cm in shields along
// her upper deck, three twin 10.5 cm, two quadruple banks of tubes on her
// quarterdeck and a catapult abaft her funnel. What set them apart by the end
// was flak. The Graf Spee was scuttled in December 1939 with the light battery
// she was built with -- eight 3.7 cm in four twins, a handful of 2 cm singles
// -- and the Scheer went on through the war being given more: twin 3.7 cm on
// her turret roofs, sixteen 2 cm quadruples in tubs along her upper deck and a
// pair of 4 cm singles on her quarterdeck.
//
// Her hull, her superstructure and every gun of hers are the model -- "The
// Third Reich Navy large cruiser ADM. SCHEER" by 全斗焕, under Creative Commons
// Attribution 4.0 -- cut by build/prepare-scheer-hull.mjs (see
// build/kriss-hull.mjs) and put together by krissShip.js with her armour and
// her insides, in the Satsuma's colours and look. Each sister is armed off her
// own datasheet, mounting by mounting, so the Graf Spee carries the guns the
// Scheer's model carries that she did and not the ones she did not; on the
// Scheer the twins on her turret roofs ride round with their turrets. Her
// catapult is the game's own, on its turntable abaft her funnel
// (seaplaneFits.js).
import * as D from './scheerHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { SEAPLANE_FITS } from './seaplaneFits.js';

const opts = {
  data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt and her armour deck over her machinery and magazines, and the
  // barbettes of her two turrets.
  armour: { citadel: [-48, 54], deck: 2.6, foot: -2.6, inset: 0.4, barbette: 4.3 },
};
const SCHEER = krissShip({ id: 'scheer', ...opts });
const SPEE = krissShip({ id: 'spee', ...opts });

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SCHEER;
export const scheerSurfaceY = SCHEER.surfaceY;
export const buildScheer = () => SCHEER.build();
export const buildSpee = () => SPEE.build();
/** Every piece of one of the two and where it sits, for the tests. */
export const panzerschiffParts = (id) => (id === 'spee' ? SPEE : SCHEER).parts();

// Her catapult's turntable: where it stands, and the bearing it is stowed on.
const FIT = SEAPLANE_FITS.scheer;
export const CAT = { x: FIT.at[0], y: 9.712, z: FIT.at[2], base: FIT.base };
