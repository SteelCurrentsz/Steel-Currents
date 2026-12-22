// Pooled effects: shell splashes, explosions, fires, funnel smoke and smoke
// screens. The puffs are drawn as one instanced batch (see puffs.js). A gun's
// flash and smoke are handed on to muzzleblast.js.

import * as THREE from '../../../vendor/three.module.js';
import { Splashes } from './splash.js';
import { MuzzleBlasts, blastSize } from './muzzleblast.js';
import { SmokeTrails } from './trails.js';
import { Shards } from './shards.js';
import { ThermiteBursts } from './thermite.js';
import { UnderwaterBlasts } from './uwblast.js';
import { Sparks } from './sparks.js';
import { PuffBatches } from './puffs.js';

// The size every picture on the puff sheet is drawn at. Big enough that a
// puff filling a quarter of the screen still has curls in it rather than a
// blur.
const TEX = 256;

/** Value noise on a lattice that wraps, so the pictures have no seams. */
function makeNoise(seed) {
  let st = seed >>> 0;
  const rnd = () => {
    st = (st * 1664525 + 1013904223) >>> 0;
    return st / 4294967296;
  };
  const N = 64;
  const lat = new Float32Array(N * N);
  for (let i = 0; i < lat.length; i++) lat[i] = rnd();
  const at = (x, y) => lat[((y % N + N) % N) * N + ((x % N + N) % N)];
  const vn = (x, y) => {
    const ix = Math.floor(x), iy = Math.floor(y);
    let fx = x - ix, fy = y - iy;
    fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy);
    const a = at(ix, iy), b = at(ix + 1, iy), c = at(ix, iy + 1), d = at(ix + 1, iy + 1);
    return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy;
  };
  const fbm = (x, y, oct = 5) => {
    let v = 0, amp = 0.5, f = 1, norm = 0;
    for (let o = 0; o < oct; o++) { v += vn(x * f, y * f) * amp; norm += amp; amp *= 0.5; f *= 2.03; }
    return v / norm;
  };
  return { fbm, rnd };
}

const smooth = (e0, e1, x) => {
  const t = Math.min(1, Math.max(0, (x - e0) / (e1 - e0)));
  return t * t * (3 - 2 * t);
};

/**
 * A wisp of smoke, or of glow.
 *
 * Not a radial gradient. A disc that fades evenly to its edge is the one thing
 * smoke never is, and a few hundred of them laid over each other add up to a
 * fog bank with a round outline. What a photograph of smoke shows is density
 * that comes and goes inside it -- thick knots and thin places -- and an edge
 * that is torn, eaten into by the air round it, with rags hanging off it.
 *
 * So the picture is fractal noise, domain-warped so it curls rather than
 * mottles, cut back to a rough blob by a falloff whose radius is itself
 * pushed in and out by the noise. The colour channel carries the knots as
 * well as the alpha, so the thick parts read darker and the thin parts paler,
 * which is what gives a puff some depth when it is tinted.
 */
function smokeTexture(seed, { core = 0.95, rag = 0.55, warp = 1.1, shade = 0.35, glow = false } = {}) {
  const c = document.createElement('canvas');
  c.width = c.height = TEX;
  const ctx = c.getContext('2d');
  const img = ctx.createImageData(TEX, TEX);
  const { fbm } = makeNoise(seed);
  const half = TEX / 2;
  for (let y = 0; y < TEX; y++) {
    for (let x = 0; x < TEX; x++) {
      const u = (x - half) / half, v = (y - half) / half;
      const r = Math.hypot(u, v);
      // Warped: the noise is looked up where other noise says, which turns
      // blobs into curls.
      const wx = fbm(u * 2.2 + 5.1, v * 2.2 + 1.7, 3) - 0.5;
      const wy = fbm(u * 2.2 + 9.4, v * 2.2 + 3.3, 3) - 0.5;
      const n = fbm(u * 3.1 + wx * warp * 3 + 11, v * 3.1 + wy * warp * 3 + 7, 5);
      // The edge, pushed in and out by the low octaves so the outline is a
      // lumpy, ragged thing and never a circle.
      const edgeN = fbm(Math.atan2(v, u) * 1.3 + 40, r * 2.0 + 13, 3);
      const R = 0.62 + (edgeN - 0.5) * rag;
      let a = 1 - smooth(R * 0.35, R + 0.12, r + (n - 0.5) * 0.45);
      // Thin where the noise is thin, thick where it is thick.
      a *= smooth(0.22, 0.72, n * 0.85 + (1 - r) * 0.35);
      // And nothing at all at the border of the card.
      a *= 1 - smooth(0.82, 0.98, r);
      a = Math.max(0, Math.min(1, a * core * 1.35));
      // Knots darker, wisps lighter -- or, for a lit one, the hot middle
      // brightest.
      const lum = glow
        ? Math.min(1, 0.6 + 0.55 * (1 - r) + (n - 0.5) * 0.5)
        : Math.min(1, Math.max(0, 1 - shade * smooth(0.35, 0.75, n) - shade * 0.3 * (1 - r)));
      const i = (y * TEX + x) * 4;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = Math.round(lum * 255);
      img.data[i + 3] = Math.round(a * 255);
    }
  }
  ctx.putImageData(img, 0, 0);
  return new THREE.CanvasTexture(c);
}

/**
 * A soft glow: a flash, a lamp-like seat of fire. Light has no edge to tear,
 * so this one is round -- but not a clean disc either: a hot core with a
 * skirt that breaks up.
 */
function glowTexture(seed) {
  const c = document.createElement('canvas');
  c.width = c.height = TEX;
  const ctx = c.getContext('2d');
  const img = ctx.createImageData(TEX, TEX);
  const { fbm } = makeNoise(seed);
  const half = TEX / 2;
  for (let y = 0; y < TEX; y++) {
    for (let x = 0; x < TEX; x++) {
      const u = (x - half) / half, v = (y - half) / half;
      const r = Math.hypot(u, v);
      const n = fbm(u * 3 + 3, v * 3 + 8, 4);
      const k = r * (1 + (n - 0.5) * 0.7);
      let a = Math.exp(-k * k * 5.5) * 0.9 + Math.exp(-k * 3.2) * 0.25;
      a *= 1 - smooth(0.75, 0.98, r);
      const i = (y * TEX + x) * 4;
      img.data[i] = 255;
      img.data[i + 1] = Math.round(255 * Math.min(1, 0.8 + 0.2 * (1 - k)));
      img.data[i + 2] = Math.round(255 * Math.min(1, 0.6 + 0.4 * (1 - k)));
      img.data[i + 3] = Math.round(Math.max(0, Math.min(1, a)) * 255);
    }
  }
  ctx.putImageData(img, 0, 0);
  return new THREE.CanvasTexture(c);
}

// Room for a magazine going up over a burning sea. A detonation alone puts a
// hundred and sixty lumps of fire into the air, and it has to do it without
// stealing every puff of smoke off the ships already alight.
/**
 * What the air does to one puff in one tick.
 *
 * Pulled out on its own because it is the whole difference between a column
 * and a mushroom, and it is worth being able to check without a renderer.
 *
 * Everything used to fall. That is right for a lump of burning debris and
 * wrong for smoke: hot smoke is lighter than the air it is in and it goes on
 * climbing for as long as it stays hot, which is most of a minute. Pulled down
 * by gravity instead, a burning ship had a grey mushroom sitting on her
 * funnel rather than a column standing a thousand feet over her.
 */
export function drift(p, dt) {
  const drag = Math.pow(1 - p.drag, dt);
  p.vx *= drag;
  p.vz *= drag;
  p.vy = p.vy * drag + p.lift * dt;
  return p;
}

const POOL_SIZE = 900;
const TMP_COLOR = new THREE.Color();
const clampN = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
const MUZZLE_DIR = new THREE.Vector3();
// A light breeze for the smoke to lean on, metres a second, when the scene has
// not said otherwise (Effects.wind).
const WIND = { x: 4, z: 2 };

