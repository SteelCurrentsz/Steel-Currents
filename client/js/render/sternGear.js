// Every ship's propellers and rudders, as things that move.
//
// The owner's models draw a ship's screws and rudder as part of her hull, and
// most draw the screws as four crossed scraps. So at the end of building her
// (see buildShip) her stern is gone over, off a table of where each of hers
// stands (sternGearFits.js):
//
//   her screws    whatever her model drew there comes off her, whole pieces at
//                 a time -- the shafts, brackets and bossings round them stay
//                 -- and a good one ripped out of another ship's model
//                 (sternGearShapes.js: the Type VIIC's, the Sovremenny's) goes
//                 on in its place, brought to her own diameter and her own
//                 number of blades, handed so that each shaft turns outward;
//   her rudders   are her own model's, lifted out of her hull and hung on
//                 their stocks. One her model never drew, or drew badly, is
//                 another ship's brought to its size.
//
// Each screw is a node with `userData.screw = { hand }` turning about z, each
// rudder one with `userData.rudder` turning about y; ShipView turns both
// (spinScrews, steer). No hull data is touched.
import * as THREE from '../../../vendor/three.module.js';
import { FITS } from './sternGearFits.js';
import { SHAPES } from './sternGearShapes.js';

/** How far over a rudder goes: thirty-five degrees, as they all did. */
export const RUDDER_MAX = (35 * Math.PI) / 180;

// ------------------------------------------------------ the shapes ----
const bytes = (s) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u.buffer; };
const raw = new Map();
function shape(k) {
  if (!raw.has(k)) raw.set(k, { P: Float32Array.from(new Int16Array(bytes(SHAPES[k].p)), (q) => q / 16000), T: new Uint16Array(bytes(SHAPES[k].t)) });
  return raw.get(k);
}

