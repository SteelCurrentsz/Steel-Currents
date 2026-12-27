// The heavy squadrons, over the battle.
//
// Built the way the carrier flights are built and for the same reason: one
// welded geometry per type, drawn as an instanced batch, so a sky with six
// formations of four-engined bombers in it costs the same handful of draw
// calls as a sky with one. What is different is that a heavy is thirty metres
// across and flies in a vic of three, so the batch is small and the spacing is
// a bomber's spacing rather than a fighter's.
//
// The models are the same models the bomber yard looks at -- her own span, her
// own engines, her own turrets -- with her structure left out: the inside of
// her is a group that only the cutaway raises, and `weld` skips anything that
// is not being shown.

import * as THREE from '../../../vendor/three.module.js';
import { cutBySight } from './ordnanceKit.js';
import { sendUsed } from './sent.js';
import { heavyBomber, heavyIsReady } from './planekit.js';
import { heavyAfar } from './kitHeavy.js';
import {
  weld, HoleField, holeRows, segment, refineSegs, segGone, centroidOf,
} from './planes.js';
import { VIC } from '../../../shared/formation.js';

// Where each machine of a vic flies, in her leader's own frame: see
// shared/formation.js, which the simulation reads too.

/**
 * Which piece of a heavy a point of her model is in: her tail unit, the outer
 * panel of each wing (outboard of her outer engines), each wing inboard of
 * that with its engines, and her fuselage -- split again by refineSegs into
 * her two tailplane halves, her fin, and her fuselage aft of the wing. So a
 * heavy can lose any of them, one machine at a time.
 */
function heavySegOf(geo) {
  geo.computeBoundingBox();
  const box = geo.boundingBox;
  const half = Math.max(Math.abs(box.min.x), Math.abs(box.max.x)) || 1;
  const len = (box.max.z - box.min.z) || 1;
  const tailZ = box.min.z + len * 0.2;
  // Her fuselage's breadth, off her nose: ahead of her wing nothing is out
  // there but fuselage (and on a few, the front of an engine, kept out by
  // looking no further out than a quarter of her half-span).
  const pos = geo.attributes.position;
  let w = 0;
  for (let i = 0; i < pos.count; i++) {
    if (pos.getZ(i) < box.max.z - len * 0.12) continue;
    const ax = Math.abs(pos.getX(i));
    if (ax < half * 0.25 && ax > w) w = ax;
  }
  const bodyW = Math.min(half * 0.2, Math.max(half * 0.05, w * 1.1));
  const outer = half * 0.56;
  return (x, y, z) => {
    const ax = Math.abs(x);
    // Her tail unit, tailplane tips and all: nothing of her wing reaches
    // that far aft that far in.
    if (z < tailZ && ax < half * 0.62) return 'tail';
    if (ax > outer) return x > 0 ? 'wingOutR' : 'wingOutL';
    if (ax > bodyW) return x > 0 ? 'wingInR' : 'wingInL';
    return 'body';
  };
}

// Under this many pixels a metre she is drawn coarse: the same as the carrier aircraft (planes.js).
const FAR_PX = 4.5;

export class Heavies {
  constructor(scene, max = 27) {
    this.scene = scene;
    this.max = max;
    this.batches = new Map();
    this.dummy = new THREE.Object3D();
    this.dummy.rotation.order = 'YXZ';
    this.props = [];
    this.spin = 0;
    // Scratch, so a sky with nine formations in it does not allocate a
    // hundred matrices a frame.
    this.pm = new THREE.Matrix4();
    this.sp = new THREE.Matrix4();
    this.axis = new THREE.Vector3(0, 0, 1);
    this.lastM = new THREE.Matrix4();
    // Each station's matrix from the last `add`, and which were drawn: for
    // the pieces thrown off a machine where she is.
    this.stM = VIC.map(() => new THREE.Matrix4());
    this.stSeen = 0;
    // What the fighters and the flak have made of her skin, in one batch.
    this.holes = new HoleField(scene);
  }

