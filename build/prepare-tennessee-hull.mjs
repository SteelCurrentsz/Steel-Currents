// DONOTREDO: the California is remade (Dec 2026 remake pass, again 19 Dec
// 2026): her own model in the Satsuma's colours and look, the model's
// doubled pieces taken off, every mounting the model draws cut free of her
// (her 14-inch, her 5"/38 twins, her quad Bofors and her Oerlikons), and
// checked (no holes, no misshapes, nothing extra; every mounting trains
// about its own seat). Leave her model and this file as they are.
// Remade again (20 Dec 2026, owner's asking: "EXACTLY the same and has
// EVERYTHING"): not thinned at all, so every door, scuttle, ladder, locker
// and raft net of her upperworks is there; planked only where the model
// planks her (its teak materials); the plates the model lays on her decks
// stood clear of them (`unfight`); and the faces the model leaves out put
// back: her stem and transom at her waterline (`plates`), the slot under
// and over her waterline band (`slots`) and every panel's missing half
// (`fillTris`, the slit up her deckhouse wall abreast her funnel).
//
// USS California (BB-44) off the owner's model of her -- "USS California" by
// HappySunpore (https://skfb.ly/oP7AS), under Creative Commons Attribution
// 4.0, credited on the game's Credits screen -- through build/kriss-hull.mjs,
// as she was rebuilt after Pearl Harbor: her hull and bulges, her tower
// bridge, her single funnel and her masts as one mesh, and every mounting of
// hers that trains cut free of her, each the model's own:
//   four triple 14-inch/50, two forward and two aft;
//   eight twin 5-inch/38 Mk 28, four a side at her deck edge;
//   ten quadruple 40 mm Bofors, four a side in their tubs about her
//   superstructure and one on her centreline over each end of it;
//   forty-three 20 mm Oerlikons.
// (Her class id stays `tennessee`, so saved load outs and designs still find
// her; she was the Tennessee until 19 Dec 2026, off this same model.)
//
// The model is a SketchUp export: each mounting is a component, so each is
// found by its component's nodes (`mesh` below), boxed round where it stands.
// The export carries the starboard half of her upperworks twice over, at the
// same place (104k faces drawn twice, which flickered), and other pieces
// doubled the same way: every mesh hung a second time at the same place is
// dropped (`doubled`), and the bow's centreline group drawn twice mirrored
// gives up its second copy.
//
//   npm i --no-save meshoptimizer@0.22 sharp     (see build/sculpt-source.mjs)
//   node build/prepare-tennessee-hull.mjs
import { readFileSync } from 'node:fs';
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, usnCruiserPaint, BOOT } from './kriss-paints.mjs';
import { mul, compose } from './glb-flatten.mjs';

const SRC = 'assets/models/uss_california-maximum-compressed.glb';
const OUT = 'client/js/render/tennesseeHull.data.js';

// ---- the model's nodes -------------------------------------------------------
const buf = readFileSync(new URL(`../${SRC}`, import.meta.url));
const J = JSON.parse(buf.subarray(20, 20 + buf.readUInt32LE(12)).toString());
const kids = (n) => J.nodes[n].children || [];
/** Every node under `n` (and `n`) that hangs a mesh: what claims a mounting's runs. */
const mesh = (...roots) => {
  const out = [];
  const walk = (n) => { if (J.nodes[n].mesh !== undefined) out.push(n); for (const c of kids(n)) walk(c); };
  for (const r of roots) walk(r);
  return out;
};
/** Every mesh hung a second time at the same place as one before it. */
const doubled = (() => {
  const seen = new Set(), out = [];
  const walk = (n, w) => {
    const m = mul(w, compose(J.nodes[n]));
    if (J.nodes[n].mesh !== undefined) {
      const k = `${J.nodes[n].mesh}:${Array.from(m, (v) => Math.round(v * 1000)).join(',')}`;
      if (seen.has(k)) out.push(n); else seen.add(k);
    }
    for (const c of kids(n)) walk(c, m);
  };
  for (const r of J.scenes[J.scene || 0].nodes) walk(r, Float64Array.from([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]));
  return out;
})();
// The bow's centreline group is drawn by both halves of her, mirrored: the
// second copy of its Oerlikon and its fittings (Component#136_7809 and
// Component#95_7798 under the port half's Component#15_7873).
const MIRRORED = mesh(19075, 19051);
console.log(`doubled: ${doubled.length} meshes hung twice; ${MIRRORED.length} mirrored twins`);

// A mounting: the model's component, boxed where it stands (her frame,
// metres: x to starboard, y up, z forward) with a hand of room round it.
const B = (nodes, [x0, x1], [y0, y1], [z0, z1], pad = 0.25) => ({
  x: [x0 - pad, x1 + pad], y: [y0 - pad, y1 + pad], z: [z0 - pad, z1 + pad], nodes: mesh(...nodes), hullToo: true, slack: 0.1,
});

