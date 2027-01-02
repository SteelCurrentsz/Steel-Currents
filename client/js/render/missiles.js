// Guided missiles in flight: the BGM-109 Tomahawk, the RGM-84 Harpoon, the
// Standards an Aegis ship puts up (SM-2MR, SM-2ER, SM-3), the RUM-139 ASROC,
// the Sovremenny's P-270 Moskit and 9M38 Uragan, and the Slava's P-1000
// Vulcan, S-300F and OSA-M.
//
// A missile is drawn at its own size, which is small -- a Tomahawk is six and
// a quarter metres long and half a metre across -- and does what launch.js
// says it is doing: stands on its booster's flame and leaves a thick white
// column behind it while that burns; hangs in the air with nothing coming out
// of it at all when it has been thrown out of its tube and not yet lit; drops
// its burnt booster; brings its wings out; and after that leaves what its
// engine leaves, which for a turbine is nothing.
//
// One small group of meshes a missile, off the models of ordnanceKit.js,
// and the smoke in a pool of its own (trails.js). Metres throughout; the
// missile points down +Z.

import * as THREE from '../../../vendor/three.module.js';
import { CODE_MISSILE } from '../../../shared/sim.js';
import { burning, launchOfKind, dropOfKind } from '../../../shared/launch.js';
import { SmokeTrails } from './trails.js';
import { RocketFire } from './rocketfire.js';
import { roundPart, roundOf, roundJoined, groupOf } from './ordnanceKit.js';

