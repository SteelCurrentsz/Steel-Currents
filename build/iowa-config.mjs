// USS Iowa's description for build/kriss-hull.mjs: what her model is, how
// she is cut and painted, and where each of her mountings is found. Her own
// build is build/prepare-iowa-hull.mjs; the Montana (build/prepare-montana-hull.mjs)
// is made from it.
import { BOOT } from './kriss-paints.mjs';
import { IOWA_PAINTS, iowaPaint, CAMO_PLANES } from './iowa-camo.mjs';

const box = (x0, x1, y0, y1, z0, z1, not) => ({ x: [x0, x1], y: [y0, y1], z: [z0, z1], hullToo: true, faces: true, ...(not ? { not } : {}) });
const range = (a, b) => [...Array(b - a + 1)].map((_, i) => a + i);

/** Her description, a fresh copy each call. */
export function iowaConfig() {
  return {
    name: 'Iowa', script: 'build/prepare-iowa-hull.mjs',
    src: 'assets/models/uss_missouri_world_of_warships-maximum-compressed.glb',
    out: 'client/js/render/iowaHull.data.js',
    credit: '"USS Missouri (World of Warships)" by KojfDiscord (https://skfb.ly/ptpCu), CC BY 4.0',
    // The blast bags and the sleeves round the bores go up with the barrels
    // (kriss-hull `bagsUp`).
    bagsUp: true,
    // 270.4 m over all, 11 m draught.
    loa: 270.4, draught: 11, bow: '+z', groupDepth: 2,
    // In her dazzle, in the Tillman's colours (see iowa-camo.mjs).
    paints: IOWA_PAINTS, paint: iowaPaint, paintLines: [0, BOOT], cutAll: true, lockSeams: true, cutPlanes: CAMO_PLANES,
    deckFallback: 5, amax: 2.0,
    // Her model as drawn, every face of it: thinned, her rails, her ladders and
    // the edges of her tubs broke up.
    decimate: true, hullTris: 150000, hullError: 0.0008,
    // The one sheet of the model's pictures that names her sister -- her hull
    // number and an ensign -- laid as a decal on Turret I's roof: not hers.
    drop: ['Object_7'],
    // Her gratings, her radar's mesh and the nets about her masts and her gun
    // tubs: cards with their holes cut out of them. Drawn solid each would be
    // a plate.
    cards: { nodes: [47, 103, 107, 124, 127] },
    rigging: { y: 14 },
    kinds: {
      main: { boxes: [
        // Turret I on her forecastle and Turret II over it, trained ahead.
        box(-7.6, 7.6, 5.1, 8.7, 50.5, 80),
        // His box takes in the Bofors' barrels on his roof and the hoods on
        // his back, so they turn with him.
        box(-8.2, 8.2, 7.0, 15.6, 27.9, 57.5, [{ z: [49, 66], y: [0, 8.8] }]),
        // Turret III aft, trained astern.
        box(-8.4, 8.4, 5.6, 13, -86.5, -55.8),
      ], gun: { guns: 3, minLen: 6, tris: 20000, rests: [0, 0, Math.PI], template: 1,
        // Each turret turns on the middle of its barbette. Turret II's stands
        // clear of the deck under it, a ring 6.2 m across its radius about
        // z 38.0; the other two sit down on theirs, and their gunhouses are
        // Turret II's own to a point, so their pivots are where his is under
        // his: 3.82 m abaft the face their barrels come out of.
        pivots: [[0, 60.45], [0, 38.0], [0, -66.5]], faces: [3.82, 3.82, 3.82],
        // Her face slopes back 0.82 m a metre up, 1.33 m out past `faces` at
        // the trunnions: what of her bloomers lies behind it stays in the
        // gunhouse, else it swung out under the raised guns, and what stands
        // before it round a bore goes up with them (`slopedFace`).
        slopedFace: { dz: 1.33, k: -0.82, r: 2.0, gap: 0.25 },
        // Her guns turn at the face where the barrels come through it
        // (`inside` -1.33: their trunnions 1.33 m before \`faces\`), so her
        // bloomers turn about their own feet; 1.7 m back in the gunhouse,
        // their lower lips swung far out of the face as the guns rose.
        inside: -1.33,
        test: (p) => p.pz1 - p.pz0 > 8 && p.px1 - p.px0 < 1.6 && p.py1 - p.py0 < 1.8 && Math.abs(p.px0 + p.px1) / 2 < 4.5 } },
      // Her ten twin 5"/38, five a side.
      sec: { auto: { regions: [{}], nodes: range(113, 117), size: [3, 9], minFaces: 2000, byNode: false, gap: 0.05 },
        // Each barrel a run of its own, three-sided, from inside the gunhouse.
        // Nothing round the bores goes up but the barrels (`bagR`, no rims):
        // the gunhouse's sloped face and sight hoods stood in the old reach.
        // Their barrels lie level in the model, and each is so few faces
        // (a three-sided prism) that a slope fitted through its points came
        // out anywhere from 50 deg down to 85 deg up, the trunnion as much as
        // 43 m under the deck: given, as drawn.
        gun: { guns: 2, tris: 6000, face: 1.0, bagR: 0.25, bagRims: false, pitch: 0,
          test: (p) => p.pz1 - p.pz0 > 3 && p.px1 - p.px0 < 0.4 && p.py1 - p.py0 < 0.5 } },
      // Her quadruple Bofors.
      aa4: { auto: { regions: [{}], nodes: range(94, 100), size: [2.5, 5], minFaces: 1200, gap: 0.05 },
        gun: { whole: true, tris: 2000, error: 0.002, shared: true } },
      // And her Oerlikons.
      aa1: { auto: { regions: [{}], nodes: range(77, 80), size: [1, 2.6], minFaces: 450, maxFaces: 800, gap: 0.05 },
        gun: { whole: true, tris: 700, error: 0.002, shared: true } },
      // Her four screws, the inner pair abaft the outer.
      screw: { boxes: [
        { x: [0.9, 6.3], y: [-10.8, -5.4], z: [-112, -108.4] },
        { x: [-6.3, -0.9], y: [-10.8, -5.4], z: [-112, -108.4] },
        { x: [7.1, 13], y: [-10.7, -4.7], z: [-103.2, -99.8] },
        { x: [-13, -7.1], y: [-10.7, -4.7], z: [-103.2, -99.8] },
      ], min: 20, hullToo: true, nodes: [48, 130] },
    },
  };
}
