// The Landing Craft Mechanized, drawn from the owner's model of her (see
// build/prepare-vehicles.mjs): "US Marine Landing Craft Utility"
// (https://skfb.ly/owIX6) by LM3D, under Creative Commons Attribution 4.0 and
// credited on the Credits screen. Also `decode`, which opens a part packed the
// way she is. (The tanks are in tankModel.js.)
//
// Local frame, as everywhere else: +Z forward, +Y up.

import * as THREE from '../../../vendor/three.module.js';
import { LCM_HULL, LCM_RAMP, LCM_HINGE } from './vehicles.data.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { mergeStatic } from './merge.js';
import { bySection } from './interior.js';
import { lcmBottom } from './lcmBottom.js';

/** One packed part (see `pack` in the build script) as a geometry. */
export function decode(b64) {
  const bin = typeof atob === 'function'
    ? Uint8Array.from(atob(b64), (c) => c.charCodeAt(0))
    : new Uint8Array(Buffer.from(b64, 'base64'));
  const buf = bin.buffer;
  const head = new Float32Array(buf, 0, 8);
  const n = head[0];
  const ni = head[1];
  const lo = head.subarray(2, 5);
  const hi = head.subarray(5, 8);
  let o = 32;
  const q = new Uint16Array(buf.slice(o, o + n * 6));
  o += n * 6;
  const col = new Uint8Array(buf.slice(o, o + n * 3));
  o += n * 3;
  o += (4 - (o % 4)) % 4;
  const idx = n > 65535
    ? new Uint32Array(buf.slice(o, o + ni * 4))
    : new Uint16Array(buf.slice(o, o + ni * 2));
  const pos = new Float32Array(n * 3);
  for (let i = 0; i < n * 3; i++) {
    const c = i % 3;
    pos[i] = lo[c] + (q[i] / 65535) * (hi[c] - lo[c]);
  }
  const colour = new Float32Array(n * 3);
  for (let i = 0; i < n * 3; i++) colour[i] = (col[i] / 255) ** 2.2;
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('color', new THREE.BufferAttribute(colour, 3));
  g.setIndex(new THREE.BufferAttribute(idx, 1));
  g.computeVertexNormals();
  return g;
}

const cache = new Map();
function geo(key, b64) {
  if (!cache.has(key)) cache.set(key, decode(b64));
  return cache.get(key);
}

let mats = null;
function materials() {
  if (mats) return mats;
  mats = {
    // The model is one flat light grey; she is painted the Navy's haze grey.
    craft: new THREE.MeshPhongMaterial({
      vertexColors: true, color: 0x9aa3aa, specular: 0x1c2024, shininess: 12, side: THREE.DoubleSide,
    }),
  };
  for (const m of Object.values(mats)) m.userData.painted = true;
  return mats;
}

/** How far the ramp turns about its hinge to lie on the sand, and how long it takes. */
const RAMP_DOWN = 0.86;
const RAMP_FALL = 2.2;

/**
 * Corners shaded off a face square to their own get the shade of their own:
 * the edge of her well deck shares its corners with its underside, and the
 * fore end of the deck came out as a dark smudge.
 */
