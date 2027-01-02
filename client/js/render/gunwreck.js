// What a battle does to a gun ashore, as it is seen.
//
// The battle says where a round struck her, which way it was going and how big
// it was (`gunHit`, see shared/gunparts.js), and this does to her own model
// what that would do to steel: her plate is dished in and rucked, a round that
// got through leaves it burst open along the way the round went, the tube is
// bent or shot off, small fittings are torn away and lie where they fall, and
// the paint is burnt off round all of it. Nothing is laid over her: the metal
// that is moved is hers, cut finer only where it has to bend.
//
// Her model is shared by every gun of her kind, so a piece of her gets a copy
// of its own the first time it is hurt, and not before. A blow is worked out a
// slice a frame (`step`) and put on her when it is done. What she has been
// through is kept by the scene (`gunLogs`), so a gun built again is built hurt.

import * as THREE from '../../../vendor/three.module.js';

/** Blows worked into her steel; past this she is only blackened. */
const BLOWS = 16;
/** Faces a gun may gain by being cut finer. */
const GROWS = 60000;
const GRAVITY = 9.81;

const v0 = new THREE.Vector3(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3();
const m4 = new THREE.Matrix4(), q0 = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0);

/** The same number every time for the same blow: a gun built again looks as she did. */
function dice(seed) {
  let s = (Math.floor(seed * 1e4) ^ 0x9e3779b9) >>> 0;
  return () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ------------------------------------------------------------------- paint --

const burnt = new WeakMap();
/** Her paint, able to be burnt: `aHurt` is how sooted (x) and how freshly torn (y) each place is. */
function hurtPaint(mat) {
  let m = burnt.get(mat);
  if (m) return m;
  m = mat.clone();
  m.side = THREE.DoubleSide;
  const was = mat.onBeforeCompile, key = mat.customProgramCacheKey?.() ?? '';
  m.onBeforeCompile = (s, r) => {
    was?.call(mat, s, r);
    s.vertexShader = s.vertexShader
      .replace('#include <common>', '#include <common>\nattribute vec2 aHurt;\nvarying vec2 vHurt;\nvarying vec3 vOwn;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\n  vHurt = aHurt; vOwn = position;');
    s.fragmentShader = s.fragmentShader
      .replace('#include <common>', `#include <common>
varying vec2 vHurt;
varying vec3 vOwn;
float gwHash(vec3 p) { p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float gwNoise(vec3 x) {
  vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(mix(gwHash(i), gwHash(i + vec3(1,0,0)), f.x), mix(gwHash(i + vec3(0,1,0)), gwHash(i + vec3(1,1,0)), f.x), f.y),
    mix(mix(gwHash(i + vec3(0,0,1)), gwHash(i + vec3(1,0,1)), f.x), mix(gwHash(i + vec3(0,1,1)), gwHash(i + vec3(1,1,1)), f.x), f.y), f.z);
}
float gwBare = 0.0, gwSoot = 0.0;`)
      .replace('#include <color_fragment>', `#include <color_fragment>
  if (vHurt.x + vHurt.y > 0.004) {
    float n = gwNoise(vOwn * 3.1) * 0.55 + gwNoise(vOwn * 9.7) * 0.3 + gwNoise(vOwn * 31.0) * 0.15;
    gwSoot = smoothstep(0.0, 0.75, vHurt.x * 1.35 + (n - 0.5) * 0.9 * step(0.02, vHurt.x) * min(1.0, vHurt.x * 4.0));
    // Paint blistered off to red lead and rust round the edge of the burn.
    float edge = gwSoot * (1.0 - gwSoot) * 4.0;
    diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.105, 0.052, 0.030) * (0.6 + n), edge * 0.45);
    diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.016, 0.015, 0.0145) * (0.5 + n * 1.4), gwSoot * 0.93);
    // Splinters: nicks through the paint to bright steel, thickest close in.
    vec3 c = vOwn * 15.0, ci = floor(c);
    float h = gwHash(ci + 3.7), far = length(fract(c) - 0.5 - (h - 0.5) * 0.3);
    float nick = step(h, vHurt.x * 0.30) * (1.0 - smoothstep(0.10 + h * 0.5, 0.20 + h * 0.6, far));
    gwBare = max(nick * 0.8, smoothstep(0.25, 0.9, vHurt.y + (n - 0.5) * 0.5) * 0.85);
    diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.085, 0.080, 0.075) * (0.45 + n * 1.0), gwBare);
    if (!gl_FrontFacing) diffuseColor.rgb *= 0.35;
  }`)
      .replace('#include <lights_phong_fragment>', '#include <lights_phong_fragment>\n  material.specularStrength *= mix(1.0 - 0.9 * gwSoot, 0.9, gwBare);');
  };
  m.customProgramCacheKey = () => `${key}|gunwreck`;
  mat.addEventListener('dispose', () => m.dispose());
  burnt.set(mat, m);
  return m;
}

// ------------------------------------------------------------------- steel --

/** A piece of her as numbers that can be bent, grown and cut. */
class Steel {
  constructor(mesh) { this.mesh = mesh; }

  /** Her numbers read off the card's copy, a stretch at a time. */
  *read() {
    const mesh = this.mesh;
    const g = mesh.geometry, p = g.attributes.position, n = g.attributes.normal, uv = g.attributes.uv, c = g.attributes.color;
    const [from, count] = g.userData.cuts?.[0] || [0, g.index ? g.index.count : p.count];
    // Only what the finest cut uses; the coarser ones would not bend alike.
    const map = new Int32Array(p.count).fill(-1);
    const idx = new Array(count);
    this.pos = []; this.nor = []; this.uv = uv ? [] : null; this.col = c ? [] : null; this.hurt = [];
    for (let i = 0; i < count; i++) {
      if (i % 9000 === 0 && i) yield;
      const j = g.index ? g.index.getX(from + i) : from + i;
      if (map[j] < 0) {
        map[j] = this.pos.length / 3;
        this.pos.push(p.getX(j), p.getY(j), p.getZ(j));
        this.nor.push(n.getX(j), n.getY(j), n.getZ(j));
        if (uv) this.uv.push(uv.getX(j), uv.getY(j));
        if (c) this.col.push(c.getX(j), c.getY(j), c.getZ(j));
        this.hurt.push(0, 0);
      }
      idx[i] = map[j];
    }
    this.idx = idx;
    this.first = count / 3;
  }

  get faces() { return this.idx.length / 3; }

  copy(a) {
    const k = this.pos.length / 3;
    for (let c = 0; c < 3; c++) this.pos.push(this.pos[a * 3 + c]);
    for (let c = 0; c < 3; c++) this.nor.push(this.nor[a * 3 + c]);
    if (this.uv) this.uv.push(this.uv[a * 2], this.uv[a * 2 + 1]);
    if (this.col) for (let c = 0; c < 3; c++) this.col.push(this.col[a * 3 + c]);
    this.hurt.push(this.hurt[a * 2], this.hurt[a * 2 + 1]);
    return k;
  }

  between(a, b) {
    const k = this.copy(a), mid = (arr, w) => { for (let c = 0; c < w; c++) arr[k * w + c] = (arr[a * w + c] + arr[b * w + c]) / 2; };
    mid(this.pos, 3); mid(this.nor, 3); mid(this.hurt, 2);
    if (this.uv) mid(this.uv, 2);
    if (this.col) mid(this.col, 3);
    return k;
  }

  /**
   * Cut her finer until no edge that `near` says matters is longer than it
   * allows. Whether an edge is cut is asked of the edge alone, so the faces
   * either side of it always agree and no crack is opened between them.
   */
  *finer(near) {
    const P = this.pos;
    for (let pass = 0; pass < 7; pass++) {
      const cut = new Map(), idx = this.idx, out = [];
      const nv = P.length / 3;
      const split = (a, b) => {
        const key = a < b ? a * 4194304 + b : b * 4194304 + a;
        let k = cut.get(key);
        if (k !== undefined) return k;
        const ax = P[a * 3], ay = P[a * 3 + 1], az = P[a * 3 + 2], bx = P[b * 3], by = P[b * 3 + 1], bz = P[b * 3 + 2];
        const l = Math.hypot(ax - bx, ay - by, az - bz);
        k = l > near(ax, ay, az, bx, by, bz, l) ? this.between(a, b) : -1;
        cut.set(key, k);
        return k;
      };
      let any = false;
      for (let i = 0; i < idx.length; i += 3) {
        if (i % 6144 === 0 && i) yield;
        const a = idx[i], b = idx[i + 1], c = idx[i + 2];
        const x = split(a, b), y = split(b, c), z = split(c, a);
        const n = (x >= 0) + (y >= 0) + (z >= 0);
        if (!n) { out.push(a, b, c); continue; }
        any = true;
        if (n === 3) out.push(a, x, z, x, b, y, z, y, c, x, y, z);
        else if (n === 1) {
          if (x >= 0) out.push(a, x, c, x, b, c); else if (y >= 0) out.push(b, y, a, y, c, a); else out.push(c, z, b, z, a, b);
        } else if (x < 0) out.push(c, z, y, z, a, b, z, b, y);
        else if (y < 0) out.push(a, x, z, x, b, c, x, c, z);
        else out.push(b, y, x, y, c, a, y, a, x);
      }
      this.idx = out;
      if (!any || this.faces - this.first > GROWS || P.length / 3 === nv) break;
      yield;
    }
  }

  /** Carry every corner `take` wants to where `to` puts it, and turn its normal with it. */
  *bend(take, to) {
    const P = this.pos, N = this.nor, e = 0.004;
    const p = [0, 0, 0], a = [0, 0, 0], b = [0, 0, 0], o = [0, 0, 0];
    for (let i = 0, n = P.length / 3; i < n; i++) {
      if (i % 6000 === 0 && i) yield;
      const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2];
      if (!take(x, y, z, i)) continue;
      const nx = N[i * 3], ny = N[i * 3 + 1], nz = N[i * 3 + 2];
      // Two ways along her surface, and where they go.
      v0.set(nx, ny, nz);
      v1.set(Math.abs(ny) < 0.9 ? 0 : 1, Math.abs(ny) < 0.9 ? 1 : 0, 0).cross(v0).normalize();
      v2.copy(v0).cross(v1);
      o[0] = x; o[1] = y; o[2] = z; to(o, p, i);
      o[0] = x + v1.x * e; o[1] = y + v1.y * e; o[2] = z + v1.z * e; to(o, a, i);
      o[0] = x + v2.x * e; o[1] = y + v2.y * e; o[2] = z + v2.z * e; to(o, b, i);
      const ux = a[0] - p[0], uy = a[1] - p[1], uz = a[2] - p[2], wx = b[0] - p[0], wy = b[1] - p[1], wz = b[2] - p[2];
      const cx = uy * wz - uz * wy, cy = uz * wx - ux * wz, cz = ux * wy - uy * wx, l = Math.hypot(cx, cy, cz);
      P[i * 3] = p[0]; P[i * 3 + 1] = p[1]; P[i * 3 + 2] = p[2];
      if (l > 1e-12) { N[i * 3] = cx / l; N[i * 3 + 1] = cy / l; N[i * 3 + 2] = cz / l; }
    }
  }

  /** Which pieces she is made of: a number for each face, faces joined at a corner alike. */
  *pieces() {
    const P = this.pos, n = P.length / 3, at = new Map(), up = new Int32Array(n);
    const key = (i) => `${Math.round(P[i * 3] * 500)},${Math.round(P[i * 3 + 1] * 500)},${Math.round(P[i * 3 + 2] * 500)}`;
    for (let i = 0; i < n; i++) {
      if (i % 2500 === 0 && i) yield;
      const k = key(i), o = at.get(k);
      if (o === undefined) at.set(k, i);
      up[i] = o ?? i;
    }
    const root = (i) => { while (up[i] !== i) { up[i] = up[up[i]]; i = up[i]; } return i; };
    for (let i = 0; i < this.idx.length; i += 3) {
      if (i % 12000 === 0 && i) yield;
      const a = root(this.idx[i]), b = root(this.idx[i + 1]), c = root(this.idx[i + 2]);
      up[b] = a; up[root(c)] = root(a);
    }
    const of = new Map();
    for (let i = 0; i < this.idx.length; i += 3) {
      if (i % 12000 === 0 && i) yield;
      const r = root(this.idx[i]);
      let g = of.get(r);
      if (!g) of.set(r, g = { faces: [], lo: [1e9, 1e9, 1e9], hi: [-1e9, -1e9, -1e9] });
      g.faces.push(i);
      for (let k = 0; k < 3; k++) for (let c = 0; c < 3; c++) {
        const d = P[this.idx[i + k] * 3 + c];
        if (d < g.lo[c]) g.lo[c] = d;
        if (d > g.hi[c]) g.hi[c] = d;
      }
    }
    return [...of.values()];
  }

  /** These faces (by where they start in `idx`) taken off her as a piece of their own, about its middle. */
  take(faces) {
    const map = new Map(), out = { pos: [], nor: [], uv: this.uv ? [] : null, col: this.col ? [] : null, hurt: [], idx: [] };
    const gone = new Set(faces);
    for (const i of faces) for (let k = 0; k < 3; k++) {
      const j = this.idx[i + k];
      let m = map.get(j);
      if (m === undefined) {
        map.set(j, m = out.pos.length / 3);
        for (let c = 0; c < 3; c++) { out.pos.push(this.pos[j * 3 + c]); out.nor.push(this.nor[j * 3 + c]); if (out.col) out.col.push(this.col[j * 3 + c]); }
        if (out.uv) out.uv.push(this.uv[j * 2], this.uv[j * 2 + 1]);
        out.hurt.push(this.hurt[j * 2], this.hurt[j * 2 + 1]);
      }
      out.idx.push(m);
    }
    const left = [];
    for (let i = 0; i < this.idx.length; i += 3) if (!gone.has(i)) left.push(this.idx[i], this.idx[i + 1], this.idx[i + 2]);
    this.idx = left;
    const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
    out.pos.forEach((d, i) => { const c = i % 3; if (d < lo[c]) lo[c] = d; if (d > hi[c]) hi[c] = d; });
    const mid = lo.map((d, c) => (d + hi[c]) / 2);
    for (let i = 0; i < out.pos.length; i++) out.pos[i] -= mid[i % 3];
    return { data: out, mid, half: lo.map((d, c) => (hi[c] - d) / 2) };
  }

  /** Without the corners no face of hers has any more. */
  tidy() {
    const n = this.pos.length / 3, to = new Int32Array(n).fill(-1);
    let k = 0;
    for (const i of this.idx) if (to[i] < 0) to[i] = 0;
    for (let i = 0; i < n; i++) if (to[i] === 0) to[i] = k++;
    if (k === n) return;
    for (const [a, w] of [[this.pos, 3], [this.nor, 3], [this.uv, 2], [this.col, 3], [this.hurt, 2]]) {
      if (!a) continue;
      for (let i = 0; i < n; i++) if (to[i] >= 0) for (let c = 0; c < w; c++) a[to[i] * w + c] = a[i * w + c];
      a.length = k * w;
    }
    for (let i = 0; i < this.idx.length; i++) this.idx[i] = to[this.idx[i]];
  }

  static geometry(d) {
    const g = new THREE.BufferGeometry(), n = d.pos.length / 3;
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(d.pos), 3));
    const nor = new Int8Array(n * 4);
    for (let i = 0; i < n; i++) for (let c = 0; c < 3; c++) nor[i * 4 + c] = Math.max(-127, Math.min(127, Math.round(d.nor[i * 3 + c] * 127)));
    g.setAttribute('normal', new THREE.BufferAttribute(nor, 4, true));
    if (d.uv) g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(d.uv), 2));
    if (d.col) g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(d.col), 3));
    const h = new Uint8Array(n * 2);
    for (let i = 0; i < h.length; i++) h[i] = Math.max(0, Math.min(255, d.hurt[i] * 255));
    g.setAttribute('aHurt', new THREE.BufferAttribute(h, 2, true));
    g.setIndex(new THREE.BufferAttribute(n > 65535 ? new Uint32Array(d.idx) : new Uint16Array(d.idx), 1));
    g.computeBoundingBox();
    g.computeBoundingSphere();
    return g;
  }

  /** On to the gun. */
  put() {
    this.tidy();
    const m = this.mesh, old = this.mine ? m.geometry : null;
    m.geometry = Steel.geometry(this);
    old?.dispose();
    if (!this.mine) {
      this.mine = true;
      m.material = hurtPaint(m.material);
      m.onBeforeRender = () => {};
      m.onBeforeShadow = () => {};
    }
  }
}

