// What hangs under an A-10's wings.
//
// Her airframe is Immersive3D's model (heavyModels.js), pylons and all, and
// nothing on them: this hangs her load there, on the pylons build/heavy-source
// measured off the model (`pylons` in her meta), in the frame her model is
// drawn in -- nose +z, +x her port side.
//
//   p2  a LAU-61 pod of nineteen Hydra 70 rockets, each side
//   p3  a LAU-88 launcher with two AGM-65 Mavericks, each side
//   p4  a Mk 82 500-lb bomb, each side
//   p5  a Mk 84 2,000-lb bomb, each side
//
// Every store is lathed and finned here rather than borrowed from the
// wartime bomb: a Mk 80 is a long, slim low-drag shape with an ogive nose
// and a conical fin, which a Second World War bomb is not. The bombs and the
// Mavericks are each their own node (`userData.store`: which kind, and its
// place in the order they go), so the battle can take each off her as it is
// let go (see Heavies.batch and heavyTrim in game.js); the pods stay.
//
// Painted at every point, in the one material, so a machine's whole load
// welds to a handful of draw calls.
import * as THREE from '../../../vendor/three.module.js';

/** Her paints, in the linear colours the welded heavies are drawn in. */
const PAINT = {
  olive: [0.105, 0.115, 0.072],
  yellow: [0.62, 0.42, 0.04],
  grey: [0.40, 0.42, 0.43],
  pale: [0.62, 0.64, 0.62],
  dark: [0.035, 0.038, 0.042],
  seeker: [0.05, 0.06, 0.08],
  brown: [0.20, 0.12, 0.05],
  steel: [0.30, 0.31, 0.32],
};

let MAT = null;
function storeMaterial() {
  if (!MAT) {
    MAT = new THREE.MeshPhongMaterial({ vertexColors: true, specular: 0x24282c, shininess: 22 });
    MAT.userData.painted = true;
  }
  return MAT;
}

/** Paint every point of `geo` by `at(x, y, z)`, which returns a colour. */
function paint(geo, at) {
  const pos = geo.attributes.position;
  const col = new Float32Array(pos.count * 3);
  for (let i = 0; i < pos.count; i++) {
    const c = at(pos.getX(i), pos.getY(i), pos.getZ(i));
    col[i * 3] = c[0]; col[i * 3 + 1] = c[1]; col[i * 3 + 2] = c[2];
  }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  return geo;
}

/** A body of revolution along +z: `profile` is [z, r] from the tail to the nose. */
function lathe(profile, seg = 20) {
  const g = new THREE.LatheGeometry(profile.map(([z, r]) => new THREE.Vector2(Math.max(r, 1e-4), z)), seg);
  // Lathed about y: turned so its axis is z, its tail aft.
  g.rotateX(Math.PI / 2);
  g.deleteAttribute('uv');
  return g;
}

/**
 * A fin: a flat plate in the plane through her axis, `pts` its outline as
 * [z, out] (out from the axis), `t` thick, turned `roll` about the axis.
 */
function fin(pts, t, roll) {
  const s = new THREE.Shape();
  pts.forEach(([z, o], i) => (i ? s.lineTo(z, o) : s.moveTo(z, o)));
  s.closePath();
  const g = new THREE.ExtrudeGeometry(s, { depth: t, bevelEnabled: false });
  g.deleteAttribute('uv');
  g.translate(0, 0, -t / 2);
  // Outline x along her, y out: turned so x is z, y is y and the thickness x.
  g.rotateY(-Math.PI / 2);
  g.rotateZ(roll);
  return g;
}

/** Several pieces as one geometry, each already painted. */
function join(parts) {
  const geos = parts.map((g) => (g.index ? g.toNonIndexed() : g));
  let n = 0;
  for (const g of geos) n += g.attributes.position.count;
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3);
  let o = 0;
  for (const g of geos) {
    if (!g.attributes.normal) g.computeVertexNormals();
    pos.set(g.attributes.position.array, o * 3);
    nor.set(g.attributes.normal.array, o * 3);
    col.set(g.attributes.color.array, o * 3);
    o += g.attributes.position.count;
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
  out.setAttribute('color', new THREE.BufferAttribute(col, 3));
  return out;
}

