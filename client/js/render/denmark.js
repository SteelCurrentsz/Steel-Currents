// The title screen's second battle: the Denmark Strait, 24 May 1941, a little
// before six in the morning. Hood and Prince of Wales coming up fine on the
// bow of Bismarck and Prinz Eugen out of the Arctic murk, the British opening
// fire first -- Hood on the wrong ship -- the German salvos walking onto her,
// a fire on her boat deck, the turn to port to open her after turrets, and
// at the fifth salvo from Bismarck her after magazines going up: a column of
// flame and smoke a thousand feet high, her bow rearing out of the sea as she
// goes down by the stern in three minutes. Then Prince of Wales alone, swinging
// past the wreck, hit on her bridge, and turning away under smoke while the
// Germans steam on south-west into the haze.
//
// Scripted the way the Yamato's last sortie is (strike.js): every ship sails
// a track laid down before the first frame, every salvo is fired at the moment
// it is due and falls where the script says -- short, over, a straddle, a hit
// -- worked out from where the target will be when the shell gets there. The
// shells themselves are drawn in flight, on the line a shell flies, and their
// fall is the game's own splashes, hits and fire.
//
// The range is shortened from the real twelve miles or so to seven, and the
// three minutes it took her to sink to under one: a title screen has five
// minutes, not an hour and a half.

import * as THREE from '../../../vendor/three.module.js';
import { Battle, Track, Hull, G, sr, srand } from './strike.js';
import { muzzleWorld, muzzleAim } from './mounts.js';
import { Shells } from './ordnance.js';

/** How long the battle runs before it goes round again, seconds. */
export const LOOP = 204;

/** Shell speed over the whole of its flight, metres a second: a time of flight a captain would recognise. */
const SHELL_V = 720;
/** Where the German line steers: south-west, down the Strait. */
const HG = 3.93;

const _v = new THREE.Vector3();
const _w = new THREE.Vector3();

/** Where a ship is at time t, on her track. */
const posAt = (hull, t, out = new THREE.Vector3()) => hull.track.local(t, 0, 0, 0, out);

/**
 * Every shell in the air, flown along its arc from the muzzle to where it is
 * going to fall: a parabola whose height is what gravity makes of its time of
 * flight. Drawn in one instanced batch (ordnance.js Shells).
 */
class Rounds {
  constructor(scene, max = 160) {
    this.shells = new Shells(scene, max);
    this.live = [];
  }

  fire(p0, p1, t0, T, cal, land) {
    const r = { p0: p0.clone(), p1: p1.clone(), t0, T, h: (G * T * T) / 8, cal, land, pos: p0.clone(), dir: new THREE.Vector3(), done: false };
    this.live.push(r);
    return r;
  }

  update(t) {
    let n = 0;
    for (let i = this.live.length - 1; i >= 0; i--) {
      const r = this.live[i];
      const u = (t - r.t0) / r.T;
      if (u >= 1) {
        r.done = true;
        r.pos.copy(r.p1);
        this.live.splice(i, 1);
        r.land();
        continue;
      }
      _v.copy(r.pos);
      r.pos.lerpVectors(r.p0, r.p1, u);
      r.pos.y += 4 * r.h * u * (1 - u);
      r.dir.subVectors(r.pos, _v);
      if (r.dir.lengthSq() < 1e-6) r.dir.set(r.p1.x - r.p0.x, 0, r.p1.z - r.p0.z);
      n = this.shells.set(n, r.pos.x, r.pos.y, r.pos.z, r.dir.x, r.dir.y, r.dir.z, r.cal);
    }
    this.shells.hideFrom(n);
    this.shells.flush();
  }

  clear() {
    this.live.length = 0;
    this.shells.hideFrom(0);
  }

  dispose(scene) {
    scene.remove(this.shells.mesh);
    scene.remove(this.shells.stripe);
  }
}

