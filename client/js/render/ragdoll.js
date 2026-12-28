// A man with nothing holding him up: soldiers ashore and airmen aboard, dead, and
// whatever has come off them.
//
// He is nineteen points and what ties them: his bones do not stretch, his knees
// and elbows bend one way, his back and neck only so far, and all of it falls, meets
// the ground, slides and comes to rest. A limb that comes away is the same man cut at
// that joint: the two sides of the cut stop holding each other and go their own
// ways, each still jointed (`cut`), so a severed arm folds at its elbow as it lands.
//
// Position based: each step he is let fall, then put right a few times over.
// About ten microseconds a man a step, nothing at all once he lies still.
// No scene and no materials in here: `pose()` answers fifteen matrices.
//
// Local frame, as everywhere else: +Z forward, +Y up, his left hand on +X.

import * as THREE from '../../../vendor/three.module.js';

/** His bones, each hung on the one named; a joint goes by the name of the bone it carries. */
export const PARTS = ['pelvis', 'torso', 'head', 'uarmL', 'uarmR', 'farmL', 'farmR', 'handL', 'handR', 'thighL', 'thighR', 'shinL', 'shinR', 'footL', 'footR'];
const HUNG = [-1, 0, 1, 1, 1, 3, 4, 5, 6, 0, 0, 9, 10, 11, 12];
const I = Object.fromEntries(PARTS.map((n, i) => [n, i]));
/** Everything that goes with a bone when it is cut at its joint. */
export function carried(part) {
  const out = [I[part]];
  for (let i = 0; i < PARTS.length; i++) if (HUNG[i] >= 0 && out.includes(HUNG[i])) out.push(i);
  return out;
}

const RADIUS = { W: 0.105, G: 0.085, N: 0.07, C: 0.115, S: 0.085, E: 0.045, H: 0.035, T: 0.024, P: 0.10, K: 0.06, A: 0.048, O: 0.03 };
const TIMES = 6, STEP = 1 / 80;

const _m = new THREE.Matrix4(), _x = new THREE.Vector3(), _y = new THREE.Vector3(), _z = new THREE.Vector3();
const _u = new THREE.Vector3(), _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion();
/** The turn whose Y lies along `y` and whose X is as near `x` as that lets it be. */
function basis(y, x, out) {
  _y.copy(y).normalize();
  _x.copy(x).addScaledVector(_y, -x.dot(_y));
  if (_x.lengthSq() < 1e-10) _x.set(_y.y, -_y.x, 0.01).addScaledVector(_y, -_x.dot(_y));
  _x.normalize();
  return out.setFromRotationMatrix(_m.makeBasis(_x, _y, _z.crossVectors(_x, _y)));
}

export class Doll {
  /**
   * `rest` where he is jointed as he was modelled: `{ W waist, N neck, C middle of his head,
   * L: { S shoulder, E elbow, H wrist, T knuckles, P hip, K knee, A ankle, O toes }, R }`.
   * `only`: the bone at whose joint he is cut, when this is no more than that piece of him.
   */
  constructor(rest, only = null) {
    this.rest = rest;
    this.only = only ? new Set(carried(only)) : null;
    this.cuts = new Set();
    this.at = {};
    this.p = []; this.v = []; this.r = []; this.o = []; this.floor = [];
    this.home = [];
    this.age = 0; this.still = 0; this.asleep = false; this.tone = 1; this.lax = 4.5; this.nil = 0;
    this.q = PARTS.map(() => new THREE.Quaternion());
    this.hinge = PARTS.map(() => new THREE.Vector3(1, 0, 0));
    this.fresh = true;
    this.touch = null;
    const add = (name, at, r) => { this.at[name] = this.r.length; this.p.push(at.x, at.y, at.z); this.v.push(0, 0, 0); this.o.push(0, 0, 0); this.r.push(r); this.floor.push(-1e9); this.home.push(at.clone()); };
    this.add = add;
    add('W', rest.W, RADIUS.W);
    // The seat of him: what he sits on, and what tells his front from his back.
    add('G', new THREE.Vector3(0, rest.L.P.y - 0.05, rest.L.P.z - 0.075), RADIUS.G);
    add('N', rest.N, RADIUS.N); add('C', rest.C, RADIUS.C);
    for (const s of ['L', 'R']) for (const k of ['S', 'E', 'H', 'T', 'P', 'K', 'A', 'O']) add(k + s, rest[s][k], RADIUS[k]);
    // Each bone from which point to which, and the joint it turns about.
    this.ends = [['W', 'G'], ['W', 'N'], ['N', 'C'], ['SL', 'EL'], ['SR', 'ER'], ['EL', 'HL'], ['ER', 'HR'], ['HL', 'TL'], ['HR', 'TR'], ['PL', 'KL'], ['PR', 'KR'], ['KL', 'AL'], ['KR', 'AR'], ['AL', 'OL'], ['AR', 'OR']];
    // What a hinge turns about as he was modelled: his knees one way, his elbows the other.
    this.axis = PARTS.map((n) => new THREE.Vector3(/arm|hand/.test(n) ? -1 : 1, 0, 0));
    if (only) this.cuts.add(I[only]);
    this.tie();
  }