/** Her boss, as [z, radius] from the tip of its cone forward, for a unit screw. */
const BOSS = {
  broad: [[-0.70, 0.006], [-0.69, 0.035], [-0.64, 0.066], [-0.56, 0.1], [-0.46, 0.13], [-0.34, 0.157], [-0.22, 0.178], [-0.08, 0.194], [0.06, 0.196], [0.18, 0.188], [0.27, 0.172]],
  slim: [[-0.78, 0.006], [-0.77, 0.045], [-0.72, 0.088], [-0.63, 0.13], [-0.5, 0.172], [-0.38, 0.2], [-0.27, 0.218], [-0.1, 0.23], [0.1, 0.23], [0.22, 0.222], [0.3, 0.205]],
};
const props = new Map();
/** A unit propeller: `n` blades of `kind` on their boss, its fore end at `front`. */
export function propeller(n, kind = 'broad', hand = 1, front = 0.3) {
  const f = Math.round(Math.min(1.1, Math.max(0.3, front)) * 20) / 20, key = `${n}|${kind}|${hand}|${f}`;
  if (props.has(key)) return props.get(key);
  const { P, T } = shape(kind), pos = [], idx = [];
  // The Type VIIC's blade is one of three: where four or five are wanted round
  // the same boss each is drawn in a little across, not down.
  const slim = kind === 'broad' ? { 3: 1, 4: 0.88, 5: 0.74 }[n] || 0.7 : 1;
  for (let b = 0; b < n; b++) {
    const a0 = (b * 2 * Math.PI) / n, base = pos.length / 3;
    for (let i = 0; i < P.length; i += 3) {
      const r = Math.hypot(P[i], P[i + 1]), a = Math.atan2(P[i], P[i + 1]) * slim * hand + a0;
      pos.push(Math.sin(a) * r, Math.cos(a) * r, P[i + 2]);
    }
    for (let i = 0; i < T.length; i += 3) idx.push(base + T[i], base + T[i + (hand > 0 ? 1 : 2)], base + T[i + (hand > 0 ? 2 : 1)]);
  }
  const line = [...BOSS[kind], [f, BOSS[kind].at(-1)[1]], [f, 0.004]], S = 20, at = pos.length / 3;
  for (const [z, r] of line) for (let i = 0; i < S; i++) { const a = (i * 2 * Math.PI) / S; pos.push(Math.cos(a) * r, Math.sin(a) * r, z); }
  for (let k = 0; k + 1 < line.length; k++) {
    for (let i = 0; i < S; i++) {
      const a = at + k * S + i, b = at + k * S + ((i + 1) % S), c = a + S, d = b + S;
      idx.push(a, b, d, a, d, c);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx); g.computeVertexNormals();
  g.userData.shared = true;
  props.set(key, g);
  return g;
}

let BRONZE = null;
const bronze = () => (BRONZE ||= new THREE.MeshPhongMaterial({ color: 0x9a7436, specular: 0x8a7650, shininess: 42, side: THREE.DoubleSide }));

const rudders = new Map();
/** Another ship's rudder, its top and leading edge at nought, `w` thick for its length. */
function rudderShape(kind) {
  if (rudders.has(kind)) return rudders.get(kind);
  const { P, T } = shape(kind), g = new THREE.BufferGeometry();
  // A point of its own to every face corner, then eased across all but the
  // sharp edges, so a flat side is flat and its rounded nose is round.
  const fn = []; for (let i = 0; i < T.length; i += 3) { const v = [0, 1, 2].map((j) => new THREE.Vector3(P[T[i + j] * 3], P[T[i + j] * 3 + 1], P[T[i + j] * 3 + 2])); fn.push(v[1].sub(v[0]).cross(v[2].sub(v[0]))); }
  const on = new Map(); T.forEach((k, i) => { if (!on.has(k)) on.set(k, []); on.get(k).push((i / 3) | 0); });
  const pos = [], nor = [], n = new THREE.Vector3();
  T.forEach((k, i) => {
    const own = fn[(i / 3) | 0], u = own.clone().normalize(); n.set(0, 0, 0);
    for (const f of on.get(k)) if (fn[f].clone().normalize().dot(u) > 0.75) n.add(fn[f]);
    n.normalize(); pos.push(P[k * 3], P[k * 3 + 1], P[k * 3 + 2]); nor.push(n.x, n.y, n.z);
  });
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  rudders.set(kind, g);
  return g;
}

// ---------------------------------------------------------- the fit ----
/** A ship's fit written out in full: every screw and every rudder of hers. */
export function gearOf(id) {
  const F = FITS[id];
  if (!F) return null;
  const screws = [], ruds = [];
  for (const [x, y, z, r, n, o = {}] of F.screws || []) {
    const c = o.c ?? F.c ?? 0, kind = o.kind || F.kind || 'broad';
    const one = (X, hand) => screws.push({ x: X, y, z, r, n, kind, hand, front: o.front, reach: o.reach, cut: !!o.cut });
    if (!x) one(c, o.hand || 1); else { one(c + x, -1); one(c - x, 1); }
  }
  for (const [x, w, y0, y1, z0, z1, o = {}] of F.rudders || []) {
    const c = o.c ?? F.c ?? 0;
    for (const s of x ? [1, -1] : [0]) ruds.push({ x: c + s * x, w, y0, y1, z0, z1, at: o.at ?? 0.27, from: o.from || null, cut: !!o.cut, post: o.post, horn: o.horn, over: !!o.over, px: o.px, side: s });
  }
  return { screws, rudders: ruds, clear: F.clear || [], shafts: F.shafts || [], arms: F.arms || [], c: F.c || 0 };
}

const PAD = 0.04;
const inBox = (b, x, y, z) => x > b[0] && x < b[1] && y > b[2] && y < b[3] && z > b[4] && z < b[5];

/**
 * What comes off her hull, worked out once a class: for every mesh of her
 * stern, which of its faces belong to which screw or rudder. A piece is taken
 * only whole -- everything joined to it, by where its corners stand -- so
 * nothing that merely passes close to a screw loses a corner to it.
 */
function sortStern(meshes, gear) {
  const zones = [];
  gear.screws.forEach((s) => {
    const R = s.r * 1.12 + PAD, a = s.z - s.r * (s.reach ? s.reach[0] : 1.0), b = s.z + s.r * (s.reach ? s.reach[1] : 0.75);
    zones.push({ to: -1, cut: s.cut, screw: s, in: (x, y, z) => z > a && z < b && (x - s.x) ** 2 + (y - s.y) ** 2 < R * R, box: [s.x - R, s.x + R, s.y - R, s.y + R, a, b] });
  });
  gear.rudders.forEach((r, i) => {
    const w = r.w / 2 + PAD, b = [r.x - w, r.x + w, r.y0 - PAD, r.y1 + PAD, r.z0 - PAD, r.z1 + PAD];
    zones.push({ to: i, cut: r.cut, horn: r.horn, in: (x, y, z) => inBox(b, x, y, z), box: b });
  });
  for (const b of gear.clear) zones.push({ to: -1, in: (x, y, z) => inBox(b, x, y, z), box: b });
  const near = [Infinity, -Infinity, Infinity, -Infinity, Infinity, -Infinity];
  for (const { box: b } of zones) for (let j = 0; j < 6; j += 2) { near[j] = Math.min(near[j], b[j] - 0.3); near[j + 1] = Math.max(near[j + 1], b[j + 1] + 0.3); }
  // Every face with a corner near, and what it is joined to.
  const faces = [], ids = new Map(), par = [];
  const find = (a) => { while (par[a] !== a) a = par[a] = par[par[a]]; return a; };
  const num = (x, y, z) => { const k = `${Math.round(x * 200)},${Math.round(y * 200)},${Math.round(z * 200)}`; let i = ids.get(k); if (i === undefined) { i = par.length; ids.set(k, i); par.push(i); } return i; };
  meshes.forEach(({ o, m }, k) => {
    const I = o.geometry.index, P = o.geometry.attributes.position, e = m.elements, n = P.count;
    const W = new Float32Array(n * 3), nearby = new Uint8Array(n), id = new Int32Array(n).fill(-1);
    for (let i = 0; i < n; i++) {
      const x = P.getX(i), y = P.getY(i), z = P.getZ(i);
      const X = (W[i * 3] = e[0] * x + e[4] * y + e[8] * z + e[12]), Y = (W[i * 3 + 1] = e[1] * x + e[5] * y + e[9] * z + e[13]), Z = (W[i * 3 + 2] = e[2] * x + e[6] * y + e[10] * z + e[14]);
      nearby[i] = inBox(near, X, Y, Z) ? 1 : 0;
    }
    const N = I ? I.count : n;
    for (let i = 0; i < N; i += 3) {
      const a = I ? I.getX(i) : i, b = I ? I.getX(i + 1) : i + 1, c = I ? I.getX(i + 2) : i + 2;
      if (!(nearby[a] || nearby[b] || nearby[c]) || a === b || b === c || a === c) continue;
      for (const v of [a, b, c]) if (id[v] < 0) id[v] = num(W[v * 3], W[v * 3 + 1], W[v * 3 + 2]);
      par[find(id[b])] = find(id[a]); par[find(id[c])] = find(id[a]);
      faces.push({ k, i, v: [a, b, c], W, r: id[a] });
    }
  });
  const runs = new Map();
  for (const f of faces) { const r = find(f.r); if (!runs.has(r)) runs.set(r, { f: [], z: zones.map(() => true) }); const u = runs.get(r); u.f.push(f); zones.forEach((zn, q) => { if (u.z[q]) for (const v of f.v) if (!zn.in(f.W[v * 3], f.W[v * 3 + 1], f.W[v * 3 + 2])) { u.z[q] = false; break; } }); }
  const off = meshes.map(() => []), parts = gear.rudders.map(() => meshes.map(() => []));
  for (const u of runs.values()) {
    const q = u.z.indexOf(true);
    if (q >= 0) {
      const zn = zones[q];
      for (const f of u.f) { off[f.k].push(f.i); if (zn.to >= 0) parts[zn.to][f.k].push(f.i); }
      // How far forward the old boss ran: the new one meets the shaft there.
      if (zn.screw) for (const f of u.f) for (const v of f.v) if (Math.hypot(f.W[v * 3] - zn.screw.x, f.W[v * 3 + 1] - zn.screw.y) < zn.screw.r * 0.32) zn.screw.met = Math.max(zn.screw.met ?? -9, (f.W[v * 3 + 2] - zn.screw.z) / zn.screw.r);
      continue;
    }
    // Drawn in one with her hull: a rudder's faces in its box, or blades
    // standing off a shaft.
    for (const f of u.f) {
      const w = zones.findIndex((zn) => zn.cut && f.v.every((v) => zn.in(f.W[v * 3], f.W[v * 3 + 1], f.W[v * 3 + 2]))
        && (!zn.horn || !f.v.every((v) => f.W[v * 3 + 1] > zn.horn[0] - 0.02 && f.W[v * 3 + 2] > zn.horn[1] - 0.02))
        && (!zn.screw || f.v.some((v) => Math.hypot(f.W[v * 3] - zn.screw.x, f.W[v * 3 + 1] - zn.screw.y) > 0.24 * zn.screw.r)));
      if (w >= 0) { off[f.k].push(f.i); if (zones[w].to >= 0) parts[zones[w].to][f.k].push(f.i); }
    }
  }
  return { off, parts, lie: [], met: gear.screws.map((s) => s.met) };
}

const seen = new Map();

/** A mesh of only some of a mesh's faces, in the ship's own frame. */
function lifted(o, list, m, back) {
  const I = o.geometry.index, src = o.geometry.attributes, to = new Map(), idx = [];
  for (const i of list) for (let j = 0; j < 3; j++) { const v = I ? I.getX(i + j) : i + j; if (!to.has(v)) to.set(v, to.size); idx.push(to.get(v)); }
  const g = new THREE.BufferGeometry();
  for (const k in src) {
    const a = src[k];
    if (a.isInterleavedBufferAttribute) continue;
    const arr = new a.array.constructor(to.size * a.itemSize);
    for (const [v, n] of to) for (let j = 0; j < a.itemSize; j++) arr[n * a.itemSize + j] = a.array[v * a.itemSize + j];
    g.setAttribute(k, new THREE.BufferAttribute(arr, a.itemSize, a.normalized));
  }
  g.setIndex(idx);
  const mesh = new THREE.Mesh(g, o.material);
  mesh.matrixAutoUpdate = true;
  mesh.applyMatrix4(back.clone().multiply(m));
  mesh.castShadow = o.castShadow; mesh.receiveShadow = o.receiveShadow;
  return mesh;
}

/**
 * Fit her stern: `id` is her class, `built` what her builder returned. What it
 * hangs is reported on `group.userData.sternGear` for whoever checks it.
 */
export function fitSternGear(g, id) {
  if (g.userData.sternGear) return;
  const gear = gearOf(id);
  if (!gear) return;
  g.updateMatrixWorld(true);
  const inv = g.matrixWorld.clone().invert(), meshes = [], olds = [];
  const walk = (o, old) => {
    if (o.userData.mounting || o.visible === false || o.userData.inside) return;
    if (o.userData.screw) { old = o; olds.push(o); }
    else if (o.userData.dynamic && !old) return;
    if (o.isMesh && !o.isInstancedMesh && !o.isSkinnedMesh && o.name !== 'cards' && o.userData.mergeKey !== 'in' && o.geometry.attributes.position) {
      if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
      meshes.push({ o, old, m: inv.clone().multiply(o.matrixWorld) });
    }
    for (const c of o.children) walk(c, old);
  };
  walk(g, null);
  // Only what lies abaft the foremost thing to be done.
  const zf = Math.max(...gear.screws.map((s) => s.z + s.r), ...gear.rudders.map((r) => r.z1)) + 0.5, bb = new THREE.Box3();
  const aft = meshes.filter(({ o, m, old }) => old || bb.copy(o.geometry.boundingBox).applyMatrix4(m).min.z < zf);
  const sig = `${id}|${aft.map(({ o }) => o.geometry.index?.count ?? o.geometry.attributes.position.count).join()}`;
  let S = seen.get(sig);
  if (!S) seen.set(sig, (S = sortStern(aft, gear)));

  // Her own rudders first, while her faces are still where they were.
  const T = new THREE.Matrix4();
  const hung = gear.rudders.map((r, i) => {
    const node = new THREE.Group(), stand = new THREE.Group();
    const zs = r.z1 - (r.z1 - r.z0) * r.at;
    node.userData.rudder = { x: r.x, y0: r.y0, y1: r.y1, z0: r.z0, z1: r.z1 };
    // One that leans turns about a stock that leans as it does; one her model
    // drew already put over is brought back amidships.
    const { lean, turn } = r.from ? { lean: 0, turn: 0 } : (S.lie[i] ||= lie(aft, S.parts[i], r));
    const xs = r.px ?? r.x + lean * (r.y1 - (r.y0 + r.y1) / 2);
    stand.position.set(xs, r.y1, zs);
    stand.rotation.z = -Math.atan(lean);
    stand.userData.dynamic = true;
    stand.add(node);
    stand.updateMatrix();
    T.copy(stand.matrix).invert();
    if (turn) T.premultiply(new THREE.Matrix4().makeRotationY(turn));
    if (!r.from) S.parts[i].forEach((list, k) => { if (list.length) node.add(lifted(aft[k].o, list, aft[k].m, T)); });
    else {
      const m = new THREE.Mesh(rudderShape(r.from), rudderPaint(aft, r));
      m.scale.set(r.w / WIDE[r.from], r.y1 - r.y0, r.z1 - r.z0);
      m.position.set(0, 0, r.z1 - zs);
      node.add(m);
    }
    // Her stock, up into her: a rudder drawn a hand clear of her hull has it
    // showing, as it does in life.
    if (r.post) {
      const p = new THREE.Mesh(new THREE.CylinderGeometry(r.post[1], r.post[1], r.post[0] - r.y1 + 0.3, 14), rudderPaint(aft, r));
      p.position.set(0, (r.post[0] - r.y1 - 0.3) / 2, 0);
      node.add(p);
    }
    return stand;
  });
  S.off.forEach((list, k) => {
    const { o } = aft[k];
    if (!list.length) return;
    const src = o.geometry, geo = new THREE.BufferGeometry();
    // A buffer of its own to be cut in: a builder may hand every ship of the
    // class the one geometry.
    for (const a in src.attributes) geo.setAttribute(a, src.attributes[a]);
    const n = src.index ? src.index.count : src.attributes.position.count;
    const I = src.index ? src.index.array.slice() : (n > 65535 ? new Uint32Array(n) : new Uint16Array(n)).map((_, i) => i);
    for (const i of list) { I[i + 1] = I[i]; I[i + 2] = I[i]; }
    geo.setIndex(new THREE.BufferAttribute(I, 1));
    for (const gr of src.groups) geo.addGroup(gr.start, gr.count, gr.materialIndex);
    geo.boundingBox = src.boundingBox; geo.boundingSphere = src.boundingSphere;
    Object.assign(geo.userData, src.userData);
    o.geometry = geo;
  });
  // What an old screw's node held besides the screw -- a bracket cut out with
  // it -- stays, and stays still.
  aft.forEach(({ o, m, old }, k) => {
    if (!old) return;
    const gone = new Set(S.off[k]), n = o.geometry.index ? o.geometry.index.count : o.geometry.attributes.position.count, keep = [];
    for (let i = 0; i < n; i += 3) if (!gone.has(i)) keep.push(i);
    if (!keep.length) return;
    const still = lifted(o, keep, m, new THREE.Matrix4());
    still.userData.dynamic = true;
    g.add(still);
  });
  for (const o of olds) o.removeFromParent();

  gear.screws.forEach((s, i) => {
    const hub = new THREE.Group();
    hub.position.set(s.x, s.y, s.z);
    hub.userData.dynamic = true;
    hub.userData.screw = { hand: s.hand, r: s.r };
    const m = new THREE.Mesh(propeller(s.n, s.kind, s.hand, s.front ?? S.met[i] ?? 0.3), bronze());
    m.scale.setScalar(s.r);
    hub.add(m);
    g.add(hub);
  });
  for (const n of hung) g.add(n);
  for (const [x, y0, z0, y1, z1, r] of gear.shafts) {
    for (const s of x ? [1, -1] : [1]) {
      const a = new THREE.Vector3(gear.c + x * s, y0, z0), b = new THREE.Vector3(gear.c + x * s, y1, z1), d = b.clone().sub(a);
      const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d.length(), 14), rudderPaint(aft, { x: x * s, y0, y1: y0, z0, z1 }));
      m.position.copy(a).add(b).multiplyScalar(0.5);
      m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize());
      m.userData.dynamic = true;
      g.add(m);
    }
  }
  // The brackets of such a shaft: a flat arm from its bearing up into her.
  for (const [x, y, z, x1, y1, z1, chord] of gear.arms) {
    for (const s of x ? [1, -1] : [1]) {
      const a = new THREE.Vector3(gear.c + x * s, y, z), b = new THREE.Vector3(gear.c + x1 * s, y1, z1), up = b.clone().sub(a), len = up.length();
      const m = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, len, 16), rudderPaint(aft, { x: x * s, y1: y, z0: z, z1: z }));
      up.normalize();
      const fore = new THREE.Vector3(0, 0, 1).addScaledVector(up, -up.z).normalize();
      m.scale.set(chord * 0.24, 1, chord);
      m.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(up.clone().cross(fore), up, fore));
      m.position.copy(a).add(b).multiplyScalar(0.5);
      m.userData.dynamic = true;
      g.add(m);
    }
  }
  g.userData.sternGear = { screws: gear.screws.length, rudders: hung.length };
}