  /**
   * The welded model of one type, built the first time she is asked for.
   *
   * Not at boot: five four-engined bombers is a good deal of geometry to build
   * for a battle that may have no heavies in it at all, and the ones that are
   * in it are known the moment the first snapshot arrives.
   */
  batch(kind) {
    let b = this.batches.get(kind);
    // A stand-in, built before her own model was in: thrown away and built
    // again now that it is.
    if (b && b.stub && heavyIsReady(kind)) { this.drop(b); this.batches.delete(kind); b = null; }
    if (b) return b;
    const g = heavyBomber(kind);
    // Her crew stay out of it: at a formation's range a man in a turret is
    // a pixel, and a dozen of them in every machine would be most of the
    // triangles in the sky.
    g.traverse((o) => { if (o.userData.airman) o.visible = false; });
    // Her airscrews turn, so they are lifted out and drawn as batches of their
    // own -- nothing welded into a body can move. The same trick the carrier
    // aircraft use; see `flightModels`.
    const discs = (g.userData.props || []).slice();
    const parts = discs.map((d) => {
      d.updateMatrixWorld(true);
      const at = new THREE.Vector3().setFromMatrixPosition(d.matrixWorld);
      const rot = new THREE.Quaternion().setFromRotationMatrix(d.matrixWorld);
      const base = new THREE.Matrix4().copy(d.matrixWorld).invert();
      const { geo, mats } = weld(d, base);
      d.parent.remove(d);
      return { at, rot, geo, mats };
    });
    // Her bay doors and the weapon in her bay, on a machine that is drawn
    // opening the one and letting go of the other (the B-29): lifted out the
    // same way, each about its own hinge or its own middle, so each machine
    // of the formation can have them where she has them.
    const trims = [];
    if (g.userData.liftTrims) {
      g.updateMatrixWorld(true);
      const lift = (node, kind, open = 0, idx = 0, sk = null) => {
        node.updateMatrixWorld(true);
        const at = new THREE.Vector3().setFromMatrixPosition(node.matrixWorld);
        const rot = new THREE.Quaternion().setFromRotationMatrix(node.matrixWorld);
        const base = new THREE.Matrix4().copy(node.matrixWorld).invert();
        // A bomb or a missile keeps its cuts for near and far; anything else is welded.
        const all = [];
        node.traverse((o) => { if (o.isMesh) all.push(o); });
        const round = all.length === 1 && all[0].geometry.userData.cuts && all[0].matrixWorld.equals(node.matrixWorld) ? all[0] : null;
        const { geo: tg, mats: tm } = round ? { geo: round.geometry, mats: round.material } : weld(node, base);
        node.parent.remove(node);
        const mesh = new THREE.InstancedMesh(tg, tm, this.max);
        if (round) cutBySight(mesh);
        mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
        mesh.frustumCulled = false;
        mesh.count = 0;
        this.scene.add(mesh);
        trims.push({ kind, at, rot, open, mesh, n: 0, idx, sk });
      };
      for (const d of g.userData.parts || []) lift(d.node, 'door', d.open);
      // A B-52's are her cruise missiles on her pylons, each its own, so they
      // can go one at a time.
      (g.userData.rack || []).forEach((cr, k) => lift(cr, g.userData.rackKind || 'bomb', 0, k));
      // An A-10's bombs and Mavericks, on every machine of the flight: each
      // carries her own load.
      for (const s of g.userData.stores || []) lift(s.node, 'store', 0, s.idx, s.sk);
    }
    const { geo, mats } = weld(g);
    // Cut into the pieces she can lose (see heavySegOf), each its own batch,
    // so a machine with her tail shot off is drawn without it and the tail is
    // drawn on its own, falling. Her skin is cut where she has been hit: see
    // HoleField.
    const segOf = refineSegs(heavySegOf(geo), geo.boundingBox);
    const holed = this.holes.material(mats);
    const segs = {};
    for (const [name, sg] of Object.entries(segment(geo, segOf))) {
      const m = new THREE.InstancedMesh(sg, holed, this.max);
      m.userData.holeRow = holeRows(m, this.max);
      m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      m.frustumCulled = false;
      m.count = 0;
      this.scene.add(m);
      segs[name] = { mesh: m, n: 0, center: centroidOf(sg) };
    }
    const mesh = (segs.body || Object.values(segs)[0]).mesh;
    for (const t of trims) t.seg = segOf(t.at.x, t.at.y, t.at.z);
    const props = parts.map((sp) => {
      const pm = new THREE.InstancedMesh(sp.geo, sp.mats, this.max);
      pm.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      pm.frustumCulled = false;
      pm.count = 0;
      this.scene.add(pm);
      return { spec: sp, mesh: pm, n: 0, seg: segOf(sp.at.x, sp.at.y, sp.at.z) };
    });
    // How many bombs hang in a machine's bay, for showing them go one by one.
    const sticks = trims.filter((q) => q.kind === 'stick').length;
    // Whole and coarse, for one far off with nothing wrong with her.
    const af = g.userData.stub ? null : heavyAfar(kind);
    let far = null;
    if (af) {
      const m = new THREE.InstancedMesh(af.geo, af.mat, this.max);
      m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      m.frustumCulled = false;
      m.count = 0;
      this.scene.add(m);
      far = { mesh: m, n: 0 };
    }
    b = { far, mesh, segs, probe: geo, props, trims, sticks, n: 0, stub: !!g.userData.stub };
    this.batches.set(kind, b);
    return b;
  }