  /** The point bone `i` turns about: its own, where it has been cut from what carried it. */
  joint(i) { return this.at[this.cuts.has(i) && this.at[`${this.ends[i][0]}'`] !== undefined ? `${this.ends[i][0]}'` : this.ends[i][0]]; }

  has(i) { return !this.only || this.only.has(i); }

  /** What ties him together, worked out again whenever something has come off. */
  tie() {
    const L = [], T = [];
    const far = (a, b) => this.home[a].distanceTo(this.home[b]);
    const rod = (a, b) => { const d = far(a, b); L.push([a, b, d, d]); };
    const lim = (a, b, lo, hi = 9) => L.push([a, b, lo, hi]);
    const on = (n) => this.has(I[n]), whole = (n) => on(n) && !this.cuts.has(I[n]);
    const A = this.at;
    this.hinges = [];
    this.keep = [];
    if (on('torso')) {
      const { W, SL, SR, N } = A;
      rod(W, SL); rod(W, SR); rod(SL, SR); rod(N, SL); rod(N, SR); rod(N, W);
    }
    if (on('head')) {
      const n = this.joint(I.head), { C, W, SL, SR } = A;
      rod(n, C);
      if (whole('head')) { lim(C, W, far(C, W) * 0.87); lim(C, SL, far(C, SL) * 0.72); lim(C, SR, far(C, SR) * 0.72); }
    }
    if (on('pelvis')) {
      const w = this.joint(I.torso) === A.W ? A.W : A["W'"], { G, PL, PR } = A;
      rod(PL, PR); rod(PL, w); rod(PR, w); rod(G, PL); rod(G, PR); rod(G, w);
      if (whole('torso')) {
        for (const [s, o] of [['L', 'R'], ['R', 'L']]) {
          lim(A[`S${s}`], A[`P${s}`], far(A[`S${s}`], A[`P${s}`]) * 0.70, far(A[`S${s}`], A[`P${s}`]) * 1.06);
          lim(A[`S${s}`], A[`P${o}`], far(A[`S${s}`], A[`P${o}`]) * 0.78, far(A[`S${s}`], A[`P${o}`]) * 1.05);
        }
        // He bends forward much further than back.
        lim(A.N, G, far(A.N, G) * 0.92);
      }
    }
    for (const [s, o] of [['L', 'R'], ['R', 'L']]) {
      const g = (k) => A[k + s];
      if (on(`uarm${s}`)) {
        const S = this.joint(I[`uarm${s}`]);
        rod(S, g('E'));
        if (whole(`uarm${s}`)) { lim(g('E'), A[`S${o}`], far(g('E'), A[`S${o}`]) * 0.72); lim(g('E'), A.N, 0.17); this.keep.push(g('E')); }
        if (whole(`farm${s}`)) { const l = far(S, g('E')) + far(g('E'), g('H')); lim(S, g('H'), l * 0.36, l * 0.992); T.push([S, g('H')]); this.keep.push(g('H')); }
      }
      if (on(`farm${s}`)) {
        const E = this.joint(I[`farm${s}`]);
        rod(E, g('H'));
        if (whole(`hand${s}`)) lim(E, g('T'), far(E, g('T')) * 0.84, (far(E, g('H')) + far(g('H'), g('T'))) * 0.999);
      }
      if (on(`hand${s}`)) rod(this.joint(I[`hand${s}`]), g('T'));
      if (on(`thigh${s}`)) {
        const P = this.joint(I[`thigh${s}`]);
        rod(P, g('K'));
        if (whole(`thigh${s}`)) {
          const K = g('K'), Q = A[`P${o}`];
          lim(K, this.joint(I.torso) === A.W ? A.W : A["W'"], far(K, A.W) * 0.62);
          lim(K, A.G, far(K, A.G) * 0.90);
          // He does not end folded flat on his own thighs.
          if (on('torso') && whole('torso')) lim(K, A[`S${s}`], far(K, A[`S${s}`]) * 0.56);
          lim(K, Q, far(K, Q) * 0.86, far(K, Q) * 1.17);
          if (whole(`shin${s}`)) this.hinges.push([P, K, g('A'), A.PL, A.PR]);
        }
        if (whole(`shin${s}`)) { const l = far(P, g('K')) + far(g('K'), g('A')); lim(P, g('A'), l * 0.42, l * 0.998); T.push([P, g('A')]); }
      }
      if (on(`shin${s}`)) {
        const K = this.joint(I[`shin${s}`]);
        rod(K, g('A'));
        if (whole(`foot${s}`)) lim(K, g('O'), far(K, g('O')) * 0.975, Math.min(far(K, g('O')) * 1.12, (far(K, g('A')) + far(g('A'), g('O'))) * 0.995));
      }
      if (on(`foot${s}`)) rod(this.joint(I[`foot${s}`]), g('O'));
    }
    if (whole('thighL') && whole('thighR') && whole('shinL') && whole('shinR')) { lim(A.KL, A.KR, 0.115); lim(A.AL, A.AR, 0.10); }
    this.links = L;
    this.tones = T.map(([a, b]) => [a, b, 0]);
    // Which points there are of him, and which of them hold together.
    const used = new Set();
    for (const [a, b] of L) { used.add(a); used.add(b); }
    this.live = [...used];
    this.apart();
  }