export class Battle1941 extends Battle {
  stage(ocean, wakes) {
    // The German line: Prinz Eugen leading, Bismarck a mile astern of her,
    // twenty-eight knots down the Strait.
    const gTurns = [[176, 0.01, 20]];
    this.bismarck = new Hull('bismarck', new Track({ x: 0, z: 0, heading: HG, knots: 28, turns: gTurns }), ocean, wakes, { dp: false });
    this.eugen = new Hull('hipper', new Track({
      x: Math.sin(HG) * 1500, z: Math.cos(HG) * 1500, heading: HG, knots: 28, turns: gTurns.map(([t, r, d]) => [t - 3, r, d]),
    }), ocean, wakes, { dp: false, name: 'eugen' });

    // The British, to the south-east and closing at a fine angle on the
    // German line, the enemy on their starboard bow: so fine that only the
    // forward turrets bear, until they turn to port to open the after ones.
    const HX = 7000, HZ = -10500;
    const brg = Math.atan2(-HX, -HZ);
    const hTrack = new Track({
      x: HX, z: HZ, heading: brg - 0.3, knots: 28,
      turns: [[52, -0.03, 12], [80, -0.025, 12]],
      // Gone: what is left of her stops where she blew up.
      speeds: [[96, 0]],
    });
    this.hood = new Hull('hood', hTrack, ocean, wakes, { dp: false });
    // Prince of Wales four cables on her starboard quarter, turning with her;
    // then hard to starboard to clear the wreck, and at last away to port.
    const p0 = hTrack.local(0, -250, 0, -750);
    this.pow = new Hull('kgv', new Track({
      x: p0.x, z: p0.z, heading: brg - 0.3, knots: 28,
      turns: [[53.5, -0.03, 12], [81.5, -0.025, 6], [98, 0.04, 10], [146, -0.07, 30]],
      speeds: [[150, 24]],
    }), ocean, wakes, { dp: false, name: 'princeofwales' });

    this.ships = [this.hood, this.pow, this.bismarck, this.eugen];
    // Nobody is flying: no guns go up.
    this.gunners = [];
    this.rounds = new Rounds(this.scene);
  }

  // --- the script -------------------------------------------------------