/** How a rudder her model drew lies: `lean`, how far across her it goes for each
 *  metre up, and `turn`, what brings one drawn put over (`over`) amidships. */
function lie(aft, lists, r) {
  const v = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()], at = [];
  lists.forEach((list, k) => {
    const { o, m } = aft[k], I = o.geometry.index, P = o.geometry.attributes.position;
    for (const i of list) {
      v.forEach((p, j) => p.fromBufferAttribute(P, I ? I.getX(i + j) : i + j).applyMatrix4(m));
      const a = v[1].clone().sub(v[0]).cross(v[2].clone().sub(v[0])).length();
      at.push([(v[0].x + v[1].x + v[2].x) / 3, (v[0].y + v[1].y + v[2].y) / 3, (v[0].z + v[1].z + v[2].z) / 3, a]);
    }
  });
  const sum = (f) => at.reduce((t, p) => t + f(p) * p[3], 0), A = sum(() => 1);
  if (!A) return { lean: 0, turn: 0 };
  const c = [0, 1, 2].map((j) => sum((p) => p[j]) / A), cov = (i, j) => sum((p) => (p[i] - c[i]) * (p[j] - c[j]));
  if (r.over) return { lean: 0, turn: -Math.atan(cov(0, 2) / cov(2, 2)) };
  const lean = cov(0, 1) / cov(1, 1);
  return { lean: Math.abs(lean) > 0.08 && Math.abs(lean) < 0.7 ? lean : 0, turn: 0 };
}