  /** The pieces he is in: each the bones still holding together, and for every bone gone from it, the cut it went at. */
  apart() {
    const near = PARTS.map((_, i) => PARTS.map((_, j) => j).filter((j) => (HUNG[j] === i || HUNG[i] === j)));
    const seen = new Set();
    this.pieces = [];
    for (let i = 0; i < PARTS.length; i++) {
      if (seen.has(i) || !this.has(i)) continue;
      const bones = [i];
      seen.add(i);
      for (const b of bones) for (const j of near[b]) if (!seen.has(j) && this.has(j) && !this.cuts.has(HUNG[j] === b ? j : b)) { seen.add(j); bones.push(j); }
      // Out from the piece, whatever is past each cut is drawn in to it.
      const goneAt = new Array(PARTS.length).fill(-1), queue = [], kept = new Set(bones);
      for (const b of bones) for (const j of near[b]) if (!kept.has(j)) { goneAt[j] = HUNG[j] === b ? j : b; kept.add(j); queue.push(j); }
      for (const b of queue) for (const j of near[b]) if (!kept.has(j)) { goneAt[j] = goneAt[b]; kept.add(j); queue.push(j); }
      const cuts = [...this.cuts].filter((c) => bones.includes(c) || bones.includes(HUNG[c]));
      this.pieces.push({ bones, goneAt, cuts });
    }
  }

