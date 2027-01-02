// The tanks, off models made for this game in Blender (build/tanks/): the M4A2
// Sherman, the Tiger I, the Type 97 Chi-Ha Shinhoto and the T-34-85.
//
// Her hull, her turret on its ring, the cradle that lifts in it and the gun
// that runs back in that are pieces of their own. So are one road wheel, one
// sprocket, one idler and one link of her track: they are drawn at every place
// they stand in one call a kind, and `roll` works them, so the ground run of a
// track lies still on the ground while she drives over it, each side by how
// far that side has gone.
//
// Metres, her front down +Z, +X her left, the ground at y = 0.

import * as THREE from '../../../vendor/three.module.js';
import { batteryModel } from './batteryModel.js';

const mod = (a, n) => ((a % n) + n) % n;

/** Her running gear, hung in `g`: `roll(left, right)` is how far each track has gone, in metres. */
function runningGear(g, model) {
  const { seats, track, reach } = model.tank;
  const { pts, n, pitch, x: gauge, links, teeth, phase } = track;
  const m = pts.length, per = m / n;
  const ball = new THREE.Sphere(new THREE.Vector3(0, 0.6, 0), Math.max(...pts.map(([z]) => Math.abs(z))) + 0.6);
  const batch = (name, count) => {
    const mesh = model.many(name, count);
    mesh.name = name;
    mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    mesh.boundingSphere = ball;
    g.add(mesh);
    return mesh;
  };
  const wheels = Object.entries(seats).map(([name, at]) => ({ at, r: reach[name], sprocket: /sprocket/.test(name), mesh: batch(name, at.length) }));
  const chain = links.map((name) => batch(name, (2 * n) / links.length));
  // Where the first link lies on the sprocket when nothing has moved, so that
  // its teeth come up into the links and not through them.
  const drive = wheels.find((w) => w.sprocket);
  const [, sy, sz] = drive.at[0];
  const spot = (s) => {
    const i = Math.floor(s), t = s - i, a = pts[mod(i, m)], b = pts[mod(i + 1, m)];
    return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
  };
  let on = 0, best = -Infinity;
  for (let k = 0; k < n; k++) {
    // The link furthest out on the side of the sprocket away from her middle.
    const [z] = spot((k + 0.5) * per);
    const out = z * Math.sign(sz);
    if (out > best) { best = out; on = k; }
  }
  const [lz, ly] = spot((on + 0.5) * per);
  const step = (Math.PI * 2) / teeth;
  const meet = Math.atan2(lz - sz, ly - sy) + step * phase;

  const was = [NaN, NaN];
  const roll = (left, right) => {
    const gone = [left, right];
    const stir = [0, 1].map((s) => !(Math.abs(gone[s] - was[s]) < 0.0015));
    if (!stir[0] && !stir[1]) return;
    for (const w of wheels) {
      const a = w.mesh.instanceMatrix.array;
      w.at.forEach(([x, y, z, flip], i) => {
        const s = x > 0 ? 0 : 1;
        if (!stir[s]) return;
        const turn = w.sprocket ? meet + (gone[s] / pitch) * step : gone[s] / w.r;
        const f = flip ? -1 : 1, c = Math.cos(turn), q = Math.sin(turn);
        // Turned end for end on the right-hand side, and rolled about its axle.
        a.set([f, 0, 0, 0, 0, c, q, 0, 0, -q * f, c * f, 0, x, y, z, 1], i * 16);
      });
      w.mesh.instanceMatrix.needsUpdate = true;
    }
    for (let s = 0; s < 2; s++) {
      if (!stir[s]) continue;
      was[s] = gone[s];
      // Links go round forward along her top run: down over her front, back along the ground.
      const off = mod(gone[s] / pitch, n);
      const x = s ? -gauge : gauge;
      for (let k = 0; k < n; k++) {
        const at = (k + off) * per;
        const i0 = Math.floor(at), t = at - i0, i1 = i0 + per;
        const a0 = pts[i0 % m], a1 = pts[(i0 + 1) % m], b0 = pts[i1 % m], b1 = pts[(i1 + 1) % m];
        const az = a0[0] + (a1[0] - a0[0]) * t, ay = a0[1] + (a1[1] - a0[1]) * t;
        const bz = b0[0] + (b1[0] - b0[0]) * t, by = b0[1] + (b1[1] - b0[1]) * t;
        let z = az - bz, y = ay - by;
        const l = Math.hypot(z, y) || 1;
        z /= l; y /= l;
        const kind = k % links.length;
        const e = chain[kind].instanceMatrix.array, o = (s * (n / links.length) + (k - kind) / links.length) * 16;
        e[o] = 1; e[o + 1] = 0; e[o + 2] = 0; e[o + 3] = 0;
        e[o + 4] = 0; e[o + 5] = z; e[o + 6] = -y; e[o + 7] = 0;
        e[o + 8] = 0; e[o + 9] = y; e[o + 10] = z; e[o + 11] = 0;
        e[o + 12] = x; e[o + 13] = (ay + by) / 2; e[o + 14] = (az + bz) / 2; e[o + 15] = 1;
      }
    }
    for (const c of chain) c.instanceMatrix.needsUpdate = true;
  };
  roll(0, 0);
  roll.gauge = gauge;
  roll.dispose = () => { for (const q of [...wheels.map((w) => w.mesh), ...chain]) q.dispose(); };
  return roll;
}

/** A builder of one of them, in the shape a battery's is (BUILDERS in battery.js). */
export const buildTank = (id) => (g) => {
  const model = batteryModel(id);
  const { node, roots, tank } = model;
  for (const r of roots) g.add(r);
  const turret = node[`${id}_turret`], cradle = node[`${id}_cradle`], gun = node[`${id}_gun`];
  for (const q of [turret, cradle, gun]) q.userData.dynamic = true;
  turret.userData.tankTurret = true;
  (g.userData.turn || (g.userData.turn = [])).push(turret);
  g.userData.guns.push({ node: gun, muzzleZ: tank.muzzle, bore: tank.bore, stroke: tank.stroke, cradle });
  g.userData.tank = true;
  g.userData.roll = runningGear(g, model);
};
