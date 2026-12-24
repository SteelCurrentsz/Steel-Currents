// How far out each gun's muzzles stand on the ship as she is drawn, against
// what her class says (`reach`, `my`: where a shell appears).
//   node build/muzzle-reach.mjs [k/n] [ship...]      lists those out by OFF (0.4 m)
import * as THREE from 'three';
import { buildShip, loadShips } from '../client/js/render/ships.js';
import { muzzleWorld } from '../client/js/render/mounts.js';
import { SHIP_CLASSES } from '../shared/ships.js';

const args = process.argv.slice(2);
const [k, n] = (/^\d+\/\d+$/.test(args[0] || '') ? args.shift() : '0/1').split('/').map(Number);
const OFF = +process.env.OFF || 0.4;
const ids = args.length ? args : Object.keys(SHIP_CLASSES).filter((i) => !SHIP_CLASSES[i].monster);
const V = new THREE.Vector3(), O = new THREE.Vector3();
for (const [q, id] of ids.entries()) {
  if (q % n !== k) continue;
  const cls = SHIP_CLASSES[id];
  await loadShips([id]);
  const b = buildShip(id);
  b.group.updateMatrixWorld(true);
  for (const [list, specs, bat, what] of [
    [b.turrets, cls.turrets, cls.gun, 'main'],
    [b.secMounts, cls.secondary ? cls.secondary.mounts : [], cls.secondary, 'sec'],
  ]) {
    if (!list || !bat || !specs) continue;
    if (list.length !== specs.length) { console.log(id, what, `${list.length} drawn, ${specs.length} listed`); continue; }
    list.forEach((m, i) => {
      const N = m.userData.muzzles?.length;
      if (!N) { console.log(id, what, i, 'no muzzles'); return; }
      if (m.userData.gunNode && m.userData.gunNode !== m) { m.userData.gunNode.rotation.x = 0; m.updateMatrixWorld(true); }  // laid level
      O.setFromMatrixPosition(m.matrixWorld);
      let out = 0, up = 0;
      for (let g = 0; g < N; g++) { muzzleWorld(m, g, V); out += Math.hypot(V.x - O.x, V.z - O.z); up += V.y; }
      out /= N; up /= N;
      const reach = specs[i].reach || bat.reach, my = specs[i].my;
      if (Math.abs(out - reach) > OFF || !(Math.abs(up - my) <= OFF)) {
        console.log(id, what, i, `reach ${reach} drawn ${out.toFixed(2)}, my ${my} drawn ${up.toFixed(2)}`);
      }
      const guns = specs[i].guns || bat.guns;
      if (guns && guns !== N) console.log(id, what, i, `guns ${guns} drawn ${N}`);
    });
  }
}
console.log('done');
