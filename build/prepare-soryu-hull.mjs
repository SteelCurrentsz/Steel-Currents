// DONOTREDO: the Sōryū is remade (Dec 2026 remake pass): her own model in the
// Satsuma's colours and look, the model's game traces and strays taken off,
// and checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
//
// IJN Sōryū off the owner's model of her -- "IJN Soryu" by 42manako
// (https://skfb.ly/pwnZy), under Creative Commons Attribution 4.0, credited on
// the game's Credits screen -- through build/kriss-hull.mjs: her hull, her
// island, her two funnels trunked down her starboard side and her galleries
// as one mesh in the Satsuma's colours; her flight deck taken up and its
// outline kept, for carrier.js to lay her planked runway over with her three
// lifts cut through it; and every gun the model stands on her cut free of
// her, each where the model put it.
//
// The model draws her guns as a handful of blocks and sticks, so where each
// stood is taken off it and the gun put back in its place is a better one
// the fleet already has (see build/borrow-guns.mjs): her six 12.7 cm/40 Type
// 89 twins and her 25 mm Type 96 twins are the Suzuya's, off "Japanese Light
// Cruiser 7-铃鹿（Suzuka）" by 全斗焕 (https://skfb.ly/owptP), CC BY 4.0.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-soryu-hull.mjs
import { prepare } from './kriss-hull.mjs';
import { borrowGuns } from './borrow-guns.mjs';
import { SATSUMA_PAINTS, inSatsuma, ijnPaint, BOOT } from './kriss-paints.mjs';

const OUT = 'client/js/render/soryuHull.data.js';
/** A 12.7 cm twin where the model stands one: its pivot, and the box round it. */
const dp = (x, z) => ({ x: [x - 4.6, x + 4.6], y: [8.75, 12.6], z: [z - 2.6, z + 2.6], pivot: [x, z], hullToo: true });
/** A 25 mm mounting in its tub: the gun stands on the tub's floor at `y`. */
const aa = (x, z, y = 10.7) => ({ x: [x - 2.0, x + 2.0], y: [y, y + 2.6], z: [z - 1.1, z + 1.1], pivot: [x, z], hullToo: true });

await prepare({
  name: 'Soryu', script: 'build/prepare-soryu-hull.mjs',
  src: 'assets/models/ijn_soryu-maximum-compressed.glb',
  out: OUT,
  credit: '"IJN Soryu" by 42manako (https://skfb.ly/pwnZy), CC BY 4.0',
  // 227.5 m over all, 7.62 m draught.
  loa: 227.5, draught: 7.62, bow: '-z', groupDepth: 2,
  // Her flight deck is carrier.js's own; the decks left of the model are
  // steel, in the Satsuma's grey.
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: inSatsuma(ijnPaint, { deck: () => false }), paintLines: [0, BOOT],
  // Thinned no further than a hundred and fifty thousand faces (fewer, and
  // her small fittings came out crumpled), her mountings no further than 8000.
  deckFallback: 9, decimate: true, hullTris: 150000, mountTris: 8000, rigging: { y: 12 },
  // Her island, well forward on her starboard side.
  // Her flight deck is flat but for its after end, which the model rounds
  // down six-tenths of a metre over its last seven: laid along that too.
  carrier: { minY: 9, island: { x0: -20, x1: -8.5, z0: 24, z1: 44, face: -9 }, profile: [[-111.25, 12.15], [-104.55, 12.75], [120, 12.75]] },
  // At the owner's asking: a slot right down through her at the after foot
  // of her island, between its platform and her flight deck. Plated across
  // just under her deck (more than `carrier.tol` under it, or it would be
  // taken up with the model's flight deck).
  plates: [{ y: 12.6, x: [-14.4, -11.8], z: [41.6, 43.0], like: [-12, 16, 36] }],
  // Her radio masts, lowered flat at her deck edge, stand a hand clear of
  // what carries them; and the struts under the after end of her flight
  // deck are left hanging when the model's deck is taken off for carrier.js's.
  floaters: { keep: [
    { x: [-16.5, -13.4], y: [20, 20.4], z: [-72, -40] }, { x: [13.3, 16.3], y: [20, 20.4], z: [-70, -37] },
    { x: [5.5, 15.5], y: [0.5, 12.6], z: [-95.5, -85.5] }, { x: [-15.6, -11.9], y: [11.6, 12.5], z: [-95.2, -88.8] },
    // (And the plate across the slot abaft her island, below.)
    { x: [-14.5, -11.7], y: [12.5, 12.7], z: [41.5, 43.1] },
  ] },
  wireTubes: {},
  innards: {},
  // A loose 12.7 cm barrel the model lays out across her after port sponson.
  removeFaces: [{ x: [-19.3, -12.8], y: [10.55, 11.1], z: [-63.4, -62.9] }],
  kinds: {
    // Her six 12.7 cm/40 Type 89 twins, in sponsons under her deck edge: two
    // to starboard forward and one aft, one to port forward and two aft.
    dp: { boxes: [
      dp(-14.08, 52.23), dp(-12.2, 65.7), dp(-14.1, -63.15),
      dp(13.19, 52.23), dp(14.8, -43.76), dp(14.21, -63.05),
    // The after starboard one stands on a sponson a hand under her deck
    // edge: set 0.55 m into its floor, its gunhouse's roof clears the strake
    // under her deck edge as it trains.
    ], gun: { whole: true, tris: 400, error: 0.05, sinks: [0, 0, 0.55, 0, 0, 0] } },
    // Her 25 mm Type 96 twins: three on her forecastle under the fore end of
    // her flight deck, and the rest in tubs along her galleries.
    aa2: { boxes: [
      aa(-3.27, 106.9, 10.4), aa(-0.29, 106.9, 10.4), aa(2.68, 106.9, 10.4),
      aa(14.25, 36.27), aa(14.25, 30.23), aa(14.25, 24.32),
      aa(14.6, -3.37), aa(14.25, -7.6), aa(14.25, -15.59), aa(14.25, -21.31),
      aa(-15.74, -25.88), aa(-14.73, -36.16), aa(-14.73, -46.3),
      aa(-14.5, -78.19), aa(-14.5, -84.68),
    ], min: 10, gun: { whole: true, tris: 200, error: 0.05 } },
  },
});
// The Mogami's Type 89 twin (the Suzuya's gunhouse stood up through her deck
// edge aft) and the Suzuya's 25 mm twin, in the Satsuma's grey.
await borrowGuns(OUT, { dp: ['mogami', 'sec'], aa2: ['suzuya', 'aa2'] }, { paint: [[0x25, 0x27, 0x2c], [0x13, 0x14, 0x17]] });