/** Each missile: its name, and its length and radius in metres. Its shape is build/ordnance/missiles.py's. */
export const MISSILE_SHAPES = {
  t: { name: 'Tomahawk', len: 6.25, r: 0.26 },
  h: { name: 'Harpoon', len: 4.63, r: 0.17 },
  // The Standards: long, slim and white, four long low strakes along the
  // body and four tail fins.
  s: { name: 'SM-2MR', len: 4.72, r: 0.17 },
  e: { name: 'SM-2ER', len: 6.55, r: 0.17 },
  b: { name: 'SM-3', len: 6.55, r: 0.17 },
  // ASROC: a rocket motor with a torpedo in front of it, a fat blunt body.
  a: { name: 'ASROC', len: 4.9, r: 0.18 },
  // The Moskit: nearly ten metres of ramjet, fat and long, four short
  // cropped wings well aft and four fins behind them.
  n: { name: 'Moskit', len: 9.75, r: 0.38 },
  // The 9M38 Uragan: long low strakes along its body and four tail fins.
  g: { name: 'Uragan', len: 5.55, r: 0.2 },
  // The P-1000 Vulcan: nearly twelve metres of it, fat, with a pair of
  // swept wings that unfold off the tube and four fins at the tail.
  v: { name: 'Vulcan', len: 11.7, r: 0.44 },
  // The S-300F: a long slim round with four small fins at its tail.
  f: { name: 'S-300F', len: 7.25, r: 0.26 },
  // The OSA-M: short and slim, its four wings well forward.
  m: { name: 'OSA-M', len: 3.16, r: 0.105 },
  // The Nimitz's: the Sea Sparrow, slim and white with its wings amidships;
  // the RAM, smaller still, finned at the tail; and the two her aircraft fire
  // at ships -- the Harpoon without its booster, and the Penguin.
  r: { name: 'Sea Sparrow', len: 3.66, r: 0.1 },
  x: { name: 'RAM', len: 2.79, r: 0.064 },
  q: { name: 'AGM-84', len: 3.84, r: 0.17 },
  p: { name: 'Penguin', len: 3.0, r: 0.14 },
  // And what a Hornet's pilot locks on and fires: the Sidewinder, slim with
  // its canards right forward; the AMRAAM, longer, its wings amidships; and
  // the Maverick, short and fat, with long low wings along it.
  w: { name: 'Sidewinder', len: 2.85, r: 0.064 },
  u: { name: 'AMRAAM', len: 3.65, r: 0.089 },
  k: { name: 'Maverick', len: 2.49, r: 0.15 },
  // The B-52H's: the AGM-86B air-launched cruise missile, with a W80-1 in
  // its nose. A long, blunt, white body, a pair of swept wings folded out of
  // its belly once it is away, and a tail.
  l: { name: 'AGM-86B ALCM', len: 6.32, r: 0.31 },
  // The Charles de Gaulle's: her Aster 15, slim and white with long strakes
  // along it; her Mistral, small enough to carry; and her Rafales' and her
  // Caimans' -- the Meteor with its ramjet's intakes amidships, the two
  // MICAs with long low wings, the SCALP-EG flat and wide, the Hammer short
  // with its tail kit, the Exocet with its four cropped wings, and the Sea
  // Venom.
  B: { name: 'Aster 15', len: 4.2, r: 0.09 },
  C: { name: 'Mistral', len: 1.86, r: 0.045 },
  d: { name: 'Meteor', len: 3.65, r: 0.089 },
  i: { name: 'MICA IR', len: 3.1, r: 0.08 },
  j: { name: 'MICA EM', len: 3.1, r: 0.08 },
  o: { name: 'SCALP-EG', len: 5.1, r: 0.3 },
  A: { name: 'AASM Hammer', len: 3.1, r: 0.16 },
  y: { name: 'Exocet', len: 4.69, r: 0.175 },
  // The Admiral Kuznetsov's: her Granit, ten metres of it with a ring
  // intake in its nose; her Kinzhal, short and slim off its drum; and her
  // aircraft's -- the R-27s with their butterfly wings, the R-77 with its
  // lattice tail, the R-73 with canards in its nose, the R-60M and the
  // Igla-V, small; the Kh-31s and the Kh-35U, the Kh-29L and the Kh-38, and
  // the Vikhr and the Ataka, thin tubes with flick-out fins.
  Q: { name: 'P-700 Granit', len: 10, r: 0.43 },
  R: { name: 'Kinzhal', len: 2.9, r: 0.1 },
  D: { name: 'R-27ER', len: 4.78, r: 0.13 },
  E: { name: 'R-27ET', len: 4.5, r: 0.13 },
  F: { name: 'R-73', len: 2.9, r: 0.085 },
  G: { name: 'R-77', len: 3.6, r: 0.1 },
  H: { name: 'R-60M', len: 2.09, r: 0.06 },
  I: { name: 'Igla-V', len: 1.57, r: 0.036 },
  J: { name: 'Kh-31A', len: 4.7, r: 0.18 },
  K: { name: 'Kh-35U', len: 3.85, r: 0.21 },
  L: { name: 'Kh-31P', len: 4.7, r: 0.18 },
  M: { name: 'Kh-29L', len: 3.9, r: 0.2 },
  N: { name: 'Vikhr', len: 2.75, r: 0.065 },
  O: { name: 'Ataka', len: 1.83, r: 0.065 },
  c: { name: 'Kh-25ML', len: 3.75, r: 0.1375 },
  P: { name: 'Kh-38', len: 4.2, r: 0.16 },
  z: { name: 'Sea Venom', len: 2.5, r: 0.1 },
};
/** A missile code the client has no shape for is drawn as a Harpoon. */
const shapeOf = (k) => (MISSILE_SHAPES[k] ? k : 'h');

/** How long the booster that comes off is, in the tail of the length given above. */
const BOOSTERS = { t: 0.69, h: 0.79, e: 1.72, b: 1.72, B: 1.6, v: 1.1, Q: 1.1 };
/** Those whose wings swing out on a hinge; everything else's stand off its body. */
const SWING = new Set(['t', 'l', 'o']);
/** Where a missile itself ends: at its booster's fore end, if it has one. */
const aftOf = (k) => -MISSILE_SHAPES[k].len / 2 + (BOOSTERS[k] || 0);
/** How far ahead of its middle its swinging wings are hinged. */
const hingeOf = (k) => { const R = roundOf(k); return R && R.hinge !== undefined ? R.len / 2 - R.hinge : 0; };

/** One with nothing burning and no booster, its swinging wings along its body: as it hangs under a wing. */
export function hungMissile(k) {
  k = shapeOf(k);
  const R = roundOf(k);
  if (!R) return null;
  const turn = {};
  [1.5, -1.5].forEach((a, i) => { turn[`wing${i}`] = new THREE.Matrix4().makeRotationY(a).setPosition(0, 0, hingeOf(k)); });
  return roundJoined(k, { parts: Object.keys(R.parts).filter((p) => p !== 'booster'), turn, key: 'hung' });
}

