// Every ship's drawn plating as bare triangles in her own frame, for measuring
// her bridge and her searchlight platforms on (see measure.mjs).
//
//   node --max-old-space-size=5000 build/bridges/dump.mjs <dir> <k>/<n> [ship ...]
//
// <dir>/<ship>.bin: Float32 x, y, z, nine a triangle: her hull and upperworks
// first, then what trains (her mountings); <ship>.json says where one ends.
import { writeFileSync } from 'node:fs';
import * as THREE from '../../vendor/three.module.js';
import { buildShip, loadShips } from '../../client/js/render/ships.js';
import { SHIP_CLASSES, SHIP_ORDER } from '../../shared/ships.js';

const [dir, slice, ...only] = process.argv.slice(2);
const [k, n] = slice.split('/').map(Number);
const ids = (only.length ? only : [...new Set([...SHIP_ORDER, ...Object.keys(SHIP_CLASSES)])]).filter((_, i) => i % n === k);
const v = new THREE.Vector3();
for (const id of ids) {
  await loadShips([id]);
  const built = buildShip(id);
  const g = built.group;
  g.updateMatrixWorld(true);
  const skip = new Set();
  g.traverse((o) => { const u = o.userData || {}; if (u.wings || u.aero) skip.add(o); });
  for (const c of g.userData.catapults || []) if (c.plane) skip.add(c.plane);
  const hull = [], guns = [];
  const walk = (o, gun) => {
    if (o.visible === false || skip.has(o)) return;
    if (o.userData.mounting) gun = true;
    if (o.isMesh && o.geometry?.attributes.position && o.userData.mergeKey !== 'in' && o.name !== 'cards') {
      const mats = Array.isArray(o.material) ? o.material : [o.material];
      if (!mats.every((q) => q.transparent || q.alphaTest > 0 || q.visible === false)) {
        const p = o.geometry.attributes.position, ix = o.geometry.index, out = gun ? guns : hull;
        const N = ix ? ix.count : p.count;
        for (let i = 0; i < N; i++) {
          v.fromBufferAttribute(p, ix ? ix.getX(i) : i).applyMatrix4(o.matrixWorld);
          out.push(v.x, v.y, v.z);
        }
      }
    }
    for (const c of o.children) walk(c, gun);
  };
  walk(g, false);
  const all = new Float32Array(hull.length + guns.length);
  all.set(hull); all.set(guns, hull.length);
  writeFileSync(`${dir}/${id}.bin`, all);
  writeFileSync(`${dir}/${id}.json`, JSON.stringify({ hull: hull.length / 9, guns: guns.length / 9 }));
  console.log(id, hull.length / 9, guns.length / 9);
}
