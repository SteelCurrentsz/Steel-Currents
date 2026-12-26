// The Sōryū's island, dressed. The model draws it as bare plated blocks: an
// open compass bridge on a two-level bridge block, a drum abaft it and a wing
// platform outboard. These are the fittings a Japanese carrier's island
// carried in 1941 (the Akagi's model draws hers), laid on the model's own
// surfaces, measured off her hull data (her metres, x negative to starboard,
// +z forward): her bridge windows under a visor, scuttles in her lower
// level, the binoculars, binnacle and the 4.5 m rangefinder of her compass
// bridge, her signal lamps, the pole mast with its yard and direction
// finder, ladders and rails. No rigging (the owner's asking).
import * as THREE from '../../../vendor/three.module.js';
import { box, cyl } from './shipkit.js';

// Her island as the model draws it.
const UP = { lo: 17.0, hi: 19.0, out: -15.7, in: -12.0, front: 39.98, fx0: -15.0, fx1: -12.5 };
const LOW = { lo: 12.75, hi: 16.9, out: -14.8, in: -12.0 };
const ROOF = 19.0;
const DRUM = { x: -13.38, z: 33.15, r: 1.45, top: 22.3 };
const WING = { y: 16.9, x0: -17.0, x1: -15.7, z0: 32.4, z1: 34.1 };

/** A thin rod from a to b (each [x, y, z]). */
function rod(g, m, r, a, b, seg = 6) {
  const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b);
  const len = A.distanceTo(B);
  const o = cyl(g, m, r, r, len, (A.x + B.x) / 2, (A.y + B.y) / 2, (A.z + B.z) / 2, seg);
  o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize());
  return o;
}

/** A row of rail posts with two rails along a run of points [x, z] at height y. */
function railRun(g, m, pts, y, h = 1.0) {
  for (let i = 0; i < pts.length - 1; i++) {
    const [x0, z0] = pts[i], [x1, z1] = pts[i + 1];
    for (const k of [0.45, 1.0]) rod(g, m, 0.018, [x0, y + h * k, z0], [x1, y + h * k, z1], 5);
    const n = Math.max(1, Math.round(Math.hypot(x1 - x0, z1 - z0) / 1.2));
    for (let j = i ? 1 : 0; j <= n; j++) {
      const u = j / n;
      rod(g, m, 0.022, [x0 + (x1 - x0) * u, y, z0 + (z1 - z0) * u], [x0 + (x1 - x0) * u, y + h, z0 + (z1 - z0) * u], 5);
    }
  }
}

/** A window: a dark pane in a frame, on a face at (x, y, z) looking along angle `ry` (0 = +z). */
function pane(g, M, x, y, z, ry, w = 0.38, h = 0.5) {
  const s = Math.sin(ry), c = Math.cos(ry);
  const f = box(g, M.steelDark, w + 0.08, h + 0.08, 0.03, x + s * 0.012, y, z + c * 0.012, ry);
  const p = box(g, M.cave, w, h, 0.03, x + s * 0.03, y, z + c * 0.03, ry);
  return [f, p];
}

/** A scuttle (porthole): a ring and its dark glass, on a face looking along `ry`. */
function scuttle(g, M, x, y, z, ry) {
  const s = Math.sin(ry), c = Math.cos(ry);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.15, 0.03, 5, 12), M.steelDark);
  ring.position.set(x + s * 0.02, y, z + c * 0.02);
  ring.rotation.y = ry;
  g.add(ring);
  const glass = new THREE.Mesh(new THREE.CircleGeometry(0.14, 12), M.cave);
  glass.position.set(x + s * 0.015, y, z + c * 0.015);
  glass.rotation.y = ry;
  g.add(glass);
}

/** Binoculars on a pedestal standing on (x, y, z), looking along `ry`. */
function binoculars(g, M, x, y, z, ry, big = false) {
  const h = big ? 1.1 : 1.0;
  cyl(g, M.steelDark, 0.06, 0.1, h, x, y + h / 2, z, 8);
  cyl(g, M.steelDark, 0.14, 0.14, 0.04, x, y + 0.02, z, 10);
  const head = new THREE.Group();
  head.position.set(x, y + h + 0.08, z);
  head.rotation.y = ry;
  g.add(head);
  box(head, M.gunDark, 0.2, 0.14, 0.18, 0, 0, 0);
  const L = big ? 0.75 : 0.45, R = big ? 0.075 : 0.05;
  for (const sx of [-0.09, 0.09]) {
    const t = cyl(head, M.gunDark, R, R, L, sx, 0.02, L / 2 - 0.05, 8);
    t.rotation.x = Math.PI / 2;
  }
  for (const sx of [-0.06, 0.06]) {
    const e = cyl(head, M.gunDark, 0.025, 0.025, 0.12, sx, 0.02, -0.14, 6);
    e.rotation.x = Math.PI / 2;
  }
}