  /** Cut at the joint that carries `part`. */
  cut(part) {
    const i = I[part];
    if (i === undefined || i === 0 || this.cuts.has(i) || !this.has(i)) return false;
    // Its own end, where the two were one. At the waist it is his hips that have the new one.
    const name = this.ends[i][0], a = this.at[name];
    if (this.at[`${name}'`] === undefined) {
      this.add(`${name}'`, this.home[a], this.r[a] * 0.85);
      const b = this.at[`${name}'`];
      for (let c = 0; c < 3; c++) { this.p[b * 3 + c] = this.p[a * 3 + c]; this.v[b * 3 + c] = this.v[a * 3 + c]; }
    }
    this.cuts.add(i);
    this.tie();
    this.wake();
    return true;
  }

  wake() { this.asleep = false; this.still = 0; this.age = Math.min(this.age, 5); }

  /** Where bone `i` starts, as it lies: his hips and his body both go about his waist. */
  start(i) { return i === 0 ? (this.cuts.has(1) && this.at["W'"] !== undefined ? this.at["W'"] : this.at.W) : i === 1 ? this.at.W : this.joint(i); }

  get(i, out) { return out.set(this.p[i * 3], this.p[i * 3 + 1], this.p[i * 3 + 2]); }

  /** Set as somebody stood: `m(bone)` the matrix each bone of him had, `v` the way he was going. */
  stand(m, v) {
    const of = { W: 1, G: 0, N: 1, C: 2 };
    for (const s of ['L', 'R']) Object.assign(of, { [`S${s}`]: 1, [`E${s}`]: I[`uarm${s}`], [`H${s}`]: I[`farm${s}`], [`T${s}`]: I[`hand${s}`], [`P${s}`]: 0, [`K${s}`]: I[`thigh${s}`], [`A${s}`]: I[`shin${s}`], [`O${s}`]: I[`foot${s}`] });
    for (const [n, a] of Object.entries(this.at)) {
      _u.copy(this.home[a]).applyMatrix4(m(of[n.replace("'", '')]));
      this.p[a * 3] = _u.x; this.p[a * 3 + 1] = _u.y; this.p[a * 3 + 2] = _u.z;
      this.v[a * 3] = v.x; this.v[a * 3 + 1] = v.y; this.v[a * 3 + 2] = v.z;
    }
    // His muscles hold him a moment as he was: he folds up, he does not drop like a coat.
    for (const t of this.tones) t[2] = Math.hypot(...[0, 1, 2].map((c) => this.p[t[0] * 3 + c] - this.p[t[1] * 3 + c]));
    this.fresh = true;
    return this;
  }

  /** Going over: turning `w` radians a second the way (dx, dz) about where he stands, and `spin` about himself. */
  topple(dx, dz, w, spin = 0) {
    let y = Infinity, x = 0, z = 0;
    for (const i of this.live) { y = Math.min(y, this.p[i * 3 + 1]); x += this.p[i * 3] / this.live.length; z += this.p[i * 3 + 2] / this.live.length; }
    for (const i of this.live) {
      const h = this.p[i * 3 + 1] - y;
      this.v[i * 3] += dx * w * h + spin * (this.p[i * 3 + 2] - z); this.v[i * 3 + 2] += dz * w * h - spin * (this.p[i * 3] - x);
    }
    this.wake();
  }

  /** Struck at a point: `(vx, vy, vz)` m/s there, less the further from it, gone at `reach` metres. */
  strike(x, y, z, vx, vy, vz, reach = 0.6) {
    for (const i of this.live) {
      const d = Math.hypot(this.p[i * 3] - x, this.p[i * 3 + 1] - y, this.p[i * 3 + 2] - z), k = Math.max(0, 1 - d / reach);
      this.v[i * 3] += vx * k; this.v[i * 3 + 1] += vy * k; this.v[i * 3 + 2] += vz * k;
    }
    this.wake();
  }