// ----------------------------------------------------------------- the gun --

export class GunWreck {
  /**
   * @param view  the scene's own record of the battery (see getBatteryView)
   * @param o.floor  (x, z) -> the height of what a piece comes to rest on
   * @param o.scene  where pieces that have come off her are hung
   */
  constructor(view, { scene, floor }) {
    this.view = view;
    this.scene = scene;
    this.floor = floor;
    this.steel = new Map();
    this.loose = [];
    this.blows = 0;
    this.jobs = [];
    this.droop = view.guns.map(() => ({ want: 0, at: 0, v: 0 }));
    this.lean = null;
    this.dead = false;
    /** Seconds she still has to burn (see BattleScene.stepGun). */
    this.burn = 0;
    // Her own steel, and the bags, boards and rounds of her pit.
    this.meshes = [];
    this.pit = [];
    view.group.children[0].traverse((m) => {
      if (!m.isMesh || m.isInstancedMesh) return;
      (m.material.name === 'battery' || m.material.type === 'MeshPhongMaterial' ? this.meshes : this.pit).push(m);
    });
  }

  get busy() { return !!this.jobs.length || this.loose.some((b) => !b.rest); }

  /** Where `at`, in the frame of mounting `s`, is in the battle; and which way `w` points. */
  place(s, at, w) {
    const V = this.view, spin = V.spin[Math.min(s, V.spin.length - 1)];
    spin.updateWorldMatrix(true, false);
    const yaw = spin.rotation.y, sn = Math.sin(yaw), cs = Math.cos(yaw);
    v0.setFromMatrixPosition(spin.matrixWorld);
    const y = V.group.position.y;
    return {
      p: new THREE.Vector3(v0.x + at[0] * cs + at[2] * sn, y + at[1], v0.z - at[0] * sn + at[2] * cs),
      d: w ? new THREE.Vector3(w[0] * cs + w[2] * sn, w[1], -w[0] * sn + w[2] * cs).normalize() : null,
    };
  }

