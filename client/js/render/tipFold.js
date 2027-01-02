// Wingtips that fold: the Zero's last half metre and the Val's outer 1.7 m,
// stood up on a deck or below so that she goes down her ship's lifts.
//
// Neither model is drawn in pieces there, so a wing is cut across at the fold,
// once for each geometry, and the tip hung on a hinge.
import * as THREE from '../../../vendor/three.module.js';

/** Each geometry's cut, by the geometry: every machine of a type shares it. */
const CUT = new WeakMap();

/** `geo` cut at `at` metres out: `rest`, a tip each side where there is one, `y` the hinge's height and `t` how thick she is there. */
export function cutTips(geo, at) {
  if (CUT.has(geo)) return CUT.get(geo);
  const g = geo.index ? geo.toNonIndexed() : geo;
  const names = Object.keys(g.attributes);
  const out = { rest: {}, port: {}, stbd: {} };
  for (const o of Object.values(out)) for (const n of names) o[n] = [];
  const corner = (i) => Object.fromEntries(names.map((n) => {
    const a = g.attributes[n];
    return [n, Array.from({ length: a.itemSize }, (_, k) => a.getComponent(i, k))];
  }));
  // What of a face lies on one side of the fold.
  const part = (tri, f) => {
    const o = [];
    tri.forEach((a, i) => {
      const b = tri[(i + 1) % tri.length], fa = f(a.position[0]), fb = f(b.position[0]);
      if (fa >= 0) o.push(a);
      if (fa * fb < 0) {
        const u = fa / (fa - fb);
        o.push(Object.fromEntries(names.map((n) => [n, a[n].map((v, k) => v + (b[n][k] - v) * u)])));
      }
    });
    return o;
  };
  const put = (o, poly) => {
    for (let i = 2; i < poly.length; i++) for (const c of [poly[0], poly[i - 1], poly[i]]) for (const n of names) o[n].push(...c[n]);
  };
  let lo = Infinity, hi = -Infinity;
  const edges = { 1: [], '-1': [] };
  const X = g.attributes.position;
  for (let i = 0; i < X.count; i += 3) {
    let s = 0;
    for (let k = 0; k < 3; k++) { const x = X.getX(i + k); if (x > at) s = 1; else if (x < -at) s = -1; }
    const tri = [corner(i), corner(i + 1), corner(i + 2)];
    if (!s) { put(out.rest, tri); continue; }
    put(out.rest, part(tri, (x) => at - s * x));
    const tip = part(tri, (x) => s * x - at);
    put(s > 0 ? out.port : out.stbd, tip);
    const cut = tip.filter((c) => Math.abs(Math.abs(c.position[0]) - at) < 1e-4);
    for (const c of cut) { lo = Math.min(lo, c.position[1]); hi = Math.max(hi, c.position[1]); }
    if (cut.length === 2) edges[s].push(cut);
  }
  // The rib either side of the fold, so that neither end is seen to be hollow.
  for (const s of [1, -1]) {
    const E = edges[s];
    if (E.length < 3) continue;
    const n = E.length * 2;
    const mid = [0, 1, 2].map((k) => E.reduce((q, [a, b]) => q + a.position[k] + b.position[k], 0) / n);
    for (const [o, way] of [[out.rest, s], [s > 0 ? out.port : out.stbd, -s]]) {
      for (const [a, b] of E) {
        const face = (c, position) => ({ ...c, position, ...(c.normal ? { normal: [way, 0, 0] } : {}) });
        const up = (a.position[1] - mid[1]) * (b.position[2] - mid[2]) - (a.position[2] - mid[2]) * (b.position[1] - mid[1]);
        const tri = [face(a, mid), face(a, a.position), face(b, b.position)];
        put(o, up * way > 0 ? tri : [tri[0], tri[2], tri[1]]);
      }
    }
  }
  const made = (o) => {
    if (!o.position.length) return null;
    const r = new THREE.BufferGeometry();
    for (const n of names) {
      const a = g.attributes[n];
      // Kept as whole-valued data is, so tags and packed normals read the same.
      const T = a.isInterleavedBufferAttribute ? Float32Array : a.array.constructor;
      r.setAttribute(n, new THREE.BufferAttribute(new T(a.normalized ? o[n].map((v) => THREE.MathUtils.normalize(v, a.array)) : o[n]), a.itemSize, a.normalized));
    }
    r.computeBoundingSphere();
    return r;
  };
  const cut = { rest: made(out.rest), port: made(out.port), stbd: made(out.stbd), y: hi > lo ? (lo + hi) / 2 : 0, t: hi > lo ? hi - lo : 0 };
  CUT.set(geo, cut);
  return cut;
}

/**
 * Hang the tips of a model `p` whose wings are drawn by `meshes`, folding at
 * `at` metres out: `p.userData.fold(u)`, 0 spread and 1 with the tips stood up.
 * The wings stay whole till she first folds, so one that never does costs nothing.
 */
export function foldTips(p, meshes, at) {
  let tips = null;
  const hang = () => {
    tips = [];
    for (const m of meshes) {
      const whole = m.geometry, c = cutTips(whole, at);
      const hinges = [];
      for (const [geo, s] of [[c.port, 1], [c.stbd, -1]]) {
        if (!geo) continue;
        const h = new THREE.Group();
        const t = new THREE.Mesh(geo, m.material);
        t.name = m.name;
        t.position.set(-s * at, -c.y, 0);
        h.add(t);
        h.visible = false;
        m.add(h);
        hinges.push({ h, s, y: c.y, t: c.t / 2 });
      }
      tips.push({ m, whole, rest: c.rest, hinges });
    }
  };
  let was = 0;
  p.userData.folded = false;
  p.userData.fold = (u) => {
    const k = Math.max(0, Math.min(1, u));
    if (k === was) return;
    was = k;
    if (!tips) hang();
    const e = k * k * (3 - 2 * k);
    for (const { m, whole, rest, hinges } of tips) {
      m.geometry = k > 0 ? rest : whole;
      for (const { h, s, y, t } of hinges) {
        h.visible = k > 0;
        h.rotation.z = s * e * Math.PI / 2;
        // Stood on the end of the wing, not half beside it.
        h.position.set(s * (at - t * e), y + t * e, 0);
      }
    }
    p.userData.folded = k > 0.5;
  };
}
