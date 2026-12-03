// The bomb, off the owner's aerial bomb model.
//
// Every bomb an aeroplane carries in this game -- a dive bomber's on its
// crutch or trapeze, a seaplane's under her wings, a bomber's stick in her
// bay -- and every one falling, is this one shape (bombModel.data.js, cut off
// its display stand by build/prepare-bomb.mjs), stretched to the size of the
// bomb it stands for. The atomic bomb is the one exception: it falls as the
// weapon off the B-29's own model.
//
// Nose first along +Z, Y up, about its own middle, as every store is hung.
import * as THREE from '../../../vendor/three.module.js';
import { BOMB_MODEL } from './bombModel.data.js';

/** How far out its body is, and its fins, a metre of it long. */
export const BOMB_BODY_R = BOMB_MODEL.radius;
export const BOMB_SPAN_R = BOMB_MODEL.span || BOMB_MODEL.radius;

let base = null;
/** The bomb a metre long, shared: clone it before changing it. */
function bombBase() {
  if (!base) {
    base = new THREE.BufferGeometry();
    base.setAttribute('position', new THREE.Float32BufferAttribute(BOMB_MODEL.position, 3));
    base.setAttribute('normal', new THREE.Float32BufferAttribute(BOMB_MODEL.normal, 3));
    base.setIndex(BOMB_MODEL.index);
  }
  return base;
}

/**
 * A bomb `len` metres long with a body `r` across the middle: the model,
 * stretched along and across to it.
 */
export function bombModelGeometry(len = 1, r = len * BOMB_BODY_R) {
  const k = r / BOMB_BODY_R;
  const g = bombBase().clone().scale(k, k, len);
  // Its normals, put right after the stretch: a bomb drawn slimmer than the
  // model is lit as the slimmer shape it is.
  if (Math.abs(k - len) > 1e-6) {
    const n = g.attributes.normal;
    for (let i = 0; i < n.count; i++) {
      const x = n.getX(i) / k, y = n.getY(i) / k, z = n.getZ(i) / len;
      const l = Math.hypot(x, y, z) || 1;
      n.setXYZ(i, x / l, y / l, z / l);
    }
  }
  return g;
}

/** A bomb as a mesh in one paint: see `bombModelGeometry`. */
export function bombMesh(len, r, mat) {
  const m = new THREE.Mesh(bombModelGeometry(len, r), mat);
  m.name = 'bomb';
  return m;
}

/**
 * The model's bomb, fitted to the box a sculpt's own bomb filled.
 *
 * The owner's aeroplane sculpts come with their bombs on them; this lays the
 * game's bomb over the same place instead -- as long as that one, as far out
 * at its fins, along whichever way it lay and with its nose the end the
 * sculpt's had (the thin end: a bomb's fins are out at its tail) -- in the
 * paint the sculpt gave it, so a Japanese bomb is still grey and an American
 * one still olive. Every attribute the sculpt's geometry has is kept,
 * so it still welds with the rest of her.
 */
export function fitBombTo(geo) {
  const pos = geo.attributes.position;
  geo.computeBoundingBox();
  const bb = geo.boundingBox;
  const size = bb.getSize(new THREE.Vector3());
  const mid = bb.getCenter(new THREE.Vector3());
  // Its long axis, and which end of it is the tail: the fatter end.
  const ax = size.x >= size.y && size.x >= size.z ? 0 : size.y >= size.z ? 1 : 2;
  const L = size.getComponent(ax);
  const c = [mid.x, mid.y, mid.z];
  const ends = [0, 0];
  for (let i = 0; i < pos.count; i++) {
    const p = [pos.getX(i), pos.getY(i), pos.getZ(i)];
    const u = (p[ax] - c[ax]) / (L || 1);
    let r = 0;
    for (let a = 0; a < 3; a++) if (a !== ax) r = Math.max(r, Math.abs(p[a] - c[a]));
    if (u > 0.3 && r > ends[1]) ends[1] = r;
    if (u < -0.3 && r > ends[0]) ends[0] = r;
  }
  const nose = ends[1] <= ends[0] ? 1 : -1;
  let across = 0;
  for (let a = 0; a < 3; a++) if (a !== ax) across = Math.max(across, size.getComponent(a) / 2);
  const out = bombModelGeometry(L, (across * BOMB_BODY_R) / BOMB_SPAN_R);
  // From nose-first along +Z to nose-first along its own axis.
  const to = new THREE.Vector3().setComponent(ax, nose);
  out.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), to));
  out.translate(mid.x, mid.y, mid.z);
  // Its paint: whatever the most of the sculpt's bomb was -- its colour, or
  // the tag a sculpt's shader picks a paint by -- all over it.
  const n = out.attributes.position.count;
  for (const [name, attr] of Object.entries(geo.attributes)) {
    if (name === 'position' || name === 'normal') continue;
    const seen = new Map();
    let most = null, best = 0;
    // Read raw, as it is stored -- a sculpt's tag is a byte -- and written
    // back the same way.
    const raw = attr.isInterleavedBufferAttribute ? null : attr.array;
    for (let i = 0; i < attr.count; i++) {
      const v = [];
      for (let k = 0; k < attr.itemSize; k++) v.push(raw ? raw[i * attr.itemSize + k] : attr.getComponent(i, k));
      const key = v.join(',');
      const c = (seen.get(key) || 0) + 1;
      seen.set(key, c);
      if (c > best) { best = c; most = v; }
    }
    const arr = new attr.array.constructor(n * attr.itemSize);
    for (let i = 0; i < n; i++) for (let k = 0; k < attr.itemSize; k++) arr[i * attr.itemSize + k] = most ? most[k] : 0;
    out.setAttribute(name, new THREE.BufferAttribute(arr, attr.itemSize, attr.normalized));
  }
  return out;
}
