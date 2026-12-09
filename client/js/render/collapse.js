// Buildings coming apart: the town's walls, floors and roofs broken into the
// pieces they were built of -- a bay of facade a storey high, a floor slab, a
// stretch of roof -- each a rigid body with its own mass and inertia, falling
// under gravity, tumbling, striking the ground (or the heap, or the roof next
// door) corner first, bouncing, sliding to a stop on friction and lying there
// until it settles into the heap the town draws in its place.
//
// A building that has had its supports shot away comes down one of two ways:
//
//  - Pancaking, as most did: the storeys above the one that failed drop as a
//    block, and each floor they land on gives way in turn, its walls burst
//    out sideways into the street as the weight comes onto them. The block
//    leans a little toward the side that was hit as it goes.
//  - Toppling, a tall slender one hit low on one side: it hinges over on the
//    broken side's foot like a felled tree, gathering speed as its weight
//    comes past the hinge, and breaks up in the air, each piece flying off
//    with the speed its place in the tower had, and the rest of it smashing
//    down across the street.
//
// A shell into a wall knocks out the bay it hit: the piece goes the way the
// burst threw it.
//
// All drawn as a handful of instanced meshes, one per facade material, the
// facade textures scaled per piece so a piece shows its own windows.

import * as THREE from '../../../vendor/three.module.js';
import { groundHeight } from '../../../shared/world.js';
import { worksFloor, buildingAt, ruinOf, standingHeight } from '../../../shared/works.js';

/** Pieces in the air or on the ground at once, all buildings together. */
export const PIECES_MAX = 1600;
/** At most this many from one building: bigger ones are broken into bigger pieces. */
const PER_BUILDING = 240;
const G = 9.8;
/** How much of its speed into the ground a piece keeps, bouncing. */
const BOUNCE = 0.18;
/** Friction of broken masonry on paving or rubble. */
const MU = 0.65;
/** How long a piece lies before it starts settling out of sight, seconds. */
const LIE = 14;
const SINK = 4;
const WALL_T = 0.4;
const SLAB_T = 0.3;

const tq = new THREE.Quaternion();
const tq2 = new THREE.Quaternion();
const tv = new THREE.Vector3();
const tv2 = new THREE.Vector3();
const tr = new THREE.Vector3();
const tn = new THREE.Vector3();
const tw = new THREE.Vector3();
const tm = new THREE.Matrix4();
const ts = new THREE.Vector3();
const tc = new THREE.Color();
const UP = new THREE.Vector3(0, 1, 0);
const CORNERS = [];
for (const x of [-1, 1]) for (const y of [-1, 1]) for (const z of [-1, 1]) CORNERS.push(new THREE.Vector3(x, y, z));

/** A unit box whose faces show one bay of facade a storey high, the right way up. */
function pieceGeometry() {
  const g = new THREE.BoxGeometry(1, 1, 1);
  // The facades are painted top-down: their v runs from 0 at a storey's foot to -1 at its head.
  const uv = g.attributes.uv;
  for (let i = 0; i < uv.count; i++) uv.setY(i, -uv.getY(i));
  return g;
}

/**
 * A material for pieces: the facade's own texture, repeated per piece by the
 * instance's `iuv` -- bays across, storeys up -- and tinted by its colour.
 */
function pieceMaterial(map) {
  const m = new THREE.MeshStandardMaterial({ map: map || null, roughness: 0.93, metalness: 0 });
  if (map) {
    m.onBeforeCompile = (sh) => {
      sh.vertexShader = sh.vertexShader
        .replace('#include <common>', '#include <common>\nattribute vec2 iuv;')
        .replace('#include <uv_vertex>', '#include <uv_vertex>\n#ifdef USE_MAP\nvMapUv = ( mapTransform * vec3( uv * iuv, 1 ) ).xy;\n#endif');
    };
    m.customProgramCacheKey = () => 'collapse-piece';
  }
  return m;
}

export class Collapse {
  /**
   * `group` to draw into, `world` for the ground, `mats` the town's own
   * materials (their textures are borrowed), `fx` for dust.
   */
  constructor(group, world, mats, fx) {
    this.group = group;
    this.world = world;
    this.mats = mats;
    this.fx = fx;
    this.geo = pieceGeometry();
    this.meshes = new Map();
    this.pieces = [];
    this.blocks = [];
    this.dustBudget = 0;
  }

