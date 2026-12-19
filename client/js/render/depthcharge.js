// The depth charges in the water.
//
// A Mk 6 is a steel drum: eighteen inches across, twenty-eight long, six
// hundred pounds of it with three hundred of TNT inside, and a hydrostatic
// pistol in one end. It is not a weapon that is aimed and it does not steer.
// It goes over the stern or out of a K-gun, hits the water flat, and then
// falls -- and the whole of the attack is the eleven seconds it spends
// falling.
//
// Which is why it is worth drawing at all. From the bridge you see the splash
// and nothing else; from under the water, which is where the camera goes when
// a submarine is being fought, you watch eight drums come down out of the
// light above you, and that is the single most frightening thing in the game.
// So: the drum itself, drawn where it actually is, with the string of bubbles
// it drags down behind it.

import * as THREE from '../../../vendor/three.module.js';
import { rocketGeometry, asWeaponGeometry } from './rockets.js';

/**
 * The drum: a Mk 6/7, standing on its end as it falls. Rolled rims at both
 * ends (the drum's chimes), the ends dished in, the hydrostatic pistol's boss
 * and its depth-setting dial in the middle of one, the booster's cover plate
 * in the other, and a lifting band round its middle. Pointing down +Z, as the
 * rockets are, to be laid on its side or end by the caller.
 */
function drumGeometry() {
  const R = 0.229, H = 0.355;
  const P = (hex) => ({ color: new THREE.Color(hex) });
  const lathe = (pts, seg = 20) => {
    const g = new THREE.LatheGeometry(pts.map(([z, r]) => new THREE.Vector2(r, z)), seg);
    g.rotateX(Math.PI / 2);
    return g;
  };
  const SHELL = [
    [-H + 0.02, 0], [-H + 0.02, R - 0.03], [-H, R - 0.012], [-H, R + 0.008], [-H + 0.02, R + 0.008],
    [-H + 0.03, R], [H - 0.03, R], [H - 0.02, R + 0.008], [H, R + 0.008], [H, R - 0.012],
    [H - 0.02, R - 0.03], [H - 0.02, 0],
  ];
  const pieces = [[lathe(SHELL), P(0x2b3138)]];
  // The lifting band and the two seams either side of it.
  for (const [z, w] of [[0, 0.05], [-0.13, 0.012], [0.13, 0.012]]) {
    const g = new THREE.CylinderGeometry(R + 0.004, R + 0.004, w, 20);
    g.rotateX(Math.PI / 2);
    g.translate(0, 0, z);
    pieces.push([g, P(z ? 0x252a30 : 0x3a4048)]);
  }
  // The pistol: a round boss, and the dial on its face.
  const boss = new THREE.CylinderGeometry(0.07, 0.08, 0.05, 16);
  boss.rotateX(Math.PI / 2);
  boss.translate(0, 0, H - 0.005);
  pieces.push([boss, P(0x5a5f63)]);
  const dial = new THREE.CylinderGeometry(0.045, 0.045, 0.012, 14);
  dial.rotateX(Math.PI / 2);
  dial.translate(0, 0, H + 0.025);
  pieces.push([dial, P(0x8f7638)]);
  // The booster's cover, flush in the other end.
  const cover = new THREE.CylinderGeometry(0.09, 0.09, 0.012, 16);
  cover.rotateX(Math.PI / 2);
  cover.translate(0, 0, -H + 0.016);
  pieces.push([cover, P(0x3a4048)]);
  return rocketGeometry(pieces);
}

export class DepthCharges {
  constructor(scene, max = 128) {
    this.max = max;
    const mat = new THREE.MeshLambertMaterial({ vertexColors: true });
    // One batch a kind: the drum, a Hedgehog's bomb, an RBU's.
    this.kinds = {};
    for (const [k, geo] of [['dc', drumGeometry()], ['hh', asWeaponGeometry('hh')], ['rbu', asWeaponGeometry('rbu')]]) {
      const mesh = new THREE.InstancedMesh(geo, mat, max);
      mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      mesh.frustumCulled = false;
      mesh.count = 0;
      scene.add(mesh);
      this.kinds[k] = { mesh, n: 0 };
    }
    this.mesh = this.kinds.dc.mesh;
    // The bubbles: a short column of them standing above each charge, which is
    // the air that went down with it coming back up.
    const bub = new THREE.MeshBasicMaterial({
      color: 0xdff0f6, transparent: true, opacity: 0.4, depthWrite: false,
    });
    this.bubbles = new THREE.InstancedMesh(
      new THREE.SphereGeometry(0.16, 6, 4), bub, max * 4);
    this.bubbles.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    this.bubbles.frustumCulled = false;
    this.bubbles.count = 0;
    scene.add(this.bubbles);
    this.dummy = new THREE.Object3D();
    // Tipped first, then turned about the upright: a bomb going down nose
    // first stays nose down whichever way it is turned.
    this.dummy.rotation.order = 'YXZ';
    this.spin = 0;
  }

  /**
   * Put every charge in the water where it is.
   *
   * `list` is the wire's, interpolated: world position with `y` negative,
   * because a depth charge is only ever under the surface, and `k` what it
   * is ('hh', 'rbu', or a drum).
   */
  update(dt, list) {
    this.spin += dt;
    const d = this.dummy;
    for (const k in this.kinds) this.kinds[k].n = 0;
    let b = 0;
    for (const c of list) {
      const B = this.kinds[c.k] || this.kinds.dc;
      if (B.n >= this.max) continue;
      d.position.set(c.x, c.y, c.z);
      if (B === this.kinds.dc) {
        // A drum goes down tumbling, slowly, end over end and round.
        d.rotation.set(Math.PI / 2 + 0.9 * Math.sin(this.spin * 1.1 + c.i), this.spin * 0.9 + c.i, 0.3 * Math.sin(this.spin * 0.7 + c.i * 2));
      } else {
        // A bomb with a tail goes down nose first, swaying a little on it.
        d.rotation.set(Math.PI / 2 + 0.08 * Math.sin(this.spin * 2.3 + c.i), c.i * 0.7,
          0.08 * Math.cos(this.spin * 1.9 + c.i * 1.3));
      }
      d.scale.setScalar(1);
      d.updateMatrix();
      B.mesh.setMatrixAt(B.n++, d.matrix);
      for (let k = 0; k < 4; k++) {
        if (b >= this.max * 4) break;
        const up = ((this.spin * 2.4 + k * 0.9 + c.i) % 3.6);
        d.position.set(
          c.x + Math.sin(k * 2.1 + c.i) * 0.5 * (B === this.kinds.dc ? 1 : 0.4),
          c.y + up + (B === this.kinds.dc ? 0 : 0.6),
          c.z + Math.cos(k * 2.1 + c.i) * 0.5 * (B === this.kinds.dc ? 1 : 0.4),
        );
        d.rotation.set(0, 0, 0);
        d.scale.setScalar(0.6 + up * 0.22);
        d.updateMatrix();
        this.bubbles.setMatrixAt(b, d.matrix);
        b++;
      }
    }
    for (const k in this.kinds) {
      const B = this.kinds[k];
      B.mesh.count = B.n;
      if (B.n) B.mesh.instanceMatrix.needsUpdate = true;
    }
    this.bubbles.count = b;
    if (b) this.bubbles.instanceMatrix.needsUpdate = true;
  }
}
