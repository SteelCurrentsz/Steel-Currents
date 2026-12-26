// DONOTREDO: the Hagen is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's strays and markings taken off, and
// checked (no holes, no misshapes, nothing extra; every mounting trains about
// its own seat). Leave her model and this file as they are.
//
// The O-class battlecruiser Hagen, drawn from the owner's model of her.
//
// The large cruiser the Kriegsmarine's Plan Z called for: a long, fast hull
// for the Atlantic trade routes, to outrun whatever could outgun her and
// outgun whatever could catch her. Here she carries nine 30.5 cm SK C/39 in
// three triples -- Anton and Bruno forward, Bruno superfiring; Caesar aft --
// fourteen 12.8 cm in seven twin turrets round her superstructure, 5.5 cm
// twins on her platforms, 3 cm twins up her tower, 2 cm quadruples on her
// tower and quarterdeck, and two quadruple banks of tubes amidships. None of
// her class was ever laid down.
//
// Her hull, her superstructure and every gun of hers are the model -- "The
// Third Reich Navy large cruiser HAGEN" by 全斗焕 (https://skfb.ly/oHuvB),
// under Creative Commons Attribution 4.0 -- cut by
// build/prepare-hagen-hull.mjs (see build/kriss-hull.mjs) and put together by
// krissShip.js with her armour and her insides, in the Satsuma's colours and
// look.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the
// waterline.
import * as D from './hagenHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const H = krissShip({
  id: 'hagen', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // Her belt and her armour deck from Anton's barbette to Caesar's, and the
  // barbettes of her three turrets.
  armour: { citadel: [-78, 66], deck: 3.0, foot: -2.8, inset: 0.4, barbette: 5.0 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = H;
export const DRAFT = H.CLS.hull.draft;
export const hagenSurfaceY = H.surfaceY;
export const buildHagen = () => H.build();
/** Her hull and upperworks alone, as the model has them, for the tests. */
export const buildHagenHull = (g) => H.hull(g);
export const hagenMaterials = () => H.materials();
/** Every piece of her and where it sits, for the tests. */
export const hagenParts = () => H.parts();