/** A signal lamp on a pedestal on (x, y, z), its lens looking along `ry`. */
function signalLamp(g, M, x, y, z, ry) {
  cyl(g, M.steelDark, 0.05, 0.08, 0.9, x, y + 0.45, z, 8);
  const head = new THREE.Group();
  head.position.set(x, y + 1.08, z);
  head.rotation.y = ry;
  g.add(head);
  const drum = cyl(head, M.steel, 0.2, 0.2, 0.36, 0, 0, 0, 14);
  drum.rotation.x = Math.PI / 2;
  const lens = new THREE.Mesh(new THREE.CircleGeometry(0.17, 14), M.cave);
  lens.position.z = 0.185;
  head.add(lens);
  box(head, M.steelDark, 0.44, 0.04, 0.42, 0, 0.23, 0.02);
  box(head, M.steelDark, 0.06, 0.24, 0.06, 0.23, 0, 0);
  box(head, M.steelDark, 0.06, 0.24, 0.06, -0.23, 0, 0);
  for (const s of [-1, 1]) box(head, M.steelDark, 0.02, 0.2, 0.3, s * 0.22, -0.05, -0.02);
}

/** A vertical ladder standing `off` clear of a face, from y0 to y1, its rungs along `ry`'s right. */
function ladder(g, M, x, z, y0, y1, ry) {
  const c = Math.cos(ry), s = Math.sin(ry);
  for (const k of [-0.2, 0.2]) rod(g, M.steelDark, 0.022, [x + c * k, y0, z - s * k], [x + c * k, y1 + 0.8, z - s * k], 5);
  for (let y = y0 + 0.3; y < y1; y += 0.3) rod(g, M.steelDark, 0.014, [x - c * 0.2, y, z + s * 0.2], [x + c * 0.2, y, z - s * 0.2], 4);
}