function trueCorners(g) {
  if (!g.index || g.userData.trued) return g;
  const P = g.attributes.position, N = g.attributes.normal, I = Array.from(g.index.array), from = [], nrm = [];
  for (let i = 0; i < I.length; i += 3) {
    const [a, b, c] = [I[i], I[i + 1], I[i + 2]];
    const u = [P.getX(b) - P.getX(a), P.getY(b) - P.getY(a), P.getZ(b) - P.getZ(a)], v = [P.getX(c) - P.getX(a), P.getY(c) - P.getY(a), P.getZ(c) - P.getZ(a)];
    const f = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...f);
    if (l < 1e-9) continue;
    for (let j = 0; j < 3; j++) {
      const k = I[i + j];
      if ((N.getX(k) * f[0] + N.getY(k) * f[1] + N.getZ(k) * f[2]) / l > 0.5) continue;
      I[i + j] = P.count + from.length;
      from.push(k); nrm.push(f[0] / l, f[1] / l, f[2] / l);
    }
  }
  for (const [name, at] of Object.entries(g.attributes)) {
    const w = at.itemSize, out = new at.array.constructor((at.count + from.length) * w);
    out.set(at.array.subarray(0, at.count * w));
    from.forEach((k, i) => { for (let q = 0; q < w; q++) out[(at.count + i) * w + q] = at.array[k * w + q]; });
    g.setAttribute(name, new THREE.BufferAttribute(out, w, at.normalized));
  }
  from.forEach((_, i) => g.attributes.normal.setXYZ(P.count + i, nrm[i * 3], nrm[i * 3 + 1], nrm[i * 3 + 2]));
  // Her number, 1650, on the after side of her conning box: the model showed it
  // only by its shading, flat in the plate, so it is painted, in white, and
  // stands a centimetre off it.
  const at = g.attributes.position, colour = g.attributes.color, own = new Set();
  for (let i = 0; i < I.length; i += 3) {
    if (![I[i], I[i + 1], I[i + 2]].every((k) => Math.abs(at.getZ(k) + 6.94) < 0.012 && at.getY(k) > 5.1 && at.getY(k) < 5.76 && at.getX(k) > 3.05 && at.getX(k) < 4.56)) continue;
    for (let j = 0; j < 3; j++) own.add(I[i + j]);
  }
  for (const k of own) { colour.setXYZ(k, 1, 1, 1); at.setZ(k, at.getZ(k) - 0.01); g.attributes.normal.setXYZ(k, 0, 0, 1); }
  g.setIndex(I);
  g.userData.trued = from.length;
  return g;
}

/** The Landing Craft Mechanized, as a ship builder returns her. */
export function buildLcm() {
  const cls = SHIP_CLASSES.lcm;
  const g = new THREE.Group();
  const m = materials();
  const mesh = new THREE.Mesh(trueCorners(geo('lcm', LCM_HULL)), m.craft);
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  g.add(mesh);
  // Under it, the hull her model has none of: her double bottom, raked up
  // forward to the foot of her ramp (lcmBottom.js).
  if (!cache.has('lcm-bottom')) cache.set('lcm-bottom', lcmBottom());
  const under = new THREE.Mesh(cache.get('lcm-bottom'), m.craft);
  under.castShadow = true;
  under.receiveShadow = true;
  g.add(under);
  // Welded a buffer per compartment, as every hull is, so a battle can cut
  // her plating up and open a compartment shot out of her.
  mergeStatic(g, bySection(cls.hull.length));
  // Her ramp, hinged across the foot of her bow: drawn up, as the model has
  // it, and let go forward onto the beach when she takes the ground (see
  // rampStep in the simulation). It does not come up again.
  const hinge = new THREE.Group();
  hinge.position.set(...LCM_HINGE);
  hinge.userData.dynamic = true;
  const ramp = new THREE.Mesh(geo('lcm-ramp', LCM_RAMP), m.craft);
  ramp.castShadow = true;
  hinge.add(ramp);
  g.add(hinge);
  g.userData.classId = 'lcm';
  let f = 0;
  g.userData.ramp = (down, dt) => {
    const want = down ? 1 : 0;
    // Falling, it gathers pace under its own weight.
    if (f !== want) {
      f = want > f ? Math.min(1, f + (dt / RAMP_FALL) * (0.3 + 1.7 * f)) : Math.max(0, f - dt / RAMP_FALL);
      hinge.rotation.x = RAMP_DOWN * f;
    }
    return f;
  };
  g.userData.rampNode = hinge;
  // Her well deck is drawn a metre up, at the waterline the battle floats every
  // hull to (see DRAFT in build/prepare-vehicles.mjs); the shipyard floats a
  // hull at y = 0 and lets her down by this much.
  g.userData.floatDown = 1.0;
  return {
    group: g, turrets: [], length: cls.hull.length, beam: cls.hull.beam,
    deckY: cls.cargo.vehicles.deck,
    secMounts: [], aaMounts: [], torpMounts: [],
  };
}