  writeScript() {
    const H = this.hood, P = this.pow, B = this.bismarck, E = this.eugen;
    // Laid on a ship: her position, raised to the elevation her range asks
    // of the guns, so the barrels go up as well as round.
    const aimAt = (from, to) => (t) => {
      const p = posAt(to, t);
      const q = posAt(from, t, _w);
      const r = Math.hypot(p.x - q.x, p.z - q.z);
      p.y = Math.tan(0.05 + r / 90000) * r;
      return p;
    };
    const train = (t, ship, at, turrets) => this.events.push({ t, k: 'train', ship, target: aimAt(ship, at), turrets });
    // The time a shell fired at t takes to get there.
    const tof = (from, to, t) => {
      let T = 15;
      for (let k = 0; k < 3; k++) {
        const a = posAt(from, t), b = posAt(to, t + T);
        T = Math.hypot(a.x - b.x, a.z - b.z) / SHELL_V;
      }
      return T;
    };
    // A salvo: `fall` is where it goes -- 'short', 'over', 'straddle' or
    // 'hit' -- and a hit lands at `hit` [lx, ly, lz] in the target's frame.
    const salvo = (t, ship, at, turrets, cal, fall, opts = {}) => {
      this.events.push({ t, k: 'fire', ship, at, turrets, cal, fall, T: tof(ship, at, t), ...opts });
    };
    // A salvo that has to land at a given moment: fired a time of flight before it.
    const landing = (t, ship, at, turrets, cal, fall, opts = {}) => {
      let f = t - 15;
      for (let k = 0; k < 4; k++) f = t - tof(ship, at, f);
      salvo(f, ship, at, turrets, cal, fall, opts);
      return f;
    };

    // ---- the British open fire. Hood on Prinz Eugen, thinking her the
    // Bismarck; Prince of Wales on the right ship.
    train(0, H, E, [0, 1]);
    train(0, P, B, [0, 1]);
    salvo(11, H, E, [0, 1], 381, 'short');
    salvo(18, P, B, [0, 1], 356, 'over');
    salvo(25, H, E, [0, 1], 381, 'over');
    salvo(32, P, B, [0, 1], 356, 'short');
    salvo(39, H, E, [0, 1], 381, 'straddle');
    salvo(46, P, B, [0, 1], 356, 'over');

    // ---- the Germans reply, both on Hood.
    train(18, B, H, [0, 1, 2, 3]);
    train(22, E, H, [0, 1, 2, 3]);
    salvo(30, B, H, [0, 1, 2, 3], 380, 'short');
    salvo(34, E, H, [0, 1, 2, 3], 203, 'short');
    salvo(44, B, H, [0, 1, 2, 3], 380, 'over');
    // Prinz Eugen's second: a hit on her boat deck, and the fire among the
    // ready-use ammunition there that everybody on Prince of Wales saw.
    this.cast.boatDeck = landing(57, E, H, [0, 1, 2, 3], 203, 'hit', { hit: [4, 17, -14], fire: 0.75 });
    salvo(58, B, H, [0, 1, 2, 3], 380, 'straddle');
    salvo(64, E, H, [0, 1, 2, 3], 203, 'straddle');
    salvo(72, B, H, [0, 1, 2, 3], 380, 'straddle');
    salvo(76, E, H, [0, 1, 2, 3], 203, 'over');

    // ---- the turn to port, and the after turrets coming round. Hood shifts
    // to the Bismarck at last.
    train(54, H, B, [0, 1, 2, 3]);
    train(56, P, B, [0, 1, 2]);
    salvo(60, P, B, [0, 1, 2], 356, 'short');
    salvo(66, H, B, [0, 1, 2, 3], 381, 'over');
    // Prince of Wales hits her twice: forward, through the bow, and the oil
    // she trails all the way to Brest.
    landing(92, P, B, [0, 1, 2], 356, 'hit', { hit: [0, 9, 98], onHit: () => { B.trimTo = 2.2; } });
    salvo(80, H, B, [0, 1, 2, 3], 381, 'short');

    // ---- the fifth salvo.
    this.cast.fatal = landing(96, B, H, [0, 1, 2, 3], 380, 'hit', { hit: [0, 14, -62], fatal: true });
    this.events.push({ t: 96, k: 'blowup' });
    this.cast.blowAt = 96;

    // ---- Prince of Wales alone. Bismarck shifts to her; she is hit on her
    // compass platform, and turns away under smoke with her after turret
    // still firing.
    salvo(100, P, B, [0, 1, 2], 356, 'over');
    train(100, B, P, [0, 1, 2, 3]);
    train(104, E, P, [0, 1, 2, 3]);
    salvo(108, B, P, [0, 1, 2, 3], 380, 'over');
    landing(110, P, B, [0, 1, 2], 356, 'hit', { hit: [6, 12, -20] });
    salvo(113, E, P, [0, 1, 2, 3], 203, 'short');
    salvo(120, B, P, [0, 1, 2, 3], 380, 'straddle');
    salvo(124, P, B, [0, 1], 356, 'short');
    this.cast.bridgeHit = landing(136, B, P, [0, 1, 2, 3], 380, 'hit', { hit: [0, 26, 16], fire: 0.6 });
    salvo(127, E, P, [0, 1, 2, 3], 203, 'straddle');
    salvo(138, P, B, [2], 356, 'short');
    salvo(142, E, P, [0, 1, 2, 3], 203, 'hit', { hit: [-8, 10, -60], fire: 0.4 });
    salvo(148, B, P, [0, 1, 2, 3], 380, 'straddle');
    this.events.push({ t: 150, k: 'smoke', ship: P });
    train(150, P, B, [2]);
    salvo(156, P, B, [2], 356, 'over');
    salvo(162, B, P, [0, 1, 2, 3], 380, 'over');
    // And the guns fall silent; they train fore and aft.
    this.events.push({ t: 176, k: 'cease', ship: B });
    this.events.push({ t: 176, k: 'cease', ship: E });
    this.events.push({ t: 168, k: 'cease', ship: P });
    this.events.sort((a, b) => a.t - b.t);
  }

  reset() {
    super.reset();
    this.rounds?.clear();
    this.cast.wreck = null;
    this.cast.shell = null;
    this.cast.chase = null;
    this.smokeFrom = null;
    for (const s of this.ships || []) s.silent = false;
  }

  // --- what happens ------------------------------------------------------

  onEvent(e) {
    if (e.k === 'fire') this.fire(e);
    else if (e.k === 'blowup') this.blowup();
    else if (e.k === 'smoke') this.smokeFrom = e.ship;
    else if (e.k === 'cease') {
      e.ship.mainTarget = () => e.ship.world(0, 0, 3000, new THREE.Vector3());
      e.ship.mainTurrets = e.ship.turrets.map((_, i) => i).filter((i) => e.ship.turrets[i].position.z > 0);
    }
  }