  meshFor(key) {
    let m = this.meshes.get(key);
    if (m) return m;
    const src = this.mats[key] || this.mats.plain;
    const mat = pieceMaterial(src?.map || null);
    const mesh = new THREE.InstancedMesh(this.geo, mat, PIECES_MAX);
    mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    const iuv = new THREE.InstancedBufferAttribute(new Float32Array(PIECES_MAX * 2).fill(1), 2);
    iuv.setUsage(THREE.DynamicDrawUsage);
    mesh.geometry = this.geo.clone();
    mesh.geometry.setAttribute('iuv', iuv);
    mesh.count = 0;
    mesh.frustumCulled = false;
    mesh.castShadow = true;
    mesh.receiveShadow = true;
    for (let k = 0; k < PIECES_MAX; k++) mesh.setColorAt(k, tc.setRGB(1, 1, 1));
    this.group.add(mesh);
    m = { mesh, iuv };
    this.meshes.set(key, m);
    return m;
  }

  /** Room for `n` more: the pieces lying longest make way, then none. */
  room(n) {
    const over = this.pieces.length + n - PIECES_MAX;
    if (over <= 0) return n;
    // Oldest lying pieces first.
    let freed = 0;
    for (let k = 0; k < this.pieces.length && freed < over; k++) {
      const p = this.pieces[k];
      if (p.st === 2) { p.dead = true; freed++; }
    }
    if (freed) this.pieces = this.pieces.filter((p) => !p.dead);
    return Math.max(0, Math.min(n, PIECES_MAX - this.pieces.length));
  }

  /**
   * A piece: centre (x, y, z), size (sx, sy, sz), turned by `q`, drawn with
   * material `key`, texture repeated (iu, iv), coloured `c`. Its mass goes
   * as its volume, its inertia as a solid box's.
   */
  piece(key, x, y, z, sx, sy, sz, q, iu, iv, c, bid) {
    const m = sx * sy * sz;
    const ib = [12 / (m * (sy * sy + sz * sz)), 12 / (m * (sx * sx + sz * sz)), 12 / (m * (sx * sx + sy * sy))];
    return {
      key, x, y, z, vx: 0, vy: 0, vz: 0,
      q: q.clone(), w: new THREE.Vector3(),
      h: [sx / 2, sy / 2, sz / 2], im: 1 / m, ib, iu, iv, c, bid,
      st: 0, calm: 0, lie: LIE * (0.7 + Math.random() * 0.6), sink: 0,
    };
  }