export class Effects {
  constructor(scene, intensity = 1, { flashLights = 6 } = {}) {
    this.scene = scene;
    this.intensity = intensity;
    // Wisps: thin, ragged smoke, for anything that drifts.
    this.puffTex = smokeTexture(20240617, { core: 0.8, rag: 0.7, warp: 1.4, shade: 0.25 });
    this.glowTex = glowTexture(7);
    // Thicker, knotted smoke, for anything that is meant to boil rather than
    // drift -- and its lit version, for flame.
    this.billowTex = smokeTexture(918273, { core: 1.0, rag: 0.5, warp: 1.0, shade: 0.45 });
    this.emberTex = smokeTexture(55511, { core: 1.0, rag: 0.55, warp: 1.2, glow: true });

    // The puffs themselves: as many as there ever were room for, drawn in
    // one draw call however many are up (see puffs.js).
    this.puffs = new PuffBatches(scene, POOL_SIZE, {
      puff: this.puffTex, glow: this.glowTex, billow: this.billowTex, ember: this.emberTex,
    });
    this.active = [];

    // The water a round throws up is meshes, not sprites -- see splash.js.
    this.splashes = new Splashes(scene, intensity);
    // And what a gun leaves in the air is its own thing too -- see
    // muzzleblast.js.
    this.blasts = new MuzzleBlasts(scene, { intensity });
    // The fire and smoke burning pieces trail on the way down. See trails.js.
    this.trails = new SmokeTrails(scene, Math.round(6000 + 6000 * Math.min(1.7, intensity)));
    // What goes on in the air round an aeroplane: the smoke and the fire off
    // one that is hit, the black of a heavy shell bursting, and what is left of
    // one that blows up. Its own pool, because a sky full of flak and burning
    // aeroplanes would otherwise eat every trail the wreckage on the sea has --
    // and drawn bigger close to, because it is looked at from a cockpit.
    this.air = new SmokeTrails(scene, Math.round(9000 + 9000 * Math.min(1.6, intensity)),
      { maxPx: 480 });
    // And the scraps one blown apart throws. See shards.js.
    this.shards = new Shards(scene, Math.round(1500 + 1500 * Math.min(1.6, intensity)));
    // And the pellets of a thermite rocket's burst. See thermite.js.
    this.thermiteBursts = new ThermiteBursts(scene, Math.round(2048 + 2048 * Math.min(1.5, intensity)));
    // And an explosion under the water as it is seen there: the flash, the
    // shock front and the gas bubble pulsing. See uwblast.js.
    this.underwater = new UnderwaterBlasts(scene, {
      cloud: Math.round(2048 + 2048 * Math.min(1.5, intensity)),
      flash: (x, y, z, p) => this.flash(x, y, z, p),
    });
    // And the sparks off steel struck by steel. See sparks.js.
    this.sparks = new Sparks(scene, Math.round(2500 + 2500 * Math.min(1.6, intensity)));
    // The fireballs, lent by the scene once it has them (see ExplosionSystem):
    // the same boiling heads of fire and soot a hit inside a ship is drawn
    // with, rather than a glowing disc.
    this.bursts = null;

    this.lights = [];
    // How bright a gun's flash is thrown over what is round it: Ultra
    // Graphics, drawn in high dynamic range, lets it go brighter.
    this.flashGain = 1;
    for (let i = 0; i < flashLights; i++) {
      const l = new THREE.PointLight(0xffbb66, 0, 900, 2);
      scene.add(l);
      this.lights.push({ light: l, life: 0 });
    }
    this.lightCursor = 0;
  }

  spawn(opts) {
    // No more at once than the pool ever held.
    if (this.active.length >= POOL_SIZE) return null;
    const color = TMP_COLOR.set(opts.color ?? 0xffffff);
    const p = {
      life: 0, ttl: opts.ttl ?? 1.2,
      vx: opts.vx ?? 0, vy: opts.vy ?? 0, vz: opts.vz ?? 0,
      grow: opts.grow ?? 12, size: opts.size ?? 12,
      fade: opts.fade ?? 1,
      // Clamped: the drag term below is pow(1 - drag, dt), so a drag over 1
      // raises a negative base to a fractional power. That is NaN, and a
      // sprite with a NaN position is one that silently disappears.
      drag: Math.min(1, Math.max(0, opts.drag ?? 0.6)),
      // What the air does to it: -6 for anything with weight, positive for
      // smoke, which is buoyant for as long as it is hot.
      lift: opts.lift ?? -6,
    };
    p.x = opts.x; p.y = opts.y; p.z = opts.z;
    p.scale = p.size;
    // Which of the four pictures it is: the soft one or the lumpy one, and
    // lit (added to the scene) or not (laid over it).
    p.glow = !!opts.glow;
    p.which = opts.billow ? 1 : 0;
    // Every puff hangs at its own angle and turns as it rises. Sprites all
    // sharing one rotation is the tell that a cloud is a handful of copies of
    // one picture, and it is the first thing the eye picks up.
    p.rotation = opts.spin0 ?? Math.random() * Math.PI * 2;
    p.spin = opts.spin ?? (Math.random() - 0.5) * 0.5;
    p.r = color.r; p.g = color.g; p.b = color.b;
    p.opacity = opts.opacity ?? 0.85;
    p.opacity0 = p.opacity;
    // A colour to cool towards, if it is something burning rather than
    // something drifting.
    if (opts.cool != null) {
      p.cool = true;
      p.r0 = p.r; p.g0 = p.g; p.b0 = p.b;
      const b = TMP_COLOR.set(opts.cool);
      p.r1 = b.r; p.g1 = b.g; p.b1 = b.b;
    }
    this.active.push(p);
    return p;
  }

  /** The next of the flash lights to use, passing over any lent out. */
  nextLight() {
    const n = this.lights.length;
    for (let i = 0; i < n; i++) {
      const entry = this.lights[this.lightCursor = (this.lightCursor + 1) % n];
      if (!entry.held) return entry;
    }
    return this.spare || (this.spare = { light: new THREE.PointLight(), life: 0 });
  }

  /**
   * One of the flash lights, lent to something that wants a light of its own
   * for a while -- an atomic burst -- and given back with releaseLight. A
   * light brought into the scene or taken out of it recompiles every lit
   * material in it; one lent like this is already there.
   */
  holdLight() {
    const entry = this.lights.find((l) => !l.held);
    if (!entry) return null;
    entry.held = true;
    entry.life = 0;
    return entry.light;
  }

  releaseLight(light) {
    const entry = this.lights.find((l) => l.light === light);
    if (!entry) return;
    entry.held = false;
    entry.life = 0;
    light.intensity = 0;
    light.distance = 900;
  }

  flash(x, y, z, power = 1) {
    const entry = this.nextLight();
    entry.light.position.set(x, y, z);
    entry.light.color.setHex(0xffbb66);
    entry.light.intensity = 8 * power * (this.flashGain ?? 1);
    entry.light.distance = 700 * power * Math.sqrt(this.flashGain ?? 1);
    entry.life = 0.12;
    entry.fade = 0.02;
  }

  /**
   * The light of a gun going off, thrown over the turret, the deck, the sea
   * and the smoke round it: as bright as the sun for the instant the gas is
   * alight, and gone again in a few hundredths of a second. The light falls
   * off with the square of the distance, so it is the size of the charge
   * squared that says how far it reaches.
   */
  gunFlash(x, y, z, caliber) {
    const entry = this.nextLight();
    const k = 0.5 + caliber / 250;
    entry.light.position.set(x, y, z);
    entry.light.color.setHex(0xffa452);
    entry.light.intensity = 170 * k * k * (this.flashGain ?? 1);
    entry.light.distance = (90 + 160 * k) * Math.sqrt(this.flashGain ?? 1);
    entry.life = 0.14;
    entry.fade = 1e-12;
  }

  /**
   * A round in the water: the column, the collar and the swell running out.
   *
   * The mesh work is in splash.js. What is left here is the mist -- the torn
   * top of the column, which is the one part of a splash that genuinely is a
   * cloud and so is the one part a billboard tells the truth about.
   */
  splash(x, z, caliber = 152, opts = {}) {
    // All of it is water now, in splash.js -- surge, stem and the head the
    // stem breaks into. No sprite mist over it: a billboard puff over a
    // column of water reads as smoke.
    this.splashes.splash(x, z, caliber, opts);
    // Whoever is watching may be close enough to wear some of it.
    if (this.onSplash && !opts.child) this.onSplash(x, z, caliber, opts);
  }

