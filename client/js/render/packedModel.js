// A model packed as the owner's 51 cm twin turret is (shikishimaGun.data.js,
// written by build/prepare-shikishima-gun.mjs): every face of it as it came,
// painted at its corners, in pieces -- each meshopt-compressed, as glTF packs
// one (EXT_meshopt_compression), with a coarser cut of it for far off.
//
// It answers as a skin does (skin.js): frame(key), meshes(key), scale and
// ready(), so krissShip.js's dressSkin hangs it on a mounting as it hangs her
// own model's pieces.
import * as THREE from '../../../vendor/three.module.js';
import { MeshoptDecoder } from '../../../vendor/meshopt_decoder.module.js';

await MeshoptDecoder.ready;

const bytes = (b64) => {
  const s = atob(b64), out = new Uint8Array(s.length);
  for (let i = 0; i < s.length; i++) out[i] = s.charCodeAt(i);
  return out;
};
// Paint as it was baked (sRGB) to the light three draws in.
const LINEAR = new Float32Array(256);
for (let i = 0; i < 256; i++) { const c = i / 255; LINEAR[i] = c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; }

/**
 * @param S       the data module: GROUPS, PACKS, and GUN.lodFar
 * @param opts    { far: metres beyond which the coarser cut is drawn (seen
 *                through a 33 degree lens; a narrower one brings it nearer),
 *                shininess, specular }
 */
export function packedModel(S, { far = S.GUN?.lodFar ?? 150, shininess = 18, specular = 0x262a2e } = {}) {
  const byKey = new Map();
  S.GROUPS.forEach((g, i) => byKey.set(g.key, i));
  const geos = new Map();
  function geometry(p) {
    if (geos.has(p)) return geos.get(p);
    const { nv, ni, nl, lo, hi } = p;
    const q = new Uint16Array(nv * 4), n8 = new Int8Array(nv * 4), c8 = new Uint8Array(nv * 4);
    MeshoptDecoder.decodeVertexBuffer(new Uint8Array(q.buffer), nv, 8, bytes(p.p));
    MeshoptDecoder.decodeVertexBuffer(new Uint8Array(n8.buffer), nv, 4, bytes(p.n), 'OCTAHEDRAL');
    MeshoptDecoder.decodeVertexBuffer(c8, nv, 4, bytes(p.c));
    const idx = new Uint32Array(ni + nl);
    MeshoptDecoder.decodeIndexBuffer(new Uint8Array(idx.buffer, 0, ni * 4), ni, 4, bytes(p.i));
    MeshoptDecoder.decodeIndexBuffer(new Uint8Array(idx.buffer, ni * 4, nl * 4), nl, 4, bytes(p.l));
    const pos = new Float32Array(nv * 3), nor = new Float32Array(nv * 3), col = new Float32Array(nv * 3);
    const k = [0, 1, 2].map((c) => (hi[c] - lo[c]) / 65535);
    for (let i = 0; i < nv; i++) {
      const x = n8[i * 4] / 127, y = n8[i * 4 + 1] / 127, z = n8[i * 4 + 2] / 127, l = Math.hypot(x, y, z) || 1;
      for (let c = 0; c < 3; c++) {
        pos[i * 3 + c] = lo[c] + q[i * 4 + c] * k[c];
        col[i * 3 + c] = LINEAR[c8[i * 4 + c]];
      }
      nor[i * 3] = x / l; nor[i * 3 + 1] = y / l; nor[i * 3 + 2] = z / l;
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
    geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
    geo.setIndex(new THREE.BufferAttribute(idx, 1));
    geo.setDrawRange(0, ni);
    geo.computeBoundingBox();
    geo.computeBoundingSphere();
    geo.userData.near = [0, ni];
    geo.userData.far = [ni, nl];
    geos.set(p, geo);
    return geo;
  }
  const material = new THREE.MeshPhongMaterial({ vertexColors: true, specular, shininess });
  material.name = 'packed';
  material.userData.skin = true;
  // Its own paint: not to be swapped for a painted surface (see dressShip).
  material.userData.painted = true;

  // Near or far: by how far off the camera is, through how wide a lens. Its
  // shadow is cast by the coarser cut.
  const at = new THREE.Vector3(), eye = new THREE.Vector3();
  const LENS = Math.tan((33 * Math.PI) / 360);
  function lod(renderer, scene, camera, geo) {
    at.setFromMatrixPosition(this.matrixWorld);
    eye.setFromMatrixPosition(camera.matrixWorld);
    let d = at.distanceTo(eye);
    if (camera.isPerspectiveCamera) d *= Math.tan((camera.getEffectiveFOV() * Math.PI) / 360) / LENS;
    const [s, n] = d > far ? geo.userData.far : geo.userData.near;
    geo.setDrawRange(s, n);
  }
  function shadow(renderer, scene, camera, shadowCamera, geo) {
    geo.setDrawRange(...geo.userData.far);
  }

  const frame = (key) => (byKey.has(key) ? S.GROUPS[byKey.get(key)] : null);
  function meshes(key) {
    const g = byKey.get(key);
    if (g === undefined) return [];
    return S.PACKS.filter((p) => p.g === g).map((p) => {
      const m = new THREE.Mesh(geometry(p), material);
      m.name = `skin:${key}`;
      m.onBeforeRender = lod;
      m.onBeforeShadow = shadow;
      return m;
    });
  }
  return { frame, meshes, scale: 1, has: (key) => byKey.has(key), ready: () => Promise.resolve() };
}