  /** A blow, off the battle's word of it. `quick`: one she took before she was drawn. */
  hit(ev, quick = false) {
    this.jobs.push({ run: this.blow(ev, quick), quick });
  }

  /** As much of what is waiting as `ms` allows. */
  step(ms) {
    const t0 = performance.now();
    while (this.jobs.length) {
      const j = this.jobs[0];
      try { if (j.run.next().done) this.jobs.shift(); } catch (e) { this.jobs.shift(); throw e; }
      if (performance.now() - t0 > ms) return;
    }
  }

  *of(mesh) {
    let s = this.steel.get(mesh);
    if (!s) {
      s = new Steel(mesh);
      yield* s.read();
      this.steel.set(mesh, s);
    }
    return s;
  }

  *blow(ev, quick) {
    const rng = dice(ev.at[0] * 7.13 + ev.at[1] * 3.7 + ev.at[2] * 1.9 + ev.cal);
    const { p, d } = this.place(ev.s || 0, ev.at, ev.w);
    const bore = ev.cal / 1000, struck = ev.on >= 0;
    const worse = new Map((ev.br || []).map(([i, l]) => [ev.parts[i], l]));
    this.group().updateMatrixWorld(true);
    const small = bore < 0.03;
    const work = !small && this.blows < BLOWS;
    if (work) this.blows++;
    // How far the burst burns, how broad it dishes her, and the hole.
    const burn = small ? 0.4 : 0.9 + bore * (ev.bomb ? 9 : 11);
    const wide = Math.min(2.6, 0.16 + bore * (struck ? 2.6 : 3.4));
    const deep = wide * (ev.th ? 0.34 : 0.16) * (struck ? 1 : 0.5);
    const hole = struck && ev.th && !small ? Math.min(1.1, 0.07 + bore * 1.05) : 0;
    const way = d || new THREE.Vector3(rng() - 0.5, 0.3, rng() - 0.5).normalize();
    if (!small) yield* this.shift(p, burn * 1.6, rng);
    for (const mesh of this.meshes) {
      const sph = mesh.geometry.boundingSphere || (mesh.geometry.computeBoundingSphere(), mesh.geometry.boundingSphere);
      v0.copy(sph.center).applyMatrix4(mesh.matrixWorld);
      if (v0.distanceTo(p) > sph.radius + burn) continue;
      const S = yield* this.of(mesh);
      m4.copy(mesh.matrixWorld).invert();
      const c = p.clone().applyMatrix4(m4), w = way.clone().transformDirection(m4);
      if (work) yield* this.dish(S, c, w, { wide, deep, hole, struck, rng });
      // Blackened, thickest where it burst.
      const P = S.pos, H = S.hurt;
      for (let i = 0; i < P.length / 3; i++) {
        const r = Math.hypot(P[i * 3] - c.x, P[i * 3 + 1] - c.y, P[i * 3 + 2] - c.z) / burn;
        if (r < 1) H[i * 2] = Math.min(1, H[i * 2] + (1 - r) ** 1.4 * (small ? 0.18 : 0.95));
      }
      yield;
      S.put();
      yield;
    }
    // The tube, when this is what finished it.
    for (let g = 0; g < this.view.guns.length; g++) {
      const l = worse.get(`barrel${g}`);
      if (l === 3) yield* this.snap(g, p, way, rng, quick);
      else if (l === 2 && !quick) this.droop[g].want = Math.max(this.droop[g].want, 0.02);
    }
    // Small things torn off her: handwheels, sights, rails, brackets.
    const torn = [...worse].filter(([n, l]) => l >= 2 && !n.startsWith('barrel') && n !== 'crew' && n !== 'ammo').length;
    if (work && (torn || ev.bomb)) yield* this.tear(p, 0.8 + bore * 5, 2 + torn * 2, rng, quick);
    if ((worse.get('lay') || 0) >= 2 || (worse.get('breech') || 0) >= 2) this.sag(0.6);
  }