  /** A ship's salvo: the guns going off, and every shell on its way to where the script has it fall. */
  fire(e) {
    const { effects } = this.fx;
    const s = e.ship, tg = e.at;
    if (s.gone || s.silent || tg.gone) return;
    const t = this.t;
    const T = e.T;
    // The line of fire, and across it.
    const a = posAt(s, t), b = posAt(tg, t + T);
    const fw = new THREE.Vector3(b.x - a.x, 0, b.z - a.z).normalize();
    const rt = new THREE.Vector3(-fw.z, 0, fw.x);
    const centre = b.clone().addScaledVector(fw, e.fall === 'short' ? -sr(260, 420) : e.fall === 'over' ? sr(300, 480) : 0);
    // The length and the breadth of the fall of a salvo: a few hundred metres
    // down the line, less across it; a cruiser's tighter than a battleship's.
    const L = e.cal > 300 ? 220 : 130, W = e.cal > 300 ? 70 : 45;
    let first = true;
    for (const i of e.turrets) {
      const m = s.turrets[i];
      if (!m) continue;
      const n = (m.userData.muzzles || []).length || 1;
      const aim = muzzleAim(m, new THREE.Vector3());
      for (let k = 0; k < n; k++) {
        const mp = muzzleWorld(m, k, new THREE.Vector3());
        if (k === 0) effects.muzzle(mp.x, mp.y, mp.z, Math.atan2(aim.x, aim.z), e.cal, aim);
        let p1, hit = false;
        if (e.fall === 'hit' && first) {
          // The one that strikes: where that part of her will be.
          const [hx, hy, hz] = e.hit;
          p1 = tg.track.local(t + T, hx, hy, hz, new THREE.Vector3());
          hit = true;
        } else {
          p1 = centre.clone().addScaledVector(fw, sr(-L, L)).addScaledVector(rt, sr(-W, W));
          if (e.fall === 'straddle' || e.fall === 'hit') {
            // Either side of her and none into her: a straddle is a near miss.
            const off = (tg.beam / 2 + sr(18, 80)) * (srand() < 0.5 ? -1 : 1);
            p1 = tg.track.local(t + T, off, 0, sr(-0.6, 0.6) * tg.length, new THREE.Vector3());
          }
          p1.y = 0;
        }
        first = false;
        // A few hundredths of a second between the guns of a turret.
        const r = this.rounds.fire(mp, p1, t + k * 0.04, T, e.cal, () => this.fall(r, e, hit));
        if (e.fatal && hit) this.cast.shell = r;
        if (!this.cast.chase && s === this.bismarck && e.fall === 'over' && tg === this.hood) this.cast.chase = r;
      }
      const mp = muzzleWorld(m, 0, new THREE.Vector3());
      effects.flash(mp.x, mp.y, mp.z, e.cal > 300 ? 5 : 2.5);
    }
  }

  /** Where a shell comes down: a column of water, or into her. */
  fall(r, e, hit) {
    const { effects } = this.fx;
    const tg = e.at;
    const p = r.p1;
    if (!hit) {
      effects.splash(p.x, p.z, e.cal);
      return;
    }
    if (tg.gone) return;
    effects.hit(p.x, p.y, p.z, e.fatal ? 'citadel' : 'pen', e.cal);
    effects.explosion(p.x, p.y, p.z, e.cal > 300 ? 1.1 : 0.6);
    if (e.fire) tg.burn(e.hit[0], e.hit[1] - 2, e.hit[2], e.fire, e.cal > 300 ? 16 : 12);
    e.onHit?.();
  }

  /** Hood's after magazines: the column, her back broken, and her bow going up as she goes down by the stern. */
  blowup() {
    const { effects, bursts } = this.fx;
    const H = this.hood;
    const p = H.world(0, 10, -55, new THREE.Vector3());
    effects.flash(p.x, 80, p.z, 10);
    effects.magazine(p.x, 6, p.z, 3.4);
    // The mushroom of it, that stood over the place for minutes.
    bursts?.smoke(p.x, 90, p.z, 95, { n: 6, life: 75, tone: 0.07, rise: 9, over: 12, delay: 2.5, spread: 0.35 });
    effects.debris?.(p.x, 30, p.z, 60, 3);
    this.later(0.35, () => effects.explosion(p.x, 20, p.z + 10, 3.2));
    this.later(0.8, () => effects.magazine(p.x, 4, p.z, 2.2));
    H.silent = true;
    H.mainTarget = null;
    H.burn(0, 12, -40, 1.0, 34);
    H.burn(0, 16, 6, 0.85, 22);
    // Down by the stern, and over a little to port; her bow rears up out of
    // the sea, stands there, and goes.
    H.pitchTo = -0.95; H.pitchRate = 0.055;
    H.listTo = 0.22; H.listRate = 0.02;
    H.sinkTo = 140; H.sinkRate = 2.7;
    this.cast.wreck = { p: p.clone(), t: this.t };
    this.later(46, () => { H.gone = true; });
  }