/** The Sōryū's island fittings, added to her group before it is merged. */
export function dressIsland(g, { M }) {
  const d = new THREE.Group();
  d.name = 'island-dress';
  const T = Math.PI / 4;

  // Her bridge windows: a band round the front and sides of her upper level,
  // under a visor, the chamfered corners windowed too.
  const wy = 18.12;
  for (let i = 0; i < 5; i++) pane(d, M, UP.fx0 + 0.27 + i * 0.49, wy, UP.front, 0);
  pane(d, M, -15.35, wy, 39.65, -T, 0.5);
  pane(d, M, -12.25, wy, 39.73, T, 0.36);
  for (let i = 0; i < 6; i++) {
    const z = 35.45 + i * 0.66;
    pane(d, M, UP.out, wy, z, -Math.PI / 2);
    pane(d, M, UP.in, wy, z, Math.PI / 2);
  }
  // The visor: a plate run out over the band, a hand deep.
  const vy = 18.5;
  box(d, M.steelDark, UP.fx1 - UP.fx0 + 0.2, 0.05, 0.34, (UP.fx0 + UP.fx1) / 2, vy, UP.front + 0.17);
  box(d, M.steelDark, 1.0, 0.05, 0.34, -15.42, vy, 39.68, -T);
  box(d, M.steelDark, 0.72, 0.05, 0.34, -12.21, vy, 39.77, T);
  for (const [x, ry] of [[UP.out, -Math.PI / 2], [UP.in, Math.PI / 2]]) {
    const s = Math.sin(ry);
    box(d, M.steelDark, 4.2, 0.05, 0.26, x + s * 0.13, vy, 37.1, ry);
  }

  // Scuttles down her lower level, each side and either side of her front.
  for (let i = 0; i < 5; i++) {
    const z = 35.3 + i * 0.95;
    scuttle(d, M, LOW.out, 15.2, z, -Math.PI / 2);
    scuttle(d, M, LOW.in, 15.2, z, Math.PI / 2);
    scuttle(d, M, LOW.out, 13.9, z + 0.45, -Math.PI / 2);
    scuttle(d, M, LOW.in, 13.9, z + 0.45, Math.PI / 2);
  }
  scuttle(d, M, -14.05, 15.2, 39.72, 0.25);
  scuttle(d, M, -12.85, 15.2, 39.76, -0.2);

  // Her compass bridge: binoculars along its front and at its wings, a big
  // pair at its middle, the binnacle and the voice-pipe head.
  binoculars(d, M, -15.05, ROOF, 39.45, 0);
  binoculars(d, M, -13.95, ROOF, 39.5, 0, true);
  binoculars(d, M, -12.9, ROOF, 39.05, 0.3);
  binoculars(d, M, -15.2, ROOF, 37.6, -Math.PI / 2);
  binoculars(d, M, -12.5, ROOF, 36.8, Math.PI / 2);
  cyl(d, M.steelDark, 0.16, 0.22, 0.85, -13.95, ROOF + 0.425, 38.4, 12);
  const dome = new THREE.Mesh(new THREE.SphereGeometry(0.2, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2), M.steel);
  dome.position.set(-13.95, ROOF + 0.85, 38.4);
  d.add(dome);
  cyl(d, M.steel, 0.09, 0.09, 0.9, -14.6, ROOF + 0.45, 38.1, 8);
  cyl(d, M.steel, 0.13, 0.09, 0.14, -14.6, ROOF + 0.97, 38.1, 8);
  // A hood of canvas over the after end of her compass bridge.
  box(d, M.canvas, 3.2, 0.06, 1.5, -13.85, ROOF + 2.05, 35.75);
  for (const x of [-15.35, -12.35]) for (const z of [35.1, 36.4]) rod(d, M.steelDark, 0.03, [x, ROOF, z], [x, ROOF + 2.03, z]);

  // Her 4.5 m rangefinder on the drum, trained ahead: its pedestal, housing,
  // arms and the hoods over its end windows; a rail round the drum's top.
  const rf = new THREE.Group();
  rf.position.set(DRUM.x, DRUM.top, DRUM.z + 0.15);
  d.add(rf);
  cyl(rf, M.steelDark, 0.42, 0.5, 0.55, 0, 0.275, 0, 14);
  box(rf, M.steel, 0.95, 0.7, 1.0, 0, 0.9, 0);
  box(rf, M.steel, 0.7, 0.12, 0.8, 0, 1.31, -0.05);
  const tube = cyl(rf, M.steel, 0.15, 0.15, 4.5, 0, 1.0, 0.1, 12);
  tube.rotation.z = Math.PI / 2;
  for (const s of [-1, 1]) {
    box(rf, M.steelDark, 0.3, 0.34, 0.36, s * 2.2, 1.0, 0.1);
    box(rf, M.steelDark, 0.28, 0.04, 0.3, s * 2.2, 1.19, 0.18);
  }
  const rim = [];
  for (let k = 0; k <= 16; k++) {
    const a = Math.PI * 0.62 + (k / 16) * Math.PI * 1.76;
    rim.push([DRUM.x + Math.cos(a) * (DRUM.r - 0.08), DRUM.z + Math.sin(a) * (DRUM.r - 0.08)]);
  }
  railRun(d, M.steelDark, rim, DRUM.top, 0.95);

  // Her pole mast abaft the rangefinder: its top, signal yard and the
  // direction finder's loop at its head.
  const mx = DRUM.x, mz = DRUM.z - 1.0;
  cyl(d, M.steelDark, 0.11, 0.17, 8.2, mx, DRUM.top + 4.1, mz, 10);
  cyl(d, M.steelDark, 0.05, 0.09, 3.2, mx, DRUM.top + 9.8, mz, 8);
  cyl(d, M.steel, 0.55, 0.55, 0.07, mx, DRUM.top + 5.6, mz, 14);
  railRun(d, M.steelDark, Array.from({ length: 13 }, (_, k) => [mx + Math.cos((k / 12) * Math.PI * 2) * 0.52, mz + Math.sin((k / 12) * Math.PI * 2) * 0.52]), DRUM.top + 5.64, 0.6);
  const yard = cyl(d, M.steelDark, 0.06, 0.06, 5.6, mx, DRUM.top + 7.7, mz, 8);
  yard.rotation.z = Math.PI / 2;
  for (const s of [-1, 1]) rod(d, M.steelDark, 0.03, [mx, DRUM.top + 7.0, mz], [mx + s * 1.6, DRUM.top + 7.68, mz]);
  const gaff = rod(d, M.steelDark, 0.04, [mx, DRUM.top + 6.6, mz], [mx, DRUM.top + 7.5, mz - 2.2]);
  gaff.name = 'gaff';
  const loop = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.035, 6, 16), M.steelDark);
  loop.position.set(mx, DRUM.top + 11.75, mz);
  d.add(loop);
  cyl(d, M.steelDark, 0.03, 0.03, 0.3, mx, DRUM.top + 11.3, mz, 6);
  // A step-iron ladder up the mast to its top.
  for (let y = DRUM.top + 0.4; y < DRUM.top + 5.5; y += 0.35) rod(d, M.steelDark, 0.012, [mx - 0.17, y, mz + 0.1], [mx + 0.17, y, mz + 0.1], 4);

  // Her wing platform outboard of the drum: two signal lamps and its rail.
  signalLamp(d, M, -16.55, WING.y, 33.75, -Math.PI / 2 + 0.6);
  signalLamp(d, M, -16.55, WING.y, 32.75, -Math.PI / 2 - 0.6);
  railRun(d, M.steelDark, [[WING.x1, WING.z1], [WING.x0 + 0.05, WING.z1], [WING.x0 + 0.05, WING.z0], [WING.x1 + 0.6, WING.z0]], WING.y, 1.0);

  // Ladders: up her inboard side from the flight deck to her compass bridge,
  // and from there up the drum's forward face to the rangefinder.
  ladder(d, M, LOW.in + 0.18, 35.7, LOW.lo, ROOF, Math.PI / 2);
  ladder(d, M, DRUM.x - 0.6, DRUM.z + DRUM.r + 0.1, ROOF, DRUM.top, 0);

  g.add(d);
  return d;
}