/** A missile: its body, wings, fins and booster (ordnanceKit.js). Its flame is rocketfire.js's (see update). */
export function buildMissile(k) {
  k = shapeOf(k);
  const S = MISSILE_SHAPES[k], swing = SWING.has(k);
  const has = roundOf(k)?.parts;
  const g = new THREE.Group();
  const add = (to, part) => { if (!has || has[part]) to.add(roundPart(k, part, groupOf(k))); };
  add(g, 'body');
  // Its wings on their hinges, or in one frame that draws in to its body.
  const wings = new THREE.Group(), fins = new THREE.Group();
  for (const p of swing ? ['wing0', 'wing1'] : ['wings']) add(wings, p);
  if (swing) wings.position.z = hingeOf(k);
  add(fins, 'fins');
  g.add(wings, fins);
  let booster = null;
  if (BOOSTERS[k]) {
    // About its own middle, which it tumbles round when it is let go.
    booster = new THREE.Group();
    booster.position.z = -S.len / 2 + BOOSTERS[k] / 2;
    add(booster, 'booster');
    for (const m of booster.children) m.position.z = -booster.position.z;
    g.add(booster);
  }
  g.userData = { k, wings, fins, booster, swing };
  return g;
}

/** Its wings and tail out by `w` and `f`, nought folded away and one out. */
export function unfold(g, w, f) {
  const u = g.userData;
  if (u.swing && u.wings.children.length > 1) {
    // Swung out of its belly from lying along it.
    u.wings.children[0].rotation.y = (1 - w) * 1.5;
    u.wings.children[1].rotation.y = -(1 - w) * 1.5;
    u.wings.visible = w > 0;
  } else {
    const s = 0.02 + 0.98 * w;
    u.wings.scale.set(s, s, 1);
    u.wings.visible = w > 0;
  }
  const s = 0.02 + 0.98 * f;
  u.fins.scale.set(s, s, 1);
  u.fins.visible = f > 0;
}

/** Off a rail or an arm, nothing of it is folded; out of a tube, everything is. */
const OFF_RAIL = new Set(['uragan', 'essm']);
const ease = (t, a, d) => { const u = Math.max(0, Math.min(1, (t - a) / d)); return u * u * (3 - 2 * u); };
/** A puff with no fire in it at all (see trails.js). */
const NO_FIRE = -1;
/** Nor has this, and it is brown: the gas that throws a round out of its tube (see trails.js). */
const BROWN = -2;
/** The letter each kind goes by on the wire. */
const KIND_CODE = Object.fromEntries(Object.entries(CODE_MISSILE).map(([c, k]) => [k, c]));
const rnd = (a) => (Math.random() - 0.5) * a;

export class Missiles {
  constructor(scene) {
    this.scene = scene;
    this.trails = new SmokeTrails(scene, 9000, { maxPx: 900, lean: 1 });
    // Their flames: a rocket's jet, the same as every other rocket's.
    this.fire = new RocketFire(scene, { max: 4, jets: 96 });
    this.live = new Map();
    this.falling = [];
    /** Launchers with a motor burning in them (see launch). */
    this.vents = [];
    this.spare = {};
    for (const k of Object.keys(MISSILE_SHAPES)) this.spare[k] = [];
    /** Set by the scene: the light of a motor near the deck, `(x, y, z, size)`. */
    this.glow = null;
    /** Set by the game: a motor has lit in the air, `(x, y, z, kind)`. */
    this.onLight = null;
  }

  /** Put a missile group into the scene, from the spares if there is one. */
  take(k) {
    k = shapeOf(k);
    const g = this.spare[k].pop() || buildMissile(k);
    g.visible = true;
    if (g.userData.booster) g.userData.booster.visible = true;
    this.scene.add(g);
    return g;
  }