const one = (c) => () => c;

/**
 * A Mk 80-series low-drag bomb, `len` long and `d` across, nose +z about its
 * middle: an olive body with the yellow band of a filled bomb at its nose,
 * a fuze in the tip, and four swept fins round its tail cone set as an X so
 * they clear the pylon. `fin` is how far its fins reach out from the axis.
 */
function mk80(len, d, span) {
  const L = len, R = d / 2;
  const z0 = -L / 2;
  // The profile, tail to nose: a fin cone tapering to a third of the body,
  // the body, and an ogive nose a third of its length with a fuze in it.
  const P = [];
  P.push([z0, 0], [z0, R * 0.32], [z0 + L * 0.02, R * 0.36]);
  P.push([z0 + L * 0.30, R * 0.94], [z0 + L * 0.36, R]);
  P.push([z0 + L * 0.62, R]);
  const nose0 = z0 + L * 0.62, nose1 = z0 + L * 0.985;
  for (let k = 1; k <= 10; k++) {
    const u = k / 10;
    // A tangent ogive, closed down onto the fuze.
    const r = R * Math.sqrt(Math.max(0, 1 - u * u)) * (1 - 0.12 * u) + R * 0.12 * u;
    P.push([nose0 + (nose1 - nose0) * u, Math.max(R * 0.13, r)]);
  }
  P.push([z0 + L, R * 0.10], [z0 + L, 0]);
  const yel0 = z0 + L * 0.64, yel1 = z0 + L * 0.70;
  const body = paint(lathe(P, 22), (x, y, z) => {
    if (z > z0 + L * 0.975) return PAINT.steel;
    if (z > yel0 && z < yel1) return PAINT.yellow;
    // And a thinner band round the tail end of the body.
    if (z > z0 + L * 0.33 && z < z0 + L * 0.355) return PAINT.yellow;
    return PAINT.olive;
  });
  const parts = [body];
  const fz0 = z0 + L * 0.005, fz1 = z0 + L * 0.27;
  const outline = [[fz0, R * 0.30], [fz0 + L * 0.03, span], [fz0 + L * 0.13, span],
    [fz1, R * 0.80], [fz1, R * 0.55]];
  for (let k = 0; k < 4; k++) {
    parts.push(paint(fin(outline, Math.max(0.006, d * 0.03), Math.PI / 4 + (k * Math.PI) / 2), one(PAINT.olive)));
  }
  // The lugs she hangs by, fourteen inches apart, on her back.
  for (const lz of [-0.18, 0.18]) {
    const lug = new THREE.BoxGeometry(0.035, 0.05, 0.06);
    lug.translate(0, R + 0.02, lz);
    parts.push(paint(lug, one(PAINT.steel)));
  }
  return join(parts);
}

/**
 * An AGM-65 Maverick, nose +z about its middle: the pale body, the dark glass
 * of its seeker, the long-chord cruciform wings and the four control fins at
 * its tail, and its yellow warhead band.
 */
