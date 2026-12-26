// The UP's aerial mines coming down: the "Unrotated Projectile" of 1940-41,
// HMS Hood's anti-aircraft rockets. Each 7-inch rocket threw out, at the top
// of its climb, a small mine on a parachute with four hundred feet of thin
// steel wire hanging under it and a second, smaller parachute at the wire's
// foot to keep it hanging straight. An aeroplane that flew into the wire
// dragged the mine down onto herself and it went off. A salvo of twenty laid
// a curtain of them across her path, sinking at a dozen feet a second.
//
// Drawn as they are, a little bigger so they can be seen at all from a ship:
// the canopy in panels of white and khaki silk, its rigging lines down to the
// mine, the mine, the wire and the drogue at its foot. One draw for every
// canopy, one for every mine and drogue, one for every line.

import * as THREE from '../../../vendor/three.module.js';

/** How much bigger than real they are drawn, so a curtain shows from a bridge. */
const DRAWN = 2.2;
const LINES = 12;

/** A parachute canopy of radius 1 (crown at y 0.42, skirt at y 0), panelled. */
function canopyGeometry(gores = 12) {
  const prof = [];
  for (let i = 0; i <= 8; i++) {
    const a = (i / 8) * (Math.PI / 2) * 0.92;
    prof.push(new THREE.Vector2(Math.max(0.02, Math.sin(a)), 0.42 * Math.cos(a)));
  }
  prof.reverse();
  const geo = new THREE.LatheGeometry(prof, gores * 2).toNonIndexed();
  // The panels: every other one white, the rest khaki; the skirt scalloped
  // between the rigging lines by pulling its edge up between them.
  const p = geo.attributes.position;
  const col = new Float32Array(p.count * 3);
  const white = new THREE.Color(0xe9e6dc), khaki = new THREE.Color(0xa59a78);
  for (let i = 0; i < p.count; i += 3) {
    const cx = (p.getX(i) + p.getX(i + 1) + p.getX(i + 2)) / 3;
    const cz = (p.getZ(i) + p.getZ(i + 1) + p.getZ(i + 2)) / 3;
    const k = Math.floor(((Math.atan2(cz, cx) + Math.PI) / (Math.PI * 2)) * gores) % 2;
    const c = k ? white : khaki;
    for (let j = 0; j < 3; j++) col.set([c.r, c.g, c.b], (i + j) * 3);
  }
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    const r = Math.hypot(x, z);
    if (r > 0.8) {
      const a = Math.atan2(z, x) * gores;
      p.setY(i, y + 0.06 * (r - 0.8) / 0.2 * (0.5 - 0.5 * Math.cos(a)));
    }
  }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  geo.computeVertexNormals();
  return geo;
}

/** The mine: a small steel canister, a little over a foot long. */
function mineGeometry() {
  const prof = [[0, 0], [0.065, 0], [0.075, 0.02], [0.075, 0.30], [0.06, 0.34], [0.02, 0.36], [0, 0.36]]
    .map(([r, y]) => new THREE.Vector2(r, y));
  const g = new THREE.LatheGeometry(prof, 12);
  g.translate(0, -0.36, 0);
  return g;
}

const yaw0 = (i, t) => i * 0.9 + t * 0.2;

export class AirMines {
  constructor(scene, max = 480) {
    this.max = max;
    this.time = 0;
    const silk = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide });
    this.canopies = new THREE.InstancedMesh(canopyGeometry(), silk, max);
    // The drogue: a little canopy at the wire's foot, the wire made fast to
    // its crown.
    this.drogues = new THREE.InstancedMesh(canopyGeometry(8), silk, max);
    this.mines = new THREE.InstancedMesh(mineGeometry(), new THREE.MeshLambertMaterial({ color: 0x4a4f48 }), max);
    for (const m of [this.canopies, this.drogues, this.mines]) {
      m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      m.frustumCulled = false;
      m.count = 0;
      scene.add(m);
    }
    // The rigging lines and the wire, as lines.
    const per = (LINES + 1) * 2;
    this.linePos = new Float32Array(max * per * 3);
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(this.linePos, 3).setUsage(THREE.DynamicDrawUsage));
    geo.setDrawRange(0, 0);
    this.lineGeo = geo;
    this.lines = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({
      color: 0x3b3d3c, transparent: true, opacity: 0.75, depthWrite: false,
    }));
    this.lines.frustumCulled = false;
    scene.add(this.lines);
    this.dummy = new THREE.Object3D();
  }

  /**
   * Every mine where it is: `list` is [{ i, x, y, z, wire }], the mine's
   * position (top of its wire) in metres, interpolated.
   */
  update(dt, list) {
    this.time += dt;
    const d = this.dummy;
    const L = this.linePos;
    let n = 0, k = 0;
    for (const m of list) {
      if (n >= this.max) break;
      const s = DRAWN;
      // It swings under its canopy, slowly.
      const sw = 0.12 * Math.sin(this.time * 1.3 + m.i * 1.7), sw2 = 0.12 * Math.cos(this.time * 1.1 + m.i);
      const top = 1.25 * s;
      const cx = m.x + Math.sin(sw) * top, cy = m.y + top * Math.cos(sw) * Math.cos(sw2), cz = m.z + Math.sin(sw2) * top;
      d.position.set(cx, cy, cz);
      d.rotation.set(sw2, yaw0(m.i, this.time), -sw);
      d.scale.setScalar(0.9 * s);
      d.updateMatrix();
      this.canopies.setMatrixAt(n, d.matrix);
      d.position.set(m.x, m.y, m.z);
      d.rotation.set(sw2, m.i, -sw);
      d.scale.setScalar(s);
      d.updateMatrix();
      this.mines.setMatrixAt(n, d.matrix);
      // The drogue at the wire's foot, the wire trailing a little in the wind
      // it falls through.
      const fx = m.x + 0.8 * Math.sin(this.time * 0.4 + m.i), fz = m.z + 0.8 * Math.cos(this.time * 0.37 + m.i);
      const fy = m.y - m.wire;
      d.position.set(fx, fy, fz);
      d.rotation.set(0, m.i * 1.3, 0);
      d.scale.setScalar(0.35 * s);
      d.updateMatrix();
      this.drogues.setMatrixAt(n, d.matrix);
      // The rigging lines, from the skirt's points between its gores (turned
      // with the canopy, as a turn about the upright of yaw moves a point at
      // bearing a to a - yaw) to the mine.
      const R = 0.9 * s;
      const yaw = yaw0(m.i, this.time);
      for (let j = 0; j < LINES; j++) {
        const a = (j / LINES) * Math.PI * 2 - yaw;
        L[k++] = cx + Math.cos(a) * R; L[k++] = cy + 0.05 * 0.9 * s; L[k++] = cz + Math.sin(a) * R;
        L[k++] = m.x; L[k++] = m.y; L[k++] = m.z;
      }
      // And the wire.
      L[k++] = m.x; L[k++] = m.y - 0.36 * s; L[k++] = m.z;
      L[k++] = fx; L[k++] = fy + 0.42 * 0.35 * s; L[k++] = fz;
      n++;
    }
    for (const m of [this.canopies, this.drogues, this.mines]) {
      m.count = n;
      if (n) m.instanceMatrix.needsUpdate = true;
    }
    this.lineGeo.setDrawRange(0, k / 3);
    if (k) {
      const a = this.lineGeo.attributes.position;
      a.clearUpdateRanges();
      a.addUpdateRange(0, k);
      a.needsUpdate = true;
    }
  }
}
