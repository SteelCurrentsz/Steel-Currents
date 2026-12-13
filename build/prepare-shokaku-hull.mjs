// DONOTREDO: the Shōkaku is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Shokaku, off the owner's model of her: "IJN CV SHOUKAKU 1960" by 全斗焕
// (https://skfb.ly/o6w8T), under Creative Commons Attribution 4.0. A
// Sketchfab export of the whole ship, textured, drawn as she might have been
// refitted in 1960 -- which is why her guns are 10 cm twins and 40 mm Bofors
// -- with a deck park of jets on her flight deck. The jets and the
// see-through sheets come off her; her hull, island, funnels and galleries
// are cut as one painted mesh in the Satsuma's colours, and every gun of
// hers that trains -- eight 10 cm twins, twenty 40 mm twins, thirty 25 mm
// singles -- cut free of her as the model drew it (see build/kriss-hull.mjs).
// Her flight deck is carrier.js's own.
//
//   node build/prepare-shokaku-hull.mjs
//
// Writes client/js/render/shokakuHull.data.js, which is committed.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';
import { SHIP_CLASSES } from '../shared/ships.js';

const CLS = SHIP_CLASSES.shokaku;
const ALL = [{}];
/** Bow first, starboard (-X) first: the order kriss-hull finds a kind's mountings in. */
const order = (mounts) => [...mounts].sort((a, b) => (Math.abs(b.z - a.z) > 1 ? b.z - a.z : a.x - b.x));
const rests = (mounts) => order(mounts).map((m) => m.rest ?? m.angle);
const gun = (cal) => CLS.aa.guns.find((g) => g.caliber === cal).mounts;

await prepare({
  name: 'Shokaku', script: 'build/prepare-shokaku-hull.mjs',
  src: 'assets/models/ijn_cv_shoukaku_1960-maximum-compressed.glb', out: 'client/js/render/shokakuHull.data.js',
  credit: '"IJN CV SHOUKAKU 1960" by 全斗焕 (https://skfb.ly/o6w8T), CC BY 4.0',
  // 257.5 m over all, 9.5 m draught, floated on the model's own waterline.
  // The blast bags go up with the barrels (kriss-hull `bagsUp`).
  bagsUp: true, // every gun kind
  loa: 257.5, draught: 9.5, bow: '+z', shiftX: 0.77,
  // The deck park of jets she never flew, and the sheets the model drew
  // see-through (nets, a grille, a cabin's glass).
  drop: [/R2Y2_Keiun|Kikka|_alpha_/],
  // Her flight deck is carrier.js's own; the decks left of the model are
  // steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint, { deck: () => false }), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 12, decimate: true, hullTris: 150000, mountTris: 8000, hullError: 0.004, amax: 2.0, rigging: { y: 15 },
  // Her island, forward of amidships on her starboard side.
  carrier: { minY: 13, island: { x0: -21, x1: -10.2, z0: 21, z1: 57, face: -10.6 } },
  floaters: {}, wireTubes: {}, innards: {},
  // At the owner's asking: her flight deck stopped short of her island, a
  // slot half a metre to a metre wide down into her along its inboard foot.
  // Plated across just under her deck (more than `carrier.tol` under it, or
  // it would be taken up with the model's flight deck).
  plates: [{ y: 14.62, x: [-12.6, -10.7], z: [22.5, 58], like: [-13, 18, 40] }],
  kinds: {
    // Her eight 10 cm/65 Type 98 twins, four a side in sponsons under her
    // deck edge: the Akizukis' gun, which the model gives her.
    dp: { auto: { names: 'Shikishima_JGS076_100mm65_Type98', regions: ALL, size: [0, 14], minFaces: 300, gap: 0.6 },
      // Stowed level: the last mounting's bore read 79 deg down off too few points.
      gun: { guns: 2, minLen: 1.0, tris: 1800, barrelTris: 300, pitch: 0 } },
    // Her twenty 40 mm Bofors twins, each with the sight it carries a metre over it.
    aa: { auto: { names: 'Hayate_jga096_40mm_bofors', regions: ALL, size: [0, 16], minFaces: 300, gap: 1.2, each: 1200 },
      gun: { whole: true, tris: 1500, error: 0.01, rests: rests(gun(40)) } },
    // Her thirty 25 mm Type 96 singles.
    lt: { auto: { names: 'jga010_25mm_type96_839', regions: ALL, size: [0, 4], minFaces: 60, gap: 0.3 },
      gun: { whole: true, tris: 400, error: 0.01, rests: rests(gun(25)) } },
    // Her four screws.
    screw: { auto: { names: 'cm001_propeller', regions: ALL, size: [0, 8], minFaces: 20, gap: 0.3 } },
  },
});
