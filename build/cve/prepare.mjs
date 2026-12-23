// Steel Currents: Naval Battles. What prepare-casablanca-hull.mjs and
// prepare-bogue-hull.mjs share: the escort carriers made for the game in Blender
// (build/cve/), cut for it by build/kriss-hull.mjs. Each mounting's seat, bearing
// and trunnions come out of the .glb itself, where run.py put them.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { prepare } from '../kriss-hull.mjs';
import { SATSUMA_PAINTS, BOOT } from '../kriss-paints.mjs';

export async function cutCarrier({ name, id, loa, draught, minY, profile, island, half }) {
  const src = `assets/models/USS-${name}-blender.glb`;
  const buf = readFileSync(fileURLToPath(new URL(`../../${src}`, import.meta.url)));
  const j = JSON.parse(buf.toString('utf8', 20, 20 + buf.readUInt32LE(12)));
  const mat = j.materials.map((m) => m.name);
  const byKind = {};
  j.nodes.forEach((n, i) => {
    if (!n.extras || !n.extras.seat) return;
    (byKind[n.extras.kind] ||= []).push({ set: [i, j.nodes.findIndex((q) => q.name === `${n.name}_Guns`)], seat: n.extras.seat, trunnion: n.extras.trunnion });
  });
  const FACES = { dp: [6000, 1400], sg51: [4000, 1200], aa2: [3200, 1600], aa1: [1400, 1300] };
  const kinds = {};
  for (const [kind, list] of Object.entries(byKind)) {
    kinds[kind] = {
      auto: { sets: list.map((m) => m.set), ordered: true, regions: [{}], size: [0, 14], minFaces: 20, gap: 3 },
      gun: { guns: kind === 'aa2' ? 2 : 1, tris: FACES[kind][0], barrelTris: FACES[kind][1], shared: true,
        pivots: list.map(({ seat: [x, y, z] }) => [x, z, y]), rests: list.map((m) => m.seat[3]),
        lifts: { nodes: list.map((m) => m.set[1]), trunnion: list[0].trunnion, pitch: 0 } },
    };
  }
  /** Her own paint by the model's materials, in the Satsuma's colours: steel decks, as an American carrier's were. */
  const PAINT = { dark: 'dark', deck: 'deck', wood: 'wood', canvas: 'canvas', glass: 'glass', gun: 'gun', black: 'black', brass: 'brass' };
  const paint = (f) => {
    const m = mat[f.mat];
    if (m === 'hull' || (f.cy < BOOT && !f.kind)) {
      if (f.cy < -0.02) return 'bottom';
      if (f.cy < BOOT) return 'boot';
    }
    return PAINT[m] || 'grey';
  };
  await prepare({
    name, script: `build/prepare-${id}-hull.mjs`, src, out: `client/js/render/${id}Hull.data.js`,
    credit: `USS ${name}, made for Steel Currents`, brand: true,
    loa, draught, bow: '+z', reshape: (m) => trueSize(m, j, loa, draught),
    paints: { ...SATSUMA_PAINTS, deck: 0x4b4d52, glass: 0x1d262d, canvas: 0x8a8678, gun: 0x2c2f33, black: 0x121417, brass: 0x9a7a3c, wood: 0x7d6a52 }, deckPaints: ['wood'],
    paint, paintLines: [0, BOOT], deckFallback: 5,
    // Made for the game, face by face: nothing of her is thinned or taken off.
    decimate: false, mountTris: 8000, amax: 2.0, wound: true, cutAll: true, weldHalves: true,
    rigging: { y: 99 },
    carrier: { minY, profile, island, half },
    kinds,
  });
}

/** The model stays the size and at the depth it was made: the pipeline would size her by her crane and her lift gear. */
function trueSize(model, j, loa, draught) {
  const { P } = model;
  let z0 = Infinity, z1 = -Infinity, keel = Infinity, x0 = Infinity, x1 = -Infinity;
  const hull = j.nodes.findIndex((n) => n.name === 'Hull');
  for (let t = 0; t < model.T.length; t++) {
    if (model.L[Math.floor(t / 3)] !== hull) continue;
    const v = model.T[t] * 3;
    z0 = Math.min(z0, P[v + 2]); z1 = Math.max(z1, P[v + 2]); keel = Math.min(keel, P[v + 1]); x0 = Math.min(x0, P[v]); x1 = Math.max(x1, P[v]);
  }
  const s = loa / (z1 - z0), mid = (z0 + z1) / 2, ctr = (x0 + x1) / 2;
  for (let i = 0; i < P.length; i += 3) { P[i] = (P[i] - ctr) * s; P[i + 1] = (P[i + 1] - keel) * s - draught; P[i + 2] = (P[i + 2] - mid) * s; }
  console.log(`true size: x${s.toFixed(5)}`);
}