  /**
   * The missiles this frame, interpolated, in world coordinates: { i, x, y,
   * z, h, p, k, a, u, ar, ag } (see protocol.js). Each one is put where it is
   * and pointed the way it points, burning what it is burning, and its smoke
   * laid from where it was last frame to where it is now.
   */
  update(list, dt) {
    const seen = new Set();
    this.fire.begin(dt);
    this.vent(dt);
    for (const m of list) {
      seen.add(m.i);
      let e = this.live.get(m.i);
      if (!e) {
        e = { g: this.take(m.k), last: null, k: shapeOf(m.k), lay: 0, fire: -1, glow: 0, kind: CODE_MISSILE[m.k] || 'harpoon' };
        this.live.set(m.i, e);
      }
      const g = e.g;
      // Aboard: in its box or its canister, out of sight.
      g.visible = !m.a;
      if (m.a) { e.last = null; continue; }
      const ag = m.ag ?? 99;
      const air = !!m.ar;
      const P = air ? dropOfKind(e.kind) : launchOfKind(e.kind);
      const S = MISSILE_SHAPES[e.k];
      const cp = Math.cos(m.p || 0), dx = Math.sin(m.h) * cp, dy = Math.sin(m.p || 0), dz = Math.cos(m.h) * cp;
      const vx = e.pos && dt > 0 ? (m.x - e.pos.x) / dt : 0, vy = e.pos && dt > 0 ? (m.y - e.pos.y) / dt : 0, vz = e.pos && dt > 0 ? (m.z - e.pos.z) / dt : 0;
      e.pos = { x: m.x, y: m.y, z: m.z };
      g.position.set(m.x, m.y, m.z);
      g.rotation.set(-(m.p || 0), m.h || 0, 0, 'YXZ');

      // Its wings and its tail, folded while it was in its tube.
      const folded = air ? !!P.tube || !!P.wings : !OFF_RAIL.has(e.kind);
      const wingsAt = P.wings ?? 0.08;
      unfold(g, folded ? (m.u ? 0 : ease(ag, wingsAt, 0.4)) : 1, folded && (!air || P.tube) ? (m.u ? 0 : ease(ag, P.sep && e.k === 't' ? wingsAt : 0.06, 0.25)) : 1);

      // In its tube a hot one is burning already; a cold one is not.
      const fire = m.u ? (P.eject ? 0 : 1) : burning(e.kind, air, ag);
      const spent = P.sep && ag > (P.light || 0) + P.burn;
      const bo = g.userData.booster;
      // An aeroplane's Harpoon and its like never had one.
      if (bo) {
        if (bo.visible && spent && e.fire === 1) this.shed(e, m, vx, vy, vz);
        bo.visible = !spent && !air;
      }
      const tailZ = bo && bo.visible ? -S.len / 2 : aftOf(e.k);
      if (fire === 1 || fire === 2) {
        // How long a flame it stands on: as wide as its motor, longer the
        // harder it pushes. A sustainer's is a short clean one.
        const push = fire === 1 ? P.push : P.sustain || 30;
        const w = S.r * (fire === 1 ? 1.15 : 0.7);
        const len = S.r * (fire === 1 ? 17 + Math.min(20, push * 0.1) : 10) * (0.92 + Math.random() * 0.16);
        this.fire.burn(m.x + dx * tailZ, m.y + dy * tailZ, m.z + dz * tailZ, -dx, -dy, -dz, len, w, fire === 1 ? 1.35 : 0.8, m.i * 1.37 || 0);
      }
      if (fire && fire < 3 && e.fire === 0) {
        // Lit in the air: a crack, a ball of fire under it and a ring of smoke.
        this.lit(m.x + dx * tailZ, m.y + dy * tailZ, m.z + dz * tailZ, dx, dy, dz, S.r);
        this.onLight?.(m.x, m.y, m.z, e.kind);
      }
      if (fire === 1 && !air && ag < 2.2 && this.glow) {
        e.glow -= dt;
        if (e.glow <= 0) { e.glow = 0.07; this.glow(m.x + dx * (tailZ - 2), m.y + dy * (tailZ - 2), m.z + dz * (tailZ - 2), 120 + S.r * 500); }
      }
      e.fire = fire;

      // Its smoke. A solid motor's is thick and white and hangs about; a
      // sustainer's or a ramjet's thin; a turbine leaves none, and nor does
      // a missile coasting or one that has not lit.
      const tail = { x: m.x + dx * (tailZ - 1), y: m.y + dy * (tailZ - 1), z: m.z + dz * (tailZ - 1) };
      // In its tube the launcher vents it (see vent), and where its middle is
      // as it comes out is how high the deck under it stands.
      if (m.u) { e.y0 = m.y; e.last = null; e.lay = 0; continue; }
      if (fire !== 1 && fire !== 2) { e.last = null; e.lay = 0; continue; }
      if (e.last) {
        const ax = tail.x - e.last.x, ay = tail.y - e.last.y, az = tail.z - e.last.z;
        const run = Math.hypot(ax, ay, az);
        const boost = fire === 1;
        const big = 0.55 + S.r * 3.2;
        const gap = boost ? 1.4 * big : 5;
        const n = Math.min(boost ? 12 : 5, Math.floor((run + e.lay) / gap));
        // Going fast, further apart and so bigger, or the column comes in beads.
        const far = n ? Math.max(1, (run + e.lay) / n / gap) : 1;
        // What comes out of it goes back the way it came before it stops.
        // (Nor through her deck, close over it.)
        const low = !air && e.y0 !== undefined && tail.y - e.y0 < 14;
        const back = boost ? (low ? 1.5 : ag < 1.5 ? 16 : 7) : 2;
        for (let i = 1; i <= n; i++) {
          const u = i / n;
          this.trails.puff(e.last.x + ax * u, e.last.y + ay * u, e.last.z + az * u,
            -dx * back + rnd(1.4), -dy * back + rnd(1), -dz * back + rnd(1.4), boost ? {
              life: (air ? 5 : 9) + Math.random() * 5, size: (1.1 + Math.random() * 0.5) * big * Math.min(4, far), grow: 2.6 * big, burn: NO_FIRE, tone: 1.3,
            } : {
              life: 3 + Math.random() * 2, size: (0.7 + Math.random() * 0.3) * Math.min(3, far), grow: 1.1, burn: NO_FIRE, tone: 1.1,
            });
        }
        e.lay = n ? 0 : e.lay + run;
        // Low over her deck or the sea, it blows flat and rolls out.
        if (boost && !air && ag < 1.6 && tail.y - (e.y0 ?? -99) < 22) {
          e.roll = (e.roll || 0) + dt * 40;
          for (; e.roll >= 1; e.roll -= 1) this.wash(m, S, e.y0);
        }
      }
      e.last = tail;
    }
    for (const [i, e] of this.live) {
      if (seen.has(i)) continue;
      this.scene.remove(e.g);
      this.spare[e.k].push(e.g);
      this.live.delete(i);
    }
    this.fire.flush();
    this.drop(dt);
    this.trails.update(dt);
  }

