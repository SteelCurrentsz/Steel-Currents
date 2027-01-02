// The battle's sound: every noise put where it happened and heard from where
// the camera is.
//
// The sounds themselves are built in sfx.js, sample by sample, in a worker so
// the battle never waits on one. What this file does is the hearing: a gun
// fifteen hundred metres off arrives a beat and a half after its flash, a
// great deal quieter than one alongside and with the crack gone out of it,
// because air takes the top off a sound long before it takes the bottom. A
// ship close aboard is heard working through the water and her machinery
// turning; one going down is heard creaking. Bring the camera in on any of
// it and it gets louder and brighter, because you are nearer to it.
//
// Nothing here is allowed to stop the game. Web Audio refuses a value that is
// not a number -- `AudioParam` and the schedulers all throw "the provided
// value is non-finite" rather than ignoring it -- and every figure in this
// file is worked out from something that happened in the battle. So every
// number is checked on the way in, and a sound that cannot be worked out is
// simply not played.

import { getSettings } from './settings.js';
import { sfxKit, RECIPES, rng } from './sfx.js';
import { GPU } from './render/gpusafe.js';

/** A number, or the fallback -- so nothing that is not a number reaches the API. */
function num(v, fallback = 0) { return Number.isFinite(v) ? v : fallback; }

/** A number held between two others, with anything that is not a number at `lo`. */
function span(v, lo, hi, fallback = lo) {
  if (!Number.isFinite(v)) return fallback;
  return v < lo ? lo : v > hi ? hi : v;
}

/** The rate the takes are built at: all a sound at a distance needs, and quick. */
const BUILD_RATE = 32000;
/** Sound in air, metres a second. */
const SPEED_OF_SOUND = 343;
/** The longest a sound is held back for its distance: past it, it is too quiet to matter. */
const MAX_DELAY = 1.6;
const MAX_VOICES = 48;
/** How many ships are heard working through the water at once, nearest first. */
const SHIP_VOICES = 4;

/**
 * The order the takes are built in: what is heard in the first seconds of a
 * battle first, the rare things last.
 */
const BUILD_ORDER = [
  'gunMedium', 'gunHeavy', 'gunLight', 'splashSmall', 'splashLarge', 'sea', 'wash',
  'turbines', 'boomSmall', 'clang', 'pom', 'rattle', 'boomInside', 'boomLarge',
  'ricochet', 'shatter', 'splashBomb', 'launch', 'rocket', 'torpHit', 'crash', 'creak', 'groan',
  'bang', 'vent', 'magazine', 'wind', 'diesels', 'alarm', 'shellAir',
];

function seedOf(name, take) {
  let h = 2166136261;
  for (let i = 0; i < name.length; i++) h = Math.imul(h ^ name.charCodeAt(i), 16777619);
  return (h ^ Math.imul(take + 1, 0x9E3779B1)) >>> 0;
}

/**
 * Ease an audio parameter toward `v` -- but not every frame. Each call puts an
 * event on the parameter's timeline, and a sound updated sixty times a second
 * for the length of a battle piled up tens of thousands of them: on an iPad,
 * where the sound is run by the same process as the graphics, that was more
 * than it would carry. So a change too small to hear is skipped, and none is
 * sent sooner than a tenth of a second after the last.
 */
function glide(param, v, now, tc) {
  if (!param || !Number.isFinite(v)) return;
  const last = param.__v;
  const ago = now - (param.__t ?? -1e9);
  if (last != null) {
    const small = Math.abs(v - last) <= 0.03 * Math.max(Math.abs(last), 0.02);
    if (ago < 0.08 || (small && ago < 0.6)) return;
  }
  param.__v = v; param.__t = now;
  param.setTargetAtTime(v, now, tc);
}

export class Audio {
  constructor() {
    this.ctx = null;
    this.master = null;
    this.enabled = true;
    this.bank = new Map();
    this.voices = 0;
    this.recent = new Map();
    this.ear = { x: 0, y: 30, z: 0, rx: 1, rz: 0, set: false };
    this.shipVoices = new Map();
    this.creaks = new Map();
    this.ambience = null;
  }