function maverick() {
  const L = 2.49, R = 0.152;
  const z0 = -L / 2;
  const P = [[z0, 0], [z0, R * 0.78], [z0 + 0.06, R]];
  P.push([z0 + L - 0.20, R]);
  for (let k = 1; k <= 7; k++) {
    const a = (k / 7) * (Math.PI / 2);
    P.push([z0 + L - 0.20 + Math.sin(a) * 0.20, R * Math.cos(a)]);
  }
  const dome = z0 + L - 0.20;
  const body = paint(lathe(P, 24), (x, y, z) => {
    if (z > dome + 0.01) return PAINT.seeker;
    if (z > dome - 0.04) return PAINT.steel;
    if (z > dome - 0.36 && z < dome - 0.30) return PAINT.yellow;
    if (z < z0 + 0.05) return PAINT.dark;
    return PAINT.pale;
  });
  const parts = [body];
  // Long-chord wings, a metre of root, out to 0.72 m span, cruciform.
  const w0 = z0 + 0.22, w1 = z0 + 1.22;
  const wing = [[w0, R * 0.9], [w0 + 0.18, 0.36], [w0 + 0.42, 0.36], [w1, R * 0.9]];
  for (let k = 0; k < 4; k++) parts.push(paint(fin(wing, 0.012, Math.PI / 4 + (k * Math.PI) / 2), one(PAINT.pale)));
  // Its control fins, small and swept, at the very tail.
  const c0 = z0 + 0.015, c1 = z0 + 0.21;
  const cf = [[c0, R * 0.9], [c0 + 0.03, 0.33], [c0 + 0.10, 0.33], [c1, R * 0.9]];
  for (let k = 0; k < 4; k++) parts.push(paint(fin(cf, 0.010, Math.PI / 4 + (k * Math.PI) / 2), one(PAINT.pale)));
  // The umbilical fairing and hangers on its back.
  const back = new THREE.BoxGeometry(0.05, 0.05, 0.70);
  back.translate(0, R + 0.02, 0.15);
  parts.push(paint(back, one(PAINT.pale)));
  return join(parts);
}

/**
 * The LAU-88/A: a beam under the pylon with a rail out to each side, laid
 * down at forty-five degrees. Built for three; she carries two, on the
 * shoulders, as a Warthog usually did. Returns the launcher and where each
 * shoulder's missile sits, off the hang point.
 */
function lau88() {
  const parts = [];
  const beam = new THREE.BoxGeometry(0.22, 0.20, 2.05);
  beam.translate(0, -0.10, 0.05);
  parts.push(paint(beam, one(PAINT.grey)));
  // A fairing on its nose.
  const nose = lathe([[0, 0.10], [0.10, 0.08], [0.22, 0.02], [0.24, 0]], 10);
  nose.scale(1.1, 1, 1);
  nose.translate(0, -0.10, 1.075);
  parts.push(paint(nose, one(PAINT.grey)));
  const seats = [];
  for (const sx of [-1, 1]) {
    // The rail arm out of the beam's side, down and out.
    const arm = new THREE.BoxGeometry(0.22, 0.07, 1.70);
    arm.rotateZ(sx * -Math.PI / 4);
    arm.translate(sx * 0.17, -0.25, 0.05);
    parts.push(paint(arm, one(PAINT.grey)));
    const rail = new THREE.BoxGeometry(0.06, 0.05, 1.60);
    rail.rotateZ(sx * -Math.PI / 4);
    rail.translate(sx * 0.24, -0.32, 0.05);
    parts.push(paint(rail, one(PAINT.steel)));
    // The missile hangs off the rail, its back to it.
    seats.push({ x: sx * 0.38, y: -0.46, roll: sx * Math.PI / 4 });
  }
  return { geo: join(parts), seats };
}

/**
 * A LAU-61/A pod of nineteen 2.75-inch rockets, nose +z about its middle:
 * an olive tube with its front plate showing the nineteen tubes, a rounded
 * rim and a tapered tail.
 */
function lau61() {
  const L = 1.70, R = 0.20;
  const z0 = -L / 2;
  const P = [[z0 + 0.02, 0], [z0 + 0.02, R * 0.70], [z0 + 0.14, R * 0.97], [z0 + 0.18, R],
    [z0 + L - 0.05, R], [z0 + L - 0.01, R * 0.95], [z0 + L, R * 0.86], [z0 + L, 0]];
  const body = paint(lathe(P, 24), (x, y, z) => {
    if (z > z0 + L - 0.005 && Math.hypot(x, y) < R * 0.86) return PAINT.steel;
    if (z > z0 + L - 0.25 && z < z0 + L - 0.20) return PAINT.brown;
    return PAINT.olive;
  });
  const parts = [body];
  // The tube mouths: one in the middle, six round it, twelve round them.
  const rings = [[0, 1], [0.062, 6], [0.124, 12]];
  for (const [rr, n] of rings) {
    for (let k = 0; k < n; k++) {
      const a = (k / n) * Math.PI * 2 + (n === 12 ? Math.PI / 12 : 0);
      const mouth = new THREE.CircleGeometry(0.029, 10);
      mouth.translate(Math.cos(a) * rr, Math.sin(a) * rr, z0 + L + 0.003);
      parts.push(paint(mouth, one(PAINT.dark)));
    }
  }
  // Its hanger on its back.
  const back = new THREE.BoxGeometry(0.07, 0.05, 0.55);
  back.translate(0, R + 0.02, 0);
  parts.push(paint(back, one(PAINT.olive)));
  return join(parts);
}