  /** Thrown out from a point by a burst, `v` m/s hard by it, and set spinning by it. */
  burst(x, y, z, v, reach = 3) {
    for (const i of this.live) {
      const dx = this.p[i * 3] - x, dy = this.p[i * 3 + 1] - y, dz = this.p[i * 3 + 2] - z, d = Math.hypot(dx, dy, dz) + 0.05;
      const k = v * Math.max(0, 1 - d / reach) / d * (0.7 + Math.random() * 0.6);
      this.v[i * 3] += dx * k; this.v[i * 3 + 1] += dy * k + v * 0.12 * Math.max(0, 1 - d / reach); this.v[i * 3 + 2] += dz * k;
    }
    this.wake();
  }

  /** One piece of him flung its own way. */
  fling(part, vx, vy, vz, spin = 4) {
    const wx = (Math.random() - 0.5) * spin, wy = (Math.random() - 0.5) * spin, wz = (Math.random() - 0.5) * spin, j = this.start(I[part]);
    this.get(j, _w);
    const names = new Set();
    for (const b of carried(part)) if (this.pieces.find((q) => q.bones.includes(I[part])).bones.includes(b)) { names.add(this.start(b)); names.add(this.at[this.ends[b][1]]); }
    for (const i of names) {
      this.get(i, _u).sub(_w);
      this.v[i * 3] = vx + wy * _u.z - wz * _u.y; this.v[i * 3 + 1] = vy + wz * _u.x - wx * _u.z; this.v[i * 3 + 2] = vz + wx * _u.y - wy * _u.x;
    }
    this.wake();
  }

  /**
   * `dt` seconds of him. `env`: `g` the way down as an acceleration, `floor(x, y, z)` how high what
   * he would come down on is there, `side(p, r)` keeps a point out of a wall (moves `p`, answers
   * whether it did), `pins` the points held, `{ i: [x, y, z] }`. `touch(i, speed)` is told what comes down hard.
   */
  step(dt, env) {
    if (this.asleep) return false;
    this.age += dt;
    const { p, v, o, r, live, floor } = this, g = env.g, n = Math.min(4, Math.max(1, Math.ceil(dt / STEP - 0.01))), h = Math.min(dt, 0.05) / n;
    this.tone = Math.exp(-this.age * this.lax);
    for (const i of live) floor[i] = env.floor(p[i * 3], p[i * 3 + 1], p[i * 3 + 2]);
    let fast = 0;
    for (let s = 0; s < n; s++) {
      const drag = Math.exp(-0.35 * h);
      for (const i of live) {
        const k = i * 3;
        for (let c = 0; c < 3; c++) { v[k + c] = (v[k + c] + g[c] * h) * drag; o[k + c] = p[k + c]; p[k + c] += v[k + c] * h; }
      }
      for (let t = 0; t < TIMES; t++) this.right(env, t === 0);
      const slow = this.age > 2.5 ? Math.exp(-(this.age - 2.5) * 1.2 * h) : 1;
      for (const i of live) {
        const k = i * 3, low = floor[i] + r[i];
        let vx = (p[k] - o[k]) / h, vy = (p[k + 1] - o[k + 1]) / h, vz = (p[k + 2] - o[k + 2]) / h;
        if (p[k + 1] <= low + 0.004) {
          // On the ground: cloth and flesh drag, and do not bounce.
          if (this.touch && v[k + 1] < -1.2) this.touch(i, -v[k + 1]);
          const sp = Math.hypot(vx, vz), keep = sp < 0.05 ? 0 : Math.max(0, 1 - (7.5 * h * 1.2) / sp) * 0.985;
          vx *= keep; vz *= keep;
          vy = vy > 0 ? Math.min(vy, 0.6) * 0.6 : 0;
        }
        const top = 14, sp = Math.hypot(vx, vy, vz), cap = (sp > top ? top / sp : 1) * slow;
        v[k] = vx * cap; v[k + 1] = vy * cap; v[k + 2] = vz * cap;
        fast = Math.max(fast, sp);
      }
    }
    // Lying still a third of a second he is let lie, and in the end whatever he is doing.
    this.still = fast < 0.16 ? this.still + dt : 0;
    if (this.still > 0.35 || (!env.pins && this.age > 9)) { this.asleep = true; for (let i = 0; i < v.length; i++) v[i] = 0; }
    return true;
  }

