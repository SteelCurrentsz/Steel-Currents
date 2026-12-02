// The Type 1 Kaiten, drawn from the owner's model of it.
//
// Fourteen and three-quarter metres of manned torpedo: a Long Lance's engine
// and oxygen flask with a man sat in the middle of it under a periscope, and a
// ton and a half of explosive in its nose. The I-53 carried six on her deck.
//
// Its skin is the model, cut down by build/prepare-kaiten.mjs: nose first
// along +Z, its axis at y = 0. `kaitenGeometry` is shared by every one drawn
// -- the six on a boat's deck (i53.js) and every one running in the sea
// (Kaitens, below) -- so the model is decoded once.
import * as THREE from '../../../vendor/three.module.js';
import * as D from './kaiten.data.js';

const bytes = (b64) => Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));

let geo = null;
/** The Kaiten's skin, nose first along +Z, 14.75 m long, its axis at y = 0. */
export function kaitenGeometry() {
  if (geo) return geo;
  const q = new Int16Array(bytes(D.POS).buffer);
  const pos = new Float32Array(q.length);
  for (let i = 0; i < q.length; i++) {
    const c = i % 3;
    pos[i] = D.LO[c] + ((q[i] + 32768) / 65535) * (D.HI[c] - D.LO[c]);
  }
  const idx = new Uint16Array(bytes(D.IDX).buffer);
  geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setIndex(new THREE.BufferAttribute(idx, 1));
  geo.computeVertexNormals();
  geo.computeBoundingBox();
  return geo;
}

/** How far its keel is under its axis, so it can be sat on a cradle. */
export const KAITEN_KEEL = -D.LO[1];
/** Its length. */
export const KAITEN_LENGTH = D.HI[2] - D.LO[2];

/** Black as they were painted, drawn a dark grey so the shape of one reads against the sea. */
export const KAITEN_COLOUR = 0xa3a9af;

let mat = null;
export function kaitenMaterial() {
  if (!mat) mat = new THREE.MeshLambertMaterial({ color: KAITEN_COLOUR });
  return mat;
}

/** One Kaiten as a mesh. */
export function kaitenMesh() {
  const m = new THREE.Mesh(kaitenGeometry(), kaitenMaterial());
  m.name = 'kaiten';
  return m;
}

/**
 * The Kaiten in the sea: every one running, at the depth its pilot holds it,
 * and every one being pushed off a boat's deck on its way to the water. Each
 * is drawn where the simulation has it -- `{ i, x, z, h, y, p }`, its height
 * against the sea (negative is under it) and how far its nose is down.
 */
export class Kaitens {
  constructor(scene, max = 24) {
    this.scene = scene;
    this.mesh = new THREE.InstancedMesh(kaitenGeometry(), kaitenMaterial(), max);
    this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.mesh.frustumCulled = false;
    this.mesh.count = 0;
    this.max = max;
    this.dummy = new THREE.Object3D();
    this.dummy.rotation.order = 'YXZ';
    // Eased heights, so one riding the snapshots does not step.
    this.heights = new Map();
    scene.add(this.mesh);
  }

  /** How high Kaiten `id` is, for the camera that rides one. */
  heightOf(id) {
    return this.heights.get(id) ?? -3;
  }

  update(dt, list) {
    let n = 0;
    const live = new Set();
    for (const k of list) {
      if (n >= this.max) break;
      live.add(k.i);
      const was = this.heights.get(k.i);
      const y = was === undefined ? k.y : was + (k.y - was) * Math.min(1, dt * 6);
      this.heights.set(k.i, y);
      const d = this.dummy;
      d.position.set(k.x, y, k.z);
      // Its pitch, its course, and how far it has rolled coming off her deck.
      d.rotation.set(k.p || 0, k.h, k.r || 0);
      d.updateMatrix();
      this.mesh.setMatrixAt(n++, d.matrix);
    }
    for (const id of this.heights.keys()) if (!live.has(id)) this.heights.delete(id);
    this.mesh.count = n;
    this.mesh.visible = n > 0;
    if (n) this.mesh.instanceMatrix.needsUpdate = true;
  }

  dispose() {
    this.scene.remove(this.mesh);
  }
}
