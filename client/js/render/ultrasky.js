// Lightning you can see, in every graphics mode. (What else Ultra Graphics once
// hung in the sky is every mode's now: see cloudsky.js.)
import * as THREE from '../../../vendor/three.module.js';

/**
 * Lightning you can see: a forked bolt from the cloud base to the sea, a few
 * miles off, on a bearing of its own each strike. Drawn as ribbons turned to
 * the eye, far past white, so the bloom flares round them. Lives as long as
 * the flash the weather already lights the battle with (weather.js).
 */
export class Bolts {
  constructor(scene) {
    this.scene = scene;
    this.mat = new THREE.MeshBasicMaterial({
      color: new THREE.Color(14, 16, 22), transparent: true, opacity: 0,
      depthWrite: false, fog: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    });
    this.mesh = null;
    this.last = 0;
  }

  /** A new bolt, seen from `eye`, somewhere in front of it if `look` is given. */
  strike(eye, look = null) {
    if (this.mesh) { this.scene.remove(this.mesh); this.mesh.geometry.dispose(); }
    // Mostly where the captain is looking: lightning behind him is only the
    // flash, which the weather already gives.
    const ahead = look ? Math.atan2(look.x, look.z) : Math.random() * Math.PI * 2;
    const bearing = ahead + (Math.random() - 0.5) * (look && Math.random() < 0.75 ? 1.1 : Math.PI * 2);
    const range = 2500 + Math.random() * 5000;
    const x0 = eye.x + Math.sin(bearing) * range;
    const z0 = eye.z + Math.cos(bearing) * range;
    // Turned square to the eye, so a ribbon has width from here.
    const side = new THREE.Vector3(Math.cos(bearing), 0, -Math.sin(bearing));
    const pos = [];
    const ribbon = (pts, w) => {
      for (let i = 0; i + 1 < pts.length; i++) {
        const a = pts[i], b = pts[i + 1];
        const wa = w * (1 - (i / pts.length) * 0.4), wb = w * (1 - ((i + 1) / pts.length) * 0.4);
        const a0 = a.clone().addScaledVector(side, -wa), a1 = a.clone().addScaledVector(side, wa);
        const b0 = b.clone().addScaledVector(side, -wb), b1 = b.clone().addScaledVector(side, wb);
        pos.push(...a0.toArray(), ...a1.toArray(), ...b1.toArray(), ...a0.toArray(), ...b1.toArray(), ...b0.toArray());
      }
    };
    // The main channel: down from the cloud in jagged steps.
    const top = 1400 + Math.random() * 500;
    const main = [];
    let p = new THREE.Vector3(x0, top, z0);
    main.push(p.clone());
    const steps = 22;
    for (let i = 1; i <= steps; i++) {
      p = p.clone();
      p.y = top * (1 - i / steps);
      p.addScaledVector(side, (Math.random() - 0.5) * 140);
      main.push(p.clone());
    }
    const width = 2.2 + range / 1800;
    ribbon(main, width);
    // And a few forks off it that die out in the air.
    for (let f = 0; f < 3; f++) {
      const from = 3 + Math.floor(Math.random() * 10);
      let q = main[from].clone();
      const dir = Math.random() < 0.5 ? -1 : 1;
      const fork = [q.clone()];
      for (let i = 0; i < 6 + Math.random() * 5; i++) {
        q = q.clone();
        q.y -= 40 + Math.random() * 60;
        q.addScaledVector(side, dir * (30 + Math.random() * 70));
        fork.push(q.clone());
      }
      ribbon(fork, width * 0.45);
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 19;
    this.scene.add(this.mesh);
  }

  /** `bolt` is the weather's strike clock: 1 when it goes, running down to 0. */
  update(bolt, eye, look = null) {
    if (bolt > this.last + 0.5) this.strike(eye, look);
    this.last = bolt;
    // On for the first hard flash and the softer second one, as the light is.
    const t = bolt;
    const on = t > 0 ? Math.exp(-(1 - t) * 7.0) + 0.6 * Math.exp(-Math.abs(t - 0.72) * 22.0) : 0;
    this.mat.opacity = Math.min(1, on);
    if (this.mesh) this.mesh.visible = on > 0.01;
  }

  dispose() {
    if (this.mesh) { this.scene.remove(this.mesh); this.mesh.geometry.dispose(); }
    this.mat.dispose();
  }
}
