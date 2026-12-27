// What floats, and for how long.
//
// Not everything that comes off a ship goes straight down. Deck planking,
// hatch boards, crates, rafts and the boats lie on the sea where they fell; an
// aeroplane's wing is an empty box with an empty tank in it and floats for a
// minute; steel plate is gone in a moment. This is the water's side of that,
// shared by everything that throws pieces about (debris.js, wreckage.js,
// breakup.js): how high a thing rides, how it lies to the slope of the sea and
// is carried along, and how it fills, settles by one end and goes down.
//
// It is made to cost nothing. A piece asks the sea its height once in a few
// frames, turn about, and is carried on between by how fast the water there is
// rising; and there are only ever so many of them (see `MOST` in each).

import * as THREE from '../../../vendor/three.module.js';
import { tossHulls } from './toss.js';

const G = 9.81;
const EVERY = 4;       // frames between one look at the sea and the next
const UP = new THREE.Vector3(), LONG = new THREE.Vector3(), WANT = new THREE.Vector3(), TURN = new THREE.Vector3(), L = new THREE.Vector3();
const Q = new THREE.Quaternion(), INV = new THREE.Matrix4();
let serial = 0;

/**
 * A thing that has just come down on the sea.
 *
 * `lift` is what the water it can push aside weighs, over what it weighs: 1.6
 * rides high, 1.05 is awash, under 1 goes down. `keeps` is how many seconds it
 * goes on floating. `h` is half its thickness and `r` half its length, metres;
 * `flat` and `long` its own axes: the way its face looks, and along it.
 */
export function afloat({ lift = 1.5, keeps = 40, h = 0.2, r = 1, flat = 1, long = 0 } = {}) {
  const a = Math.random() * Math.PI * 2, v = 0.15 + Math.random() * 0.35;
  return {
    lift, leak: Math.max(0, lift - 0.97) / Math.max(1, keeps), h: Math.max(0.06, h), r: Math.max(0.2, r), flat, long,
    dx: Math.cos(a) * v, dz: Math.sin(a) * v, sy: null, sv: 0, nx: 0, nz: 0, n: serial++ % EVERY, since: 0, t: 0, down: 0, end: Math.random() < 0.5 ? 1 : -1,
  };
}

/** Whether it is still on top of the sea. */
export const swimming = (f) => !!f && f.lift >= 1;

/**
 * One frame of it. `p` has x, y, z, vx, vy, vz, wx, wy, wz and a quaternion q;
 * `f` is what `afloat` gave. False once it is out of sight below.
 */
export function swim(p, f, dt, heightAt) {
  dt = Math.min(dt, 0.05);
  f.t += dt;
  f.since += dt;
  if (f.sy === null || ++f.n >= EVERY) {
    f.n = 0;
    const s = heightAt(p.x, p.z);
    if (f.sy !== null && f.since > 0) f.sv = Math.max(-6, Math.min(6, (s - f.s0) / f.since));
    f.s0 = f.sy = s;
    f.since = 0;
    if (f.lift >= 1) {
      const e = Math.max(0.6, f.r);
      f.nx = (s - heightAt(p.x + e, p.z)) / e;
      f.nz = (s - heightAt(p.x, p.z + e)) / e;
      aside(p, f);
    }
  } else f.sy += f.sv * dt;
  const deep = f.sy - p.y, under = deep > f.h * 3 + 0.5;
  // (Coming up from below, it begins to fill only once it is there.)
  if (!under || f.lift < 1) f.lift = Math.max(0.45, f.lift - f.leak * dt * (f.lift < 1 ? 5 : 1));
  // How much of it is under, and what that holds up.
  const sunk = Math.max(0, Math.min(1, (deep + f.h) / (2 * f.h)));
  // (Its weight and what holds it up together, and then what slows it: the
  // other way about a thin thing is damped out of its own lift and sinks.)
  p.vy += G * (f.lift * sunk - 1) * dt;
  if (sunk > 0) {
    // Held by the skin of the sea it rides on; deep in it, it goes freely.
    const k = 1 - Math.exp(-dt * (under ? 1.6 : 2.4 + 1.2 / f.h) * sunk);
    p.vy += ((f.lift >= 1 ? f.sv : 0) - p.vy) * k;
    // Carried by the water, which slides down the face of each wave.
    const c = 1 - Math.exp(-dt * 0.9 * sunk);
    p.vx += (f.dx + f.nx * 1.6 - p.vx) * c;
    p.vz += (f.dz + f.nz * 1.6 - p.vz) * c;
  }
  p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
  // It lies to the slope of the sea; filling, one end goes under first.
  if (f.lift < 1) f.down = Math.min(1, f.down + dt * 0.35);
  UP.set(f.flat === 0 ? 1 : 0, f.flat === 1 ? 1 : 0, f.flat === 2 ? 1 : 0).applyQuaternion(p.q);
  if (UP.y < 0) UP.negate();
  WANT.set(f.nx, 1, f.nz);
  const settle = Math.max(f.down * 2.2, Math.max(0, 1.14 - f.lift) * 2.5);
  if (settle > 0) {
    LONG.set(f.long === 0 ? f.end : 0, f.long === 1 ? f.end : 0, f.long === 2 ? f.end : 0).applyQuaternion(p.q);
    WANT.x += LONG.x * settle; WANT.z += LONG.z * settle;
  }
  WANT.normalize();
  TURN.crossVectors(UP, WANT);
  const pull = (6 / (0.5 + f.r)) * Math.max(0.15, sunk) * dt, damp = Math.exp(-dt * (0.4 + 2.2 * sunk));
  p.wx = (p.wx + TURN.x * pull * 2.2) * damp;
  p.wy = p.wy * damp;
  p.wz = (p.wz + TURN.z * pull * 2.2) * damp;
  const w = Math.hypot(p.wx, p.wy, p.wz);
  if (w > 1e-5) {
    const s = Math.sin(w * dt / 2) / w;
    p.q.premultiply(Q.set(p.wx * s, p.wy * s, p.wz * s, Math.cos(w * dt / 2))).normalize();
  }
  return deep < 14;
}

/** Shouldered aside by a hull coming through it, and not through the hull. */
function aside(p, f) {
  for (const H of tossHulls()) {
    const g = H.group, dx = p.x - g.position.x, dz = p.z - g.position.z, R = H.half + f.r;
    if (dx * dx + dz * dz > R * R) continue;
    L.set(p.x, p.y, p.z).applyMatrix4(INV.copy(g.matrixWorld).invert());
    const u = Math.abs(L.z) / H.half;
    if (u > 1) continue;
    const wide = H.beam * Math.sqrt(Math.max(0, 1 - u * u * u)) + f.r * 0.7;
    if (Math.abs(L.x) >= wide) continue;
    const out = Math.sign(L.x || f.end), push = Math.min(4, 0.8 + (wide - Math.abs(L.x)) * 1.5);
    TURN.set(out, 0, 0).transformDirection(g.matrixWorld);
    p.vx = TURN.x * push; p.vz = TURN.z * push;
    p.wy += out * 0.3;
    return;
  }
}
