// A ship making smoke.
//
// Not a few pale puffs set down round her. A destroyer laying a screen shut
// her air down to the burners and poured unburnt fuel oil up her funnels, and
// what came out of them was a black, greasy, rolling column that fell back
// over her quarter, spread across the water and stood there -- a wall a
// hundred feet high and a mile long, laid along her track as she ran, that
// took the best part of a minute to thin out.
//
// So each puff is laid at the top of one of her funnels, thrown up out of it
// at the speed the gas leaves, carried a little way on with the ship, and
// then left behind in the air: it swells, slumps towards the water, spreads
// wide and slowly greys and thins. Laid every fraction of a second from each
// funnel while she is making smoke, the puffs run together into the wall.
//
// Each is the film of real soot the smoke off a fire is (see flames.js), lit by
// the same sun, and moves in the battle's own air (smokeair.js): round
// a ship that steams into the bank and parted by her, off a hillside, blown open by
// a burst, with a tunnel through it where a shell or an aeroplane went.

import * as THREE from '../../../vendor/three.module.js';
import { film, litBy } from './explosion.js';
import { fireMaterial } from './flames.js';
import { sendUsed } from './sent.js';

/** How soon the air stops what it was thrown out with. */
const STOP = 0.55;
/**
 * How much of a whole life each has, in turn. It takes them all to make a column of it at
 * the funnel; a dozen seconds on they are thirty metres across and lie ten deep,
 * and one in four or so is still a wall. (LEAN_SHARE: on the light presets.)
 */
const SHARE = [1, 0.2, 0.4, 0.2], LEAN_SHARE = [1, 0.12, 0.3, 0.12];