  ensure() {
    if (this.ctx) return this.ctx;
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) { this.enabled = false; return null; }
    this.ctx = new Ctx();
    const ctx = this.ctx;
    this.master = ctx.createGain();
    this.master.gain.value = span(getSettings().volume / 100, 0, 1);
    this.master.connect(ctx.destination);
    // Everything that happens goes through one compressor, the way an ear
    // closes up under gunfire: a broadside alongside is not allowed to clip,
    // and the sea goes quiet under it for a moment.
    const comp = ctx.createDynamicsCompressor();
    comp.threshold.value = -16;
    comp.knee.value = 10;
    comp.ratio.value = 5;
    comp.attack.value = 0.004;
    comp.release.value = 0.35;
    comp.connect(this.master);
    this.sfx = ctx.createGain();
    this.sfx.gain.value = 0.85;
    // A shell bursting close by stuns the ear: everything goes dull and far
    // away for a moment and comes back (see deafen). Wide open the rest of
    // the time, and the ambience goes through it too.
    this.muffle = ctx.createBiquadFilter();
    this.muffle.type = 'lowpass';
    this.muffle.frequency.value = 20000;
    this.muffle.Q.value = 0.6;
    this.muffle.connect(comp);
    this.sfx.connect(this.muffle);
    this.amb = ctx.createGain();
    this.amb.gain.value = 1;
    this.amb.connect(this.muffle);
    this.startBuilding();
    return ctx;
  }

  resume() { const c = this.ensure(); if (c && c.state === 'suspended') c.resume(); }
  /** Silent while nobody can see the battle: put away, or its picture lost. */
  hush(on) {
    const c = this.ctx;
    if (!c || c.state === 'closed') return;
    if (on) { if (c.state === 'running') { this.hushed = true; c.suspend().catch(() => {}); } }
    else if (this.hushed) { this.hushed = false; c.resume().catch(() => {}); }
  }

  setVolume(v) { if (this.master) this.master.gain.value = span(v / 100, 0, 1); }

  // ------------------------------------------------------------ building ----

  /**
   * Every take of every sound, built off the main thread: one at a time, in
   * the order they are wanted. Without a worker -- a host that refuses one --
   * they are built here instead, one between frames.
   */
  startBuilding() {
    const jobs = [];
    for (const name of BUILD_ORDER) {
      const r = RECIPES[name];
      if (!r) continue;
      for (let take = 0; take < r.takes; take++) jobs.push({ name, take });
    }
    this.jobs = jobs;
    try {
      const src = `const K = (${sfxKit.toString()})();\n`
        + 'onmessage = (e) => { const { name, take, sr, seed } = e.data;'
        + ' const chs = K.RECIPES[name].make(sr, K.rng(seed));'
        + ' postMessage({ name, take, sr, chs }, chs.map((c) => c.buffer)); };';
      const url = URL.createObjectURL(new Blob([src], { type: 'text/javascript' }));
      const w = new Worker(url);
      w.onmessage = (e) => { this.store(e.data); this.nextJob(); };
      w.onerror = (e) => {
        if (e && e.preventDefault) e.preventDefault();
        this.worker = null;
        try { w.terminate(); } catch { /* gone */ }
        // Whatever was in hand goes back on the list for the main thread.
        if (this.inHand) this.jobs.unshift(this.inHand);
        this.inHand = null;
        this.buildHere();
      };
      this.worker = w;
      this.nextJob();
    } catch {
      this.worker = null;
      this.buildHere();
    }
  }

  nextJob() {
    const job = this.jobs.shift();
    this.inHand = job || null;
    if (!job || !this.worker) return;
    this.worker.postMessage({ ...job, sr: BUILD_RATE, seed: seedOf(job.name, job.take) });
  }

  buildHere() {
    const step = () => {
      const job = this.jobs.shift();
      if (!job) return;
      try {
        const chs = RECIPES[job.name].make(BUILD_RATE, rng(seedOf(job.name, job.take)));
        this.store({ ...job, sr: BUILD_RATE, chs });
      } catch { /* that one is not heard */ }
      setTimeout(step, 60);
    };
    setTimeout(step, 0);
  }

  store({ name, sr, chs }) {
    const ctx = this.ctx;
    if (!ctx || !chs || !chs.length) return;
    try {
      const buf = ctx.createBuffer(chs.length, chs[0].length, sr);
      chs.forEach((c, i) => buf.copyToChannel ? buf.copyToChannel(c, i) : buf.getChannelData(i).set(c));
      if (!this.bank.has(name)) this.bank.set(name, []);
      this.bank.get(name).push(buf);
      // A loop that was waiting on its take starts now.
      if (this.ambience && (name === 'sea' || name === 'wind')) this.startAmbienceLoops();
    } catch { /* a buffer the device would not make */ }
  }

  take(name) {
    const list = this.bank.get(name);
    if (!list || !list.length) return null;
    return list[(Math.random() * list.length) | 0];
  }

  // ------------------------------------------------------------- hearing ----

  /** Where the ears are: the camera, every frame. */
  listen(camera) {
    if (!camera || !camera.position) return;
    const p = camera.position;
    if (!Number.isFinite(p.x) || !Number.isFinite(p.y) || !Number.isFinite(p.z)) return;
    const e = camera.matrixWorld && camera.matrixWorld.elements;
    let rx = 1, rz = 0;
    if (e && Number.isFinite(e[0]) && Number.isFinite(e[2])) {
      const l = Math.hypot(e[0], e[2]);
      if (l > 1e-4) { rx = e[0] / l; rz = e[2] / l; }
    }
    this.ear = { x: p.x, y: p.y, z: p.z, rx, rz, set: true };
    this.updateAmbience();
  }

  /**
   * How a sound at `at` reaches the camera: how loud, how dull, which side
   * and how late. `at` is a point in the world; nothing is a sound at the
   * ears themselves (the ship's own alarm); and a bare number is the old 0..1
   * of how far off, for a caller that has no point to give.
   */
  hear(at, ref) {
    if (at == null) return { g: 1, fc: 20000, pan: 0, delay: 0 };
    if (typeof at === 'number') {
      const f = span(at, 0, 1, 1);
      return { g: (1 - f) * (1 - f), fc: 20000 * (1 - f) + 300, pan: 0, delay: 0 };
    }
    const ear = this.ear;
    const x = num(at.x, NaN), z = num(at.z, NaN);
    if (!Number.isFinite(x) || !Number.isFinite(z)) return null;
    const y = num(at.y, 4);
    const dx = x - ear.x, dy = y - ear.y, dz = z - ear.z;
    const d = Math.hypot(dx, dy, dz);
    // Spreading: half as loud for twice as far, once past the sound's own size.
    const g = ref / Math.max(ref, d);
    // And the air: the top goes first.
    const fc = span(19000 / (1 + d / 260), 160, 19000);
    const side = d > 1 ? (dx * ear.rx + dz * ear.rz) / d : 0;
    const pan = span(side * Math.min(1, d / 40) * 0.8, -0.8, 0.8, 0);
    const delay = Math.min(MAX_DELAY, d / SPEED_OF_SOUND);
    return { g, fc, pan, delay, d };
  }

  /**
   * One sound, once, where it happened. `level` is how loud it is at `ref`
   * metres; `rate` pitches it (and its length) by that much; `dull` takes more
   * of the top off, for something heard through a hull or the sea.
   */
  play(name, at, { level = 1, ref = 200, rate = 1, dull = 1, after = 0 } = {}) {
    const ctx = this.ensure(); if (!ctx) return;
    const buf = this.take(name);
    if (!buf) return;
    const h = this.hear(at, span(ref, 1, 1e5, 200));
    if (!h) return;
    const g = h.g * span(level, 0, 4, 0);
    if (g < 0.0025) return;
    if (this.voices >= MAX_VOICES || (this.voices >= MAX_VOICES * 0.7 && g < 0.06)) return;
    // The same noise at the same place in the same instant is one noise: a
    // salvo of nine landing together is not nine times as loud.
    // (A burst put down round by round is not: those are held apart on purpose.)
    if (at && typeof at === 'object' && !(after > 0)) {
      const key = `${name}|${Math.round(num(at.x) / 30)}|${Math.round(num(at.z) / 30)}`;
      const last = this.recent.get(key);
      if (last != null && ctx.currentTime - last < 0.04) return;
      this.recent.set(key, ctx.currentTime);
      if (this.recent.size > 200) this.recent.clear();
    }
    try {
      const src = ctx.createBufferSource();
      src.buffer = buf;
      src.playbackRate.value = span(rate * (0.96 + Math.random() * 0.08), 0.25, 4, 1);
      const gain = ctx.createGain();
      gain.gain.value = span(g, 0, 4, 0);
      const lp = ctx.createBiquadFilter();
      lp.type = 'lowpass';
      lp.frequency.value = span(h.fc / span(dull, 1, 40, 1), 60, 20000, 20000);
      lp.Q.value = 0.5;
      let tail = src.connect(gain).connect(lp);
      if (ctx.createStereoPanner) {
        const pan = ctx.createStereoPanner();
        pan.pan.value = h.pan;
        tail = tail.connect(pan);
      }
      tail.connect(this.sfx);
      this.voices++;
      src.onended = () => { this.voices--; try { src.disconnect(); gain.disconnect(); lp.disconnect(); } catch { /* gone */ } };
      src.start(ctx.currentTime + 0.005 + h.delay + span(after, 0, 10, 0));
    } catch { /* not heard */ }
  }

  // ---------------------------------------------------------------- guns ----

  /**
   * A gun, or a turret's worth of them, going off at `at`. Heavier guns are
   * louder and carry further, and what is heard of them from far off is the
   * roll and not the crack -- the air sees to that.
   */
  gun(caliber = 152, at = null, barrels = 1) {
    const cal = span(caliber, 7, 510, 152);
    const n = span(barrels, 1, 4, 1);
    const more = 1 + 0.18 * (n - 1);
    if (cal >= 250) {
      this.play('gunHeavy', at, { level: (0.8 + 0.2 * (cal - 250) / 210) * more, ref: 200 + cal * 1.4, rate: 1.06 - (cal - 250) / 1600 });
    } else if (cal >= 120) {
      this.play('gunMedium', at, { level: (0.55 + 0.3 * (cal - 120) / 130) * more, ref: 120 + cal * 1.4, rate: 1.12 - (cal - 120) / 700 });
    } else if (cal >= 60) {
      this.play('gunLight', at, { level: (0.42 + 0.15 * (cal - 60) / 60) * more, ref: 90 + cal * 1.3, rate: 1.15 - (cal - 60) / 500 });
    } else if (cal >= 30) {
      this.play('pom', at, { level: 0.38, ref: 90, rate: 1.1 - (cal - 30) / 120 });
    } else {
      this.play('rattle', at, { level: 0.3, ref: 60, rate: 1.05 - cal / 200 });
    }
  }

  /** A rifle going off ashore; `mg` a tank's machine gun instead. */
  rifle(at = null, mg = false) {
    if (mg) this.play('rattle', at, { level: 0.22, ref: 45, rate: 1.25 });
    else this.play('rifle', at, { level: 0.42, ref: 40 });
  }

  /** The rifle in your own hands: right by your ear, and heavier for it. */
  rifleOwn() {
    this.play('rifle', null, { level: 0.75, rate: 0.94 + Math.random() * 0.06 });
  }

  /** The tick in your ear when a round of yours goes home: sharper for a kill. */
  hitTick(kill = false) {
    this.play('ping', null, { level: kill ? 0.4 : 0.28, rate: kill ? 1.35 : 1.9 });
  }

  /** The Garand's clip flying out, empty. Only heard close to. */
  ping(at = null) { this.play('ping', at, { level: 0.35, ref: 6 }); }

  /** A round going into a man. Only heard close to. */
  flesh(at = null) { this.play('flesh', at, { level: 0.5, ref: 8 }); }

  /**
   * The light battery firing at aircraft: the automatic guns going in short
   * bursts, as many rounds as there are barrels on her, about, or the heavy
   * dual-purpose mountings banging away out at long range.
   */
  aa(caliber = 40, barrels = 4, at = null) {
    const cal = span(caliber, 7, 200, 40);
    const n = span(barrels, 1, 80, 4);
    if (cal >= 75) {
      this.play('gunLight', at, { level: 0.42, ref: 200, rate: 1.1 });
      if (n > 6) this.play('gunLight', at, { level: 0.32, ref: 200, rate: 1.04, after: 0.08 + Math.random() * 0.12 });
      return;
    }
    const pom = cal >= 30;
    const shots = Math.min(pom ? 4 : 7, Math.max(1, Math.round(pom ? n / 5 : n / 3)));
    const gap = pom ? 0.075 : 0.045;
    for (let i = 0; i < shots; i++) {
      this.play(pom ? 'pom' : 'rattle', at, {
        level: pom ? 0.34 : 0.24, ref: pom ? 110 : 70,
        rate: (pom ? 1.0 : 1.08) + (Math.random() - 0.5) * 0.06,
        after: i * gap + Math.random() * gap,
      });
    }
  }

  // ------------------------------------------------------ what lands ----

  /** A round into the sea (`caliber` in mm), or a bomb if `bomb`. */
  splash(caliber = 150, at = null, bomb = false) {
    // The old call: splash(distance).
    if (typeof caliber === 'number' && at == null && caliber <= 1) {
      this.play('splashSmall', caliber, { level: 0.5 });
      return;
    }
    const cal = span(caliber, 5, 2000, 150);
    if (bomb) { this.play('splashBomb', at, { level: 0.95, ref: 380, rate: 0.95 + Math.random() * 0.1 }); return; }
    if (cal < 30) return;
    if (cal >= 200) {
      this.play('splashLarge', at, { level: 0.5 + 0.3 * Math.min(1, (cal - 200) / 260), ref: 180 + cal * 0.5, rate: 1.08 - Math.min(0.2, (cal - 200) / 1300) });
    } else {
      this.play('splashSmall', at, { level: 0.3 + 0.3 * (cal - 30) / 170, ref: 70 + cal * 0.6, rate: 1.15 - (cal - 30) / 900 });
    }
  }

  /**
   * A round arriving on a ship. What got in goes off inside her, deadened by
   * the plating round it; what did not, rings the plate; a citadel is the
   * worst of both.
   */
  hit(kind, caliber = 150, at = null) {
    const cal = span(caliber, 5, 510, 150);
    const big = Math.min(1, cal / 406);
    const ref = 140 + cal * 0.9;
    switch (kind) {
      case 'citadel':
        this.play('boomInside', at, { level: 1, ref, rate: 0.9 });
        this.play('boomLarge', at, { level: 0.6, ref, after: 0.05 });
        break;
      case 'pen':
        this.play('boomInside', at, { level: 0.55 + 0.4 * big, ref, rate: 1.1 - 0.2 * big });
        break;
      case 'he':
        this.play(cal >= 200 ? 'boomLarge' : 'boomSmall', at, { level: 0.5 + 0.4 * big, ref, rate: 1.1 - 0.15 * big });
        break;
      case 'overpen':
        // In one side and out of the other without going off: a hard punch
        // through the plate.
        this.play('clang', at, { level: 0.5 + 0.3 * big, ref, rate: 0.85 });
        break;
      case 'shatter':
        this.play('shatter', at, { level: 0.5 + 0.3 * big, ref, rate: 1.1 - 0.25 * big });
        break;
      case 'ricochet':
        this.play('ricochet', at, { level: 0.5 + 0.3 * big, ref, rate: 1.1 - 0.25 * big });
        break;
      case 'splash':
        break;
      default:
        this.play('clang', at, { level: 0.45 + 0.3 * big, ref, rate: 1.15 - 0.3 * big });
    }
  }

  /**
   * Anything else blowing up. `scale` is the old measure of how big (0.5 a
   * small burst, 2 and over something very large); `at` a point, or the old
   * 0..1 of how far off.
   */
  explosion(scale = 1, at = null) {
    const s = span(scale, 0.1, 4, 1);
    const name = s >= 1.35 ? 'boomLarge' : 'boomSmall';
    this.play(name, at, { level: Math.min(1, 0.45 + s * 0.3), ref: 150 + s * 220, rate: 1.12 - Math.min(0.3, s * 0.1) });
  }

  /** A magazine going up: heard from anywhere in the action. */
  magazine(at = null) {
    this.play('magazine', at, { level: 1.1, ref: 2600 });
  }

  /**
   * An atomic bomb: the loudest thing there is, heard from anywhere in the
   * action -- a crack, and then a roar that goes on and on as the rest of the
   * blast arrives and the cloud climbs.
   */
  nuke(at = null) {
    this.play('magazine', at, { level: 1.3, ref: 9000, rate: 0.62 });
    this.play('boomLarge', at, { level: 1.2, ref: 9000, rate: 0.45, after: 0.12 });
    this.play('magazine', at, { level: 1.0, ref: 9000, rate: 0.38, after: 0.9 });
    this.play('groan', at, { level: 0.8, ref: 9000, rate: 0.5, after: 1.6 });
    this.play('splashLarge', at, { level: 0.9, ref: 9000, rate: 0.5, after: 2.4 });
  }

  // ------------------------------------------------------- Monster One ----

  /**
   * Her roar: made here, not played, because nothing in the bank is a
   * living thing a hundred metres tall. A low growl of detuned saws shaped
   * by the resonances of a throat that big, rising into a scream as her
   * jaw opens and falling away into a rumble, with breath under it all.
   */
  roar(at = null, { level = 1, dur = 3.2 } = {}) {
    const ctx = this.ensure(); if (!ctx) return;
    const h = this.hear(at, 4000);
    if (!h) return;
    const g0 = h.g * span(level, 0, 2, 1);
    if (g0 < 0.003) return;
    const t0 = ctx.currentTime + 0.02 + h.delay;
    try {
      const out = ctx.createGain();
      out.gain.setValueAtTime(0.0001, t0);
      out.gain.exponentialRampToValueAtTime(0.55 * g0, t0 + 0.25);
      out.gain.setValueAtTime(0.55 * g0, t0 + dur * 0.55);
      out.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
      const lp = ctx.createBiquadFilter();
      lp.type = 'lowpass';
      lp.frequency.value = Math.min(h.fc, 5200);
      let tail = out.connect(lp);
      if (ctx.createStereoPanner) { const p = ctx.createStereoPanner(); p.pan.value = h.pan; tail = tail.connect(p); }
      tail.connect(this.sfx);
      // The throat: three formants that open as the jaw does.
      const formants = [[380, 820, 6], [900, 1500, 5], [2300, 2900, 7]].map(([a, b, q]) => {
        const f = ctx.createBiquadFilter();
        f.type = 'bandpass';
        f.Q.value = q;
        f.frequency.setValueAtTime(a, t0);
        f.frequency.linearRampToValueAtTime(b, t0 + dur * 0.4);
        f.frequency.linearRampToValueAtTime(a * 0.8, t0 + dur);
        f.connect(out);
        return f;
      });
      const stop = t0 + dur + 0.1;
      // The voice: saws a little apart, gliding up and down again, roughened.
      for (const [base, gain] of [[62, 0.5], [63.7, 0.45], [93, 0.32], [124.5, 0.22]]) {
        const o = ctx.createOscillator();
        o.type = 'sawtooth';
        o.frequency.setValueAtTime(base * 0.8, t0);
        o.frequency.exponentialRampToValueAtTime(base * 2.1, t0 + dur * 0.35);
        o.frequency.exponentialRampToValueAtTime(base * 0.7, t0 + dur);
        const rough = ctx.createOscillator();
        rough.frequency.value = 23 + Math.random() * 9;
        const rg = ctx.createGain();
        rg.gain.value = base * 0.18;
        rough.connect(rg).connect(o.frequency);
        const og = ctx.createGain();
        og.gain.value = gain;
        o.connect(og);
        for (const f of formants) og.connect(f);
        o.start(t0); o.stop(stop); rough.start(t0); rough.stop(stop);
      }
      // And breath through it.
      const n = ctx.createBufferSource();
      const len = Math.ceil(ctx.sampleRate * (dur + 0.2));
      const buf = ctx.createBuffer(1, len, ctx.sampleRate);
      const d = buf.getChannelData(0);
      for (let i = 0; i < len; i++) d[i] = Math.random() * 2 - 1;
      n.buffer = buf;
      const ng = ctx.createGain();
      ng.gain.value = 0.25;
      n.connect(ng);
      for (const f of formants) ng.connect(f);
      n.start(t0); n.stop(stop);
      // A low rumble under it, felt more than heard.
      this.play('groan', at, { level: 0.6 * level, ref: 4000, rate: 0.4 });
    } catch { /* not heard */ }
  }

  /** Her breath gathering: a hum rising under everything, and crackling. */
  breathCharge(at = null, dur = 8) {
    const ctx = this.ensure(); if (!ctx) return;
    const h = this.hear(at, 5000);
    if (!h || h.g < 0.003) return;
    const t0 = ctx.currentTime + 0.02 + h.delay;
    try {
      const out = ctx.createGain();
      out.gain.setValueAtTime(0.0001, t0);
      out.gain.exponentialRampToValueAtTime(0.32 * h.g, t0 + dur * 0.9);
      out.gain.exponentialRampToValueAtTime(0.0001, t0 + dur + 0.3);
      out.connect(this.sfx);
      for (const [f0, f1, type] of [[40, 220, 'sawtooth'], [80, 440, 'square'], [1200, 2600, 'sine']]) {
        const o = ctx.createOscillator();
        o.type = type;
        o.frequency.setValueAtTime(f0, t0);
        o.frequency.exponentialRampToValueAtTime(f1, t0 + dur);
        const g = ctx.createGain();
        g.gain.value = type === 'sine' ? 0.08 : 0.2;
        o.connect(g).connect(out);
        o.start(t0); o.stop(t0 + dur + 0.4);
      }
    } catch { /* not heard */ }
  }

  /** Her breath let go: a tearing roar of light, heard across the sea. */
  breathFire(at = null) {
    this.play('rocket', at, { level: 1.3, ref: 6000, rate: 0.35 });
    this.play('magazine', at, { level: 0.9, ref: 6000, rate: 0.8 });
    this.play('vent', at, { level: 1.1, ref: 6000, rate: 0.5, after: 0.1 });
    this.roar(at, { level: 0.6, dur: 3.6 });
  }

  /** A rocket going off its rail. */
  rocket(at = null) {
    this.play('rocket', at, { level: 0.75, ref: 260, rate: 0.94 + Math.random() * 0.12 });
  }

  /** A torpedo leaving her tubes. */
  torpedo(at = null) { this.play('launch', at, { level: 0.5, ref: 80 }); }

  /** A torpedo going off against a hull. */
  torpHit(at = null) { this.play('torpHit', at, { level: 1, ref: 500, rate: 0.95 + Math.random() * 0.1 }); }

  /** A depth charge: a deep, deadened blow, and the sea going up over it. */
  depthCharge(at = null, depth = 0) {
    const shallow = span(1 - depth / 90, 0.3, 1, 1);
    this.play('splashBomb', at, { level: 0.9 * shallow, ref: 320, rate: 0.85, dull: 1 + (1 - shallow) * 4 });
  }

  /** Two hulls meeting, as hard as `v` metres a second. */
  crash(at = null, v = 5) {
    const hard = span(v / 10, 0.2, 1.6, 0.5);
    this.play('crash', at, { level: 0.5 + 0.4 * Math.min(1, hard), ref: 200, rate: 1.1 - 0.2 * Math.min(1, hard) });
  }

  /** Steel tearing: a back breaking, a bow coming off. */
  tear(at = null, size = 1) {
    const s = span(size, 0.3, 2, 1);
    this.play('groan', at, { level: 1, ref: 260 * s, rate: 1.15 - s * 0.2 });
    this.play('crash', at, { level: 0.7, ref: 220 * s, rate: 0.75, after: 0.15 });
    this.play('splashLarge', at, { level: 0.7, ref: 260 * s, rate: 0.8, after: 0.5 });
  }

  /** Thousands of tonnes of her going into the sea at once. */
  slam(at = null, size = 1) {
    this.play('splashBomb', at, { level: 0.9, ref: 300 * span(size, 0.3, 2, 1), rate: 0.75 });
  }

  /** The sea closing over her: the air in her coming out all at once. */
  founder(at = null) {
    this.play('vent', at, { level: 1, ref: 220, rate: 0.85 });
    this.play('bang', at, { level: 0.8, ref: 220, after: 0.4 });
    this.play('splashLarge', at, { level: 0.6, ref: 240, rate: 0.7, after: 0.2 });
  }

  alarm() {
    const ctx = this.ensure(); if (!ctx) return;
    if (this.take('alarm')) { this.play('alarm', null, { level: 0.3 }); return; }
    const t = ctx.currentTime;
    for (let i = 0; i < 3; i++) this.tone(t + i * 0.42, 0.5, { f0: 430, f1: 425, gain: 0.08, type: 'sine' });
  }

  /**
   * An aero engine being started: a cough as a cylinder fires and does not
   * catch, or -- `caught` -- the bang and blare of it catching. Heard from
   * where she is on the deck.
   */
  cough(at = null, caught = false) {
    const ctx = this.ensure(); if (!ctx) return;
    const h = this.hear(at, 60);
    if (!h || h.g < 0.02) return;
    const t = ctx.currentTime + (h.delay || 0);
    const g = Math.min(0.5, 0.35 * h.g);
    this.tone(t, caught ? 0.35 : 0.16, { f0: caught ? 95 : 70, f1: 30, gain: g, type: 'sawtooth' });
    this.tone(t, caught ? 0.25 : 0.1, { f0: caught ? 210 : 160, f1: 60, gain: g * 0.5, type: 'square' });
    if (caught) {
      // And then she runs: a rasp of exhausts climbing as she winds up.
      for (let i = 1; i < 6; i++) {
        this.tone(t + i * 0.09, 0.12, { f0: 80 + i * 18, f1: 60 + i * 15, gain: g * 0.35, type: 'sawtooth' });
      }
    }
  }

  click() {
    const ctx = this.ensure(); if (!ctx) return;
    this.tone(ctx.currentTime, 0.05, { f0: 420, f1: 260, gain: 0.1, type: 'triangle' });
  }

  tone(when, dur, { f0 = 120, f1 = 40, gain = 0.4, type = 'sine' } = {}) {
    const ctx = this.ensure(); if (!ctx) return;
    when = num(when, ctx.currentTime);
    dur = span(dur, 0.01, 8, 0.3);
    gain = span(gain, 0.0002, 1, 0.0002);
    f0 = span(f0, 12, 20000, 120);
    f1 = span(f1, 12, 20000, 40);
    const osc = ctx.createOscillator();
    osc.type = type;
    osc.frequency.setValueAtTime(f0, when);
    osc.frequency.exponentialRampToValueAtTime(Math.max(12, f1), when + dur);
    const g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, when);
    g.gain.exponentialRampToValueAtTime(gain, when + 0.01);
    g.gain.exponentialRampToValueAtTime(0.0001, when + dur);
    osc.connect(g).connect(this.master);
    osc.start(when); osc.stop(when + dur + 0.05);
  }

  // ------------------------------------------------------- close quarters ----
  //
  // The noises of a man on the ground and a crew in a tank, made here as they
  // are wanted: they are short, there are a great many of them, and each is
  // a little different from the last, which a bank of takes cannot be.

  /** A second of white noise, made once and shared by every burst below. */
  noiseBuf() {
    const ctx = this.ensure(); if (!ctx) return null;
    if (this.noise) return this.noise;
    const n = ctx.sampleRate;
    const buf = ctx.createBuffer(1, n, n);
    const d = buf.getChannelData(0);
    let b = 0;
    for (let i = 0; i < n; i++) {
      // A little brown in it, so a low-passed burst still has a body.
      const w = Math.random() * 2 - 1;
      b = (b + 0.02 * w) / 1.02;
      d[i] = w * 0.7 + b * 3.5;
    }
    this.noise = buf;
    return buf;
  }

  /**
   * A burst of filtered noise: `f` and `q` the band, `dur` how long it rings,
   * `gain` how loud, `at` where (null at the ear). The building block of a
   * footstep, a bullet's crack, a bolt going home.
   */
  burst({ f = 1000, q = 1, type = 'bandpass', dur = 0.08, gain = 0.3, at = null, ref = 20, after = 0, attack = 0.002, rate = 1 } = {}) {
    const ctx = this.ensure(); if (!ctx) return;
    const buf = this.noiseBuf(); if (!buf) return;
    if (this.voices >= MAX_VOICES) return;
    const h = this.hear(at, ref);
    if (!h) return;
    const g = span(gain * h.g, 0, 2, 0);
    if (g < 0.002) return;
    try {
      const when = ctx.currentTime + 0.005 + h.delay + span(after, 0, 10, 0);
      const d = span(dur, 0.005, 4, 0.08);
      const src = ctx.createBufferSource();
      src.buffer = buf;
      src.playbackRate.value = span(rate, 0.1, 4, 1);
      const bp = ctx.createBiquadFilter();
      bp.type = type;
      bp.frequency.value = span(Math.min(f, h.fc), 20, 20000, 1000);
      bp.Q.value = span(q, 0.05, 40, 1);
      const env = ctx.createGain();
      env.gain.setValueAtTime(0.0001, when);
      env.gain.exponentialRampToValueAtTime(Math.max(0.0002, g), when + span(attack, 0.001, 1, 0.002));
      env.gain.exponentialRampToValueAtTime(0.0001, when + d);
      let tail = src.connect(bp).connect(env);
      if (ctx.createStereoPanner) { const p = ctx.createStereoPanner(); p.pan.value = h.pan; tail = tail.connect(p); }
      tail.connect(this.sfx);
      this.voices++;
      src.onended = () => { this.voices--; try { src.disconnect(); bp.disconnect(); env.disconnect(); } catch { /* gone */ } };
      src.start(when, Math.random() * 0.8);
      src.stop(when + d + 0.05);
    } catch { /* not heard */ }
  }

  /** A street's windows coming down: the crack of them going, and a second of it falling on the stones. */
  glass(at = null, k = 1) {
    this.burst({ f: 5200, q: 0.8, type: 'highpass', dur: 0.22, gain: 0.5 * k, at, ref: 70 });
    for (let i = 0; i < 7; i++) this.burst({ f: 3400 + Math.random() * 5200, q: 9, dur: 0.05 + Math.random() * 0.09, gain: (0.42 - i * 0.03) * k, at, ref: 60, after: 0.08 + i * 0.11 + Math.random() * 0.12, rate: 1.3 });
  }

  /** A low thump at the ear or at `at`: the body of a footfall, a hatch, a gun. */
  thump(f0, f1, dur, gain, at = null, ref = 20, after = 0) {
    const ctx = this.ensure(); if (!ctx) return;
    const h = this.hear(at, ref);
    if (!h) return;
    const g = span(gain * h.g, 0, 1, 0);
    if (g < 0.002) return;
    const when = ctx.currentTime + 0.005 + h.delay + span(after, 0, 10, 0);
    dur = span(dur, 0.01, 4, 0.1);
    try {
      const osc = ctx.createOscillator();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(span(f0, 15, 4000, 80), when);
      osc.frequency.exponentialRampToValueAtTime(span(f1, 15, 4000, 40), when + dur);
      const env = ctx.createGain();
      env.gain.setValueAtTime(0.0001, when);
      env.gain.exponentialRampToValueAtTime(Math.max(0.0002, g), when + 0.006);
      env.gain.exponentialRampToValueAtTime(0.0001, when + dur);
      osc.connect(env).connect(this.sfx);
      osc.start(when); osc.stop(when + dur + 0.05);
    } catch { /* not heard */ }
  }

  /** One footfall of the man in hand: grit and a heel, heavier at the run. */
  footstep(k = 1, wet = false) {
    const v = span(k, 0.2, 1.6, 1);
    this.burst({ f: wet ? 700 : 1500 + Math.random() * 900, q: 0.9, dur: 0.07 + 0.04 * v, gain: 0.09 * v, type: 'bandpass' });
    this.burst({ f: 380, q: 0.7, dur: 0.05, gain: 0.07 * v, type: 'lowpass' });
    this.thump(95, 50, 0.08, 0.12 * v);
    // His kit: a canteen and webbing, now and then.
    if (Math.random() < 0.3) this.burst({ f: 3200, q: 4, dur: 0.05, gain: 0.025 * v, after: 0.03 });
  }

  /** Coming down off a jump: boots and everything he carries landing at once. */
  landing(k = 1) {
    this.burst({ f: 900, q: 0.6, dur: 0.16, gain: 0.18 * k });
    this.thump(80, 35, 0.16, 0.25 * k);
    this.burst({ f: 3000, q: 3, dur: 0.08, gain: 0.04 * k, after: 0.04 });
  }

  /**
   * A round going past the man in hand: a supersonic crack right at the
   * ear, sharp as a whip and gone, and a thin whine after it for the near
   * ones. `near` 0 (four metres off) to 1 (past his ear); `side` -1 left to 1 right.
   */
  crack(near = 0.5, side = 0) {
    const ctx = this.ensure(); if (!ctx) return;
    const k = span(near, 0, 1, 0.5);
    const at = { x: this.ear.x + this.ear.rx * side * 3, y: this.ear.y, z: this.ear.z + this.ear.rz * side * 3 };
    this.burst({ f: 3800, q: 0.7, type: 'highpass', dur: 0.025, gain: 0.35 + 0.45 * k, at, ref: 6 });
    this.burst({ f: 1800, q: 2, dur: 0.05, gain: 0.12 + 0.2 * k, at, ref: 6, after: 0.004 });
    if (k > 0.45) this.tone(ctx.currentTime + 0.01, 0.22, { f0: 2400 + Math.random() * 900, f1: 700, gain: 0.03 + 0.04 * k, type: 'sine' });
  }

  /** A round striking close to him: the snap of it into dirt or stone. */
  impactNear(at, hard = false) {
    this.burst({ f: hard ? 2600 : 1100, q: 1.4, dur: hard ? 0.06 : 0.09, gain: 0.25, at, ref: 6 });
    if (hard && Math.random() < 0.5) this.tone((this.ctx?.currentTime || 0) + 0.02, 0.3, { f0: 3100, f1: 1400, gain: 0.025, type: 'triangle' });
  }

  /**
   * Your own rifle, and the country answering it: the report off the hills
   * and the houses a beat later, dull and long.
   */
  rifleEcho() {
    this.play('rifle', null, { level: 0.16, rate: 0.7, dull: 9, after: 0.28 + Math.random() * 0.15 });
    this.play('rifle', null, { level: 0.08, rate: 0.6, dull: 14, after: 0.7 + Math.random() * 0.3 });
    // And the action working: the bolt carrier back and home.
    this.burst({ f: 2600, q: 5, dur: 0.03, gain: 0.06, after: 0.07 });
    this.burst({ f: 1900, q: 6, dur: 0.03, gain: 0.05, after: 0.11 });
  }

  /** The reload, as he does it: the clip into the magazine, his thumb clear, the bolt slamming home. */
  reloadSounds() {
    this.burst({ f: 1400, q: 3, dur: 0.05, gain: 0.08, after: 0.25 });
    this.burst({ f: 2200, q: 6, dur: 0.04, gain: 0.1, after: 0.9 });
    this.thump(220, 120, 0.05, 0.08, null, 20, 0.92);
    this.burst({ f: 3000, q: 5, dur: 0.05, gain: 0.12, after: 1.45 });
    this.thump(160, 90, 0.07, 0.12, null, 20, 1.47);
  }

  /** Cloth and kit as he gets up or goes down, or swings his rifle up. */
  rustle(k = 1) {
    this.burst({ f: 2400, q: 0.5, dur: 0.18, gain: 0.03 * k, attack: 0.05 });
  }

  /** His heart, when he is badly hurt. */
  heartbeat(k = 1) {
    const g = span(k, 0, 1, 0.5);
    this.thump(62, 40, 0.13, 0.32 * g);
    this.thump(55, 38, 0.12, 0.22 * g, null, 20, 0.2);
  }

  /**
   * The ear stunned by a burst close by: `k` 0..1, how badly. Everything is
   * dulled almost to nothing and comes back over a few seconds, with a
   * ringing in it for the worst of them.
   */
  deafen(k = 0.5) {
    const ctx = this.ensure(); if (!ctx || !this.muffle) return;
    const s = span(k, 0, 1, 0.5);
    if (s < 0.05) return;
    const now = ctx.currentTime;
    const f = this.muffle.frequency;
    const low = 18000 * Math.pow(1 - s, 2.4) + 280;
    try {
      f.cancelScheduledValues(now);
      f.setValueAtTime(Math.max(low, Math.min(20000, f.value)), now);
      f.exponentialRampToValueAtTime(low, now + 0.03);
      f.setTargetAtTime(20000, now + 0.4 + s * 1.2, 0.6 + s * 1.4);
    } catch { /* left as it was */ }
    if (s > 0.55 && (!this.ringUntil || now > this.ringUntil)) {
      this.ringUntil = now + 2;
      try {
        const o = ctx.createOscillator();
        o.type = 'sine';
        o.frequency.value = 3600 + Math.random() * 900;
        const g = ctx.createGain();
        g.gain.setValueAtTime(0.0001, now);
        g.gain.exponentialRampToValueAtTime(0.05 * s, now + 0.08);
        g.gain.exponentialRampToValueAtTime(0.0001, now + 2.5 + s * 2);
        // The ringing is inside the head: it does not go through the muffle.
        o.connect(g).connect(this.master);
        o.start(now); o.stop(now + 5);
      } catch { /* not heard */ }
    }
  }

  /**
   * The tank's own gun, heard from inside her turret: the slam of it through
   * the whole hull, the breech coming back, and the shot rolling away over
   * the country after it.
   */
  tankGunOwn(cal = 75) {
    const big = span((cal - 50) / 60, 0, 1, 0.4);
    this.play('gunMedium', null, { level: 0.95 + 0.3 * big, rate: 0.82 - 0.12 * big });
    this.play('gunHeavy', null, { level: 0.5, rate: 1.1, dull: 3 });
    this.thump(70 - 20 * big, 26, 0.5, 0.6);
    this.burst({ f: 700, q: 0.5, type: 'lowpass', dur: 0.4, gain: 0.35 });
    // The breech and the spent case on the turret floor.
    this.burst({ f: 1800, q: 4, dur: 0.06, gain: 0.12, after: 0.18 });
    this.tone((this.ctx?.currentTime || 0) + 0.55, 0.5, { f0: 1300, f1: 1100, gain: 0.04, type: 'triangle' });
    // The echo off the land.
    this.play('boomLarge', null, { level: 0.22, rate: 0.6, dull: 8, after: 0.6 + Math.random() * 0.3 });
    this.play('boomSmall', null, { level: 0.14, rate: 0.55, dull: 12, after: 1.4 + Math.random() * 0.4 });
  }

  /** A round of the loader's going into the breech, and the block closing on it. */
  tankLoaded() {
    this.burst({ f: 900, q: 2, dur: 0.08, gain: 0.12 });
    this.burst({ f: 2500, q: 6, dur: 0.05, gain: 0.14, after: 0.22 });
    this.thump(180, 90, 0.08, 0.14, null, 20, 0.23);
  }

  /** A round striking your own tank: the clang of it through the plate, and the spall. */
  tankStruck(pen = false) {
    this.play('clang', null, { level: pen ? 1.1 : 0.9, rate: 0.8 });
    this.thump(55, 30, 0.4, 0.5);
    if (pen) this.play('boomInside', null, { level: 0.7, rate: 1.1 });
    this.deafen(pen ? 0.9 : 0.6);
  }

  /**
   * The tank in hand's engine and tracks, every frame while it is driven:
   * `speed` m/s, `throttle` -1..1, `turn` -1..1, `traverse` how hard the
   * turret is slewing (0..1), `big` 0 for a medium, 1 for a heavy. A
   * diesel's or a V12's beat that rises with the revs, the tracks' clatter
   * keeping time with the speed, the squeal of the idlers on a turn, and
   * the whine of the turret drive.
   */
  tankEngine({ speed = 0, throttle = 0, turn = 0, traverse = 0, big = 0 } = {}) {
    const ctx = this.ensure(); if (!ctx) return;
    const buf = this.noiseBuf(); if (!buf) return;
    let e = this.engine;
    const now = ctx.currentTime;
    try {
      if (!e) {
        e = this.engine = {};
        e.out = ctx.createGain(); e.out.gain.value = 0;
        e.out.connect(this.sfx);
        // The engine: two saws a hair apart for the beat, shaped by a
        // low-pass that opens as the throttle does.
        e.lp = ctx.createBiquadFilter(); e.lp.type = 'lowpass'; e.lp.Q.value = 2.5; e.lp.frequency.value = 220;
        e.lp.connect(e.out);
        e.o1 = ctx.createOscillator(); e.o1.type = 'sawtooth';
        e.o2 = ctx.createOscillator(); e.o2.type = 'sawtooth';
        e.o3 = ctx.createOscillator(); e.o3.type = 'square';
        e.g1 = ctx.createGain(); e.g1.gain.value = 0.22;
        e.g2 = ctx.createGain(); e.g2.gain.value = 0.18;
        e.g3 = ctx.createGain(); e.g3.gain.value = 0.08;
        e.o1.connect(e.g1).connect(e.lp); e.o2.connect(e.g2).connect(e.lp); e.o3.connect(e.g3).connect(e.lp);
        // A firing beat over it: the cylinders, not a smooth hum.
        e.am = ctx.createGain(); e.am.gain.value = 0.5;
        e.lfo = ctx.createOscillator(); e.lfo.type = 'square'; e.lfo.frequency.value = 9;
        e.lfoG = ctx.createGain(); e.lfoG.gain.value = 0.25;
        e.lfo.connect(e.lfoG).connect(e.am.gain);
        e.lp.disconnect(); e.lp.connect(e.am).connect(e.out);
        // The tracks: noise through a band, chopped by the links going over the sprocket.
        e.trk = ctx.createBufferSource(); e.trk.buffer = buf; e.trk.loop = true;
        e.tbp = ctx.createBiquadFilter(); e.tbp.type = 'bandpass'; e.tbp.frequency.value = 900; e.tbp.Q.value = 1.3;
        e.tg = ctx.createGain(); e.tg.gain.value = 0;
        e.tch = ctx.createGain(); e.tch.gain.value = 0.5;
        e.tlfo = ctx.createOscillator(); e.tlfo.type = 'sawtooth'; e.tlfo.frequency.value = 4;
        e.tlfoG = ctx.createGain(); e.tlfoG.gain.value = 0.5;
        e.tlfo.connect(e.tlfoG).connect(e.tch.gain);
        e.trk.connect(e.tbp).connect(e.tch).connect(e.tg).connect(e.out);
        // The rumble of the hull over the ground.
        e.rum = ctx.createBufferSource(); e.rum.buffer = buf; e.rum.loop = true; e.rum.playbackRate.value = 0.5;
        e.rlp = ctx.createBiquadFilter(); e.rlp.type = 'lowpass'; e.rlp.frequency.value = 120;
        e.rg = ctx.createGain(); e.rg.gain.value = 0;
        e.rum.connect(e.rlp).connect(e.rg).connect(e.out);
        // The turret drive.
        e.wh = ctx.createOscillator(); e.wh.type = 'triangle'; e.wh.frequency.value = 320;
        e.whg = ctx.createGain(); e.whg.gain.value = 0;
        e.wh.connect(e.whg).connect(e.out);
        // The idlers squealing on a turn.
        e.sq = ctx.createBufferSource(); e.sq.buffer = buf; e.sq.loop = true;
        e.sqbp = ctx.createBiquadFilter(); e.sqbp.type = 'bandpass'; e.sqbp.frequency.value = 3200; e.sqbp.Q.value = 9;
        e.sqg = ctx.createGain(); e.sqg.gain.value = 0;
        e.sq.connect(e.sqbp).connect(e.sqg).connect(e.out);
        for (const n of [e.o1, e.o2, e.o3, e.lfo, e.trk, e.tlfo, e.rum, e.wh, e.sq]) n.start(now, 0);
        glide(e.out.gain, 1, now, 0.4);
      }
      const v = Math.abs(num(speed, 0));
      const thr = Math.abs(num(throttle, 0));
      const b = span(big, 0, 1, 0);
      // The revs: idle, up with the throttle, up again with the speed in
      // each gear and dropping back at every change.
      const gear = Math.min(4, Math.floor(v / 2.6));
      const inGear = (v - gear * 2.6) / 2.6;
      const rpm = 0.18 + 0.45 * thr + 0.37 * span(inGear, 0, 1, 0) * Math.min(1, v / 1.2);
      const base = (b ? 22 : 30) + rpm * (b ? 48 : 62);
      glide(e.o1.frequency, base, now, 0.12);
      glide(e.o2.frequency, base * 1.012, now, 0.12);
      glide(e.o3.frequency, base * 0.5, now, 0.12);
      glide(e.lfo.frequency, base * 0.33, now, 0.12);
      glide(e.lp.frequency, 160 + rpm * 900, now, 0.15);
      glide(e.g1.gain, 0.16 + rpm * 0.16, now, 0.15);
      const tr = span(v / 8, 0, 1.2, 0);
      glide(e.tg.gain, 0.24 * tr, now, 0.15);
      glide(e.tlfo.frequency, 2 + v * 3.2, now, 0.15);
      glide(e.tbp.frequency, 600 + v * 90, now, 0.2);
      glide(e.rg.gain, 0.5 * tr + 0.06, now, 0.2);
      glide(e.whg.gain, 0.035 * span(traverse, 0, 1, 0), now, 0.06);
      glide(e.wh.frequency, 260 + 160 * span(traverse, 0, 1, 0), now, 0.1);
      glide(e.sqg.gain, 0.05 * span(Math.abs(num(turn, 0)), 0, 1, 0) * Math.min(1, v / 2 + 0.3), now, 0.1);
    } catch { /* not heard */ }
  }

  /** The tank's engine stopped: out of the tank, or knocked out. */
  tankEngineOff() {
    const e = this.engine;
    if (!e || !this.ctx) return;
    this.engine = null;
    const now = this.ctx.currentTime;
    try {
      glide(e.out.gain, 0, now, 0.25);
      for (const n of [e.o1, e.o2, e.o3, e.lfo, e.trk, e.tlfo, e.rum, e.wh, e.sq]) n.stop(now + 1.5);
      setTimeout(() => { try { e.out.disconnect(); } catch { /* gone */ } }, 1800);
    } catch { /* gone */ }
  }

  // --------------------------------------------------------------- ships ----

  /**
   * The ships near the camera, every frame: `{ id, x, z, load, len, sub,
   * depth, alive, sinking }`. The nearest few are heard under way -- the
   * water at her bow and along her side, her machinery -- louder the harder
   * she is steaming; and any going down is heard creaking and groaning as she
   * goes, now and then, from wherever she is.
   */
  ships(list) {
    const ctx = this.ctx;
    if (!ctx || !this.ambience || !Array.isArray(list)) return;
    const now = ctx.currentTime;
    const scored = [];
    for (const s of list) {
      if (!s || !Number.isFinite(s.x) || !Number.isFinite(s.z)) continue;
      const len = span(s.len, 10, 400, 150);
      const h = this.hear({ x: s.x, y: 3, z: s.z }, 60 + len * 0.6);
      if (!h) continue;
      scored.push({ s, h, len });
    }
    scored.sort((a, b) => b.h.g - a.h.g);
    const keep = new Set();
    let n = 0;
    for (const e of scored) {
      if (!e.s.alive || n >= SHIP_VOICES || e.h.g < 0.01) continue;
      n++;
      keep.add(e.s.id);
      this.shipVoice(e.s, e.h, e.len, now);
    }
    for (const [id, v] of this.shipVoices) {
      if (keep.has(id)) continue;
      this.fadeShip(v, now);
      if (now - v.quietSince > 1.5) { this.dropShip(v); this.shipVoices.delete(id); }
    }
    // And those going down.
    let sinking = 0;
    const live = new Set();
    for (const e of scored) {
      if (!e.s.sinking || sinking >= 3) continue;
      sinking++;
      live.add(e.s.id);
      let next = this.creaks.get(e.s.id);
      if (next == null) { next = now + 0.8 + Math.random() * 1.8; this.creaks.set(e.s.id, next); }
      if (now < next) continue;
      this.creaks.set(e.s.id, now + 2.2 + Math.random() * 4.5);
      const r = Math.random();
      const name = r < 0.4 ? 'creak' : r < 0.68 ? 'groan' : r < 0.86 ? 'bang' : 'vent';
      // Heard from her, low down: most of what is making it is under water.
      const at = { x: e.s.x + (Math.random() - 0.5) * e.len * 0.6, y: -1, z: e.s.z + (Math.random() - 0.5) * e.len * 0.3 };
      const big = Math.min(1.2, e.len / 220);
      this.play(name, at, { level: 0.75 + 0.25 * big, ref: 90 + e.len * 0.7, rate: 1.12 - 0.25 * big + (Math.random() - 0.5) * 0.12 });
    }
    for (const id of [...this.creaks.keys()]) if (!live.has(id)) this.creaks.delete(id);
  }

  /**
   * The rounds in the air near the camera, every frame: `{ i, x, y, z, c }`
   * (c the calibre in mm). A shell going through the air shrieks: torn air,
   * pitched by how big the shell is and how fast it is going, and pitched up
   * coming on and down going away, so a round passing overhead is heard
   * falling in pitch as it goes by. Riding one on the shell camera it is a
   * steady scream that slowly drops as she loses her speed. The nearest few
   * only; the rest are too far off to be heard over the guns.
   */
  shells(list, dt) {
    const ctx = this.ctx;
    if (!ctx || !this.ambience || !Array.isArray(list)) return;
    // Left off on a device that has lost its graphics (see gpusafe.js).
    if (!GPU.whistles) list = [];
    const now = ctx.currentTime;
    const ear = this.ear;
    const seen = this.shellSeen || (this.shellSeen = new Map());
    const voices = this.shellVoices || (this.shellVoices = new Map());
    const step = Math.max(1 / 240, num(dt, 1 / 60));
    const near = [];
    for (const sh of list) {
      if (!sh || !Number.isFinite(sh.x) || !Number.isFinite(sh.z)) continue;
      const y = num(sh.y, 0);
      const d = Math.hypot(sh.x - ear.x, y - ear.y, sh.z - ear.z);
      const was = seen.get(sh.i);
      let speed = 0, closing = 0;
      if (was) {
        speed = Math.hypot(sh.x - was.x, y - was.y, sh.z - was.z) / step;
        closing = (was.d - d) / step;
        // Faster than a shell flies is a jump of the camera, not a shell.
        if (speed > 1500) { speed = was.speed || 0; closing = 0; }
      }
      seen.set(sh.i, { x: sh.x, y, z: sh.z, d, speed, t: now });
      const reach = 250 + span(num(sh.c, 150), 20, 460, 150) * 1.6;
      if (d < reach && y > 0.5) near.push({ sh, d, speed, closing, reach });
    }
    for (const [id, w] of seen) if (now - w.t > 1) seen.delete(id);
    near.sort((a, b) => a.d - b.d);
    const keep = new Set();
    for (const e of near.slice(0, 3)) {
      keep.add(e.sh.i);
      this.shellVoice(e, now);
    }
    for (const [id, v] of voices) {
      if (keep.has(id)) continue;
      try { v.g.gain.setTargetAtTime(0, now, 0.08); v.g.gain.__v = 0; v.g.gain.__t = now; } catch { /* gone */ }
      if (v.quietSince == null) v.quietSince = now;
      if (now - v.quietSince > 0.6) {
        try { v.src.stop(); v.src.disconnect(); v.g.disconnect(); v.bp.disconnect(); v.bp2.disconnect(); v.lp.disconnect(); v.pan && v.pan.disconnect(); } catch { /* gone */ }
        voices.delete(id);
      }
    }
  }

  shellVoice(e, now) {
    const ctx = this.ctx;
    const voices = this.shellVoices;
    let v = voices.get(e.sh.i);
    if (!v) {
      const buf = this.take('shellAir');
      if (!buf) return;
      try {
        const src = ctx.createBufferSource();
        src.buffer = buf; src.loop = true;
        // The shriek: a narrow band of the torn air, and under it the rush.
        const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.Q.value = 11;
        const bp2 = ctx.createBiquadFilter(); bp2.type = 'bandpass'; bp2.Q.value = 0.9;
        const g = ctx.createGain(); g.gain.value = 0;
        const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.Q.value = 0.5;
        let tail = g.connect(lp);
        let pan = null;
        if (ctx.createStereoPanner) { pan = ctx.createStereoPanner(); tail = tail.connect(pan); }
        tail.connect(this.sfx);
        const g1 = ctx.createGain(); g1.gain.value = 1;
        const g2 = ctx.createGain(); g2.gain.value = 0.35;
        src.connect(bp).connect(g1).connect(g);
        src.connect(bp2).connect(g2).connect(g);
        src.start(now, Math.random() * buf.duration);
        v = { src, bp, bp2, g, lp, pan, quietSince: null };
        voices.set(e.sh.i, v);
      } catch { return; }
    }
    v.quietSince = null;
    const cal = span(num(e.sh.c, 150), 20, 460, 150);
    // The bigger the round the lower it sings; the slower, the lower still.
    const base = 1250 - 1.6 * cal;
    const pace = Math.sqrt(span(e.speed / 650, 0.3, 1.6, 1));
    // Coming on, higher; going away, lower. Supersonic, the formula runs away:
    // held to what still sounds like the thing.
    const c = SPEED_OF_SOUND;
    const dop = span(c / Math.max(60, c - span(e.closing, -c * 0.6, c * 0.8, 0)), 0.6, 2.2, 1);
    const f = span(base * pace * dop, 180, 5000, 800);
    const h = this.hear({ x: e.sh.x, y: e.sh.y, z: e.sh.z }, 30);
    if (!h) return;
    // Loud close by, gone at the edge of hearing it.
    const edge = 1 - span(e.d / e.reach, 0, 1, 1);
    const level = 0.55 * (0.5 + cal / 460) * h.g * edge * edge;
    const tc = 0.05;
    try {
      glide(v.bp.frequency, f, now, tc);
      glide(v.bp2.frequency, f * 0.55, now, tc);
      glide(v.src.playbackRate, span(0.8 + 0.3 * dop, 0.5, 2, 1), now, tc);
      glide(v.g.gain, span(level, 0, 1.5, 0), now, tc);
      glide(v.lp.frequency, span(h.fc, 200, 20000, 20000), now, tc);
      if (v.pan) glide(v.pan.pan, h.pan, now, tc);
    } catch { /* next frame */ }
  }

  shipVoice(s, h, len, now) {
    const ctx = this.ctx;
    let v = this.shipVoices.get(s.id);
    const sub = !!s.sub;
    const machName = sub ? 'diesels' : 'turbines';
    if (!v) {
      const washBuf = this.take('wash'), machBuf = this.take(machName);
      if (!washBuf || !machBuf) return;
      try {
        const out = ctx.createGain(); out.gain.value = 1;
        const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.Q.value = 0.5; lp.frequency.value = h.fc;
        let tail = out.connect(lp);
        let pan = null;
        if (ctx.createStereoPanner) { pan = ctx.createStereoPanner(); tail = tail.connect(pan); }
        tail.connect(this.sfx);
        const loop = (buf) => {
          const src = ctx.createBufferSource();
          src.buffer = buf; src.loop = true;
          const g = ctx.createGain(); g.gain.value = 0;
          src.connect(g).connect(out);
          src.start(now + Math.random() * 0.05, Math.random() * buf.duration);
          return { src, g };
        };
        v = { wash: loop(washBuf), mach: loop(machBuf), out, lp, pan, quietSince: Infinity };
        this.shipVoices.set(s.id, v);
      } catch { return; }
    }
    v.quietSince = Infinity;
    const load = span(s.load, 0, 1, 0);
    const size = span(len / 250, 0.3, 1.2, 0.6);
    const under = sub && num(s.depth, 0) > 4;
    const wash = under ? 0 : 0.5 * size * Math.pow(load, 1.3);
    // Machinery is heard close to, being inside her: it falls away over a
    // much shorter distance than the water she is throwing about.
    const near = 40 + len * 0.3;
    const machG = near / Math.max(near, num(h.d, 0));
    const mach = 0.34 * size * (0.4 + 0.6 * load) * (under ? 0.4 : 1) * machG;
    const tc = 0.3;
    try {
      glide(v.wash.g.gain, span(wash * h.g, 0, 2, 0), now, tc);
      glide(v.mach.g.gain, span(mach, 0, 2, 0), now, tc);
      glide(v.wash.src.playbackRate, span(0.85 + 0.3 * load, 0.5, 2, 1), now, tc);
      glide(v.mach.src.playbackRate, span(0.65 + 0.6 * load, 0.3, 2, 1), now, tc);
      glide(v.lp.frequency, span(under ? Math.min(380, h.fc) : h.fc, 60, 20000, 20000), now, tc);
      if (v.pan) glide(v.pan.pan, h.pan, now, tc);
    } catch { /* next frame */ }
  }

  fadeShip(v, now) {
    if (v.quietSince === Infinity) {
      v.quietSince = now;
      try {
        for (const g of [v.wash.g.gain, v.mach.g.gain]) { g.setTargetAtTime(0, now, 0.3); g.__v = 0; g.__t = now; }
      } catch { /* gone */ }
    }
  }

  dropShip(v) {
    for (const p of [v.wash, v.mach]) {
      try { p.src.stop(); p.src.disconnect(); p.g.disconnect(); } catch { /* gone */ }
    }
    try { v.out.disconnect(); v.lp.disconnect(); v.pan && v.pan.disconnect(); } catch { /* gone */ }
  }

  // ------------------------------------------------------------ ambience ----

  /** The sea and the wind, started once the battle opens. */
  startAmbience() {
    const ctx = this.ensure(); if (!ctx || this.ambience) return;
    const bed = (name) => {
      const g = ctx.createGain(); g.gain.value = 0;
      g.connect(this.amb);
      return { g, src: null, name };
    };
    this.ambience = { sea: bed('sea'), wind: bed('wind') };
    this.startAmbienceLoops();
  }

  startAmbienceLoops() {
    const ctx = this.ctx;
    const a = this.ambience;
    if (!ctx || !a) return;
    for (const bed of [a.sea, a.wind]) {
      if (bed.src) continue;
      const buf = this.take(bed.name);
      if (!buf) continue;
      try {
        const src = ctx.createBufferSource();
        src.buffer = buf; src.loop = true;
        src.connect(bed.g);
        src.start(ctx.currentTime, Math.random() * buf.duration);
        bed.src = src;
      } catch { /* not heard */ }
    }
    this.updateAmbience();
  }

  /** Low over the water it is the sea; high up, the wind. */
  updateAmbience() {
    const a = this.ambience, ctx = this.ctx;
    if (!a || !ctx) return;
    const h = span(this.ear.y, 0, 5000, 30);
    const sea = 0.2 * span(1 - (h - 15) / 700, 0.12, 1, 1);
    const wind = 0.035 + 0.11 * span((h - 60) / 900, 0, 1, 0);
    try {
      glide(a.sea.g.gain, sea, ctx.currentTime, 0.6);
      glide(a.wind.g.gain, wind, ctx.currentTime, 0.6);
    } catch { /* next frame */ }
  }

  /** Kept for the callers: her machinery is heard with every other ship's now. */
  setEngineLoad() {}

  stopAmbience() {
    const a = this.ambience;
    if (a) {
      for (const bed of [a.sea, a.wind]) {
        try { if (bed.src) bed.src.stop(); bed.g.disconnect(); } catch { /* already stopped */ }
      }
    }
    this.ambience = null;
    for (const v of this.shipVoices.values()) this.dropShip(v);
    this.shipVoices.clear();
    this.creaks.clear();
  }
}

export const audio = new Audio();