  /**
   * Break a building into its pieces and bring it down. `spec`:
   *   b: the building, y0/y1: the part of it coming down, over its level,
   *   key: its facade material, tint, fh: storey height, bay: bay width,
   *   roof: 'flat' | 'pitched' | null, roofTint,
   *   dir: [ux, uz] toward the side that was knocked out, or null,
   *   far: true when nobody is near enough to see it in pieces.
   * Returns false when it could not be done (no room).
   */
  bringDown(spec) {
    const { b, key, tint, fh, bay } = spec;
    const y0 = Math.max(0, spec.y0 || 0);
    const y1 = spec.y1;
    if (y1 - y0 < 1.5) return false;
    // How coarse to break it: bays and storeys grouped until it fits.
    const per = (2 * (b.w + b.d)) / bay;
    let mx = 1;
    let my = 1;
    const count = () => (per / mx) * Math.ceil((y1 - y0) / (fh * my)) * 1.25;
    while (count() > PER_BUILDING && mx < 8) {
      if (mx <= my) mx++;
      else my++;
    }
    const want = Math.ceil(count()) + 12;
    if (this.room(want) < want * 0.5) return false;

    const s = Math.sin(b.rot);
    const k = Math.cos(b.rot);
    const L = b.level;
    const F = (a, y, c) => [b.x + k * a + s * c, L + y, b.z - s * a + k * c];
    const hw = b.w / 2;
    const hd = b.d / 2;
    const list = [];
    const ph = fh * my;
    const storeys = Math.max(1, Math.ceil((y1 - y0) / ph));
    // The four faces: from corner to corner, and the way each faces.
    const faces = [
      { a0: -hw, c0: hd, a1: hw, c1: hd, yaw: b.rot },
      { a0: hw, c0: -hd, a1: -hw, c1: -hd, yaw: b.rot + Math.PI },
      { a0: hw, c0: hd, a1: hw, c1: -hd, yaw: b.rot + Math.PI / 2 },
      { a0: -hw, c0: -hd, a1: -hw, c1: hd, yaw: b.rot - Math.PI / 2 },
    ];
    for (const f of faces) {
      const len = Math.hypot(f.a1 - f.a0, f.c1 - f.c0);
      const n = Math.max(1, Math.round(len / (bay * mx)));
      const pw = len / n;
      tq.setFromAxisAngle(UP, f.yaw);
      // Inward from the face, half a wall's thickness.
      const ia = -(f.a0 + f.a1) / 2;
      const ic = -(f.c0 + f.c1) / 2;
      const il = Math.hypot(ia, ic) || 1;
      for (let j = 0; j < storeys; j++) {
        const ya = y0 + j * ph;
        const yb = Math.min(y1, ya + ph);
        if (yb - ya < 0.5) continue;
        for (let i = 0; i < n; i++) {
          const t = (i + 0.5) / n;
          const a = f.a0 + (f.a1 - f.a0) * t + (ia / il) * WALL_T / 2;
          const c = f.c0 + (f.c1 - f.c0) * t + (ic / il) * WALL_T / 2;
          const [x, y, z] = F(a, (ya + yb) / 2, c);
          const shade = 0.85 + Math.random() * 0.22;
          list.push({
            p: this.piece(key, x, y, z, pw, yb - ya, WALL_T, tq, pw / bay, (yb - ya) / fh,
              tint.map((v) => v * shade), b.id),
            j, out: [(-ia / il), (-ic / il)], wall: true,
          });
        }
      }
    }
    // The floors, a few slabs to each, and the roof over them.
    const na = Math.max(1, Math.min(3, Math.round(b.w / 9)));
    const nc = Math.max(1, Math.min(3, Math.round(b.d / 9)));
    tq.setFromAxisAngle(UP, b.rot);
    const concrete = [0.4, 0.38, 0.35];
    for (let j = 1; j <= storeys; j++) {
      const top = j === storeys;
      const y = Math.min(y1, y0 + j * ph) - SLAB_T / 2;
      if (!top && my > 1 && j % 2) continue;
      const roofed = top && spec.roof;
      for (let ia = 0; ia < na; ia++) {
        for (let ic = 0; ic < nc; ic++) {
          const sa = (b.w - WALL_T * 2) / na;
          const sc = (b.d - WALL_T * 2) / nc;
          const a = -hw + WALL_T + sa * (ia + 0.5);
          const c = -hd + WALL_T + sc * (ic + 0.5);
          const [x, yy, z] = F(a, y, c);
          const shade = 0.85 + Math.random() * 0.25;
          list.push({
            p: this.piece(roofed ? 'roof' : 'plain', x, yy, z, sa * 0.98, SLAB_T, sc * 0.98, tq,
              roofed ? sa / 4 : 1, roofed ? sc / 4 : 1,
              (roofed ? spec.roofTint : concrete).map((v) => v * shade), b.id),
            j: j - 1, slab: true,
          });
        }
      }
    }
    if (!list.length) return false;
    for (const e of list) this.pieces.push(e.p);

    // How it comes down.
    const h = y1 - y0;
    const dir = spec.dir;
    const slender = (y1 / Math.max(4, Math.min(b.w, b.d)));
    // Only a whole building topples: the top of one falling in drops into it.
    const topple = dir && y0 === 0 && slender >= 1.4 && y1 >= 14 && Math.random() < 0.75;
    if (topple) {
      // Hinged on the foot of its broken side.
      const ext = Math.abs(dir[0] * k - dir[1] * s) * hw + Math.abs(dir[0] * s + dir[1] * k) * hd;
      const pivot = new THREE.Vector3(b.x + dir[0] * ext, L + y0, b.z + dir[1] * ext);
      // Turning so its head goes toward dir: axis x up = dir.
      const axis = new THREE.Vector3(dir[1], 0, -dir[0]).normalize();
      const block = {
        mode: 'topple', pivot, axis, th: 0.02, om: 0.12 + Math.random() * 0.1,
        // A rod on its end, its weight at mid-height and as far in as its middle.
        k: (3 * G) / (2 * Math.hypot(h, ext * 2)),
        members: [], t: 0, h, y0: L + y0, base: L + y0,
        // The broken side's foot crushing down under it as it goes over.
        crush: Math.min(h * 0.3, ph * (1.5 + Math.random())),
      };
      for (const e of list) {
        const p = e.p;
        block.members.push({ p, o: new THREE.Vector3(p.x, p.y, p.z).sub(pivot), q0: p.q.clone(), j: e.j,
          // Upper storeys break away first, and in the air; the rest as they strike.
          brk: e.j === 0 ? 0.08 + Math.random() * 0.25
            : 0.3 + (1 - e.j / storeys) * 0.6 + Math.random() * 0.3 });
      }
      this.blocks.push(block);
    } else {
      // The storey that gave way: low down, as it usually was.
      const k0 = Math.min(storeys - 1, Math.floor(storeys * (0.15 + Math.random() * 0.35)));
      const axis = dir ? new THREE.Vector3(dir[1], 0, -dir[0]).normalize()
        : new THREE.Vector3(Math.random() - 0.5, 0, Math.random() - 0.5).normalize();
      const block = {
        mode: 'pancake', drop: 0, vd: 0, k0, ph, storeys,
        pivot: new THREE.Vector3(b.x, L + y0 + k0 * ph, b.z), axis,
        lean: (dir ? 0.06 + Math.random() * 0.08 : 0.03 * Math.random()), th: 0,
        members: [], t: 0, crushed: k0,
      };
      for (const e of list) {
        const p = e.p;
        let at;
        if (e.j < k0) at = (k0 - e.j) * ph * 0.45;
        else at = k0 * ph + (e.j - k0) * ph * 0.3 + ph * 0.15;
        block.members.push({ p, o: new THREE.Vector3(p.x, p.y, p.z).sub(block.pivot), q0: p.q.clone(), j: e.j,
          at: at * (0.9 + Math.random() * 0.2), out: e.out, held: e.j >= k0 });
        // The storeys under the failure stand until the weight reaches them.
        if (e.j < k0) p.st = 3;
      }
      this.blocks.push(block);
    }
    this.dust(b, h);
    return true;
  }

