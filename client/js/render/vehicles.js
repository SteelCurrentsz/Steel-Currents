// `decode`, which opens a part packed as build/prepare-vehicles.mjs packs them:
// the 8.8 cm Flak 37, the Gustav gun and the men are carried that way.

import * as THREE from '../../../vendor/three.module.js';

/** One packed part (see `pack` in the build script) as a geometry. */
export function decode(b64) {
  const bin = typeof atob === 'function'
    ? Uint8Array.from(atob(b64), (c) => c.charCodeAt(0))
    : new Uint8Array(Buffer.from(b64, 'base64'));
  const buf = bin.buffer;
  const head = new Float32Array(buf, 0, 8);
  const n = head[0];
  const ni = head[1];
  const lo = head.subarray(2, 5);
  const hi = head.subarray(5, 8);
  let o = 32;
  const q = new Uint16Array(buf.slice(o, o + n * 6));
  o += n * 6;
  const col = new Uint8Array(buf.slice(o, o + n * 3));
  o += n * 3;
  o += (4 - (o % 4)) % 4;
  const idx = n > 65535
    ? new Uint32Array(buf.slice(o, o + ni * 4))
    : new Uint16Array(buf.slice(o, o + ni * 2));
  const pos = new Float32Array(n * 3);
  for (let i = 0; i < n * 3; i++) {
    const c = i % 3;
    pos[i] = lo[c] + (q[i] / 65535) * (hi[c] - lo[c]);
  }
  const colour = new Float32Array(n * 3);
  for (let i = 0; i < n * 3; i++) colour[i] = (col[i] / 255) ** 2.2;
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('color', new THREE.BufferAttribute(colour, 3));
  g.setIndex(new THREE.BufferAttribute(idx, 1));
  g.computeVertexNormals();
  return g;
}