  /** The blast coming off the deck under one going up: out along it, all round. */
  wash(m, S, y0 = 0) {
    for (let i = 0; i < 2; i++) {
      const a = Math.random() * Math.PI * 2, s = 9 + Math.random() * 13;
      this.trails.puff(m.x + rnd(1.5), Math.max(1, y0) + Math.random() * 1.2, m.z + rnd(1.5),
        Math.cos(a) * s, 0.5 + Math.random() * 2, Math.sin(a) * s, {
          life: 6 + Math.random() * 6, size: 1.6 + S.r * 3 + Math.random(), grow: 3.4, burn: NO_FIRE, tone: 1.25,
        });
    }
  }

  /** A motor lighting clear of its tube. */
  lit(x, y, z, dx, dy, dz, r) {
    this.glow?.(x, y, z, 200 + r * 500);
    for (let i = 0; i < 18; i++) {
      const a = Math.random() * Math.PI * 2, s = 4 + Math.random() * 9;
      // Out square to the way it points, and back.
      const ux = Math.cos(a) * s, uz = Math.sin(a) * s;
      this.trails.puff(x, y, z, ux * (1 - Math.abs(dx)) - dx * s * 1.6, -dy * s * 1.6 + rnd(3), uz * (1 - Math.abs(dz)) - dz * s * 1.6, {
        life: 4 + Math.random() * 4, size: 0.8 + r * 4, grow: 2.4 + r * 4, burn: i < 5 ? 0.02 : NO_FIRE, tone: 1.25,
      });
    }
  }

