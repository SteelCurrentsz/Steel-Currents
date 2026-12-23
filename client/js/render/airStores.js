// What hangs under the modern aeroplanes: missiles, bombs, rocket pods and
// torpedoes, on the stations shared/airstores.js gives them.
//
// Each kind of store is one welded, painted geometry, drawn as one instanced
// batch for every aeroplane in the sky, so a sky full of loaded Hornets is a
// dozen draw calls. A round is left out as soon as the wire says it has gone,
// and the missile in the air starts from that very station.
import * as THREE from '../../../vendor/three.module.js';
import { sendUsed } from './sent.js';
import { stationsOf } from '../../../shared/airstores.js';
import { MISSILE_CODE } from '../../../shared/sim.js';
import { MISSILE_SHAPES, buildMissile } from './missiles.js';

const TUBES = new Set(['vikhr', 'ataka', 'iglav']);
const GREY = [0.30, 0.31, 0.32], DARK = [0.03, 0.03, 0.035], OLIVE = [0.10, 0.115, 0.07], YELLOW = [0.6, 0.4, 0.05];

let MAT = null;
const material = () => {
  if (!MAT) {
    MAT = new THREE.MeshPhongMaterial({ vertexColors: true, specular: 0x2a2e32, shininess: 24, side: THREE.DoubleSide });
    MAT.userData.painted = true;
  }
  return MAT;
};