  group() { return this.view.group; }

  /** Her plate driven in at `c` along `w`, and burst open there if the round went through. */
  *dish(S, c, w, { wide, deep, hole, struck, rng }) {
    const reach = wide * 1.25;
    const thick = Math.max(0.22, wide * 0.55);
    const fine = Math.max(0.035, Math.min(wide * 0.13, hole ? hole * 0.34 : 1));
    yield* S.finer((ax, ay, az, bx, by, bz, l) => {
      // The nearest the edge comes to it.
      const dx = bx - ax, dy = by - ay, dz = bz - az;
      const t = Math.max(0, Math.min(1, ((c.x - ax) * dx + (c.y - ay) * dy + (c.z - az) * dz) / (l * l || 1)));
      const r = Math.hypot(ax + dx * t - c.x, ay + dy * t - c.y, az + dz * t - c.z);
      return r > reach ? Infinity : fine * (r < (hole || wide * 0.4) * 1.3 ? 1 : 2.2);
    });
    // Across the way it came.
    const s = new THREE.Vector3(Math.abs(w.y) < 0.9 ? 0 : 1, Math.abs(w.y) < 0.9 ? 1 : 0, 0).cross(w).normalize();
    const t = w.clone().cross(s);
    const ph = rng() * 6.28, ph2 = rng() * 6.28, folds = 3 + Math.floor(rng() * 3);
    const petals = hole ? 5 + Math.floor(rng() * 4) : 0;
    const curl = Array.from({ length: petals }, () => 1.3 + rng() * 1.3);
    // Which leaf of the hole a corner is on: a corner shared by two is made two.
    const leaf = new Map();
    if (hole) {
      const own = new Map(), n0 = S.pos.length / 3;
      for (let i = 0; i < S.idx.length; i += 3) {
        if (i % 12000 === 0 && i) yield;
        let mx = 0, my = 0, inside = false;
        for (let k = 0; k < 3; k++) {
          const j = S.idx[i + k] * 3;
          const x = S.pos[j] - c.x, y = S.pos[j + 1] - c.y, z = S.pos[j + 2] - c.z;
          const a = x * w.x + y * w.y + z * w.z, u = x * s.x + y * s.y + z * s.z, q = x * t.x + y * t.y + z * t.z;
          mx += u; my += q;
          if (Math.abs(a) < thick && Math.hypot(u, q) < hole) inside = true;
        }
        if (!inside) continue;
        const f = Math.min(petals - 1, Math.floor(((Math.atan2(my, mx) + Math.PI + ph) % 6.2832) / 6.2832 * petals));
        for (let k = 0; k < 3; k++) {
          const j = S.idx[i + k];
          if (j >= n0) continue;
          const was = own.get(j);
          if (was === undefined) { own.set(j, { [f]: j }); leaf.set(j, f); } else if (was[f] === undefined) {
            was[f] = S.copy(j); leaf.set(was[f], f); S.idx[i + k] = was[f];
          } else S.idx[i + k] = was[f];
        }
      }
    }
    const H = S.hurt;
    yield* S.bend((x, y, z) => Math.hypot(x - c.x, y - c.y, z - c.z) < reach, (o, p, i) => {
      const x = o[0] - c.x, y = o[1] - c.y, z = o[2] - c.z;
      const a = x * w.x + y * w.y + z * w.z, u = x * s.x + y * s.y + z * s.z, q = x * t.x + y * t.y + z * t.z;
      const r = Math.hypot(u, q), th = Math.atan2(q, u);
      const lay = Math.exp(-((a / thick) ** 2) * 1.4);
      let k = r / wide;
      let push = 0;
      if (k < 1) {
        push = deep * (1 - k * k) ** 2 * lay;
        // Rucked, not spun on a lathe.
        push *= 1 + 0.34 * Math.sin(th * folds + ph) * k + 0.2 * Math.sin(th * (folds * 2 + 1) + ph2) * k;
      } else if (k < 1.25) push = -deep * 0.1 * Math.sin((k - 1) * 4 * Math.PI) * lay;
      if (!struck) push *= Math.max(0, 1 - Math.hypot(x, y, z) / reach);
      let nu = u, nq = q, na = a + push;
      const f = leaf.get(i);
      if (f !== undefined && r < hole && r > 1e-5) {
        // A leaf of plate, rolled back the way the round went.
        const arc = hole - r, bent = curl[f] / hole;
        const inn = Math.sin(arc * bent) / bent, down = (1 - Math.cos(arc * bent)) / bent;
        const nr = hole - inn;
        nu = (u / r) * nr; nq = (q / r) * nr; na += down;
      }
      for (let m = 0; m < 3; m++) {
        const C = m === 0 ? c.x : m === 1 ? c.y : c.z, W = m === 0 ? w.x : m === 1 ? w.y : w.z;
        const A = m === 0 ? s.x : m === 1 ? s.y : s.z, B = m === 0 ? t.x : m === 1 ? t.y : t.z;
        p[m] = C + W * na + A * nu + B * nq;
      }
    });
    for (const [i] of leaf) H[i * 2 + 1] = Math.min(1, H[i * 2 + 1] + 0.55 + rng() * 0.45);
  }

