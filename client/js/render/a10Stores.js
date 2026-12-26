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
// The bombs and the Mavericks are the game's own models (ordnanceKit.js), each its
// own node (`userData.store`: which kind, and its place in the order they go), so
// the battle can take each off her as it is let go (see Heavies.batch and
// heavyTrim in game.js). The launchers and the pods are built here, painted at
// every point in one material, and stay.
import * as THREE from '../../../vendor/three.module.js';
import { hungMissile } from './missiles.js';
import { meshOf, roundJoined, roundOf } from './ordnanceKit.js';

/** Her paints, in the linear colours the welded heavies are drawn in. */
const PAINT = {
  olive: [0.105, 0.115, 0.072],
  grey: [0.40, 0.42, 0.43],
  dark: [0.035, 0.038, 0.042],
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
      mk82: roundJoined('mk82'),
      mk84: roundJoined('mk84'),
      mav: hungMissile('k'),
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
  if (!pylons || !roundOf('mk82')) return [];
  const G = geos();
  const M = storeMaterial();
  const out = [];
  const put = (geo, at, name, extra = {}) => {
    const m = meshOf(geo, M);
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