  update(dt, eye = null) {
    super.update(dt, eye);
    const t = this.t;
    const { effects, flames } = this.fx;
    this.rounds.update(t);
    // Where she went: oil and wreckage burning on the sea under the smoke.
    const w = this.cast.wreck;
    if (w && t - w.t < 100) {
      const k = Math.min(1, (t - w.t) / 4) * (1 - Math.max(0, Math.min(1, (t - w.t - 80) / 20)));
      flames.at('hood0', w.p.x, 4, w.p.z, 0.9 * k, 60);
      flames.at('hood1', w.p.x + 60, 3, w.p.z - 40, 0.6 * k, 40);
      flames.at('hood2', w.p.x - 40, 3, w.p.z + 70, 0.55 * k, 36);
    }
    // Prince of Wales making smoke as she goes.
    const P = this.smokeFrom;
    if (P && !P.gone && t < LOOP - 4) {
      this.smokeT = (this.smokeT || 0) - dt;
      if (this.smokeT <= 0) {
        this.smokeT = 0.35;
        const s = P.world(0, 14, -P.length * 0.42, _v);
        effects.smokeOver(s.x, s.y, s.z, 4, { dark: 0.32, count: 3, life: 22 });
      }
    }
  }

  dispose() {
    super.dispose();
    this.rounds.dispose(this.scene);
  }
}

export { Battle1941 as Battle };

// ------------------------------------------------------------- the shots --

const ease = (k) => { const c = Math.max(0, Math.min(1, k)); return c * c * (3 - 2 * c); };

