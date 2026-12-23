// A mesh's triangles filed in blocks of a few metres, each a mesh of its own over the
// same corners, so a ray asks only the blocks it passes: the same triangles and the same
// answers, many times sooner. Used by survey-arcs.mjs and the tests.
import * as THREE from '../vendor/three.module.js';

/** The mesh as a list of blocks `size` metres a side, or itself alone where that gains nothing. */
export function fileMesh(o, size = 4) {
  const { index, attributes: { position: P } } = o.geometry;
  const n = index ? index.count : P.count;
  if (o.isInstancedMesh || o.isSkinnedMesh || o.geometry.groups.length > 1 || n < 3000) return [o];
  const cells = new Map(), q = new THREE.Vector3();
  for (let t = 0; t + 2 < n; t += 3) {
    const v = [t, t + 1, t + 2].map((k) => (index ? index.getX(k) : k));
    const key = [P.getX(v[0]), P.getY(v[0]), P.getZ(v[0])].map((c) => Math.floor(c / size)).join();
    if (!cells.has(key)) cells.set(key, []);
    cells.get(key).push(...v);
  }
  return [...cells.values()].map((list) => {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', P);
    geo.setIndex(list);
    geo.boundingBox = new THREE.Box3();
    for (const v of list) geo.boundingBox.expandByPoint(q.fromBufferAttribute(P, v));
    geo.boundingSphere = geo.boundingBox.getBoundingSphere(new THREE.Sphere());
    const m = new THREE.Mesh(geo, o.material);
    m.matrixAutoUpdate = false;
    m.matrixWorld.copy(o.matrixWorld);
    return m;
  });
}