  /** An aircraft's round into the sea. See Splashes.spout. */
  spout(x, z, caliber = 12.7) { this.splashes.spout(x, z, caliber); }

  /** Something of an aeroplane dragging through the sea. See Splashes.skim. */
  skim(x, z, vx, vz, depth, dt) { this.splashes.skim(x, z, vx, vz, depth, dt); }

  /**
   * A round striking something solid.
   *
   * One that does not get in -- shattered on the plate, glanced off it, or
   * only dented it -- does not burst and makes no cloud. What it makes is
   * sparks: a stab of flash where it struck, a shower of white-hot splinters
   * spraying back off the armour and dying out orange as they fall, a few
   * pieces of the shell itself tumbling into the sea, and a wisp of dirty
   * smoke off the burnt paint that the wind has away in a couple of seconds.
   *
   * One that goes off -- high explosive bursting on the surface, a round into
   * the ground -- is a small hard fireball that is soot almost as soon as it
   * is fire, the fragments and the smoke standing over it.
   */
  hit(x, y, z, kind, caliber = 152) {
    if (kind === 'air') { this.strike(x, y, z, caliber); return; }
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const bore = Math.max(0.04, caliber / 1000);
    // How much a round of this size throws, against a six-inch shell.
    const sz = Math.sqrt(bore / 0.152);
    const k = Math.min(1.5, this.intensity);
    if (kind === 'shatter' || kind === 'ricochet' || kind === 'splash') {
      const glance = kind === 'ricochet';
      const dent = kind === 'splash';
      // The flash: small, hard, and gone in a few hundredths of a second.
      this.flash(x, y + 1, z, 0.35 * sz);
      this.spawn({
        x, y, z, size: (2.2 + 1.6 * sz) * (dent ? 0.6 : 1), grow: 10 * sz, ttl: 0.07,
        glow: true, color: 0xffe7b8, opacity: 0.9,
      });
      // The shower. Out and up off her side: most of it goes back the way
      // the shell came, the rest everywhere. A glancing round throws its
      // sparks on along its own line, in a narrower fan.
      const n = Math.round((dent ? 10 : glance ? 24 : 44) * Math.min(2, sz) * k);
      this.sparks.shower(x, y, z, n, {
        speed: (glance ? 70 : 55) * Math.min(1.6, sz),
        life: glance ? 0.55 : 0.75,
        ny: 0.55, spread: glance ? 0.6 : 0.95,
      });
      // Pieces of the shell itself, dull and cold, into the sea.
      const bits = dent ? 1 : Math.round((glance ? 2 : 5) * k);
      for (let i = 0; i < bits; i++) {
        const d = this.sphere(0.2);
        const v = 10 + Math.random() * 22;
        this.shards.throw(x, y, z, d.x * v, Math.abs(d.y) * v + 6, d.z * v, {
          life: 2 + Math.random() * 1.5, size: (0.25 + Math.random() * 0.35) * sz, hot: i === 0 ? 1 : 0,
        });
      }
      // Burnt paint and the dust off the plate: a little, dark, and soon
      // gone -- a wisp, not a cloud.
      const wind = this.wind || WIND;
      const wisps = dent ? 1 : 2;
      for (let i = 0; i < wisps; i++) {
        const d = this.sphere(0.4);
        this.air.puff(x + d.x, y + d.y, z + d.z,
          d.x * 3 + wind.x * 0.6, 1.5 + Math.random() * 2, d.z * 3 + wind.z * 0.6, {
            delay: i * 0.04, life: 1.6 + Math.random() * 1.2,
            size: 0.9 * sz, grow: (2.6 + Math.random()) * sz,
            tone: 0.16 + Math.random() * 0.1,
          });
      }
      return;
    }
    // A burst on the surface: the same film as one inside a ship.
    const big = kind === 'citadel' ? 2.4 : kind === 'pen' ? 1.3 : 0.8;
    const s = big * Math.max(0.6, sz);
    const size = 2.8 + 3.6 * s;
    this.burstLight(x, y + 2, z, size);
    this.bursts?.blast(x, y, z, { size, power: Math.min(0.6, s / 3), tone: this.groundTone(x, z) });
    this.burstRemains(x, y, z, 0.6 * s);
  }

