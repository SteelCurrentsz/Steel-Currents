// Whether a point is inside a heavy's skin: what the check on her crew asks (test/run.js).
import * as THREE from '../../vendor/three.module.js';

class Slicer {
  constructor(tris) {
    this.t = Float32Array.from(tris);
    let lo = Infinity, hi = -Infinity;
    for (let i = 2; i < this.t.length; i += 3) { lo = Math.min(lo, this.t[i]); hi = Math.max(hi, this.t[i]); }
    this.lo = lo; this.hi = hi;
    this.bins = new Map();
    for (let f = 0; f < this.t.length / 9; f++) {
      const z0 = Math.min(this.t[f * 9 + 2], this.t[f * 9 + 5], this.t[f * 9 + 8]);
      const z1 = Math.max(this.t[f * 9 + 2], this.t[f * 9 + 5], this.t[f * 9 + 8]);
      for (let b = Math.floor(z0 / 0.2); b <= Math.floor(z1 / 0.2); b++) {
        let a = this.bins.get(b);
        if (!a) this.bins.set(b, a = []);
        a.push(f);
      }
    }
  }

  /** Where her skin crosses the plane across her at `z`: segments [x0, y0, x1, y1, ...]. */
  slice(z) {
    const out = [];
    const t = this.t;
    for (const f of this.bins.get(Math.floor(z / 0.2)) || []) {
      const pts = [];
      for (let k = 0; k < 3; k++) {
        const a = f * 9 + k * 3, b = f * 9 + ((k + 1) % 3) * 3;
        const za = t[a + 2] - z, zb = t[b + 2] - z;
        if ((za < 0) === (zb < 0)) continue;
        const s = za / (za - zb);
        pts.push(t[a] + (t[b] - t[a]) * s, t[a + 1] + (t[b + 1] - t[a + 1]) * s);
      }
      if (pts.length === 4) out.push(pts[0], pts[1], pts[2], pts[3]);
    }
    return out;
  }
}

/**
 * Every triangle of her outside -- her airframe and, apart, her glass -- in
 * her own frame, binned by where along her it lies.
 */
function hullOf(p) {
  const body = [], glass = [];
  p.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(p.matrixWorld).invert();
  const v = new THREE.Vector3();
  // Not her skin: her airscrews, what hangs in her bay or under her wings, and her crew.
  const skip = new Set();
  for (const h of p.userData.props || []) skip.add(h);
  for (const c of [...(p.userData.rack || []), ...(p.userData.stores || [])]) skip.add(c);
  const meshes = [];
  const walk = (o) => {
    if (skip.has(o) || o.userData.airman || o.userData.interior) return;
    if (o.isMesh) meshes.push(o);
    for (const c of o.children) walk(c);
  };
  walk(p);
  for (const o of meshes) {
    if (!o.geometry?.attributes.position) continue;
    const m = o.material;
    if (Array.isArray(m)) continue;
    const isGlass = m.transparent;
    if (o.name === 'bayWell' || o.name === 'plug') continue;
    const out = isGlass ? glass : body;
    const geo = o.geometry;
    const pos = geo.attributes.position;
    const idx = geo.index;
    const mw = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld);
    const n = idx ? idx.count : pos.count;
    for (let i = 0; i < n; i++) {
      v.fromBufferAttribute(pos, idx ? idx.getX(i) : i).applyMatrix4(mw);
      out.push(v.x, v.y, v.z);
    }
  }
  return { body: new Slicer(body), glass: new Slicer(glass) };
}

/** Every distance along (dx, dy) from (ox, oy) at which a segment is crossed, within `cap`. */
function hitsAlong(segs, ox, oy, dx, dy, cap) {
  const out = [];
  for (let i = 0; i < segs.length; i += 4) {
    const ax = segs[i] - ox, ay = segs[i + 1] - oy, ex = segs[i + 2] - segs[i], ey = segs[i + 3] - segs[i + 1];
    const den = dx * ey - dy * ex;
    if (Math.abs(den) < 1e-9) continue;
    const t = (ax * ey - ay * ex) / den;
    const u = (ax * dy - ay * dx) / den;
    if (t > 0.02 && u >= 0 && u <= 1 && t <= cap) out.push(t);
  }
  return out;
}

/**
 * Whether a point (in the model's own frame) is inside her: her skin and
 * her glazing, sliced across her where the point is, are met by a ray out
 * from it in every one of eight directions. A point that some ray gets out
 * from without meeting either is outside her -- a man clipping through her
 * side, or a gunner whose elbow is out through his turret.
 */
export function insideTest(p) {
  return insideOf(hullOf(p));
}

function insideOf(h) {
  const cache = new Map();
  const dirs = Array.from({ length: 8 }, (_, k) => [Math.sin((k / 8) * Math.PI * 2), Math.cos((k / 8) * Math.PI * 2)]);
  return (x, y, z) => {
    const key = Math.round(z * 20);
    let segs = cache.get(key);
    if (!segs) {
      segs = h.body.slice(key / 20).concat(h.glass.slice(key / 20));
      cache.set(key, segs);
    }
    if (segs.length < 8) return false;
    // A point inside her has her all round it; a gap in her skin -- a hatch,
    // the seam of a door -- lets one ray out, or two. A point outside her has
    // the whole of the open sky on one side of it, and three rays and more
    // get away.
    let away = 0;
    for (const [dx, dy] of dirs) if (!hitsAlong(segs, x, y, dx, dy, 12).length && ++away >= 3) return false;
    return true;
  };
}