  right(env, first) {
    const { p, r, floor } = this;
    const pull = (a, b, lo, hi, k) => {
      const i = a * 3, j = b * 3, dx = p[j] - p[i], dy = p[j + 1] - p[i + 1], dz = p[j + 2] - p[i + 2], d = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-6;
      const want = d < lo ? lo : d > hi ? hi : d;
      if (want === d) return;
      const f = (d - want) / d * 0.5 * k;
      p[i] += dx * f; p[i + 1] += dy * f; p[i + 2] += dz * f; p[j] -= dx * f; p[j + 1] -= dy * f; p[j + 2] -= dz * f;
    };
    if (first && this.tone > 0.03) for (const [a, b, d] of this.tones) if (d) pull(a, b, d * 0.98, d * 1.02, 0.12 * this.tone);
    for (const [a, b, lo, hi] of this.links) pull(a, b, lo, hi, 1);
    // Knees bend back and never forward.
    for (const [a, k, c, l, m] of this.hinges) {
      const A = a * 3, K = k * 3, C = c * 3, ax = p[K] - p[A], ay = p[K + 1] - p[A + 1], az = p[K + 2] - p[A + 2], bx = p[C] - p[K], by = p[C + 1] - p[K + 1], bz = p[C + 2] - p[K + 2];
      const s = (ay * bz - az * by) * (p[l * 3] - p[m * 3]) + (az * bx - ax * bz) * (p[l * 3 + 1] - p[m * 3 + 1]) + (ax * by - ay * bx) * (p[l * 3 + 2] - p[m * 3 + 2]);
      if (s >= 0) continue;
      const cx = p[C] - p[A], cy = p[C + 1] - p[A + 1], cz = p[C + 2] - p[A + 2], t = (ax * cx + ay * cy + az * cz) / (cx * cx + cy * cy + cz * cz + 1e-9);
      const ox = (p[A] + cx * t - p[K]) * 0.5, oy = (p[A + 1] + cy * t - p[K + 1]) * 0.5, oz = (p[A + 2] + cz * t - p[K + 2]) * 0.5;
      p[K] += ox; p[K + 1] += oy; p[K + 2] += oz;
      p[A] -= ox * 0.5; p[A + 1] -= oy * 0.5; p[A + 2] -= oz * 0.5; p[C] -= ox * 0.5; p[C + 1] -= oy * 0.5; p[C + 2] -= oz * 0.5;
    }
    // His arms lie on his body, not in it.
    if (this.keep.length) {
      const W = this.at.W * 3, N = this.at.N * 3, dx = p[N] - p[W], dy = p[N + 1] - p[W + 1], dz = p[N + 2] - p[W + 2], dd = dx * dx + dy * dy + dz * dz + 1e-9;
      for (const e of this.keep) {
        const i = e * 3, t = Math.max(-0.15, Math.min(1, ((p[i] - p[W]) * dx + (p[i + 1] - p[W + 1]) * dy + (p[i + 2] - p[W + 2]) * dz) / dd));
        const x = p[i] - p[W] - dx * t, y = p[i + 1] - p[W + 1] - dy * t, z = p[i + 2] - p[W + 2] - dz * t, d = Math.sqrt(x * x + y * y + z * z) || 1e-6, low = 0.155;
        if (d < low) { const f = (low - d) / d; p[i] += x * f; p[i + 1] += y * f; p[i + 2] += z * f; }
      }
    }
    for (const i of this.live) {
      const k = i * 3, low = floor[i] + r[i];
      if (p[k + 1] < low) p[k + 1] = low;
      if (env.side) env.side(p, k, r[i], this.o);
    }
    if (env.pins) for (const i in env.pins) { const at = env.pins[i]; p[i * 3] = at[0]; p[i * 3 + 1] = at[1]; p[i * 3 + 2] = at[2]; }
  }