  /**
   * What a shell bursting in a ship throws out of her and leaves over her: a
   * spray of splinters, a few heavy pieces going up on long smoking arcs and
   * into the sea, and black smoke coming off the place after.
   */
  burstRemains(x, y, z, scale = 1) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const k = Math.min(1.5, this.intensity);
    const sc = Math.min(2.2, scale);
    // Plating, splinters, fittings: black against the sky, tumbling, most of
    // them cold.
    const bits = Math.round((9 + 11 * sc) * k);
    for (let i = 0; i < bits; i++) {
      const d = this.sphere(0.1);
      const v = (18 + Math.random() * 38) * Math.sqrt(sc);
      this.shards.throw(x, y + 1, z, d.x * v * 0.7, (0.5 + Math.random() * 0.9) * v, d.z * v * 0.7, {
        life: 2.5 + Math.random() * 3,
        size: (0.18 + Math.pow(Math.random(), 3) * 0.9) * Math.sqrt(sc),
        hot: Math.random() < 0.3 ? 0.5 + Math.random() * 0.5 : 0,
        heft: Math.random() * 0.5,
      });
    }
    // White-hot splinters, out before the eye has caught up with them.
    this.sparks.shower(x, y + 1, z, Math.round((8 + 12 * sc) * k), { speed: 60 * Math.sqrt(sc), life: 0.7, ny: 0.8, spread: 1 });
    this.wreckage(x, y + 1, z, Math.round((1.4 + 2.6 * sc) * k), { speed: 26 * Math.sqrt(sc), size: 0.5 + 0.5 * sc });
    if (this.bursts) {
      this.bursts.smoke(x, y + 1.5, z, 4 + 5.5 * scale, {
        n: Math.max(1, Math.round((1.4 + 1.2 * sc) * Math.min(1, k))), life: 11 + 4 * sc, tone: 0.09, delay: 0.8, over: 2.4, spread: 0.3, rise: 2.4 + sc,
      });
    } else this.smokeOver(x, y + 2, z, 0.9 + 0.9 * scale, { count: 6 + Math.round(4 * sc), life: 7 + 3 * sc });
  }

  /**
   * Heavy pieces of whatever went up: a hatch, a length of frame, a boiler
   * tube. Each is thrown hard, slowed by the air, falls under its own weight,
   * drags a thread of smoke the whole way and, over the sea, goes into it with
   * a spout of its own.
   */
  wreckage(x, y, z, n, { speed = 30, size = 1, vx = 0, vy = 0, vz = 0, up = 0.35 } = {}) {
    const sea = !this.groundAt || this.groundAt(x, z) <= 0;
    const floor = this.groundAt ? Math.max(0, this.groundAt(x, z)) : 0;
    for (let i = 0; i < n; i++) {
      const a = Math.random() * Math.PI * 2, el = up + Math.random() * (1.45 - up);
      const v = speed * (0.55 + 0.9 * Math.random());
      const ux = Math.cos(a) * Math.cos(el) * v + vx, uy = Math.sin(el) * v + vy, uz = Math.sin(a) * Math.cos(el) * v + vz;
      const sz = size * (0.55 + Math.pow(Math.random(), 2) * 1.2), drag = 0.28;
      // When it comes down, and where.
      let t = 0, py = y;
      while (t < 11) {
        t += 0.05;
        const e = (1 - Math.exp(-drag * t)) / drag;
        py = y + uy * e - 9.81 * (t - e) / drag;
        if (py < floor) break;
      }
      this.shards.throw(x, y, z, ux, uy, uz, { life: t + (sea ? 0 : 6), size: sz, hot: 0.7, heft: 1, floor });
      this.trails.arc(x, y, z, ux, uy, uz, {
        flight: t, floor, drag, even: true, limit: Math.round((30 + 45 * Math.min(1.3, this.intensity)) * (0.4 + 0.6 * Math.random())),
        size: 0.75 * sz, grow: 0.9 * sz, life: 1.6 + Math.random() * 1.6, tone: 0.10 + Math.random() * 0.14,
      });
      if (sea && t < 11) {
        const e = (1 - Math.exp(-drag * t)) / drag, sx = x + ux * e, zz = z + uz * e;
        this.later(t, () => this.spout(sx, zz, 20 + 25 * sz));
      }
    }
  }

  /** What a burst here throws up: earth ashore, soot and paint in a ship. */
  groundTone(x, z) {
    return this.groundAt && this.groundAt(x, z) > 0.5 ? 0.48 : null;
  }

  /**
   * The light of a blast on whatever is round it: as hard as a flash bulb for
   * a moment and then the red of the fire going out in its own smoke.
   */
  burstLight(x, y, z, size) {
    const entry = this.nextLight(), g = this.flashGain ?? 1;
    entry.light.position.set(x, y, z);
    entry.light.color.setHex(0xff9c50);
    entry.light.intensity = Math.min(24000, 26 * Math.pow(size, 1.55)) * g;
    entry.light.distance = (60 + 24 * size) * Math.sqrt(g);
    entry.life = 0.35 + 0.02 * Math.min(40, size);
    entry.fade = size > 20 ? 0.02 : 0.002;
  }

  /**
   * The smoke a burst leaves standing over where it went off: dark, dirty,
   * boiling up on its own heat and taken off by the wind as it goes. Lumpy
   * puffs of soot from the trail pool, each its own shade, so it breaks up
   * into separate gouts the way smoke does instead of fading as one ball.
   */
  smokeOver(x, y, z, scale = 1, { dark = 0.08, count = 7, life = 7 } = {}) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const k = Math.min(1.5, this.intensity);
    const wind = this.wind || WIND;
    const n = Math.max(2, Math.round(count * k * Math.min(1.6, Math.sqrt(scale))));
    for (let i = 0; i < n; i++) {
      const d = this.sphere(0.45);
      const sp = (1.5 + Math.random() * 4) * Math.sqrt(scale);
      this.air.puff(
        x + d.x * 2 * scale, y + Math.abs(d.y) * 2 * scale, z + d.z * 2 * scale,
        d.x * sp + wind.x * 0.8, 2.5 + Math.random() * 4 * Math.sqrt(scale), d.z * sp + wind.z * 0.8, {
          // Coming out of the fire over its first half second, not all at once.
          delay: 0.05 + Math.random() * 0.45,
          life: life * (0.7 + Math.random() * 0.6),
          size: (1.6 + Math.random() * 1.6) * scale, grow: (4 + Math.random() * 3.5) * scale,
          burn: 0, tone: dark + Math.random() * 0.14,
        });
    }
    // And the heavy gouts of it, torn and knotted, climbing and leaning off
    // downwind: the body of the column.
    const gouts = Math.max(2, Math.round(count * 0.6 * k));
    for (let i = 0; i < gouts; i++) {
      const up = i / gouts;
      const g = 0.05 + Math.random() * 0.12;
      this.later(up * 0.5 + Math.random() * 0.15, () => this.spawn({
        x: x + (Math.random() - 0.5) * 3 * scale, y: y + up * 4 * scale,
        z: z + (Math.random() - 0.5) * 3 * scale,
        vx: (Math.random() - 0.5) * 4 + wind.x * 0.8, vy: 5 + Math.random() * 6 * Math.sqrt(scale),
        vz: (Math.random() - 0.5) * 4 + wind.z * 0.8,
        size: (3 + Math.random() * 2.5) * scale, grow: (2.2 + Math.random() * 1.8) * scale,
        ttl: life * (0.8 + Math.random() * 0.5), drag: 0.15, lift: 0.6, billow: true,
        spin: (Math.random() - 0.5) * 0.2,
        color: TMP_COLOR.setRGB(g, g, g * 1.03).getHex(),
        cool: TMP_COLOR.setRGB(g + 0.17, g + 0.17, g + 0.18).getHex(),
        opacity: 0.7,
      }));
    }
  }

  /**
   * Something going up: a fireball, the soot it turns into, and what it throws.
   *
   * `vel` is how fast whatever blew up was going, when it was going anywhere:
   * an aeroplane at two hundred knots does not stop when her tanks go, and
   * neither does the fire. It is carried on down her track for a hundred
   * yards, smearing out as it slows, which is the shape every gun-camera film
   * of one going up has in it.
   */
  explosion(x, y, z, scale = 1, vel = null) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const size = 5 + 7 * scale;
    const floor = this.groundAt ? Math.max(0, this.groundAt(x, z)) : 0;
    const vx = vel?.x || 0, vy = vel?.y || 0, vz = vel?.z || 0;
    this.burstLight(x, y + 2, z, size);
    if (vel || y > floor + 45) {
      // In the air: her petrol, a rolling mass of fire carried on down her
      // track and going over to black, and what is left of her falling out of
      // the bottom of it.
      const go = { x: vx * 0.62, y: vy * 0.5, z: vz * 0.62 };
      this.bursts?.blast(x, y, z, { size: size * 1.45, kind: 'fuel', vel: go, power: 0.5 });
      const d = this.sphere(0.3), off = size * 0.45;
      this.later(0.08 + Math.random() * 0.14, () => this.bursts?.blast(x + d.x * off + vx * 0.1, y + d.y * off + vy * 0.1, z + d.z * off + vz * 0.1, {
        size: size * (0.7 + Math.random() * 0.3), kind: Math.random() < 0.5 ? 'fuel' : 'air', vel: { x: go.x * 0.8, y: go.y * 0.8, z: go.z * 0.8 }, power: 0.3, flash: false,
      }));
      this.wreckage(x, y, z, Math.round((2 + 2.5 * Math.min(2, scale)) * Math.min(1.5, this.intensity)), {
        speed: 20 + 6 * scale, size: 0.6 + 0.3 * scale, vx: vx * 0.7, vy: vy * 0.6, vz: vz * 0.7, up: -0.5,
      });
      return;
    }
    this.bursts?.blast(x, y, z, { size, power: Math.min(1, 0.25 + scale / 2.5), tone: this.groundTone(x, z) });
    this.burstRemains(x, y, z, scale);
  }

  /**
   * An aeroplane flown into something: a ship's side, a deck, a hillside.
   *
   * Not explosion() made bigger. What every film of a kamikaze hit shows is
   * that it has a direction. The machine is doing two hundred knots and so is
   * everything in her tanks: the fuel goes on down her track as a sheet of
   * flame that rolls along the deck and over the side, the fireball is a
   * smear rather than a ball, the wreckage sprays forward in a fan, and what
   * stands over the place a second later is the thick black smoke of burning
   * petrol, not a grey puff. If she was still carrying her bomb, a hard white
   * flash and a real detonation come up out of the middle of all that.
   *
   * `heading` is the way she was flying (radians, the sim's convention),
   * `speed` how fast, `armed` whether her bomb or fish went with her.
   */
  impact(x, y, z, { heading = null, speed = 110, armed = false, scale = 1, dive = 0.35 } = {}) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const s = scale;
    const k = Math.min(1.5, this.intensity);
    const h = Number.isFinite(heading) ? heading : Math.random() * Math.PI * 2;
    // Her track, and the two directions across it.
    const fx = Math.sin(h), fz = Math.cos(h);
    const sx = fz, sz = -fx;
    const v = clampN(speed || 110, 50, 260);
    const run = v / 110;
    const floor = this.groundAt ? Math.max(0, this.groundAt(x, z)) : 0;

    this.burstLight(x, y + 3, z, (armed ? 16 : 11) * s);

    // Where she struck: the machine herself, broken up and burst.
    this.bursts?.blast(x, y, z, { size: (armed ? 12 : 9.5) * s, power: 0.35 });

    // The petrol, carried on down her track at what is left of her speed: a
    // run of rolling fires, each further on, later and lower, so it reads as
    // one sheet of flame going along the deck and spilling off it, and then as
    // the bank of black smoke that stands along the way it went.
    const heads = Math.max(2, Math.round((armed ? 5 : 4) * Math.min(1, 0.4 + k * 0.6)));
    for (let i = 0; i < heads; i++) {
      const f = (i + 0.5) / heads;
      const d = (3 + 20 * f) * run * s * (0.8 + Math.random() * 0.4), off = (Math.random() - 0.5) * 9 * s;
      const bx = x + fx * d + sx * off, bz = z + fz * d + sz * off;
      const by = Math.max(floor + 1.5, y + 1 - dive * d * 0.4) + Math.random() * 2;
      const go = v * (0.42 - 0.2 * f), lat = (Math.random() - 0.5) * 12;
      this.later(0.03 + f * 0.16 + Math.random() * 0.04, () => this.bursts?.blast(bx, by, bz, {
        size: (armed ? 14 : 11) * s * (1.1 - f * 0.45) * (0.8 + Math.random() * 0.35), kind: 'fuel', power: 0.45, flash: i === 0,
        vel: { x: fx * go + sx * lat, y: 4 + Math.random() * 5, z: fz * go + sz * lat }, linger: 1.1,
      }));
    }
    // ...and the smoke of it going on coming off the place.
    this.bursts?.smoke(x + fx * 8 * s, y + 3, z + fz * 8 * s, (armed ? 13 : 10) * s, {
      n: Math.max(2, Math.round(4 * Math.min(1.2, k))), life: 18, tone: 0.03, rise: 4, over: 4, delay: 1.0, spread: 0.6,
    });

    // The wreckage: a fan thrown on ahead of her, low and fast, with a few
    // heavy pieces tumbling end over end and a scatter of sparks.
    const pieces = Math.round((armed ? 42 : 30) * this.intensity);
    for (let i = 0; i < pieces; i++) {
      const fwd = (0.25 + Math.random() * 0.85) * v * 0.45;
      const lat = (Math.random() - 0.5) * 2 * fwd * 0.55;
      const up = (0.05 + Math.pow(Math.random(), 1.6) * 0.55) * fwd + 3;
      this.shards.throw(x, y + 1, z,
        fx * fwd + sx * lat, up, fz * fwd + sz * lat, {
          life: 2.5 + Math.random() * 3.5,
          size: (0.3 + Math.pow(Math.random(), 2.4) * 1.5) * s,
          hot: 0,
          floor,
        });
    }
    // What she was carrying. A hard white flash and a real detonation come up
    // through the fire a beat after she hits, with plating and a column of
    // smoke going up out of the ship.
    if (armed) {
      this.later(0.06, () => {
        this.burstLight(x, y + 8, z, 18 * s);
        this.bursts?.blast(x + fx * 4 * s, y + 1, z + fz * 4 * s, { size: 17 * s, power: 0.8 });
        this.burstRemains(x + fx * 4 * s, y + 1, z + fz * 4 * s, 1.6 * s);
      });
    }

    // Low enough to be in the water: she throws the sea up as well.
    if (y < floor + 4 && floor <= 0.5) this.splash(x + fx * 10, z + fz * 10, armed ? 380 : 240);
  }

  /** Something to set off a moment from now. See update. */
  later(t, fn) {
    (this.pending || (this.pending = [])).push({ t, fn });
  }

  /** A random direction, flattened towards the horizontal by `flat` (0..1). */
  sphere(flat = 0) {
    const a = Math.random() * Math.PI * 2;
    const y = (Math.random() * 2 - 1) * (1 - flat);
    const r = Math.sqrt(Math.max(0, 1 - y * y));
    return { x: Math.cos(a) * r, y, z: Math.sin(a) * r };
  }

  /**
   * An aeroplane coming apart: the pieces thrown out of it.
   *
   * Not smoke -- smoke billows and stands still, and this is the opposite of
   * that. These are small, hard, fast things going outwards and then falling,
   * with a little burning trash among them, and they are what tells you an
   * aeroplane blew up rather than that something caught fire near you.
   */
  debris(x, y, z, n = 10, scale = 1, vel = null) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const count = Math.round(n * this.intensity);
    // What it comes down on: the sea, or the ground where there is ground --
    // and a scrap that lands ashore lies there rather than going on through.
    const floor = this.groundAt ? Math.max(0, this.groundAt(x, z)) : 0;
    const vx = vel?.x || 0, vy = vel?.y || 0, vz = vel?.z || 0;
    for (let i = 0; i < count; i++) {
      const d = this.sphere(0.2);
      const out = 16 + Math.random() * 46;
      // Torn scraps rather than dots: see shards.js. Three for every piece
      // there used to be, because most of an aeroplane is skin.
      for (let j = 0; j < 3; j++) {
        const sp = out * (0.5 + Math.random() * 0.7);
        const e = this.sphere(0.1);
        this.shards.throw(x, y, z,
          (d.x + e.x * 0.5) * sp + vx * 0.7,
          (Math.abs(d.y) + 0.25 + e.y * 0.4) * sp + vy * 0.5,
          (d.z + e.z * 0.5) * sp + vz * 0.7, {
            life: 3 + Math.random() * 3.5,
            size: (0.35 + Math.pow(Math.random(), 2) * 1.1) * scale,
            hot: 0,
            floor,
          });
      }
    }
    // And the smoke it all came out of.
    for (let i = 0; i < Math.round(4 * this.intensity); i++) {
      const d = this.sphere(0.3);
      this.air.puff(x + d.x * 2, y + d.y * 2, z + d.z * 2,
        d.x * 8 + vx * 0.2, 2 + Math.random() * 5, d.z * 8 + vz * 0.2, {
          life: 4 + Math.random() * 3, size: 3.5 * scale, grow: 5 * scale,
          tone: 0.18 + Math.random() * 0.12,
        });
    }
  }

  /**
   * Sand and earth thrown up by something ploughing through it: a keel going
   * up a beach. Pale, low and slow -- it is dust, not smoke.
   */
  dust(x, y, z, size = 1) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    for (let i = 0; i < Math.max(1, Math.round(3 * this.intensity)); i++) {
      const d = this.sphere(0.5);
      this.air.puff(x + d.x * size * 3, y + Math.abs(d.y) * size, z + d.z * size * 3,
        d.x * 3 * size, 1 + Math.random() * 2.5 * size, d.z * 3 * size, {
          life: 3 + Math.random() * 3, size: 3 * size, grow: 7 * size,
          tone: 0.62 + Math.random() * 0.14,
        });
    }
  }

  /**
   * The smoke out of a burning aeroplane on her way down.
   *
   * One puff, laid where she is now: strung together as she falls it is the
   * trail, and the trail is the thing you actually see from a mile off.
   */
  wreckSmoke(x, y, z, fire = 1) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    for (let i = 0; i < 3; i++) {
      const d = this.sphere(0.3);
      this.air.puff(x + d.x, y + d.y, z + d.z, d.x * 3, 1 + Math.random() * 2, d.z * 3, {
        life: 5 + Math.random() * 3, size: 2.4, grow: 5.5,
        burn: fire > 0 ? 0.06 : 0, tone: 0.08 + Math.random() * 0.08,
      });
    }
    if (fire > 0) {
      this.air.puff(x, y, z, 0, 0, 0, { life: 0.35, size: 3, grow: 4, burn: 0.95, tone: 0.1 });
    }
  }

  /**
   * The trail off something moving through the air: an aeroplane hit and still
   * flying, one going down, a burning piece of one.
   *
   * Laid along the line it flew since the last call, not where it is now: at
   * ninety metres a second one puff a frame is a string of beads a metre and a
   * half apart, and one every tenth of a second is a row of balls. So `run` is
   * the caller's own -- an object kept with the thing that is smoking, which
   * remembers where the last puff went -- and the puffs are laid at a fixed
   * spacing along the way from there, closer than they are wide, so what is
   * left in the sky is one continuous ribbon that swells and breaks up as it
   * ages.
   *
   * `fire` is how much of her is alight, 0 to 1. Burning, the newest of it is
   * flame -- a short streaming tongue right behind her, white at the root and
   * orange at the tip, going straight into oily black smoke. Not burning,
   * which is a glycol or an oil leak or a shot-up engine, it is a thinner,
   * paler grey. `thick` scales the lot: a heavy is four engines' worth.
   */
  smokeRun(run, x, y, z, { fire = 0, thick = 1, heavy = false } = {}) {
    if (!run || !Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    if (run.x === undefined || Math.hypot(x - run.x, y - run.y, z - run.z) > 160) {
      run.x = x; run.y = y; run.z = z;
      return;
    }
    const dx = x - run.x, dy = y - run.y, dz = z - run.z;
    const d = Math.hypot(dx, dy, dz);
    const w = (heavy ? 1.8 : 1) * Math.max(0.3, thick);
    const step = (heavy ? 2.4 : 1.6) / Math.sqrt(Math.max(0.3, Math.min(1.6, this.intensity)));
    if (d < step) return;
    const n = Math.min(40, Math.floor(d / step));
    const ux = dx / d, uy = dy / d, uz = dz / d;
    const burning = fire > 0.05;
    for (let i = 1; i <= n; i++) {
      const px = run.x + ux * step * i, py = run.y + uy * step * i, pz = run.z + uz * step * i;
      const j = () => (Math.random() - 0.5);
      // The smoke.
      this.air.puff(px + j() * 0.6 * w, py + j() * 0.6 * w, pz + j() * 0.6 * w,
        j() * 1.6, 0.6 + Math.random() * 0.8, j() * 1.6, {
          life: (burning ? 6.5 : 4.5) * (0.8 + Math.random() * 0.4) * Math.min(1.4, 0.6 + thick * 0.5),
          size: (burning ? 1.3 : 0.9) * w * (0.8 + Math.random() * 0.4),
          grow: (burning ? 4.2 : 3) * w,
          burn: burning ? 0.035 : 0,
          tone: burning ? 0.04 + Math.random() * 0.07 : 0.34 + Math.random() * 0.12,
        });
      // And the flame, streaming back off her, only as long as it lasts.
      if (burning && Math.random() < Math.min(1, fire + 0.25)) {
        this.air.puff(px + j() * 0.4 * w, py + j() * 0.4 * w, pz + j() * 0.4 * w,
          j() * 0.8, 0.4, j() * 0.8, {
            life: (0.16 + Math.random() * 0.14) * (heavy ? 1.5 : 1),
            size: (1.5 + Math.random() * 1.0) * w, grow: 1.6 * w,
            burn: 0.96, tone: 0.08,
          });
      }
    }
    run.x += ux * step * n; run.y += uy * step * n; run.z += uz * step * n;
  }

  /**
   * A gun going off: the flash, and then the smoke that stands there.
   *
   * The work is in muzzleblast.js. What is left here is the light the flash
   * throws on the ship, and working out which way the bore is pointing when
   * the caller only knows the bearing.
   *
   * `aim` is the barrel's own line, elevation and all, when the model knows
   * it; without it the blast goes out level on `bearing`.
   */
  muzzle(x, y, z, bearing, caliber = 152, aim = null) {
    const d = aim
      ? MUZZLE_DIR.copy(aim).normalize()
      : MUZZLE_DIR.set(Math.sin(bearing), 0.04, Math.cos(bearing)).normalize();
    // A turret's barrels go off together and light the same water: one light
    // for the lot, out in the middle of the fire in front of the muzzles.
    if (!this.blasts.near(x, y, z)) {
      const L = blastSize(caliber);
      this.gunFlash(x + d.x * 0.35 * L, y + d.y * 0.35 * L + 2, z + d.z * 0.35 * L, caliber);
    }
    this.blasts.fire(x, y, z, d, caliber);
  }

  /**
   * A burst out of an aircraft's gun: the flicker at the muzzle and the thread
   * of smoke that goes astern with it.
   *
   * Not `muzzle`, which is scaled for a naval mounting and would hang a bank
   * of propellant smoke the size of a destroyer off a fighter's wing. What you
   * see of a fifty firing is a small hot flicker on the leading edge, gone in
   * a twentieth of a second, and a grey thread streaming back over the panel.
   *
   * `dx, dy, dz` is the way the bore is pointing, which is her nose rather
   * than her flight path.
   */
  wingGun(x, y, z, dx, dy, dz, calibre = 12.7) {
    const k = 0.55 + calibre / 26;
    this.air.puff(x + dx * 1.4, y + dy * 1.4, z + dz * 1.4, -dx * 14, -dy * 14, -dz * 14, {
      life: 0.6, size: 0.35 * k, grow: 1.8 * k, tone: 0.6, burn: 0.08,
    });
  }

  /**
   * A heavy anti-aircraft round bursting: the flash, and the black puff that
   * hangs there afterwards.
   *
   * This is what a miss looks like, and nearly all of them are misses. The
   * shell is fused for a time of flight and goes off wherever it happens to be
   * when the fuse runs out, which is why the sky over a ship under air attack
   * fills up with these whether or not anything is being hit.
   */
  flakBurst(x, y, z, caliber = 127) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const scale = 0.4 + caliber / 200;
    // Black -- American and British heavy flak burst black, and it is the one
    // thing every gun-camera film of an attack has in it: a wink of orange
    // inside a knot of smoke thrown out every way at once, tight and hard for
    // the first second, that then hangs there, turning over, and is still
    // there as a ragged smudge when the aeroplanes have gone.
    if (this.bursts) {
      this.bursts.flash(x, y, z, 6.5 * scale, { life: 0.09 });
      const rot = Math.random() * 6.283, d = this.sphere(0);
      for (let i = this.intensity >= 0.9 && this.bursts.cards.length < 300 ? 0 : 1; i < 2; i++) {
        this.bursts.card({
          kind: 'air', x: x + d.x * (1 - i) * 1.6 * scale, y: y + d.y * (1 - i) * 1.6 * scale, z: z + d.z * (1 - i) * 1.6 * scale,
          w: (i ? 7.5 : 5.6) * scale * (0.85 + Math.random() * 0.3), rate: 2.0, life: 11 + Math.random() * 6,
          tone: 0.02 + Math.random() * 0.07, fire: 1.3, rot: rot + (1 - i) * (1.6 + Math.random() * 3), turn: (Math.random() - 0.5) * 0.05, rise: 0.3,
        });
      }
    }
    // The shell case going out of it, too fast to be anything but a glint.
    for (let i = 0; i < Math.round(4 * Math.min(1.5, this.intensity)); i++) {
      const d = this.sphere(0);
      const sp = 40 + Math.random() * 50;
      this.shards.throw(x, y, z, d.x * sp, d.y * sp, d.z * sp,
        { life: 1.2 + Math.random(), size: 0.3 * scale, hot: 0 });
    }
  }

  /**
   * `kg` of explosive going off under the water at (x, y, z): a torpedo, a
   * depth charge, a Hedgehog's or an RBU's bomb. What it throws up at the
   * surface is the splash's (see splash); this is what is seen under it.
   */
  underwaterBlast(x, y, z, kg) {
    this.underwater.blast(x, y, z, kg);
  }

  /**
   * A thermite anti-aircraft rocket bursting (the Hyuga's 12 cm): a short
   * hard flash, a little white smoke where the case split, and its pellets
   * thrown on forward along its line, burning, each trailing white smoke.
   */
  thermite(x, y, z, dx, dy, dz, speed = 150) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    this.air.puff(x, y, z, 0, 0, 0, { life: 0.16, size: 2.6, grow: 14, burn: 0.99, tone: 0.1 });
    this.air.puff(x, y, z, dx * 4, dy * 4 + 0.4, dz * 4, { life: 3.2, size: 2.2, grow: 3.2, burn: 0, tone: 0.92 });
    this.thermiteBursts.burst(x, y, z, dx, dy, dz, speed, Math.round(16 * Math.min(1.4, this.intensity)));
  }

  /**
   * A salvo of flares and chaff off a modern aeroplane: each flare a white-hot
   * point falling away behind her on the line the simulation gave it, with a
   * thick white trail curling off it, and a glitter of foil round her tail.
   *
   * `list` is [vx, vy, vz, life] a flare, as the simulation threw them; the
   * flight is worked out here the same way it is there (see stepChaff), and
   * laid in one go, each puff waiting its turn.
   */
  flares(x, y, z, list) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z) || !Array.isArray(list)) return;
    const step = 0.05;
    for (const f of list) {
      let [vx, vy, vz, life] = f;
      let px = x, py = y, pz = z;
      for (let t = 0, k = 0; t < life && py > 0; t += step, k++) {
        // The flare itself: brightest at first, burning down as it goes.
        const left = 1 - t / life;
        this.air.puff(px, py, pz, 0, 0, 0, {
          delay: t, life: 0.14, size: 1.2 + 1.4 * left, grow: 2, burn: 0.99, tone: 1,
        });
        // And its smoke, every other step.
        if (k % 2 === 0) {
          this.air.puff(px, py, pz, (Math.random() - 0.5) * 0.8, 0.4, (Math.random() - 0.5) * 0.8, {
            delay: t, life: 2.6 + Math.random() * 1.2, size: 0.9, grow: 2.4, burn: 0, tone: 0.95,
          });
        }
        const drag = Math.exp(-1.4 * step);
        vx *= drag; vz *= drag;
        vy = Math.max(-28, vy - 9.8 * 0.6 * step);
        px += vx * step; py += vy * step; pz += vz * step;
      }
    }
    // The chaff: a cloud of foil glinting as it spreads behind her.
    for (let i = 0; i < Math.round(14 * Math.min(1.5, this.intensity)); i++) {
      const d = this.sphere(0);
      const sp = 6 + Math.random() * 14;
      this.shards.throw(x, y, z, d.x * sp, d.y * sp, d.z * sp,
        { life: 1.6 + Math.random() * 1.6, size: 0.12 + Math.random() * 0.12, hot: 0 });
    }
  }

  /**
   * A round arriving on an aeroplane: a spark off the metal, a scrap or two of
   * her skin, and a pinch of grey where it went in.
   */
  strike(x, y, z, caliber = 8) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    const k = 0.6 + caliber / 20;
    this.air.puff(x, y, z, 0, 0, 0, { life: 0.12, size: 0.8 * k, grow: 3 * k, burn: 0.98, tone: 0.1 });
    for (let i = 0; i < 3; i++) {
      const d = this.sphere(0);
      const sp = 12 + Math.random() * 25;
      this.shards.throw(x, y, z, d.x * sp, d.y * sp, d.z * sp,
        { life: 1 + Math.random() * 1.5, size: 0.18 + Math.random() * 0.25, hot: i === 0 ? 1 : 0 });
    }
    this.air.puff(x, y, z, (Math.random() - 0.5) * 2, 0.5, (Math.random() - 0.5) * 2,
      { life: 1.4, size: 0.7 * k, grow: 2.2 * k, tone: 0.42 });
  }

  /**
   * Something burning aboard a ship.
   *
   * `heat` is how hard, 0 to 1, and it changes what a fire looks like rather
   * than only how much of it there is. A small one is a yellow flicker with a
   * thread of grey over it. A big one has a bright core with dark red rolling
   * out of the top of it, embers going up on the draught, and a column of
   * black that leans away and spreads -- which is what you actually see from
   * ten miles off, long before you can see the ship.
   */
  fire(x, y, z, heat = 0.5) {
    // A ship on fire is a black column, not an orange glow.
    //
    // What you see of a fuel fire from any distance at all is the smoke: an
    // oily, near-black, boiling column that leaves the flame in a narrow neck
    // and doubles its width every few seconds as it climbs, lit from below and
    // black everywhere else. The flame itself is small, low, and almost all of
    // it is at the bottom -- and it is where the light comes from.
    const h = Math.max(0.12, Math.min(1, heat));
    // The seat of it: bright, low, and short-lived, sitting in the fuel.
    this.spawn({
      x: x + (Math.random() - 0.5) * 5 * h, y: y + 1.5,
      z: z + (Math.random() - 0.5) * 5 * h,
      vy: 6 + Math.random() * 5 * h, size: 3.5 + 6 * h, grow: 7 + 8 * h,
      ttl: 0.6 + 0.4 * h, glow: true, billow: true,
      color: h > 0.6 ? 0xfff2c8 : 0xffc061, cool: 0xd8451c, opacity: 0.95,
    });
    // Flame rolling off the top of the seat, where the colour is.
    this.spawn({
      x: x + (Math.random() - 0.5) * 7 * h, y: y + 5 + 4 * h,
      z: z + (Math.random() - 0.5) * 7 * h,
      vy: 9 + 7 * h, vx: (Math.random() - 0.5) * 3, vz: (Math.random() - 0.5) * 3,
      size: 6 + 8 * h, grow: 13 + 12 * h, ttl: 0.9 + 0.7 * h,
      glow: true, billow: true,
      color: 0xff7a24, cool: 0x2a1a12, opacity: 0.55 + 0.3 * h,
    });
    // Embers, on the draught the fire makes itself.
    if (Math.random() < h) {
      this.spawn({
        x: x + (Math.random() - 0.5) * 10, y: y + 8,
        z: z + (Math.random() - 0.5) * 10,
        vy: 16 + Math.random() * 18, vx: (Math.random() - 0.5) * 9,
        vz: (Math.random() - 0.5) * 9,
        size: 1.1, grow: 0.4, ttl: 1.4 + Math.random(), glow: true,
        color: 0xffbe5e, cool: 0x30231a, opacity: 0.9,
      });
    }
    // And the column. Two puffs a call rather than one, started narrow right
    // over the flame and given a long life and a lot of growth, so what builds
    // up over a burning ship is a tall boiling stack rather than a haze that
    // has blown away by the time the next one is spawned.
    //
    // Not a solid black cone, though. Smoke is translucent at its edges and
    // thick only in knots; it comes off the fire in separate gouts, each a
    // shade of its own, and the wind takes it -- so the column leans and
    // shreds as it climbs instead of standing up as a funnel of ink.
    const wind = this.wind || WIND;
    for (let i = 0; i < 2; i++) {
      const up = i * 0.5 + Math.random() * 0.5;
      // Each gout its own grey: from the near-black of burning oil to the
      // brown-grey of paint and wood, and paler in a small fire.
      const g = (h > 0.5 ? 0.07 : 0.2) + Math.random() * 0.1;
      const col = TMP_COLOR.setRGB(g * 1.04, g, g * 0.95).getHex();
      this.spawn({
        x: x + (Math.random() - 0.5) * (3 + up * 10) * h,
        y: y + 8 + up * 22 * h,
        z: z + (Math.random() - 0.5) * (3 + up * 10) * h,
        vy: 9 + 8 * h + Math.random() * 4,
        vx: (Math.random() - 0.5) * 5 + wind.x * (0.5 + up),
        vz: (Math.random() - 0.5) * 5 + wind.z * (0.5 + up),
        size: (5 + 7 * h) * (0.8 + up * 0.8) * (0.8 + Math.random() * 0.5),
        // Spreading as it climbs, but by mixing, which is slow: grown at the
        // rate it used to be, a minute's smoke was a single blur three
        // hundred metres across with no shape left in it.
        grow: (4 + 7 * h) * (0.8 + Math.random() * 0.5),
        ttl: 10 + 12 * h + Math.random() * 4, drag: 0.02, billow: Math.random() < 0.7,
        lift: 1.4 + 2.0 * h, spin: (Math.random() - 0.5) * 0.25,
        color: col,
        // Paler as it thins and spreads, the way a column greys toward its top.
        cool: TMP_COLOR.setRGB(g + 0.16, g + 0.16, g + 0.17).getHex(),
        opacity: 0.4 + 0.32 * h,
      });
    }
  }

  funnelSmoke(x, y, z, load) {
    // A wisp, carried off on the wind and torn up as it goes, not a ball.
    const wind = this.wind || WIND;
    const g = 0.17 + Math.random() * 0.08;
    this.spawn({
      x: x + (Math.random() - 0.5) * 1.5, y, z: z + (Math.random() - 0.5) * 1.5,
      vy: 3 + load * 4, vx: (Math.random() - 0.5) * 1.5 + wind.x, vz: (Math.random() - 0.5) * 1.5 + wind.z,
      size: 3.5 + Math.random() * 2, grow: 3.5 + Math.random() * 3, ttl: 5 + Math.random() * 2,
      drag: 0.03, lift: 0.2, spin: (Math.random() - 0.5) * 0.3,
      color: TMP_COLOR.setRGB(g, g * 1.02, g * 1.06).getHex(),
      cool: 0x5a5f66, opacity: 0.2 + load * 0.2,
    });
  }

  /**
   * A magazine going up.
   *
   * Not a bigger explosion. What everybody who ever saw one describes is the
   * column: a mile of black smoke standing over the place where the ship was,
   * going up far faster than smoke has any business going and hanging there
   * long after the noise has gone. So that is what this is -- the flash at the
   * bottom is almost incidental, and it is over in a second.
   */
  magazine(x, y, z, scale = 1) {
    if (!Number.isFinite(x) || !Number.isFinite(y) || !Number.isFinite(z)) return;
    // The Hood, the Barham, the Arizona: a white light, and then a wall of
    // fire going up out of her faster than anything that size should move,
    // wreckage arcing out of the head of it trailing smoke, a white ring
    // running out over the sea; the fire rolling over on itself and going to
    // black from the outside in; and the cloud standing over the place, still
    // climbing, long after.
    const s = scale;
    const big = 2 + 8 * Math.min(8, 4 * s);
    const k = Math.min(1.3, this.intensity);
    const floor = this.groundAt ? Math.max(0, this.groundAt(x, z)) : 0;
    const sea = floor <= 0.5 && y < 60;
    this.burstLight(x, y + big * 0.5, z, big * 1.3);
    const B = this.bursts;
    if (B) {
      B.flash(x, y + big * 0.4, z, big * 4, { life: 0.24 });
      B.blast(x, y, z, { size: big, power: 1, flash: false, linger: 1.15 });
      // The pillar: cordite burning as it goes up.
      // Several together, each let go a little later and left lower than the
      // last, stood on end, so they roll into one another and it is one thing.
      const heads = Math.round(3 + 2 * Math.min(1, k));
      for (let i = 0; i < heads; i++) {
        const f = 1 - i / heads, side = (Math.random() - 0.5) * big * 0.35, deep = (Math.random() - 0.5) * big * 0.35;
        B.card({ kind: 'fuel', x: x + side, y: y + big * (0.25 + 0.55 * f), z: z + deep, w: big * (0.85 + 0.35 * f), vy: big * (0.35 + 1.5 * f), drag: 1.0,
          delay: 0.03 + i * 0.09, life: (20 + big * 0.2) * (0.75 + 0.35 * Math.random()), rate: 0.95 * Math.sqrt(16 / big) * (0.8 + 0.3 * Math.random()),
          fire: 1.5, tone: 0.03 + 0.05 * Math.random(), rise: 2.5 + big * 0.05, rot: (Math.random() < 0.5 ? 1 : -1) * Math.PI * (0.35 + 0.3 * Math.random()), turn: (Math.random() - 0.5) * 0.04 });
      }
      // Not one bang: the rest of what is in there, finding the fire.
      const more = Math.round((s > 0.6 ? 4 : 1) * Math.min(1, 0.5 + k * 0.5));
      for (let i = 0; i < more; i++) {
        const d = this.sphere(0.4), off = big * (0.35 + 0.35 * Math.random()), sz = big * (0.3 + Math.random() * 0.25);
        this.later(0.18 + i * i * 0.28 + Math.random() * 0.3, () => {
          B.blast(x + d.x * off, y + (i % 2 ? Math.abs(d.y) * off : 0), z + d.z * off, { size: sz, kind: i % 2 ? 'fuel' : 'ground', power: 0.9, flash: false });
          this.burstLight(x + d.x * off, y + sz * 0.5, z + d.z * off, sz);
        });
      }
      // The column, seen from the other end of the map.
      B.smoke(x, y + big * 0.5, z, big * 0.95, { n: Math.round(6 * Math.min(1, 0.4 + k * 0.6)), life: 34 + big * 0.25, tone: 0.05,
        rise: 3.5 + big * 0.07, over: 9, delay: 2.2, spread: 0.4 });
      if (sea) {
        B.ring(x, z, big * 5.5, { life: 1.9 });
        // And the sea it blew flat, thrown out along the surface as a bank of
        // spray and steam.
        const n = Math.round(11 * Math.min(1, 0.4 + k * 0.6));
        for (let i = 0; i < n; i++) {
          const a = ((i + Math.random() * 0.7) / n) * Math.PI * 2, v = big * (0.9 + Math.random() * 0.5);
          B.card({ kind: 'air', x: x + Math.cos(a) * big * 0.5, y: big * 0.1, z: z + Math.sin(a) * big * 0.5, vx: Math.cos(a) * v, vz: Math.sin(a) * v,
            drag: 1.0, w: big * (1.3 + Math.random() * 0.5), from: 0.5, fire: 0, tone: 1.3, thick: 0.15, life: 7 + Math.random() * 4, rate: 0.5, delay: 0.1, flat: 0.34 });
        }
      }
    }
    this.burstRemains(x, y + 2 * s, z, Math.min(2.2, 1.6 * s));
    // Her: plating, guns' shields, boats, thrown a thousand feet.
    this.wreckage(x, y + big * 0.2, z, Math.round((4 + 10 * Math.min(1.6, s)) * k), { speed: 22 + 8 * Math.sqrt(big), size: 1 + 0.9 * Math.min(2, s), up: 0.45 });
  }

  /** `camera` is what the gun smoke is sorted against; see muzzleblast.js. */
  update(dt, camera) {
    if (this.pending && this.pending.length) {
      const due = [];
      this.pending = this.pending.filter((q) => ((q.t -= dt) > 0 ? true : (due.push(q), false)));
      for (const q of due) q.fn();
    }
    this.splashes.update(dt);
    this.blasts.update(dt, camera);
    this.trails.update(dt);
    this.air.update(dt);
    this.shards.update(dt);
    this.thermiteBursts.update(dt);
    this.underwater.update(dt, this.scene.fog);
    this.sparks.update(dt);
    for (let i = this.active.length - 1; i >= 0; i--) {
      const p = this.active[i];
      p.life += dt;
      const k = p.life / p.ttl;
      if (k >= 1) {
        // Out of order: which one fills the gap does not matter, and a splice
        // in the middle of nine hundred does.
        const last = this.active.pop();
        if (last !== p) this.active[i] = last;
        continue;
      }
      drift(p, dt);
      p.x += p.vx * dt;
      p.y = Math.max(0.5, p.y + p.vy * dt);
      p.z += p.vz * dt;
      p.scale = p.size + p.grow * p.life;
      p.rotation += p.spin * dt;
      // How it goes out. A puff of smoke thins evenly; a lump of burning fuel
      // is at its brightest immediately and cools through orange to black,
      // which is the whole difference between a fireball and a fog bank.
      if (p.cool) {
        p.r = p.r0 + (p.r1 - p.r0) * k;
        p.g = p.g0 + (p.g1 - p.g0) * k;
        p.b = p.b0 + (p.b1 - p.b0) * k;
        p.opacity = p.opacity0 * Math.min(1, (1 - k) * 2.2);
      } else {
        p.opacity = p.opacity0 * (1 - k * k);
      }
      // Smoke thickens out of nothing over its first moments rather than
      // appearing whole: a puff that pops in at full strength is a card being
      // laid down, and a column of them flickers.
      if (!p.glow) p.opacity *= Math.min(1, p.life / Math.min(0.35, p.ttl * 0.12));
    }
    for (const p of this.active) this.puffs.add(p);
    this.puffs.write(camera);
    this.stepLights(dt);
  }

  /** The flashes' lights dying away. */
  stepLights(dt) {
    for (const l of this.lights) {
      if (l.life > 0 && !l.held) {
        l.life -= dt;
        l.light.intensity *= Math.pow(l.fade ?? 0.02, dt);
        if (l.life <= 0) l.light.intensity = 0;
      }
    }
  }
}
