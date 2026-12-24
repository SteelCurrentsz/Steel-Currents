// Steel Currents: Naval Battles. The model is the game's own, and carries its mark (build/brand.mjs).
//
// Cut the owner's model of the Dutch light cruiser De Ruyter for the game (see
// build/kriss-hull.mjs): her hull, her tower and bridge, her funnel, her
// after deckhouse, boats and every fitting on her as one mesh in the
// Satsuma's paints; and every mounting of hers that trains -- her three twin
// and one single 15 cm turrets, her five twin 40 mm Bofors and her four twin
// 0.5 in machine guns -- cut free of her, each as the model draws it.
//
//   node build/prepare-deruyter-hull.mjs
//
// Reads assets/models/HNLMS_De_Ruyter_1935-high-quality-compressed.glb, made
// for the game off her plan of 1941 and photographs of her. Its crew, its
// flags, its catapult and its two Fokkers come off her here: the game works
// her catapult and flies her Fokkers itself (seaplaneFits.js).
// Writes client/js/render/deruyterHull.data.js, which is committed.
import { prepare } from './kriss-hull.mjs';
import { SATSUMA_PAINTS, BOOT, onWeatherDeck } from './kriss-paints.mjs';

// The model's materials, by number.
const DECK = 0, BRONZE = 23;
const [GLASS, BLACK, CANVAS, RED, WHITE, WOOD, BLUE, TEAK, ORANGE, LENS] = [3, 6, 7, 10, 11, 12, 17, 18, 20, 21];
const FLAG = new Set([RED, WHITE, BLUE, ORANGE]);
const DEG = Math.PI / 180;
const BOAT_GEAR = 3, RIGGING = 79, DECK_FITTINGS = 63, HULL = 71, HULL_FITTINGS = 72;

/**
 * The model at its own size: the pipeline brings what it reads to her length
 * over all, and it reads the ensign staff leaning out past her stern. Her hull
 * is 170.9 m from stem to stern, floated with her keel 4.92 m down.
 */
function trueSize(model) {
  const { P } = model;
  let z0 = Infinity, z1 = -Infinity, keel = Infinity;
  for (let t = 0; t < model.T.length; t++) {
    const v = model.T[t] * 3, node = model.L[Math.floor(t / 3)];
    if (node === HULL) { z0 = Math.min(z0, P[v + 2]); z1 = Math.max(z1, P[v + 2]); }
    if (node === HULL || node === HULL_FITTINGS) keel = Math.min(keel, P[v + 1]);
  }
  const s = 170.9 / (z1 - z0), mid = (z0 + z1) / 2;
  for (let i = 0; i < P.length; i += 3) { P[i] *= s; P[i + 1] = (P[i + 1] - keel) * s - 4.92; P[i + 2] = (P[i + 2] - mid) * s; }
  console.log(`true size: x${s.toFixed(4)}`);
}

/** Her screws' blades and bosses, which the game's own turning bronze ones stand in for
 * (sternGearFits.js), and her flags: the coloured cloth in her rigging, and the ensign on its staff over her stern. */
function strikeFlags(model) {
  const { P } = model, keep = [];
  for (let t = 0; t < model.T.length / 3; t++) {
    const y = P[model.T[t * 3] * 3 + 1], z = P[model.T[t * 3] * 3 + 2];
    const cloth = FLAG.has(model.M[t]) && (model.L[t] === RIGGING || (model.L[t] === DECK_FITTINGS && Math.abs(z) > 78 && y > 6));
    const screw = model.L[t] === HULL_FITTINGS && model.M[t] === BRONZE;
    if (!cloth && !screw) keep.push(t);
  }
  console.log(`flags struck, screws unshipped: ${model.T.length / 3 - keep.length} faces`);
  model.T = keep.flatMap((t) => [model.T[t * 3], model.T[t * 3 + 1], model.T[t * 3 + 2]]);
  for (const k of ['O', 'G', 'L', 'M']) model[k] = keep.map((t) => model[k][t]);
}

/**
 * Her bower anchors and the frames of their recesses, off at the owner's asking
 * (22 Dec 2026): every run of her side's fittings that lies wholly in that
 * stretch of her bow, but for the scuttles there.
 */
function weighAnchors(model) {
  const { P, T, L } = model;
  const id = new Map(), up = [];
  const find = (a) => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; };
  const point = (v) => {
    const k = `${Math.round(P[v * 3] * 500)},${Math.round(P[v * 3 + 1] * 500)},${Math.round(P[v * 3 + 2] * 500)}`;
    if (!id.has(k)) { id.set(k, up.length); up.push(up.length); }
    return id.get(k);
  };
  const at = new Map();
  for (let t = 0; t < L.length; t++) {
    if (L[t] !== HULL_FITTINGS || P[T[t * 3] * 3 + 2] < 70) continue;
    const w = [0, 1, 2].map((k) => point(T[t * 3 + k]));
    up[find(w[1])] = find(w[0]); up[find(w[2])] = find(w[0]);
    at.set(t, w[0]);
  }
  const runs = new Map();
  for (const [t, w] of at) {
    const r = find(w), b = runs.get(r) || { y: [1e9, -1e9], z: [1e9, -1e9] };
    for (let k = 0; k < 3; k++) {
      const v = T[t * 3 + k] * 3;
      b.y = [Math.min(b.y[0], P[v + 1]), Math.max(b.y[1], P[v + 1])];
      b.z = [Math.min(b.z[0], P[v + 2]), Math.max(b.z[1], P[v + 2])];
    }
    runs.set(r, b);
  }
  const theirs = ({ y, z }) => y[0] > 1.3 && y[1] < 4.95 && z[0] > 74.2 && z[1] < 82.2 && !(y[0] > 2.9 && y[1] < 3.45);
  const keep = [];
  for (let t = 0; t < L.length; t++) if (!at.has(t) || !theirs(runs.get(find(at.get(t))))) keep.push(t);
  console.log(`anchors weighed: ${L.length - keep.length} faces`);
  model.T = keep.flatMap((t) => [T[t * 3], T[t * 3 + 1], T[t * 3 + 2]]);
  for (const k of ['O', 'G', 'L', 'M']) model[k] = keep.map((t) => model[k][t]);
}