  dust(b, h) {
    if (!this.fx) return;
    const R = Math.hypot(b.w, b.d) / 2;
    const n = Math.min(8, 3 + Math.round(R / 7));
    for (let k = 0; k < n; k++) {
      const a = Math.random() * Math.PI * 2;
      this.fx.dust(b.x + Math.sin(a) * R * 0.9, b.level + 1 + Math.random() * h * 0.3, b.z + Math.cos(a) * R * 0.9, 2.5 + R / 8);
    }
  }

  /**
   * A shell into a wall: the bay it struck knocked out of it, and maybe the
   * one next to it, thrown off the face the way the burst threw them.
   * `face` is { yaw, nx, nz } of the wall struck.
   */
  knockOut(b, x, y, z, face, cal, key, tint, fh, bay) {
    const n = cal >= 300 ? 3 : cal >= 150 ? 2 : cal >= 100 ? 1 : 0;
    if (!n || !this.room(n)) return;
    tq.setFromAxisAngle(UP, face.yaw);
    const push = 4 + Math.min(14, cal / 30);
    for (let i = 0; i < n; i++) {
      const along = (i - (n - 1) / 2) * bay * 0.9;
      const px = x + Math.cos(face.yaw) * along;
      const pz = z - Math.sin(face.yaw) * along;
      const sx = bay * (0.5 + Math.random() * 0.4);
      const sy = fh * (0.4 + Math.random() * 0.4);
      const shade = 0.8 + Math.random() * 0.25;
      const p = this.piece(key, px, Math.max(b.level + sy / 2, y + (Math.random() - 0.5) * fh * 0.5), pz,
        sx, sy, WALL_T * 0.8, tq, sx / bay, sy / fh, tint.map((v) => v * shade), b.id);
      const v = push * (0.6 + Math.random() * 0.7);
      p.vx = face.nx * v + (Math.random() - 0.5) * 3;
      p.vz = face.nz * v + (Math.random() - 0.5) * 3;
      p.vy = 2 + Math.random() * 4;
      p.w.set((Math.random() - 0.5) * 6, (Math.random() - 0.5) * 3, (Math.random() - 0.5) * 6);
      p.st = 1;
      this.pieces.push(p);
    }
  }