/** Everything in `list` ([geometry, colour, matrix]) as one painted geometry. */
function weld(list) {
  const pos = [], nor = [], col = [];
  const v = new THREE.Vector3(), n3 = new THREE.Matrix3();
  for (const [g0, c, m = null] of list) {
    const g = g0.index ? g0.toNonIndexed() : g0;
    const P = g.attributes.position, N = g.attributes.normal;
    if (m) n3.getNormalMatrix(m);
    for (let i = 0; i < P.count; i++) {
      v.fromBufferAttribute(P, i); if (m) v.applyMatrix4(m); pos.push(v.x, v.y, v.z);
      v.fromBufferAttribute(N, i); if (m) v.applyMatrix3(n3).normalize(); nor.push(v.x, v.y, v.z);
      col.push(c[0], c[1], c[2]);
    }
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  out.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  return out;
}
const lathe = (profile, seg = 14) => {
  const g = new THREE.LatheGeometry(profile.map(([z, r]) => new THREE.Vector2(Math.max(r, 1e-4), z)), seg);
  g.rotateX(Math.PI / 2);
  return g;
};
const fins = (n, r, span, chord, z, a0 = Math.PI / 4) => Array.from({ length: n }, (_, i) => {
  const g = new THREE.BoxGeometry(0.02, span, chord);
  g.translate(0, r + span / 2, z);
  g.rotateZ(a0 + (i * 2 * Math.PI) / n);
  return g;
});

const GEO = new Map();
/** A store's geometry about its own middle, nose +z. `gone` is what is left of a tube with its round away. */
function geometryOf(kind) {
  let g = GEO.get(kind);
  if (g) return g;
  if (kind === 'pylon') g = weld([[new THREE.BoxGeometry(1, 1, 1), GREY]]);
  else if (kind === 'bomb') {
    g = weld([[lathe([[-1.1, 0.05], [-0.9, 0.09], [-0.45, 0.137], [0.35, 0.137], [0.75, 0.1], [1.0, 0.045], [1.1, 0]]), OLIVE],
      [lathe([[0.62, 0.119], [0.66, 0.117], [0.7, 0.112]]), YELLOW], ...fins(4, 0.05, 0.2, 0.34, -0.88).map((f) => [f, OLIVE])]);
  } else if (kind === 'pod') {
    g = weld([[lathe([[-1.35, 0], [-1.35, 0.11], [-1.0, 0.2], [1.1, 0.2], [1.22, 0.18], [1.22, 0]]), GREY],
      ...Array.from({ length: 13 }, (_, i) => {
        const c = new THREE.CircleGeometry(0.036, 8), a = (i * Math.PI) / 4;
        c.translate(i < 8 ? Math.cos(a) * 0.135 : i < 12 ? Math.cos(a * 2) * 0.06 : 0, i < 8 ? Math.sin(a) * 0.135 : i < 12 ? Math.sin(a * 2) * 0.06 : 0, 1.225);
        return [c, DARK];
      })]);
  } else if (kind === 'fish') {
    g = weld([[lathe([[-1.3, 0], [-1.3, 0.06], [-1.0, 0.162], [1.1, 0.162], [1.25, 0.12], [1.3, 0]]), GREY],
      [lathe([[0.86, 0.165], [1.1, 0.165], [1.25, 0.122], [1.302, 0]]), DARK], ...fins(4, 0.05, 0.12, 0.2, -1.12).map((f) => [f, GREY])]);
  } else if (TUBES.has(kind.replace('*', ''))) {
    // In its tube, a pale cap over its nose; gone, the tube open at both ends.
    const S = MISSILE_SHAPES[MISSILE_CODE[kind.replace('*', '')]];
    const l = S.len * 0.52, r = S.r * 1.18;
    g = weld([[lathe([[-l, r * 0.8], [-l, r], [l, r], [l, r * 0.8]]), OLIVE],
      [lathe([[l - 0.03, r * 0.92], [l - 0.03, 0]]), kind.endsWith('*') ? DARK : [0.42, 0.40, 0.33]], [lathe([[-l + 0.03, 0], [-l + 0.03, r * 0.92]]), DARK]]);
  } else {
    const m = buildMissile(MISSILE_CODE[kind] || 'h', { flame: false });
    const { booster, wings, swing } = m.userData;
    // No booster under a wing, and swing wings lie along its belly.
    if (booster) m.remove(booster);
    if (swing) { wings.children[0].rotation.y = 1.5; wings.children[1].rotation.y = -1.5; }
    m.updateMatrixWorld(true);
    const list = [];
    m.traverse((o) => { if (o.isMesh) list.push([o.geometry, o.material.color.toArray(), o.matrixWorld]); });
    g = weld(list);
  }
  GEO.set(kind, g);
  return g;
}

/** How thick a store is across its middle, for where its pylon ends. */
const thick = (kind) => ({ bomb: 0.137, pod: 0.2, fish: 0.162 }[kind] ?? MISSILE_SHAPES[MISSILE_CODE[kind]]?.r ?? 0.1);

const PLANS = new Map();
/** Every station of a load as it is drawn: `{ kind, at: Matrix4, n, x, y, z }`, and the pylons over them. */
export function planOf(type, load, standoff = null) {
  const key = `${type}:${load}:${standoff || ''}`;
  if (PLANS.has(key)) return PLANS.get(key);
  const L = stationsOf(type, load);
  let out = null;
  if (L) {
    out = [];
    const count = {}, arms = new Set();
    for (const [k0, x, y, z, top] of L) {
      if (k0 === 'rack') {
        out.push({ kind: 'pylon', n: -1, x, y, z, at: new THREE.Matrix4().makeScale(0.46, 0.07, 1.2).setPosition(x, y, z) });
        continue;
      }
      // Two ships' Kamovs call different missiles their anti-ship load.
      const kind = standoff && k0 === 'kh35' ? standoff : k0;
      const n = (count[kind] = (count[kind] ?? -1) + 1);
      out.push({ kind, n, x, y, z, at: new THREE.Matrix4().makeTranslation(x, y, z) });
      if (!top) continue;
      const foot = y + thick(kind) * 0.8;
      if (top - foot > 0.02) {
        out.push({ kind: 'pylon', n: -1, x, y, z, at: new THREE.Matrix4().makeScale(0.1, top - foot, 1.3).setPosition(x, (top + foot) / 2, z) });
      }
      // A helicopter's stores ride on an arm out from her side.
      const arm = ARMS[type];
      if (arm && !arms.has(Math.sign(x))) {
        arms.add(Math.sign(x));
        const x0 = arm, x1 = Math.max(...L.map((s) => Math.abs(s[1]))) + 0.06;
        out.push({ kind: 'pylon', n: -1, x, y, z, at: new THREE.Matrix4().makeScale(x1 - x0, 0.08, 0.75).setPosition(Math.sign(x) * (x0 + x1) / 2, top, z) });
      }
    }
  }
  PLANS.set(key, out);
  return out;
}
/** How far out a helicopter's side is where her arm leaves it. */
const ARMS = { ka27: 0.85 };

/** What is drawn at a station: the round, what is left of its tube, or nothing. */
function shown(s, fired, dropped) {
  if (s.n < 0) return 'pylon';
  if (s.kind === 'pod') return 'pod';
  const gone = s.kind === 'bomb' || s.kind === 'fish' ? dropped : s.n < ((fired && fired[s.kind]) || 0);
  if (!gone) return s.kind;
  return TUBES.has(s.kind) ? `${s.kind}*` : null;
}

/** The loads of every flight in the air, instanced. */
export class HungStores {
  constructor(scene, max = 480) {
    this.scene = scene;
    this.max = max;
    this.batches = {};
    this.m = new THREE.Matrix4();
  }

  batch(kind) {
    let b = this.batches[kind];
    if (!b) {
      const mesh = new THREE.InstancedMesh(geometryOf(kind), material(), this.max);
      mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      mesh.frustumCulled = false;
      mesh.count = 0;
      mesh.visible = false;
      this.scene.add(mesh);
      b = this.batches[kind] = { mesh, n: 0 };
    }
    return b;
  }

  begin() { for (const k in this.batches) this.batches[k].n = 0; }

  /** Hang a machine's load on her: `trim` her load, what has gone, and `lost(x, y, z)` whether what it hangs on has. */
  hang(type, body, trim, lost = null) {
    const plan = trim && trim.load ? planOf(type, trim.load, trim.standoff) : null;
    if (!plan) return;
    for (const s of plan) {
      if (lost && lost(s.x, s.y, s.z)) continue;
      const k = shown(s, trim.fired, trim.gone);
      if (!k) continue;
      const b = this.batch(k);
      if (b.n >= this.max) continue;
      b.mesh.setMatrixAt(b.n++, this.m.multiplyMatrices(body, s.at));
    }
  }

  end() {
    for (const k in this.batches) {
      const b = this.batches[k];
      b.mesh.count = b.n;
      b.mesh.visible = b.n > 0;
      if (b.n) sendUsed(b.mesh.instanceMatrix, b.n);
    }
  }
}

/** Hang a load on one aeroplane model of her own -- one on a deck -- in place of whatever is on it. */
export function dressStores(p, type, load, standoff = null) {
  const had = p.userData.hung;
  if (had && had.userData.load === `${load}:${standoff}`) return;
  if (had) { p.remove(had); for (const m of had.userData.away) m.removeFromParent(); }
  p.userData.hung = null;
  const plan = load ? planOf(type, load, standoff) : null;
  if (!plan) return;
  const g = new THREE.Group(), away = g.userData.away = [];
  g.userData.load = `${load}:${standoff}`;
  for (const s of plan) {
    const m = new THREE.Mesh(geometryOf(s.kind), material());
    m.matrixAutoUpdate = false;
    m.matrix.copy(s.at);
    // Under a panel that folds, it folds with her wing.
    const on = p.userData.panelAt ? p.userData.panelAt(s.x) : p;
    if (on === p) { g.add(m); continue; }
    m.matrix.premultiply(new THREE.Matrix4().makeTranslation(-on.position.x, -on.position.y, -on.position.z));
    on.add(m);
    away.push(m);
  }
  p.add(g);
  p.userData.hung = g;
}