  /** Barrel `g` shot off where it was struck, its end torn and what was beyond it on the ground. */
  *snap(g, p, way, rng, quick) {
    const gun = this.view.guns[g];
    if (!gun || gun.dead) return;
    gun.dead = true;
    const mouth = gun.mouth || gun.node;
    mouth.updateWorldMatrix(true, false);
    m4.copy(mouth.matrixWorld).invert();
    const at = p.clone().applyMatrix4(m4);
    const from = gun.muzzleZ * 0.42, to = gun.muzzleZ * 0.86;
    const zb = Math.max(from, Math.min(to, Number.isFinite(at.z) ? at.z : from));
    const side = Math.atan2(at.y, at.x);
    const tubes = [];
    gun.node.traverse((m) => { if (m.isMesh && this.meshes.includes(m)) tubes.push(m); });
    for (const mesh of tubes) {
      const S = yield* this.of(mesh);
      // The tube's own frame, which may stand off the bore's.
      mesh.updateWorldMatrix(true, false);
      const off = new THREE.Matrix4().copy(mesh.matrixWorld).invert().multiply(mouth.matrixWorld);
      const back = off.clone().invert();
      const o = new THREE.Vector3().applyMatrix4(off);
      // How thick she is there.
      let R = gun.bore * 0.6;
      for (let i = 0; i < S.pos.length; i += 3) {
        v0.set(S.pos[i], S.pos[i + 1], S.pos[i + 2]).applyMatrix4(back);
        if (Math.abs(v0.z - zb) < gun.muzzleZ * 0.25) R = Math.max(R, Math.min(gun.bore * 1.7, Math.hypot(v0.x, v0.y)));
      }
      const zc = zb + o.z;
      yield* S.finer((ax, ay, az, bx, by, bz, l) => {
        const lo = Math.min(az, bz), hi = Math.max(az, bz);
        const d = zc < lo ? lo - zc : zc > hi ? zc - hi : 0;
        return d > R * 3 ? Infinity : R * (d < R * 1.6 ? 0.32 : 0.9);
      });
      const ph = rng() * 6.28, ph2 = rng() * 6.28;
      const rag = (x, y) => { const a = Math.atan2(y - o.y, x - o.x); return zc + R * (0.42 * Math.sin(a * 3 + ph) + 0.3 * Math.sin(a * 7 + ph2) + 0.5 * Math.cos(a - side)); };
      // Peeled outward at the tear, and bent a little by the blow behind it.
      const bent = 0.05 + rng() * 0.05, bx = Math.cos(side + Math.PI), by = Math.sin(side + Math.PI);
      const H = S.hurt;
      for (let i = 0; i < S.pos.length / 3; i++) {
        const d = Math.abs(S.pos[i * 3 + 2] - rag(S.pos[i * 3], S.pos[i * 3 + 1])) / R;
        if (d < 5) { H[i * 2] = Math.min(1, H[i * 2] + (1 - d / 5) * 0.9); if (d < 0.45) H[i * 2 + 1] = Math.max(H[i * 2 + 1], 1 - d); }
      }
      const off_ = [];
      for (let i = 0; i < S.idx.length; i += 3) {
        const a = S.idx[i] * 3, b = S.idx[i + 1] * 3, d = S.idx[i + 2] * 3;
        const x = (S.pos[a] + S.pos[b] + S.pos[d]) / 3, y = (S.pos[a + 1] + S.pos[b + 1] + S.pos[d + 1]) / 3, z = (S.pos[a + 2] + S.pos[b + 2] + S.pos[d + 2]) / 3;
        if (z > rag(x, y)) off_.push(i);
      }
      yield;
      const flare = (sg) => (q, r) => {
        const e = sg * (q[2] - zc), k = Math.max(0, 1 - Math.abs(e) / (R * 1.5));
        const x = q[0] - o.x, y = q[1] - o.y, a = Math.atan2(y, x);
        const sw = 1 + k * k * (0.55 + 0.5 * Math.sin(a * 3 + ph) + 0.25 * Math.sin(a * 5 + ph2));
        const far = sg < 0 ? Math.max(0, q[2] - (zc - R * 14)) / (R * 14) : 0;
        r[0] = o.x + x * sw + bx * bent * R * 6 * far * far; r[1] = o.y + y * sw + by * bent * R * 6 * far * far; r[2] = q[2];
      };
      const near = (x, y, z) => z > zc - R * 14;
      const piece = off_.length > 20 ? S.take(off_) : null;
      if (piece) {
        const T = Object.assign(Object.create(Steel.prototype), piece.data);
        const mid = piece.mid;
        const f = flare(1);
        yield* T.bend(() => true, (q, r) => { f([q[0] + mid[0], q[1] + mid[1], q[2] + mid[2]], r); r[0] -= mid[0]; r[1] -= mid[1]; r[2] -= mid[2]; });
        yield;
        this.cast(mesh, piece, way.clone().multiplyScalar(1.5).add(v0.set(0, 1.6 + rng() * 1.4, 0)), rng, quick);
      }
      yield* S.bend(near, flare(-1));
      yield;
      S.put();
    }
    this.droop[g].want = Math.max(this.droop[g].want, 0.05 + rng() * 0.05);
  }