// Her Oerlikons (Component#136), where each stands: [node, x0, y0, z0, x1, y1, z1],
// forward to aft, starboard first.
const OERLIKONS = [
  [18653, -0.56, 8.06, 71.22, 0.6, 10.18, 74.04],
  [1989, 1.53, 8.79, 67.97, 2.69, 10.9, 70.79],
  [4550, -2.36, 8.79, 67.97, -1.2, 10.9, 70.79],
  [2056, 7.8, 8.06, 25.1, 9.46, 10.18, 27.57],
  [4617, -9.13, 8.06, 25.1, -7.47, 10.18, 27.57],
  [1725, 6.42, 11.09, 24.97, 9.03, 13.21, 26.32],
  [4286, -8.7, 11.09, 24.97, -6.09, 13.21, 26.32],
  [2077, 10.12, 8.06, 22.98, 11.77, 10.18, 25.45],
  [4638, -11.44, 8.06, 22.98, -9.79, 10.18, 25.45],
  [1578, 7.39, 11.09, 22.57, 10, 13.21, 23.92],
  [4139, -9.67, 11.09, 22.57, -7.06, 13.21, 23.92],
  [1746, 8.36, 11.09, 20.17, 10.97, 13.21, 21.53],
  [4307, -10.64, 11.09, 20.17, -8.03, 13.21, 21.53],
  [1704, 9.33, 11.09, 17.77, 11.94, 13.21, 19.13],
  [4265, -11.61, 11.09, 17.77, -9, 13.21, 19.13],
  [2031, 4.3, 16, 10.66, 7.12, 18.12, 11.83],
  [4592, -6.79, 16, 10.66, -3.97, 18.12, 11.83],
  [1641, 7.74, 13.77, 3.57, 10.56, 15.88, 4.74],
  [4202, -10.23, 13.77, 3.57, -7.41, 15.88, 4.74],
  [1683, 7.75, 13.77, 1.05, 10.57, 15.88, 2.22],
  [4244, -10.24, 13.77, 1.05, -7.42, 15.88, 2.22],
  [1662, 7.76, 13.77, -1.48, 10.57, 15.88, -0.31],
  [4223, -10.24, 13.77, -1.48, -7.43, 15.88, -0.31],
  [1599, 7.76, 13.77, -4, 10.58, 15.88, -2.83],
  [4160, -10.25, 13.77, -4, -7.43, 15.88, -2.83],
  [1863, 8, 11.45, -16.73, 10.82, 13.57, -15.56],
  [4424, -10.49, 11.45, -16.73, -7.68, 13.57, -15.56],
  [1620, 8.01, 11.45, -19.12, 10.83, 13.57, -17.95],
  [4181, -10.5, 11.45, -19.12, -7.68, 13.57, -17.95],
  [1947, 14.02, 6.32, -22.24, 16.83, 8.44, -21.07],
  [4508, -16.51, 6.32, -22.24, -13.69, 8.44, -21.07],
  [1926, 11.03, 8.18, -24.44, 12.2, 10.29, -21.62],
  [4487, -11.87, 8.18, -24.44, -10.71, 10.29, -21.62],
  [1884, 3.3, 11.26, -26.11, 6.12, 13.38, -24.94],
  [4445, -5.79, 11.26, -26.11, -2.98, 13.38, -24.94],
  [1905, 3.31, 11.27, -28.7, 6.13, 13.39, -27.54],
  [4466, -5.8, 11.27, -28.7, -2.98, 13.39, -27.54],
  [1968, 8.98, 5.46, -39.52, 11.41, 7.57, -37.81],
  [4529, -11.08, 5.46, -39.52, -8.65, 7.57, -37.81],
  [18903, 1.99, 12.83, -41.39, 3.16, 14.95, -38.57],
  [18952, -3.35, 12.83, -41.41, -2.18, 14.95, -38.59],
  [2010, 2.63, 5.54, -92.02, 5.06, 7.66, -90.31],
  [4571, -4.73, 5.54, -92.02, -2.3, 7.66, -90.31],
];

// What stands on No.3's roof less its two Oerlikons, which are mountings of their own.
const ROOF_TUBS = (() => {
  const guns = new Set(mesh(18903, 18952));
  return { x: [-4.6, 4.6], y: [12.5, 15.2], z: [-41.6, -35], nodes: mesh(18901, 18950).filter((n) => !guns.has(n)), hullToo: true, slack: 0.1 };
})();