  // ---- stepping

  step(dt) {
    if (!this.pieces.length && !this.blocks.length) return;
    dt = Math.min(dt, 1 / 20);
    this.dustBudget = Math.min(4, this.dustBudget + dt * 6);
    for (let k = this.blocks.length - 1; k >= 0; k--) {
      const B = this.blocks[k];
      B.t += dt;
      if (B.mode === 'topple') this.stepTopple(B, dt);
      else this.stepPancake(B, dt);
      if (!B.members.length) this.blocks.splice(k, 1);
    }
    // Two steps a frame: a piece striking the ground corner first needs them.
    const n = 2;
    const h = dt / n;
    for (const p of this.pieces) {
      if (p.st !== 1) continue;
      for (let i = 0; i < n; i++) this.integrate(p, h);
    }
    let w = 0;
    for (const p of this.pieces) {
      if (p.st === 2) {
        p.lie -= dt;
        if (p.lie <= 0) {
          p.sink += dt / SINK;
          if (p.sink >= 1) continue;
        }
      }
      if (p.dead) continue;
      this.pieces[w++] = p;
    }
    this.pieces.length = w;
    this.draw();
  }

  /** Release a held piece: it flies on with the speed the block gave it. */
  free(p, vx, vy, vz, w) {
    p.st = 1;
    p.vx = vx; p.vy = vy; p.vz = vz;
    p.w.copy(w);
  }

  stepTopple(B, dt) {
    // Gathering speed as its weight comes out past the hinge.
    const al = B.k * Math.sin(B.th + 0.05);
    B.om += al * dt;
    B.th += B.om * dt;
    // The hinge going down as the storeys under it are crushed.
    B.pivot.y = B.base - B.crush * Math.min(1, B.th / 0.9);
    tq.setFromAxisAngle(B.axis, B.th);
    tw.copy(B.axis).multiplyScalar(B.om);
    const keep = [];
    for (const m of B.members) {
      const p = m.p;
      tv.copy(m.o).applyQuaternion(tq);
      p.x = B.pivot.x + tv.x; p.y = B.pivot.y + tv.y; p.z = B.pivot.z + tv.z;
      p.q.copy(tq).multiply(m.q0);
      // Struck the ground, or torn away in the air.
      const low = p.y - Math.max(p.h[0], p.h[1], p.h[2]) * 0.5 < this.floorAt(p.x, p.z, p.bid);
      if (low || B.th > m.brk) {
        tv2.crossVectors(tw, tv);
        const jit = 1.5 + B.om * 3;
        tn.set((Math.random() - 0.5) * jit, (Math.random() - 0.5) * jit, (Math.random() - 0.5) * jit).add(tw);
        this.free(p, tv2.x * (0.8 + Math.random() * 0.3), tv2.y, tv2.z * (0.8 + Math.random() * 0.3), tn);
        if (low && this.fx && this.dustBudget >= 1 && Math.random() < 0.2) {
          this.dustBudget -= 1;
          this.fx.dust(p.x, p.y, p.z, 3 + B.h / 10);
        }
        continue;
      }
      keep.push(m);
    }
    B.members = keep;
  }

