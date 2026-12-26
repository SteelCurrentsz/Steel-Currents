// A bulkhead across a ship's hull where two sections of her model's plating
// meet.
//
// Some of the owner's models draw a hull in sections -- forward of the
// citadel, the citadel, the bulges over it -- butted together at a station,
// and not welded: the two edges do not follow the same line, so at the
// station one section stands a few centimetres to a third of a metre proud
// of the other, and between them there is a slit the sea and the sky show
// through. A plate across her at the station, cut to her own lines and
// painted as her shell is -- red under the waterline, the black of her boot
// topping, her grey over it -- closes the step and the slit: what is seen
// through it is her side, not the far side of her.
//
// `zs`: the stations, in her metres. `paint`: { bottom, boot, side } colours.
import * as THREE from '../../../vendor/three.module.js';

/** Her waterline band: the boot topping runs from here up to `BOOT`. */
const WATER = -0.02, BOOT = 0.6;

export function seamPlates(g, { LOA, keelY, deckOver, shellAt }, zs, paint, { inset = 0.01, step = 0.2, reach = 0.6 } = {}) {
  const mats = {};
  const mat = (k) => mats[k] || (mats[k] = new THREE.MeshLambertMaterial({ color: paint[k], side: THREE.DoubleSide }));
  for (const z of zs) {
    const t = (2 * z) / LOA;
    const y0 = keelY(t) + 0.02, y1 = deckOver(t) - 0.05;
    if (!(y1 > y0)) continue;
    // Her bands: under the waterline, the boot topping, and her side over it.
    for (const [k, lo, hi] of [['bottom', y0, WATER], ['boot', WATER, BOOT], ['side', BOOT, y1]]) {
      const a = Math.max(y0, lo), b = Math.min(y1, hi);
      if (!(b > a)) continue;
      const ys = [];
      for (let y = a; y < b; y += step) ys.push(y);
      ys.push(b);
      // Out to the wider of the two sections: her lines are measured a metre
      // apart along her, and at the station itself they split the difference.
      const tf = (2 * (z + reach)) / LOA, ta = (2 * (z - reach)) / LOA;
      const half = (y) => Math.max(0, Math.max(shellAt(t, y), shellAt(tf, y), shellAt(ta, y)) - inset);
      const pts = [...ys.map((y) => new THREE.Vector2(half(y), y)), ...ys.slice().reverse().map((y) => new THREE.Vector2(-half(y), y))];
      const m = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(pts)), mat(k));
      m.position.z = z;
      m.name = 'seam';
      g.add(m);
      // Counted on her, for the checks: her static meshes are merged after.
      g.userData.seams = (g.userData.seams || 0) + 1;
    }
  }
}

/** A rod from `a` to `b` ([x, y, z], her metres): a lift or a stay the model drew flat. */
export function rod(g, mat, a, b, r = 0.03) {
  const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b);
  const len = A.distanceTo(B);
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, 6), mat);
  m.position.copy(A).add(B).multiplyScalar(0.5);
  m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize());
  g.add(m);
  return m;
}