  /** A batch done with: out of the scene and its geometry let go. */
  drop(b) {
    if (b.far) this.scene.remove(b.far.mesh);
    for (const m of [...Object.values(b.segs).map((q) => q.mesh), ...b.props.map((q) => q.mesh), ...b.trims.map((q) => q.mesh)]) {
      this.scene.remove(m);
      m.geometry.dispose();
    }
  }

  /**
   * Where a hole at `h` is on a heavy of this type, in her own frame: the same
   * ray her holes are cut by. Null when the ray finds no aeroplane.
   */
  pointOn(kind, h, span, out) {
    const at = this.holes.snap(kind, this.batch(kind).probe, h, span);
    return at ? out.copy(at.p) : null;
  }

  /**
   * A new frame: nothing is in the air until it has been added. `camera` is who is looking and `px`
   * how tall his picture is: far ones are drawn coarse for him.
   */
  begin(dt = 0, camera = null, px = 1080) {
    this.eye = camera ? (this.eye || new THREE.Vector3()).setFromMatrixPosition(camera.matrixWorld) : null;
    if (camera) this.farAt = px / (2 * Math.tan((camera.getEffectiveFOV() * Math.PI) / 360)) / FAR_PX;
    // The airscrews, wound on at the rate a cruising heavy turns hers.
    this.spin = (this.spin + dt * 22) % (Math.PI * 2);
    for (const b of this.batches.values()) {
      b.n = 0;
      if (b.far) b.far.n = 0;
      for (const q of Object.values(b.segs)) q.n = 0;
      for (const q of b.props) q.n = 0;
      for (const q of b.trims) q.n = 0;
    }
    this.holes.begin();
  }

  /**
   * One formation: her leader's place in the sky and how many of her are left.
   *
   * `count` machines are drawn, each at her own station on the leader -- or
   * the stations `mask` names -- so a squadron that has lost two comes
   * through as a vic with two gaps in it.
   */
  /**
   * `poses`, when it is given, is where each station is on her own -- a
   * squadron forming up over its airfield, each machine off the runway and
   * round the circle by herself (see formPose): `poses[i]` is
   * `{ x, y, z, h, bank }` in the world, and the vic is not used.
   */
  /**
   * `cuts`, when given, is what has been shot off each station (CUT bits,
   * off the wire): those pieces are left off that machine.
   */
  add(kind, x, y, z, heading, bank, pitch, count, holes = null, span = 31, mask = 0, trim = null, poses = null,
    cuts = null) {
    const b = this.batch(kind);
    const d = this.dummy;
    const n = Math.max(1, Math.min(VIC.length, count | 0));
    this.stSeen = 0;
    const sn = Math.sin(heading);
    const cs = Math.cos(heading);
    // `mask` is which stations are still flying, when a machine has gone out
    // of the middle of the vic and left a gap there.
    // Which machine of the formation is carrying the weapon: the first of
    // her still flying, which is the leader unless the leader has gone.
    let carrier = -1;
    for (let i = 0; i < VIC.length; i++) {
      if (mask ? (mask >> i) & 1 : i < n) { carrier = i; break; }
    }
    for (let i = 0; i < VIC.length && b.n < this.max; i++) {
      if (mask ? !((mask >> i) & 1) : i >= n) continue;
      const own = poses && poses[i];
      if (poses && !own) continue;
      if (own) {
        d.position.set(own.x, own.y, own.z);
        d.rotation.set(-0.06, own.h, -(own.bank || 0));
      } else {
        const [ox, oy, oz] = VIC[i];
        d.position.set(x + cs * ox + sn * oz, y + oy, z - sn * ox + cs * oz);
      }
      // Nose up is a negative rotation about her own X axis, and a bank to
      // starboard is a negative one about her Z -- the same convention every
      // other aeroplane in the game is drawn with, and the heavies were the
      // one batch passing both straight through. A formation turning right
      // dropped her left wing, and cruised three degrees nose-down while she
      // was at it.
      if (!own) d.rotation.set(-(pitch || 0), heading, -(bank || 0));
      d.updateMatrix();
      // What the fighters and the flak have made of her skin. A heavy is
      // thirty metres across and flies straight and level through everything
      // the fleet can put up, so she is the aeroplane in this battle that ends
      // a sortie looking most like a colander.
      const cut = cuts ? (cuts[i] || 0) : 0;
      const row = this.holes.on(d.matrix, holes, span, i, b.probe, kind);
      const afar = b.far && this.eye && !cut && row < 0 && !(trim && trim.bay > 0.02)
        && Math.hypot(d.position.x - this.eye.x, d.position.y - this.eye.y, d.position.z - this.eye.z) > this.farAt;
      if (afar) b.far.mesh.setMatrixAt(b.far.n++, d.matrix);
      else for (const [name, sg] of Object.entries(b.segs)) {
        if (sg.n >= this.max || segGone(name, cut)) continue;
        sg.mesh.userData.holeRow.array[sg.n] = row;
        sg.mesh.setMatrixAt(sg.n++, d.matrix);
      }
      b.n++;
      // Where she is, for whatever is drawn on her afterwards (pieces thrown
      // off her, her fires).
      this.lastM.copy(d.matrix);
      this.stM[i].copy(d.matrix);
      this.stSeen |= 1 << i;
      // Her airscrews, turning about their own shafts wherever the engine
      // mounted them, and then carried round by whatever the aeroplane herself
      // is doing. Each machine of the formation gets her own, so all four
      // engines of all three bombers are turning.
      this.sp.makeRotationAxis(this.axis, this.spin);
      for (const q of b.props) {
        if (q.n >= this.max || segGone(q.seg, cut)) continue;
        this.pm.makeRotationFromQuaternion(q.spec.rot);
        this.pm.multiply(this.sp);
        this.pm.setPosition(q.spec.at);
        this.pm.premultiply(d.matrix);
        q.mesh.setMatrixAt(q.n++, this.pm);
      }
      // Her bay doors, open as far as `trim.bay` says -- on every machine of
      // the formation, as each of them lays her stick -- and the weapon, in
      // the leading machine's bay until it has gone. Her bombs, the ones
      // still hanging in her: `trim.rack` is how much of her load each
      // station still has, and they go from the last hung.
      const left = trim && trim.rack ? (trim.rack[i] ?? 0) / 100 : 1;
      const hung = b.sticks - Math.ceil(b.sticks * (1 - left) - 1e-6);
      for (const q of b.trims) {
        if (q.n >= this.max || segGone(q.seg, cut)) continue;
        // Shut up and far off, nothing in her bay shows and her doors are part of her.
        if (afar && q.kind !== 'store') continue;
        const mine = i === carrier && trim;
        if (q.kind === 'stick' && q.idx >= hung) continue;
        if (q.kind === 'bomb' && !(mine && trim.bomb)) continue;
        if (q.kind === 'alcm' && !(mine && q.idx < (trim.alcm || 0))) continue;
        if (q.kind === 'store' && trim && trim.st && !(q.idx < (trim.st[q.sk] ?? 99))) continue;
        this.pm.makeRotationFromQuaternion(q.rot);
        if (q.kind === 'door') this.pm.multiply(this.sp.makeRotationZ(q.open * (trim ? trim.bay || 0 : 0)));
        this.pm.setPosition(q.at);
        this.pm.premultiply(d.matrix);
        q.mesh.setMatrixAt(q.n++, this.pm);
      }
    }
  }