  stepPancake(B, dt) {
    // The block falls, checked by each floor it crushes on the way down.
    B.vd += G * dt;
    B.drop += B.vd * dt;
    const crushedNow = B.k0 + Math.floor(Math.max(0, B.drop - B.k0 * B.ph) / (B.ph * 0.3));
    if (crushedNow > B.crushed) {
      B.vd *= 0.82 ** (crushedNow - B.crushed);
      B.crushed = crushedNow;
    }
    B.th = Math.min(B.lean, B.lean * (B.drop / Math.max(1, B.k0 * B.ph + B.ph)));
    tq.setFromAxisAngle(B.axis, B.th);
    const keep = [];
    for (const m of B.members) {
      const p = m.p;
      if (!m.held) {
        // A storey below the failure: standing until the weight comes onto it,
        // then its walls burst out into the street and its floor goes down.
        if (B.drop >= m.at) {
          const v = 2 + B.vd * (0.25 + Math.random() * 0.3);
          const [ox, oz] = m.out || [0, 0];
          tn.set((Math.random() - 0.5) * 3, (Math.random() - 0.5) * 2, (Math.random() - 0.5) * 3);
          this.free(p, ox * v, -B.vd * 0.3, oz * v, tn);
          continue;
        }
        keep.push(m);
        continue;
      }
      tv.copy(m.o).applyQuaternion(tq);
      p.x = B.pivot.x + tv.x; p.y = B.pivot.y + tv.y - B.drop; p.z = B.pivot.z + tv.z;
      p.q.copy(tq).multiply(m.q0);
      if (B.drop >= m.at || p.y - p.h[1] < this.floorAt(p.x, p.z, p.bid) - 0.5) {
        // Its storey crushed: the walls burst out, the floor drops on through.
        const [ox, oz] = m.out || [0, 0];
        const v = 1 + B.vd * (0.2 + Math.random() * 0.35);
        tn.set((Math.random() - 0.5) * 4, (Math.random() - 0.5) * 2, (Math.random() - 0.5) * 4);
        this.free(p, ox * v + (Math.random() - 0.5), -B.vd, oz * v + (Math.random() - 0.5), tn);
        if (this.fx && this.dustBudget >= 1 && Math.random() < 0.08) {
          this.dustBudget -= 1;
          this.fx.dust(p.x, p.y, p.z, 3 + B.ph);
        }
        continue;
      }
      keep.push(m);
    }
    B.members = keep;
  }

  /**
   * What a piece lands on at (x, z): the ground, the paving, a heap -- and a
   * building still standing next door, its roof or what is left of it.
   */
  floorAt(x, z, bid) {
    const g = groundHeight(this.world, x, z);
    const f = worksFloor(this.world, x, z);
    let y = g + (f.rise || 0);
    if (f.blocked) {
      const o = buildingAt(this.world, x, z, 0.15);
      if (o && o.id !== bid) y = Math.max(y, o.level + standingHeight(o, ruinOf(this.world, o.id)));
    }
    return y;
  }

  /** One step of a free piece: gravity, its spin, and the ground it strikes. */
  integrate(p, dt) {
    p.vy -= G * dt;
    // A little air and a lot of dust about it.
    const lin = Math.exp(-0.05 * dt);
    p.vx *= lin; p.vy *= lin; p.vz *= lin;
    p.w.multiplyScalar(Math.exp(-0.25 * dt));
    p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
    const wl = p.w.length();
    if (wl > 1e-6) {
      tq.setFromAxisAngle(tv.copy(p.w).divideScalar(wl), wl * dt);
      p.q.premultiply(tq).normalize();
    }
    // Into the sea: gone with a splash.
    const g = groundHeight(this.world, p.x, p.z);
    if (g < 0 && p.y < -1) {
      if (this.fx && Math.max(p.h[0], p.h[1], p.h[2]) > 0.8 && Math.random() < 0.5) this.fx.splash(p.x, p.z, 40 + p.h[0] * 60);
      p.dead = true;
      p.st = 2;
      return;
    }
    const floor = this.floorAt(p.x, p.z, p.bid);
    // Its corners against the floor: each one below it pushes back.
    let deepest = 0;
    let hits = 0;
    for (const C of CORNERS) {
      tr.set(C.x * p.h[0], C.y * p.h[1], C.z * p.h[2]).applyQuaternion(p.q);
      const pen = floor - (p.y + tr.y);
      if (pen <= 0) continue;
      hits++;
      if (pen > deepest) deepest = pen;
      this.impulse(p, tr);
    }
    if (hits) {
      p.y += deepest;
      const v = Math.hypot(p.vx, p.vy, p.vz);
      if (v < 0.35 && p.w.length() < 0.4) {
        p.calm += dt;
        if (p.calm > 0.35) { p.st = 2; p.vx = p.vy = p.vz = 0; p.w.set(0, 0, 0); }
      } else p.calm = 0;
    }
  }