  /** Up to `n` small pieces of her about `p` knocked off. */
  *tear(p, reach, n, rng, quick) {
    for (const mesh of this.meshes) {
      if (n <= 0) return;
      const sph = mesh.geometry.boundingSphere;
      v0.copy(sph.center).applyMatrix4(mesh.matrixWorld);
      if (v0.distanceTo(p) > sph.radius + reach) continue;
      const S = yield* this.of(mesh);
      const c = p.clone().applyMatrix4(m4.copy(mesh.matrixWorld).invert());
      const all = yield* S.pieces();
      if (all.length < 3) continue;
      const near = all.map((g) => {
        const mid = g.lo.map((d, k) => (d + g.hi[k]) / 2), size = Math.hypot(...g.lo.map((d, k) => g.hi[k] - d));
        return { g, size, r: Math.hypot(mid[0] - c.x, mid[1] - c.y, mid[2] - c.z) };
      }).filter((q) => q.r < reach && q.size > 0.12 && q.size < 1.9 && q.g.faces.length > 8 && q.g.faces.length < 4000)
        .sort((a, b) => b.size * (1 - b.r / reach) - a.size * (1 - a.r / reach)).slice(0, n);
      if (!near.length) continue;
      n -= near.length;
      // Where each starts moves as the one before it is taken: by what they are, all at once.
      const kept = near.map((q) => q.g.faces.map((i) => [S.idx[i], S.idx[i + 1], S.idx[i + 2]]));
      const gone = new Set(near.flatMap((q) => q.g.faces));
      const rest = [];
      for (let i = 0; i < S.idx.length; i += 3) if (!gone.has(i)) rest.push(S.idx[i], S.idx[i + 1], S.idx[i + 2]);
      for (const faces of kept) {
        S.idx = faces.flat();
        const piece = S.take(faces.map((_, i) => i * 3));
        v1.set(...piece.mid).applyMatrix4(mesh.matrixWorld);
        const out = v1.clone().sub(p).setY(0);
        if (out.lengthSq() < 0.01) out.set(rng() - 0.5, 0, rng() - 0.5);
        out.normalize().multiplyScalar(2.5 + rng() * 5).add(v2.set(0, 3 + rng() * 5, 0));
        this.cast(mesh, piece, out, rng, quick);
        yield;
      }
      S.idx = rest;
      S.put();
      yield;
    }
  }