export class SmokeScreens {
  constructor(scene, max = 2600, { thrift = false, funnel = false } = {}) {
    this.share = thrift ? LEAN_SHARE : SHARE;
    this.scene = scene;
    this.max = max;
    this.time = 0;
    this.puffs = [];
    this.laid = 0;
    // The scene's air, if it has one.
    this.air = null;
    this.lamps = null;
    const geo = new THREE.InstancedBufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0], 3));
    geo.setIndex([0, 1, 2, 0, 2, 3]);
    this.at4 = ['iP', 'iA', 'iB', 'iC'].map((n) => {
      const a = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4);
      a.setUsage(THREE.DynamicDrawUsage);
      geo.setAttribute(n, a);
      return a;
    });
    geo.instanceCount = 0;
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1);
    this.geo = geo;
    // (Its film goes by at a frame a second or so: one look at it does.)
    this.mat = fireMaterial({ thrift: true, funnel });
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.matrixAutoUpdate = false;
    this.mesh.renderOrder = 3;
    this.mesh.visible = false;
    this.mesh.userData.alwaysDraw = true;
    scene.add(this.mesh);
  }

  /**
   * One puff of it out of a funnel at `x, y, z`, off a ship going `vx, vz`.
   * `scale` is how big a ship's funnel it came out of, and `wx, wz` the wind
   * it is carried down, already cut to what smoke on the water feels of it.
   */
  puff(x, y, z, vx, vz, scale = 1, wx = 0, wz = 0) {
    if (this.puffs.length >= this.max) this.puffs.shift();
    const j = () => Math.random() - 0.5;
    // Up out of the funnel, and on with the ship for a moment before the air
    // has it -- which is what lays it back along her track in a wall.
    // Some of it boils up well clear of the funnel and some barely leaves it,
    // which is what makes a bank of it lumpy rather than a sausage.
    const boil = Math.random();
    this.puffs.push({
      x: x + j() * 2 * scale, y, z: z + j() * 2 * scale,
      vx: vx * 0.35 + j() * 6 + wx, vy: 4 + boil * boil * 14, vz: vz * 0.35 + j() * 6 + wz, wx, wz,
      // And most of it slumps back towards the water as it cools; a little of it stays up.
      sink: -0.1 + Math.random() * 0.55,
      age: 0, ttl: (42 + Math.random() * 18) * this.share[this.laid++ & 3], r0: (2.4 + Math.random() * 2.6) * scale, grow: (4.6 + Math.random() * 5) * scale,
      tone: Math.random() * 0.06, thick: 1 + Math.random() * 0.35, from: 0.3 + Math.random() * 0.12, seed: Math.random(),
      side: Math.random() < 0.5 ? -1 : 1, rot: j() * 6.28, turn: j() * 0.12, torn: 0,
    });
  }

  update(dt, camera = null) {
    this.time += dt;
    const L = this.puffs, meta = film.ready ? film.meta : null, F = meta?.kinds.fuel;
    let n = 0;
    const k = 1 - Math.exp(-STOP * dt);
    for (const p of L) {
      p.age += dt;
      if (p.age >= p.ttl) continue;
      L[n++] = p;
      // Thrown out and stopped within a few seconds, then down the wind the
      // way the simulation's bank goes (see laySmoke), and settling.
      p.vx += (p.wx - p.vx) * k; p.vz += (p.wz - p.vz) * k; p.vy += (-p.sink - p.vy) * k;
      p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
      p.rot += p.turn * dt;
      p.e = p.r0 + p.grow * Math.sqrt(p.age);
      this.air?.feel(p, p.e, dt, p.age);
      p.torn *= 1 - 0.12 * Math.min(1, dt);
      p.y = Math.max(p.y, p.e * 0.4);
    }
    L.length = n;
    const S = this.lay(camera, F);
    if (!S) return;
    const [P, A, B, C] = this.at4.map((a) => a.array);
    for (let i = 0; i < n; i++) {
      const p = S[i], j = i * 4, u = p.age / p.ttl;
      const at = p.from + (0.98 - p.from) * (1 - Math.exp(-2.2 * u));
      P[j] = p.x; P[j + 1] = p.y; P[j + 2] = p.z; P[j + 3] = Math.min(meta.frames - 1.01, meta.frames * Math.pow(at, 1 / F.pow));
      // Thick for most of its life; it thins away at the end rather than going out.
      A[j] = p.e * 1.15; A[j + 1] = p.rot; A[j + 2] = 2 * p.side; A[j + 3] = Math.min(1, 0.35 + p.age / 0.8) * Math.min(1, (1 - u) / 0.45);
      // Black and oily out of the funnel, a dirty grey once it has spread.
      const g = Math.min(1, u / 0.7);
      B[j] = p.tone + 0.28 * g * g * (3 - 2 * g); B[j + 1] = 0; B[j + 2] = p.seed; B[j + 3] = p.thick * 1.25 / (1 + 0.35 * p.torn);
      C[j] = 0; C[j + 1] = 0; C[j + 2] = 0; C[j + 3] = p.age;
    }
    for (const a of this.at4) sendUsed(a, n);
  }

  /** Lit, and every puff of it in order to be drawn, furthest first; null when there is nothing to draw. */
  lay(camera, F) {
    const L = this.puffs, n = L.length, meta = film.meta;
    this.mesh.visible = n > 0 && !!F;
    this.geo.instanceCount = this.mesh.visible ? n : 0;
    if (!this.mesh.visible) return null;
    litBy(this);
    this.mat.uniforms.uFilm.value.set(meta.grid, meta.frames, meta.em, meta.ep);
    this.mat.uniforms.uMove.value = meta.mv;
    if (camera && n > 1) {
      const q = camera.matrixWorldInverse.elements;
      for (const p of L) p.depth = q[2] * p.x + q[6] * p.y + q[10] * p.z;
    }
    // Furthest first. (Kept apart: the list itself stays in the order they were laid.)
    const S = this.sorted || (this.sorted = []);
    S.length = 0;
    for (const p of L) S.push(p);
    if (camera) S.sort((a, b) => a.depth - b.depth);
    return S;
  }
}