  /**
   * The ground pushing on a corner of a piece (`r` from its centre, in the
   * world's axes): the impulse that stops it going in -- less what it keeps
   * as bounce -- and friction along the ground, no more than MU of it.
   */
  impulse(p, r) {
    // The corner's own velocity: the piece's, and its spin's.
    tv.crossVectors(p.w, r);
    const vx = p.vx + tv.x;
    const vy = p.vy + tv.y;
    const vz = p.vz + tv.z;
    if (vy >= 0) return;
    // Effective mass along the normal: 1/m + n . ((I^-1 (r x n)) x r).
    const kn = p.im + this.angTerm(p, r, UP);
    const j = (-(1 + (vy < -3 ? BOUNCE : 0)) * vy) / kn;
    this.apply(p, r, 0, j, 0);
    // Friction, against the sliding of that corner.
    const sl = Math.hypot(vx, vz);
    if (sl > 1e-4) {
      tn.set(-vx / sl, 0, -vz / sl);
      const kt = p.im + this.angTerm(p, r, tn);
      const jt = Math.min(sl / kt, MU * j);
      this.apply(p, r, tn.x * jt, 0, tn.z * jt);
    }
    // A heavy piece striking hard raises dust.
    if (vy < -7 && this.fx && this.dustBudget >= 1 && p.h[0] * p.h[1] > 1.5 && Math.random() < 0.15) {
      this.dustBudget -= 1;
      this.fx.dust(p.x, p.y, p.z, 1.5 + p.h[0]);
    }
  }

  /** n . ((I^-1 (r x n)) x r), for the piece's inertia turned into the world. */
  angTerm(p, r, n) {
    ts.crossVectors(r, n);
    this.invI(p, ts);
    ts.cross(r);
    return ts.dot(n);
  }

  /** v <- I^-1 v, the piece's inverse inertia in the world's axes. */
  invI(p, v) {
    tq2.copy(p.q).invert();
    v.applyQuaternion(tq2);
    v.set(v.x * p.ib[0], v.y * p.ib[1], v.z * p.ib[2]);
    v.applyQuaternion(p.q);
    return v;
  }

  apply(p, r, jx, jy, jz) {
    p.vx += jx * p.im; p.vy += jy * p.im; p.vz += jz * p.im;
    tv2.set(jx, jy, jz);
    ts.crossVectors(r, tv2);
    this.invI(p, ts);
    p.w.add(ts);
  }

  draw() {
    for (const m of this.meshes.values()) m.n = 0;
    for (const p of this.pieces) {
      const m = this.meshFor(p.key);
      const i = m.n++;
      const sink = p.sink * p.h[1] * 2.2;
      tm.compose(tv.set(p.x, p.y - sink, p.z), p.q, ts.set(p.h[0] * 2, p.h[1] * 2, p.h[2] * 2));
      m.mesh.setMatrixAt(i, tm);
      m.mesh.setColorAt(i, tc.setRGB(p.c[0], p.c[1], p.c[2]));
      m.iuv.setXY(i, p.iu, p.iv);
    }
    for (const m of this.meshes.values()) {
      m.mesh.count = m.n;
      m.mesh.instanceMatrix.needsUpdate = true;
      if (m.mesh.instanceColor) m.mesh.instanceColor.needsUpdate = true;
      m.iuv.needsUpdate = true;
    }
  }

  /** Whether anything is coming down or lying about. */
  get busy() { return this.pieces.length > 0; }

  dispose() {
    for (const m of this.meshes.values()) {
      this.group.remove(m.mesh);
      m.mesh.geometry.dispose();
      m.mesh.material.dispose();
    }
    this.meshes.clear();
    this.geo.dispose();
    this.pieces.length = 0;
    this.blocks.length = 0;
  }
}