  /** The middle of one piece of this type, in her own frame: what it tumbles about. */
  centerOf(kind, name) {
    const sg = this.batch(kind).segs[name];
    return sg ? sg.center : null;
  }

  /**
   * One piece that has come off a heavy, on its own way down, at `matrix`,
   * which places it the way it sat on her (see Pieces). Her airscrews on it
   * go with it, stopped.
   */
  piece(kind, name, matrix) {
    const b = this.batch(kind);
    const sg = b.segs[name];
    if (!sg || sg.n >= this.max) return;
    sg.mesh.userData.holeRow.array[sg.n] = -1;
    sg.mesh.setMatrixAt(sg.n++, matrix);
    for (const q of b.props) {
      if (q.seg !== name || q.n >= this.max) continue;
      this.pm.makeRotationFromQuaternion(q.spec.rot);
      this.pm.setPosition(q.spec.at);
      this.pm.premultiply(matrix);
      q.mesh.setMatrixAt(q.n++, this.pm);
    }
  }

  /** The frame is finished: whatever was not added is not in the sky. */
  end() {
    for (const b of this.batches.values()) {
      if (b.far) {
        b.far.mesh.count = b.far.n;
        b.far.mesh.visible = b.far.n > 0;
        if (b.far.n) sendUsed(b.far.mesh.instanceMatrix, b.far.n);
      }
      for (const sg of Object.values(b.segs)) {
        sg.mesh.count = sg.n;
        sg.mesh.visible = sg.n > 0;
        if (!sg.n) continue;
        sendUsed(sg.mesh.instanceMatrix, sg.n);
        sendUsed(sg.mesh.userData.holeRow, sg.n);
      }
      for (const q of [...b.props, ...b.trims]) {
        q.mesh.count = q.n;
        q.mesh.visible = q.n > 0;
        if (q.n) sendUsed(q.mesh.instanceMatrix, q.n);
      }
    }
    this.holes.end();
  }
}