  /** Its booster, burnt out, let go: it tumbles away behind and falls into the sea. */
  shed(e, m, vx, vy, vz) {
    const src = e.g.userData.booster;
    const b = src.clone();
    e.g.updateMatrixWorld(true);
    src.getWorldPosition(b.position);
    src.getWorldQuaternion(b.quaternion);
    b.visible = true;
    this.scene.add(b);
    this.falling.push({ b, v: [vx * 0.93 + rnd(4), vy * 0.93 + rnd(3), vz * 0.93 + rnd(4)], ax: new THREE.Vector3(rnd(1), rnd(0.3), rnd(1)).normalize(), w: 2 + Math.random() * 4, t: 0 });
    for (let i = 0; i < 5; i++) {
      this.trails.puff(b.position.x, b.position.y, b.position.z, vx * 0.3 + rnd(4), vy * 0.3 + rnd(4), vz * 0.3 + rnd(4), { life: 2.5, size: 0.8, grow: 1.6, burn: NO_FIRE, tone: 1 });
    }
  }

  drop(dt) {
    for (let i = this.falling.length - 1; i >= 0; i--) {
      const f = this.falling[i];
      f.t += dt;
      const sp = Math.hypot(...f.v), k = Math.exp(-0.0022 * sp * dt);
      f.v[0] *= k; f.v[2] *= k; f.v[1] = f.v[1] * k - 9.81 * dt;
      f.b.position.x += f.v[0] * dt; f.b.position.y += f.v[1] * dt; f.b.position.z += f.v[2] * dt;
      f.b.rotateOnWorldAxis(f.ax, f.w * dt);
      if (f.b.position.y > 0 && f.t < 60) continue;
      if (f.b.position.y <= 0) this.onSplash?.(f.b.position.x, f.b.position.z);
      this.scene.remove(f.b);
      this.falling.splice(i, 1);
    }
  }

  /**
   * What comes out of a launcher as one goes, at its mouth `o` with the tube
   * running along `d` (unit, out of her). Lit in its cell, its exhaust turns
   * round under it and comes up the uptake in a sheet of flame and smoke
   * (`uptake`, where that is), or straight out of the back of a canister
   * (`len` behind its mouth), while the missile climbs its tube; `again` says
   * where all that is now, as she steams on. Thrown out, there is no fire: only the gas that
   * threw it, a thick dark column that follows it up and hangs over the hatch.
   */
  launch(kind, o, d, { uptake = null, len = 0 } = {}, again = null) {
    const P = launchOfKind(kind);
    if (P.eject) {
      // The cover going: a wisp of white, ahead of everything.
      for (let i = 0; i < 6; i++) {
        this.trails.puff(o.x + rnd(0.4), o.y, o.z + rnd(0.4), d.x * 12 + rnd(3), d.y * 12 + rnd(3), d.z * 12 + rnd(3), {
          life: 1.2 + Math.random(), size: 0.5 + Math.random() * 0.4, grow: 1.6, burn: NO_FIRE, tone: 1.3,
        });
      }
      // Then the charge: thick dark gas dragged up the way the round went,
      // the fastest of it close behind, and the last of it welling out of the
      // tube. It leaves no broader than the tube is, so the lid stood open
      // beside it is seen.
      for (let i = 0; i < 64; i++) {
        const u = Math.random(), late = i % 3 === 0;
        const s = late ? 7 + Math.random() * 9 : (0.22 + 0.68 * u) * P.eject;
        // Rolling out as it slows, most at the head of the column.
        const w = late ? 1.6 : 1 + u * u * 7;
        this.trails.puff(o.x + d.x * 0.5 + rnd(0.3), o.y + d.y * 0.5, o.z + d.z * 0.5 + rnd(0.3), d.x * s + rnd(w), d.y * s + rnd(w * 0.6), d.z * s + rnd(w), {
          delay: late ? 0.15 + Math.random() * 0.6 : Math.random() * 0.22, life: 3.5 + Math.random() * 4,
          size: 0.3 + Math.random() * 0.4 + u * 0.7, grow: late ? 1.2 + Math.random() : 1.2 + (0.6 + Math.random()) * 2.2 * u, burn: BROWN, tone: 0.08 + Math.random() * 0.34,
        });
      }
      return;
    }
    // The cover blown off it, in the first of the smoke.
    for (let i = 0; i < 10; i++) {
      this.trails.puff(o.x + rnd(0.5), o.y, o.z + rnd(0.5), d.x * 14 + rnd(6), d.y * 14 + rnd(3), d.z * 14 + rnd(6), {
        life: 4 + Math.random() * 4, size: 0.9 + Math.random() * 0.8, grow: 3, burn: i < 4 ? 0.02 : NO_FIRE, tone: P.wet ? 1.5 : 1.25,
      });
    }
    // And its motor's exhaust, for as long as it is climbing its tube.
    const run = MISSILE_SHAPES[shapeOf(KIND_CODE[kind])]?.len || 5;
    const up = Math.sqrt((2 * run) / Math.max(4, P.push - 9.81 * d.y));
    this.vents.push({ t: 0, life: Math.min(1.8, Math.max(0.35, up + 0.15)), from: { o, d, uptake, len }, again, wet: !!P.wet, owe: 0, seed: Math.random() * 9 });
  }