  /** How every bone lies: its turn in `q`, about `start(i)`. */
  lie() {
    const { rest, at, q } = this, G = (n, out) => this.get(at[n], out), first = this.fresh;
    this.fresh = false;
    if (this.has(1)) {
      G('SL', _u).sub(G('SR', _v)); G('SR', _w).addScaledVector(_u, 0.5).sub(G('W', _v));
      basis(_w, _u, q[1]).multiply(this.inv ||= basis(_w.copy(rest.L.S).add(rest.R.S).multiplyScalar(0.5).sub(rest.W), _u.copy(rest.L.S).sub(rest.R.S), new THREE.Quaternion()).invert());
    }
    if (this.has(0)) {
      const seat = this.home[at.G];
      G('PL', _u).sub(G('PR', _v)); this.get(this.start(0), _w).sub(G('G', _v));
      basis(_w, _u, q[0]).multiply(this.inv0 ||= basis(_w.copy(rest.W).sub(seat), _u.copy(rest.L.P).sub(rest.R.P), new THREE.Quaternion()).invert());
    }
    for (let i = 2; i < PARTS.length; i++) {
      if (!this.has(i)) continue;
      const a = this.start(i), b = at[this.ends[i][1]], up = HUNG[i], loose = this.cuts.has(i);
      const was = _dir.subVectors(this.home[b], this.home[at[this.ends[i][0]]]).normalize(), now = this.get(b, _now).sub(this.get(a, _v)).normalize();
      if (loose && first) q[i].identity();
      // Carried by what it hangs on, or, cut from it, as it lay the moment before.
      const base = loose ? _base.copy(q[i]) : _base.copy(q[up]);
      _q.setFromUnitVectors(_u.copy(was).applyQuaternion(base), now);
      const swung = _swung.copy(_q).multiply(base);
      const next = i >= 3 && i <= 6 ? i === 3 || i === 4 ? i + 2 : -1 : i === 9 || i === 10 ? i + 2 : -1;
      if (next > 0 && !this.cuts.has(next)) {
        // The way it is bent says which way it faces.
        const c = at[this.ends[next][1]];
        this.get(c, _u).sub(this.get(b, _v)).normalize();
        const bend = _bend.crossVectors(now, _u), ax = _ax.copy(this.axis[i]).addScaledVector(was, -this.axis[i].dot(was)).normalize(), ref = _ref.copy(ax).applyQuaternion(swung);
        const want = _w.copy(ref).multiplyScalar(0.3).add(bend);
        if (want.lengthSq() < 0.01) want.copy(this.hinge[i]);
        if (!first) want.normalize().addScaledVector(this.hinge[i], 1.5);
        this.hinge[i].copy(want).addScaledVector(now, -want.dot(now)).normalize();
        basis(now, this.hinge[i], q[i]).multiply(basis(was, ax, _q).invert());
      } else q[i].copy(swung);
    }
    return this;
  }

  /** The matrices of one of his pieces, into `out` (one a part): what is not of it is drawn in to where it was cut. */
  pose(piece, out) {
    for (let i = 0; i < PARTS.length; i++) {
      const c = piece.goneAt[i];
      if (c >= 0) {
        // Which side of the cut this piece is on.
        const j = piece.bones.includes(c) ? this.start(c) : c === 1 ? this.start(0) : this.at[this.ends[c][0]];
        out[i].makeScale(this.nil, this.nil, this.nil).setPosition(this.get(j, _u));
      } else {
        const a = this.start(i), at = this.home[a];
        out[i].compose(this.get(a, _u), this.q[i], ONE);
        const e = out[i].elements;
        e[12] -= e[0] * at.x + e[4] * at.y + e[8] * at.z; e[13] -= e[1] * at.x + e[5] * at.y + e[9] * at.z; e[14] -= e[2] * at.x + e[6] * at.y + e[10] * at.z;
      }
    }
  }
}
const _dir = new THREE.Vector3(), _now = new THREE.Vector3(), _bend = new THREE.Vector3(), _ax = new THREE.Vector3(), _ref = new THREE.Vector3(), ONE = new THREE.Vector3(1, 1, 1);
const _base = new THREE.Quaternion(), _swung = new THREE.Quaternion();