// Her planking is where the model planks her (20 Dec 2026, owner's asking):
// the faces it draws in its deck-plank pictures (boat_deck, Wood_Floor_Light)
// are the Satsuma's teak and every other face her grey, so the hatches, blast
// plates and fittings' feet the model lays on her deck in steel stay steel
// (read by height, they had been planked, in patches). Her boot topping, her
// bottom and her screws as usnCruiserPaint lays them.
const WOOD = new Set(J.materials.map((m, i) => (/^(boat_deck|Wood_Floor_Light(_0)?)$/.test(m.name) ? i : -1)).filter((i) => i >= 0));
console.log(`planked materials: ${[...WOOD].join(', ')}`);
const californiaPaint = (f) => {
  const k = usnCruiserPaint(f);
  if (k === 'bottom' || k === 'boot' || k === 'dark') return k;
  return !f.kind && f.up && WOOD.has(f.mat) ? 'wood' : 'grey';
};

await prepare({
  name: 'California', script: 'build/prepare-tennessee-hull.mjs',
  src: SRC, out: OUT,
  credit: '"USS California" by HappySunpore (https://skfb.ly/oP7AS), CC BY 4.0',
  // 190.3 m over all (624 ft), 9.2 m deep.
  loa: 190.3, draught: 9.2, bow: '+x', groupDepth: 2,
  paints: SATSUMA_PAINTS, deckPaints: ['wood'], paint: californiaPaint, paintLines: [0, BOOT],
  // Not thinned at all (20 Dec 2026, owner's asking): thinned to 150k faces
  // her upperworks lost their doors, scuttles, wall ladders, lockers and
  // raft nets, and walls came out notched; every face of the model is kept.
  deckFallback: 8, decimate: false, amax: 2.0,
  drop: [...doubled, ...MIRRORED],
  // Her forecastle deck runs from her stem to z -24.4, 8.06 m up, her main
  // deck abaft it at 5.38. Read at her deck edge, the tops of her bulges
  // (5.4 m, outside her old side) were taken for her deck from her bow to
  // her bridge, and her forecastle's teak there came out grey.
  deckRuns: [{ z: [-24.3, 97], y: 8.06 }, { z: [-97, -24.5], y: 5.38 }],
  weldHalves: true,
  // The plates, hatch tops and fittings' feet the model lays right on her
  // planking stand 2 cm proud of it, so the two don't flicker.
  unfight: {},
  // Whatever hangs clear of her goes.
  floaters: {},
  // The model leaves her port bulge open along its top: her starboard
  // bulge and the side over it copied across.
  mirrorBox: [{ x: [10.5, 17.6], y: [-0.8, 6.6], z: [-96, 96] }],
  // Her waterline band (0.6 m under her waterline to 1.56 m over it) leaves
  // out a face at each end: one a side at her stem, the forward half of its
  // last panel, and a wedge in the middle of her transom -- open slots into
  // her from ahead and astern (20 Dec 2026, owner's asking). Plated.
  plates: [
    { poly: [[1.602, -0.6, 83.623], [0, -0.603, 87.474], [0, 1.565, 87.874]] },
    { poly: [[-1.602, -0.6, 83.623], [0, -0.603, 87.474], [0, 1.565, 87.874]] },
    { poly: [[0, -0.6, -94.933], [0.33, 1.565, -94.933], [-0.33, 1.565, -94.933]] },
  ],
  // And it is drawn wider than her bottom plating's top edge under it and
  // the plating's foot over it, leaving a flat slot up to 0.8 m wide along
  // her side, open into her (seen from astern, a ragged edge at her
  // waterline): plated across.
  slots: [{ y: -0.603 }, { y: 1.5645 }],
  // And elsewhere: a panel drawn as two triangles with one left out (a
  // sliver slit up her deckhouse's port wall abreast her funnel) put back.
  fillTris: {},
  // Nothing of the model is taken off her (20 Dec 2026, owner's asking): her
  // pennant at the foremast head and the SK radar on her mainmast's pole,
  // taken off while she was thinned, are hers again.
  rigging: { y: 16 },
  wireTubes: {},
  kinds: {
    // Her four triple 14-inch/50 Mk 4 (Component#6): No.1 on her forecastle
    // and No.2 superfiring over it, trained ahead; No.3 superfiring over
    // No.4 aft, trained astern.
    main: { boxes: [
      B([7398], [-6.1, 5.9], [8.0, 12.2], [39.1, 61.9], 0.4),
      B([7567], [-6.1, 5.9], [11.7, 15.8], [25.6, 48.4], 0.4),
      // No.3 carries two 20 mm tubs on her roof (Component#156, with their
      // lockers and ladders): they go round with her, their Oerlikons
      // riding her (`turret` in her class).
      { ...B([7736], [-6.1, 5.9], [8.7, 12.8], [-56.1, -33.3], 0.4), also: [ROOF_TUBS] },
      B([7229], [-6.1, 5.9], [5.0, 9.2], [-69.6, -46.8], 0.4),
    ], gun: { guns: 3, minLen: 6, barrelTris: 900, bagsUp: true, bagR: 0.9, bagReach: 2, test: (q) => (q.px1 - q.px0 > 0.9 && q.px1 - q.px0 < 1.3 && q.pz1 - q.pz0 > 11) || (q.px1 - q.px0 < 0.3 && q.py1 - q.py0 < 0.5 && q.pz1 - q.pz0 > 6 && Math.abs(q.px0 + q.px1) < 0.8), faceFromRoot: -1.7, tris: 3600, error: 0.005, rests: [0, 0, Math.PI, Math.PI],
      // Each turns 6.52 m ahead of its gunhouse's after end (the four are
      // one component): on No.2's barbette, fitted at z 32.16, and No.3's at
      // -39.6; No.1 and No.4 stand on her deck with theirs under it.
      pivots: [[0, 45.64], [0, 32.16], [0, -39.86], [0, -53.35]] } },
    // Her eight twin 5-inch/38 Mk 28 (Component#13), four a side at her deck
    // edge: the forward and after pair on her main deck, the middle two a
    // deck higher. Starboard then port, forward to aft.
    sec: { boxes: [
      B([1215], [12.2, 17.4], [8.5, 12.2], [9.7, 16.9]),
      B([852], [12.0, 17.2], [11.4, 15.1], [-0.2, 7.0]),
      B([489], [12.0, 17.1], [11.4, 15.1], [-10.7, -3.6]),
      B([126], [11.9, 17.1], [8.5, 12.2], [-20.4, -13.3]),
      B([3776], [-17.0, -11.8], [8.5, 12.2], [9.7, 16.9]),
      B([3413], [-16.9, -11.7], [11.4, 15.1], [-0.2, 7.0]),
      B([3050], [-16.8, -11.6], [11.4, 15.1], [-10.7, -3.6]),
      B([2687], [-16.8, -11.6], [8.5, 12.2], [-20.4, -13.3]),
    ], gun: { guns: 2, minLen: 1.5, barrelTris: 500, tris: 6000, error: 0.004, test: (q) => q.px1 - q.px0 < 0.45 && q.py1 - q.py0 < 0.45 && q.pz1 - q.pz0 > 3.2 } },
    // Her ten quadruple 40 mm Bofors (two Component#64 halves each): on her
    // centreline over her bridge, four a side in their tubs, and on her
    // centreline over her after superstructure.
    aa4: { boxes: [
      B([19357], [-1.9, 1.9], [17.7, 19.0], [23.5, 26.8]),
      B([2098], [7.4, 11.2], [13.4, 14.7], [13.4, 16.8]),
      B([2245], [7.7, 11.5], [14.4, 15.7], [8.9, 12.2]),
      B([2392], [4.6, 8.5], [13.8, 15.1], [-14.6, -11.3]),
      B([2539], [10.7, 14.6], [6.0, 7.3], [-37.4, -34.1]),
      B([4659], [-10.9, -7.0], [13.4, 14.7], [13.4, 16.8]),
      B([4806], [-11.2, -7.3], [14.4, 15.7], [8.9, 12.2]),
      B([4953], [-8.2, -4.3], [13.8, 15.1], [-14.6, -11.3]),
      B([5100], [-14.3, -10.4], [6.0, 7.3], [-37.4, -34.1]),
      B([1767, 4328], [-1.8, 2.1], [16.2, 17.5], [-31.7, -28.4]),
    ],
    // The model draws her forward quads trained ahead and her after ones
    // (the tubs abaft her funnel, the pair aft and the one over her after
    // superstructure) trained astern; their barrels in short lengths and
    // rings (each a run of its own): every slim run before the mounting's
    // face goes up with the guns.
    gun: { guns: 4, minLen: 1, barrelTris: 300, tris: 5000, error: 0.003, rests: [0, 0, 0, Math.PI, Math.PI, 0, 0, Math.PI, Math.PI, Math.PI],
      test: (q) => q.px1 - q.px0 < 0.25 && q.py1 - q.py0 < 0.25 && q.pz1 > q.face + 0.15 } },
    // Her forty-three Oerlikons (Component#136), each the model's own.
    oer: { boxes: OERLIKONS.map(([n, x0, y0, z0, x1, y1, z1]) => B([n], [x0, x1], [y0, y1], [z0, z1], 0.15)), gun: { whole: true, tris: 1500, error: 0.002 } },
  },
});