/** The camera's script, in the form menu.js plays: [{ t0, t1, glide?, at(t, u, cam) }]. */
export function shots(S) {
  const H = S.hood, P = S.pow, B = S.bismarck, E = S.eugen;
  const _t = new THREE.Vector3(), _f = new THREE.Vector3(), _q = new THREE.Quaternion();
  const follow = (c, p, k = 0.08) => { c.look.lerp(p, k); };
  // Over the back of a turret and along her barrels.
  const overTurret = (ship, i, back, up, side) => (t, u, c) => {
    const m = ship.turrets[i];
    m.getWorldPosition(_t);
    m.getWorldQuaternion(_q);
    _f.set(0, 0, 1).applyQuaternion(_q).setY(0).normalize();
    c.pos.copy(_t).addScaledVector(_f, -back);
    c.pos.y += up;
    c.pos.x += -_f.z * side;
    c.pos.z += _f.x * side;
    c.look.copy(_t).addScaledVector(_f, 400);
    c.look.y += 60;
    c.fov = 58;
  };
  const W = () => S.cast.wreck?.p || H.world(0, 0, -55, _t);
  return [
    // ---- the British line.
    // Low on the sea off Hood's starboard bow, the long Arctic swell going
    // past, Prince of Wales coming on astern of her.
    { t0: 0, t1: 9, at: (t, u, c) => {
      H.track.local(t, -150 - 20 * u, 9, 250 - 30 * u, c.pos);
      H.track.local(t, 10, 18, -120, c.look);
      c.fov = 46;
    } },
    // Over the back of her B turret as she opens fire.
    { t0: 9, t1: 17, at: overTurret(H, 1, 34, 10, -6) },
    // Prince of Wales from her starboard bow, her forward turrets going off.
    { t0: 17, t1: 25, at: (t, u, c) => {
      P.track.local(t, -230 + 30 * u, 16, 190 + 20 * u, c.pos);
      P.track.local(t, 0, 16, 10, c.look);
      c.fov = 44;
    } },
    // ---- the German line. Bismarck from low on her port bow, Prinz Eugen
    // ahead of her, and her first salvo.
    { t0: 25, t1: 35, at: (t, u, c) => {
      B.track.local(t, 190 + 20 * u, 8, 300 - 40 * u, c.pos);
      B.track.local(t, 0, 20, -20, c.look);
      c.fov = 42;
    } },
    // From Prince of Wales's compass platform, Hood ahead: the first German
    // salvos falling short of her, the next over.
    { t0: 35, t1: 50, at: (t, u, c) => {
      P.world(-3, 30, 42, c.pos);
      H.world(0, 14, 0, _t);
      if (u < 0.02) c.look.copy(_t);
      follow(c, _t, 0.08);
      c.fov = 30;
    } },
    // Riding a 38 cm shell down onto her.
    { t0: 50, t1: 61, at: (t, u, c) => {
      const r = S.cast.chase;
      if (!r || r.done || t < r.t0) {
        H.world(-600, 120, 300, c.pos);
        H.world(0, 14, 0, c.look);
        c.fov = 40;
        return;
      }
      // Off its shoulder, so the shell is seen side on and flying, the
      // target growing beyond it.
      _f.copy(r.dir).normalize();
      c.pos.copy(r.pos).addScaledVector(_f, -34);
      c.pos.x += -_f.z * 9;
      c.pos.z += _f.x * 9;
      c.pos.y += 5;
      c.look.copy(r.pos).addScaledVector(_f, 160);
      c.fov = 46;
    } },
    // Hood from low on her port quarter, the fire on her boat deck, the
    // splashes standing up beyond her.
    { t0: 61, t1: 72, at: (t, u, c) => {
      H.track.local(t, 330 - 30 * u, 10, -260 + 60 * u, c.pos);
      H.track.local(t, 0, 20, 10, c.look);
      c.fov = 40;
    } },
    // Over Bismarck's after turrets, laid out to port, as she fires.
    { t0: 72, t1: 82, at: overTurret(B, 2, 30, 11, 7) },
    // ---- the fifth salvo. From a mile and a bit off Hood's starboard side,
    // the camera held: the straddle, and her after magazines.
    { t0: 82, t1: 104, at: (t, u, c) => {
      if (!c.fix) c.fix = H.track.local(96, -1900, 22, -500, new THREE.Vector3());
      c.pos.copy(c.fix);
      const k = ease((t - 96) / 6);
      H.track.local(Math.min(t, 96), 0, 30 + 200 * k, -20, c.look);
      c.fov = 34 + 10 * k;
    } },
    // Down on the water close in: her bow standing up out of the smoke.
    { t0: 104, t1: 116, at: (t, u, c) => {
      const w = W();
      if (!c.fix) c.fix = H.track.local(96, -520, 8, 380, new THREE.Vector3());
      c.pos.copy(c.fix);
      H.world(0, 0, 90, _t);
      _t.y = Math.max(20, _t.y);
      if (u < 0.02) c.look.copy(_t);
      follow(c, _t.lerp(w, 0.15), 0.1);
      c.fov = 38;
    } },
    // From Prince of Wales's forecastle as she swings out past the wreck.
    { t0: 116, t1: 128, at: (t, u, c) => {
      P.world(-6, 15, 88, c.pos);
      const w = W();
      _t.set(w.x, 25, w.z);
      if (u < 0.02) c.look.copy(_t);
      follow(c, _t, 0.06);
      c.fov = 50;
    } },
    // ---- Prince of Wales alone. Bismarck firing on her, from high on
    // Bismarck's starboard quarter.
    { t0: 128, t1: 137, at: (t, u, c) => {
      B.track.local(t, -240 + 40 * u, 70 - 20 * u, -330 + 50 * u, c.pos);
      B.track.local(t, 300, 10, 200, c.look);
      c.fov = 46;
    } },
    // The hit on her bridge.
    { t0: 137, t1: 148, at: (t, u, c) => {
      P.track.local(t, 300 - 40 * u, 14, 260 - 40 * u, c.pos);
      P.track.local(t, 0, 24, 0, c.look);
      c.fov = 36;
    } },
    // Turning away under smoke, from high astern.
    { t0: 148, t1: 164, glide: 2, at: (t, u, c) => {
      P.track.local(t, 160, 220 - 40 * u, -900 + 100 * u, c.pos);
      P.track.local(t, 0, 0, 200, c.look);
      c.fov = 42;
    } },
    // ---- the Germans steaming on. Bismarck from low ahead, down by the
    // bow, Prinz Eugen beyond her.
    { t0: 164, t1: 180, at: (t, u, c) => {
      B.track.local(t, 60 + 30 * u, 7, 420 - 60 * u, c.pos);
      B.track.local(t, 0, 16, 0, c.look);
      c.fov = 40;
    } },
    // And up and away over where Hood was, Bismarck going on into the murk.
    { t0: 180, t1: LOOP, at: (t, u, c) => {
      const e = ease(u);
      const w = W();
      c.pos.set(w.x - 500 - 300 * e, 30 + 420 * e, w.z - 400 - 300 * e);
      _t.set(w.x, 10, w.z).lerp(posAt(B, t, _f), 0.35 + 0.35 * e);
      c.look.copy(_t);
      c.fov = 40;
    } },
  ];
}