  /** A piece of her, off her: a body with her own metal for its shape. */
  cast(mesh, piece, vel, rng, quick) {
    const m = new THREE.Mesh(Steel.geometry(piece.data), this.steel.get(mesh)?.mine ? mesh.material : hurtPaint(mesh.material));
    m.castShadow = mesh.castShadow;
    m.userData.dynamic = true;
    mesh.updateWorldMatrix(true, false);
    m.position.set(...piece.mid).applyMatrix4(mesh.matrixWorld);
    mesh.getWorldQuaternion(m.quaternion);
    this.scene.add(m);
    const size = Math.max(...piece.half);
    const b = { m, half: piece.half, v: vel, w: new THREE.Vector3(rng() - 0.5, rng() - 0.5, rng() - 0.5).multiplyScalar(5 / Math.max(0.5, size)), rest: false, t: 0 };
    this.loose.push(b);
    if (quick) for (let i = 0; i < 160 && !b.rest; i++) this.fall(b, 1 / 25);
  }

  /** One piece, a moment on: flies, strikes on its lowest corner, topples and lies. */
  fall(b, dt) {
    const m = b.m;
    b.t += dt;
    b.v.y -= GRAVITY * dt;
    m.position.addScaledVector(b.v, dt);
    const a = b.w.length();
    if (a > 1e-4) m.quaternion.premultiply(q0.setFromAxisAngle(v0.copy(b.w).divideScalar(a), a * dt));
    const g = this.floor(m.position.x, m.position.z);
    // Its lowest corner, and where that is off its middle.
    let low = Infinity, lx = 0, lz = 0;
    for (let i = 0; i < 8; i++) {
      v0.set((i & 1 ? 1 : -1) * b.half[0], (i & 2 ? 1 : -1) * b.half[1], (i & 4 ? 1 : -1) * b.half[2]).applyQuaternion(m.quaternion);
      if (v0.y < low - 1e-3) { low = v0.y; lx = v0.x; lz = v0.z; }
    }
    if (m.position.y + low >= g) return;
    m.position.y = g - low;
    if (b.v.y < 0) b.v.y *= -(b.v.y < -2 ? 0.24 : 0);
    const grip = Math.exp(-dt * 7);
    b.v.x *= grip; b.v.z *= grip;
    b.w.multiplyScalar(Math.exp(-dt * 5));
    // Its weight takes it over about the corner it stands on, till it lies on its flat.
    b.w.x += -lz * 9 * dt / Math.max(0.15, b.half[2] + b.half[1]);
    b.w.z += lx * 9 * dt / Math.max(0.15, b.half[0] + b.half[1]);
    if (b.v.length() < 0.35 && b.t > 0.6) {
      // Flat on whichever side is nearest down.
      let best = null, dot = -1;
      const flat = Math.min(...b.half);
      for (let c = 0; c < 3; c++) {
        if (b.half[c] > flat * 1.6 + 0.02) continue;
        v0.set(c === 0 ? 1 : 0, c === 1 ? 1 : 0, c === 2 ? 1 : 0).applyQuaternion(m.quaternion);
        if (Math.abs(v0.y) > dot) { dot = Math.abs(v0.y); best = v0.clone().multiplyScalar(Math.sign(v0.y) || 1); }
      }
      q0.setFromUnitVectors(best, UP);
      const turn = 2 * Math.acos(Math.min(1, Math.abs(q0.w)));
      const k = Math.min(1, (dt * 3.5) / Math.max(1e-3, turn));
      m.quaternion.premultiply(new THREE.Quaternion().slerp(q0, k)).normalize();
      b.w.multiplyScalar(0.6);
      if (turn < 0.02) { b.rest = true; m.updateMatrixWorld(true); }
    }
    if (b.t > 14) b.rest = true;
  }