/** The model's own paint, by its materials, in the Satsuma's colours. */
function paint(f) {
  if (f.kind === 'screw') return 'dark';
  if (f.cy < -0.02) return 'bottom';
  if (f.shell && f.cy < BOOT) return 'boot';
  if (f.mat === GLASS || f.mat === LENS) return 'glass';
  if (f.mat === BLACK) return 'dark';
  if (f.mat === CANVAS) return 'canvas';
  // Her weather decks planked right out to the side, as the Satsuma's are.
  // (Her upper deck runs on over the break to her quarterdeck, round X turret,
  // where her deck reads as the quarterdeck beside it.)
  const xDeck = f.cz < -36 && f.cz > -50.5 && f.cy > 5.9 && f.cy < 6.9;
  if ((f.mat === TEAK || f.mat === DECK) && f.up && (onWeatherDeck(f) || xDeck)) return 'wood';
  if (f.mat === WOOD && f.up) return 'wood';
  return 'grey';
}

await prepare({
  name: 'De Ruyter', script: 'build/prepare-deruyter-hull.mjs',
  src: 'assets/models/HNLMS_De_Ruyter_1935-high-quality-compressed.glb',
  out: 'client/js/render/deruyterHull.data.js',
  credit: 'HNLMS De Ruyter (1935), made for Steel Currents', brand: true,
  loa: 170.9, draught: 4.92, bow: '+x',
  // Her two gigs abreast Y turret go with them, at the owner's asking (24 Dec
  // 2026), and their davits and chocks: they stood in the way of his training.
  drop: [/^Crew_/, /^Fokker_/, 'Catapult_Heinkel', /^Aircraft_Trolley/, /^Gig_/],
  removeFaces: [{ node: BOAT_GEAR, z: [-56, -50] }],
  reshape: (model) => { trueSize(model); strikeFlags(model); weighAnchors(model); },
  paints: { ...SATSUMA_PAINTS, glass: 0x1d262d, canvas: 0x6f6d66 }, deckPaints: ['wood'],
  paint, paintLines: [0, BOOT],
  deckFallback: 5, decimate: true, hullTris: +(process.env.HULL_TRIS || 180000), mountTris: 8000, hullError: 0.0015, amax: 2.0,
  weldHalves: true, pinFine: 0.12,
  // Her bilge keels came out notched when her bottom was thinned.
  pinUnder: true,
  // Her after rangefinder's tube, which the model stands a hand clear of its hood.
  floaters: { keep: [{ x: [-2.2, 2.2], y: [13.8, 15.8], z: [-22.5, -17.5] }] }, wound: true, ...(process.env.GUNS_ONLY ? { hullError: 1, hullTris: 20000 } : {}),
  kinds: {
    // Each turns where the model turns it, and what elevates is a piece of
    // the model to itself, on the trunnions the model hangs it by.
    // A and the single B superfiring over it forward, X superfiring over Y aft.
    main: { auto: { sets: [[86, 87, 106], [89, 109], [91, 92, 107], [94, 95, 108]], regions: [{}], size: [0, 20], minFaces: 20, gap: 3 },
      gun: { guns: [2, 1, 2, 2], tris: 8000, barrelTris: 4000, pivots: [[0, 52.468, 6.369], [0, 42.084, 9.92], [0, -42.267, 6.489], [0, -56.01, 4.435]],
        rests: [0, 0, Math.PI, Math.PI],
        lifts: { nodes: [86, 87, 89, 91, 92, 94, 95], trunnion: [[1.56, 0.45], [1.38, 0.45], [1.56, 0.45], [1.56, 0.45]], pitch: 3 * DEG } } },
    // Her twin 40 mm Bofors on their Hazemeyer mountings, on her after
    // deckhouse, bow first and starboard first.
    bofors: { auto: { sets: [[4, 101], [6, 102], [8, 103], [10, 104], [12, 105]], regions: [{}], size: [0, 8], minFaces: 20, gap: 3 },
      gun: { guns: 2, tris: 6000, barrelTris: 3000, pivots: [[-3.8, -19.24, 11.47], [3.8, -19.24, 11.47], [-3.8, -24.249, 11.47], [3.8, -24.249, 11.47], [0, -27.303, 11.47]],
        rests: [-42 * DEG, 42 * DEG, -136 * DEG, 136 * DEG, Math.PI],
        lifts: { nodes: [4, 6, 8, 10, 12], trunnion: [1.25, 0], pitch: [42, 42, 38, 38, 28].map((d) => d * DEG) } } },
    // Her twin 0.5 in machine guns: a pair on her tower, a pair on her bridge wings.
    mg: { auto: { nodes: [73, 74, 75, 76], byNode: true, regions: [{}], size: [0, 5], minFaces: 10, gap: 3 },
      gun: { guns: 2, minLen: 0.6, pitch: 24 * DEG, face: 0.2, tris: 1976, barrelTris: 800, pivots: [[-1.55, 35.854, 20.83], [1.55, 35.854, 20.83], [-4.4, 31.455, 10.8], [4.4, 31.455, 10.8]],
        rests: [-18 * DEG, 18 * DEG, -35 * DEG, 35 * DEG] } },
  },
});