/** How thick each borrowed rudder is for its own length. */
const WIDE = { rudder: 1.2 / 5.96, spade: 1.12 / 6.29 };

const paints = new Map();
/** Her bottom paint, read off her own plating nearest a point under water. */
function rudderPaint(aft, r) {
  let best = Infinity, col = new THREE.Color(0x5a2620), mat = null;
  const v = new THREE.Vector3(), at = new THREE.Vector3(r.x, r.y1, (r.z0 + r.z1) / 2);
  for (const { o, m, old } of aft) {
    const C = o.geometry.attributes.color, P = o.geometry.attributes.position;
    if (old || !C || !o.material.vertexColors) continue;
    for (let i = 0; i < P.count; i += 3) {
      v.fromBufferAttribute(P, i).applyMatrix4(m);
      if (v.y > -0.8) continue;
      const d = v.distanceToSquared(at);
      if (d < best) { best = d; col.setRGB(C.getX(i), C.getY(i), C.getZ(i)); mat = o.material; }
    }
  }
  if (mat) col.multiply(mat.color);
  const k = col.getHexString();
  if (!paints.has(k)) paints.set(k, new THREE.MeshPhongMaterial({ color: col, specular: 0x222628, shininess: 18, side: THREE.DoubleSide }));
  return paints.get(k);
}