  /** The bags, crates and rounds of her pit, thrown about by a burst at `p`: each whole, each where it lands. */
  *shift(p, reach, rng) {
    for (const mesh of this.pit) {
      const g0 = mesh.geometry;
      g0.boundingSphere || g0.computeBoundingSphere();
      v0.copy(g0.boundingSphere.center).applyMatrix4(mesh.matrixWorld);
      if (v0.distanceTo(p) > g0.boundingSphere.radius + reach) continue;
      if (!mesh.userData.runs) { mesh.userData.runs = yield* runsOf(g0); yield; }
      const c = p.clone().applyMatrix4(m4.copy(mesh.matrixWorld).invert());
      let P = null;
      for (const r of mesh.userData.runs) {
        const dx = r.mid[0] - c.x, dy = r.mid[1] - c.y, dz = r.mid[2] - c.z, d = Math.hypot(dx, dy, dz);
        // Decking and floors stay; so does what is too far off to feel it.
        if (d > reach || r.size > 1.7) continue;
        if (!P) {
          if (!mesh.userData.mine) { mesh.geometry = g0.clone(); mesh.userData.mine = true; }
          P = mesh.geometry.attributes.position;
        }
        const k = (1 - d / reach) * (1.5 + rng() * 2.2), l = Math.hypot(dx, dz) || 1;
        const mx = (dx / l) * k, mz = (dz / l) * k;
        q0.setFromAxisAngle(v1.set(rng() - 0.5, rng() * 0.6, rng() - 0.5).normalize(), k * (rng() - 0.3) * 1.3);
        let low = Infinity;
        for (const i of r.points) {
          v0.set(P.getX(i) - r.mid[0], P.getY(i) - r.mid[1], P.getZ(i) - r.mid[2]).applyQuaternion(q0);
          P.setXYZ(i, r.mid[0] + v0.x + mx, r.mid[1] + v0.y, r.mid[2] + v0.z + mz);
          if (v0.y < low) low = v0.y;
        }
        // Down onto the ground, wherever in the pile it lay.
        const drop = r.mid[1] + low - 0.02 * rng();
        for (const i of r.points) P.setY(i, P.getY(i) - drop);
        r.mid = [r.mid[0] + mx, r.mid[1] - drop, r.mid[2] + mz];
      }
      if (P) { P.needsUpdate = true; mesh.geometry.computeVertexNormals(); mesh.geometry.computeBoundingSphere(); yield; }
    }
  }

  /** Her elevating gear gone: the tube comes down on its own weight. */
  sag(k) {
    this.droop.forEach((d, i) => {
      const arm = this.view.guns[i].arm;
      if (arm) d.want = Math.max(d.want, Math.min(0.16, Math.max(0.03, -arm.rotation.x * k + 0.03)));
    });
  }

  /** Finished with: off her level, her tube down. */
  finish(quick = false) {
    if (this.dead) return;
    this.dead = true;
    const rng = dice(this.view.group.position.x + this.view.group.position.z * 3.1);
    this.sag(1);
    const big = Math.min(1, 9 / this.view.span);
    this.lean = this.view.spin.map((s) => {
      s.rotation.order = 'YXZ';
      return { s, x: (rng() - 0.35) * 0.13 * big, z: (rng() - 0.5) * 0.16 * big, k: quick ? 1 : 0 };
    });
    if (quick) this.droop.forEach((d) => { d.at = d.want; });
  }

  update(dt, ms) {
    this.step(ms);
    for (const b of this.loose) if (!b.rest) for (let n = Math.min(3, Math.ceil(dt / 0.034)), i = 0; i < n; i++) this.fall(b, Math.min(dt, 0.1) / n);
    this.droop.forEach((d, i) => {
      const arm = this.view.guns[i].arm;
      if (!arm || d.at === d.want) return;
      // Falls, and jolts once on the stop.
      if (d.base === undefined) d.base = arm.rotation.x - d.at;
      d.v += dt * 0.9;
      d.at += d.v * dt;
      if (d.at >= d.want) { d.at = d.want; d.v = d.v > 0.1 ? -d.v * 0.3 : 0; if (d.v) d.at -= 1e-4; }
      arm.rotation.x = d.base + d.at;
    });
    if (this.lean) for (const l of this.lean) {
      l.k = Math.min(1, l.k + dt * 1.8);
      l.s.rotation.x = l.x * l.k * l.k; l.s.rotation.z = l.z * l.k * l.k;
    }
  }

  dispose() {
    this.jobs.length = 0;
    for (const s of this.steel.values()) if (s.mine) s.mesh.geometry.dispose();
    for (const b of this.loose) { this.scene.remove(b.m); b.m.geometry.dispose(); }
    for (const m of this.pit) if (m.userData.mine) m.geometry.dispose();
    this.steel.clear();
    this.loose.length = 0;
  }
}

/** The separate things welded into one mesh: every bag, crate and round by its own corners. */
function* runsOf(g) {
  const P = g.attributes.position, n = P.count, ix = g.index, up = new Int32Array(n), at = new Map();
  for (let i = 0; i < n; i++) {
    if (i % 3000 === 0 && i) yield;
    const k = `${Math.round(P.getX(i) * 400)},${Math.round(P.getY(i) * 400)},${Math.round(P.getZ(i) * 400)}`;
    const o = at.get(k);
    if (o === undefined) at.set(k, i);
    up[i] = o ?? i;
  }
  const root = (i) => { while (up[i] !== i) { up[i] = up[up[i]]; i = up[i]; } return i; };
  const m = ix ? ix.count : n;
  for (let i = 0; i < m; i += 3) {
    const a = ix ? ix.getX(i) : i, b = ix ? ix.getX(i + 1) : i + 1, c = ix ? ix.getX(i + 2) : i + 2;
    up[root(b)] = root(a); up[root(c)] = root(a);
  }
  const of = new Map();
  for (let i = 0; i < n; i++) { const r = root(i); if (!of.has(r)) of.set(r, []); of.get(r).push(i); }
  return [...of.values()].map((points) => {
    const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
    for (const i of points) [P.getX(i), P.getY(i), P.getZ(i)].forEach((d, c) => { if (d < lo[c]) lo[c] = d; if (d > hi[c]) hi[c] = d; });
    return { points, mid: lo.map((d, c) => (d + hi[c]) / 2), size: Math.hypot(...lo.map((d, c) => hi[c] - d)) };
  });
}