/** Built once and shared by every A-10 the game draws. */
let GEO = null;
function geos() {
  if (!GEO) {
    const L = lau88();
    GEO = {
      mk82: mk80(2.22, 0.273, 0.19),
      mk84: mk80(3.28, 0.457, 0.32),
      mav: maverick(),
      lau88: L.geo, seats: L.seats,
      lau61: lau61(),
    };
  }
  return GEO;
}

/** Where a pylon hangs her store from, by name and side ('L' port, 'R' starboard). */
function pylon(pylons, name, side) {
  const p = pylons && pylons[`${name}${side}`];
  return p ? new THREE.Vector3(p[0], p[1], p[2]) : null;
}

/**
 * Hang her load on her pylons. `p` is her model (heavyModel), whose
 * `userData.pylons` are the model's own. Returns the stores that go, each
 * `{ node, sk, idx }`: `sk` 'bomb' or 'mav', and `idx` its place in what she
 * still has -- a store is aboard while her count of its kind is more than its
 * `idx`. The order is the simulation's: the Mk 82s go before the Mk 84s, and
 * the Mavericks off the outer shoulder first, starboard before port.
 */
export function hangA10Stores(p) {
  const pylons = p.userData.pylons;
  if (!pylons) return [];
  const G = geos();
  const M = storeMaterial();
  const out = [];
  const put = (geo, at, name, extra = {}) => {
    const m = new THREE.Mesh(geo, M);
    m.position.copy(at);
    if (extra.roll) m.rotation.z = extra.roll;
    m.name = name;
    p.add(m);
    return m;
  };
  for (const side of ['L', 'R']) {
    const sx = side === 'L' ? 1 : -1;
    // The rocket pods stay on her: what goes is the rockets inside.
    const p2 = pylon(pylons, 'p2', side);
    if (p2) put(G.lau61, p2.clone().add(new THREE.Vector3(0, -0.22, 0.05)), 'lau61');
    // The Mavericks' launcher, and a Maverick on each of its shoulders.
    const p3 = pylon(pylons, 'p3', side);
    if (p3) {
      put(G.lau88, p3.clone().add(new THREE.Vector3(0, -0.01, 0)), 'lau88');
      G.seats.forEach((s) => {
        // Outer is the shoulder away from her middle.
        const outer = Math.sign(s.x) === sx;
        const at = p3.clone().add(new THREE.Vector3(s.x, s.y, 0.12));
        const node = put(G.mav, at, 'agm65', { roll: s.roll });
        // Starboard's outer goes first (the simulation's first is to
        // starboard), then port's outer, then the inner pair the same way.
        const idx = (outer ? 2 : 0) + (side === 'R' ? 1 : 0);
        out.push({ node, sk: 'mav', idx });
      });
    }
    const p4 = pylon(pylons, 'p4', side);
    if (p4) {
      const node = put(G.mk82, p4.clone().add(new THREE.Vector3(0, -0.137 - 0.03, 0.10)), 'mk82');
      out.push({ node, sk: 'bomb', idx: side === 'L' ? 2 : 3 });
    }
    const p5 = pylon(pylons, 'p5', side);
    if (p5) {
      const node = put(G.mk84, p5.clone().add(new THREE.Vector3(0, -0.229 - 0.03, 0.25)), 'mk84');
      out.push({ node, sk: 'bomb', idx: side === 'L' ? 0 : 1 });
    }
  }
  return out;
}