  /** The exhaust of every missile still in its tube, coming out where that launcher lets it out. */
  vent(dt) {
    for (let i = this.vents.length - 1; i >= 0; i--) {
      const V = this.vents[i];
      V.t += dt;
      if (V.t > V.life) { this.vents.splice(i, 1); continue; }
      // She steams on under it.
      const at = V.again?.() || V.from;
      const { o, d, uptake, len } = at;
      const strong = Math.min(1, (V.life - V.t) / (V.life * 0.35));
      V.owe += dt * 46 * (0.4 + 0.6 * strong);
      const n = Math.min(8, Math.floor(V.owe));
      V.owe -= n;
      if (uptake) {
        // Up between the two rows of cells, a sheet the length of the hatch.
        const half = (uptake.len || 2.4) / 2;
        for (let j = -2; j <= 2; j++) {
          this.fire.burn(uptake.x + uptake.ax * half * j * 0.4, uptake.y - 0.6, uptake.z + uptake.az * half * j * 0.4, uptake.ax * j * 0.05, 1, uptake.az * j * 0.05,
            (7.2 - Math.abs(j) * 1.1) * (0.35 + 0.65 * strong) * (0.75 + Math.random() * 0.4), 0.72, 0.62 * strong, V.seed + j * 2.3);
        }
        for (let j = 0; j < n; j++) {
          const l = rnd(half * 2);
          this.trails.puff(uptake.x + uptake.ax * l, uptake.y + 1 + Math.random() * 3, uptake.z + uptake.az * l, rnd(4), 12 + Math.random() * 16 * strong, rnd(4), {
            life: 5 + Math.random() * 6, size: 0.9 + Math.random() * 0.8, grow: 3.3, burn: V.t < 0.2 ? 0.02 : NO_FIRE, tone: 1.25,
          });
        }
      } else if (V.wet) {
        // Her tube was full of the sea: it comes out round it as steam.
        for (let j = 0; j < n * 2; j++) {
          const s = 8 + Math.random() * 22 * strong;
          this.trails.puff(o.x + rnd(1.4), o.y, o.z + rnd(1.4), d.x * s + rnd(9), d.y * s + rnd(4), d.z * s + rnd(9), {
            life: 4 + Math.random() * 4, size: 1.2 + Math.random(), grow: 3.8, burn: NO_FIRE, tone: 1.5,
          });
        }
      } else if (len) {
        // Straight out of the back of it, and along whatever is behind.
        const bx = o.x - d.x * len, by = Math.max(1, o.y - d.y * len), bz = o.z - d.z * len;
        this.fire.burn(bx, by, bz, -d.x, -d.y, -d.z, (3 + len * 0.55) * (0.4 + 0.6 * strong) * (0.85 + Math.random() * 0.3), 0.3 + len * 0.035, 1.1 * strong, V.seed);
        for (let j = 0; j < n; j++) {
          const s = 8 + Math.random() * 26 * strong;
          this.trails.puff(bx - d.x * 1.5, by + 0.8, bz - d.z * 1.5, -d.x * s + rnd(6), Math.abs(d.y) * s * 0.3 + 1 + Math.random() * 4, -d.z * s + rnd(6), {
            life: 5 + Math.random() * 6, size: 1.2 + Math.random(), grow: 3.6, burn: V.t < 0.12 ? 0.02 : NO_FIRE, tone: 1.25,
          });
        }
      }
    }
  }

  dispose() {
    this.scene.remove(this.trails.points);
    this.trails.geo.dispose();
    this.trails.mat.dispose();
    this.fire.dispose();
  }
}
