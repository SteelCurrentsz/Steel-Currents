// The title screen's third battle: Midway, 4 June 1942. Enterprise flying off
// her Dauntlesses; the Kido Butai two hundred miles away -- Akagi, Kaga, Soryu
// and Hiryu in their box with the destroyers round them -- putting up Zeros;
// the American torpedo squadrons coming in low and slow and being cut to
// pieces, their fish running wide while the carriers comb them; and then, at
// twenty past ten, with every Zero down on the water after the torpedo planes,
// the Dauntlesses out of the sun from fourteen thousand feet. Kaga, Akagi and
// Soryu burning in five minutes. Then Hiryu's answer: her Vals and Kates on
// Yorktown, the Wildcats in among them, bombs on her flight deck and two fish
// in her port side, and Yorktown stopped and listing -- and at the end of the
// day Enterprise's Dauntlesses finding Hiryu, and four carriers burning.
//
// Scripted and filmed the way the Yamato's last sortie is (strike.js): ships
// on tracks laid down before the first frame, aeroplanes on paths through
// points in time, and every bomb, fish and burst set off when it is due. The
// day is compressed into five minutes and the two hundred miles into a
// twenty-five-kilometre stretch of sea.

import * as THREE from '../../../vendor/three.module.js';
import { Battle, Track, Hull, Flight, MODELS, sr } from './strike.js';
import { AERO, launchProfile } from './aero.js';
import { zeroModel } from './zeroModel.js';
import { b5nModel } from './b5nModel.js';
import { devastatorModel } from './devastatorModel.js';
import { valModel } from './valModel.js';
import { navalAirModel } from './navalAirModel.js';
import * as AKAGI from './akagi.js';
import * as SORYU from './soryu.js';
import * as HORNET from './hornet.js';
import * as ENTERPRISE from './enterprise.js';

/** How long the battle runs before it goes round again, seconds. */
export const LOOP = 300;

// The aeroplanes of both sides, built the way strike.js builds its own.
MODELS.zero ||= () => zeroModel();
MODELS.kate ||= () => b5nModel();
MODELS.devastator ||= () => devastatorModel();
MODELS.wildcat ||= () => navalAirModel('wildcat');
// The Val's legs are fixed in their spats: they never come up.
MODELS.val ||= () => valModel();

/** The Enterprise's flight deck: its height, and how far forward it runs, off her model. */
const ENT_FD = ENTERPRISE.FD, ENT_FWD = ENTERPRISE.FD_FWD;
/** Where the aeroplanes are spotted, her own frame: metres to port and ahead of midships. */
const PARK = [[-7.4, -46], [7.4, -46], [-7.4, -60], [7.4, -60], [-7.4, -74], [7.4, -74], [-7.4, -88], [7.4, -88], [0, -102]];
const LAUNCH_Z = -30;
const LAUNCH_EVERY = 6;

/** Where the Kido Butai steers: north-east, towards Midway. */
const HJ = 0.75;

const V = (x, y, z) => new THREE.Vector3(x, y, z);
const at = (t, p, v) => ({ t, p, v });

export class Midway extends Battle {
  stage(ocean, wakes) {
    // ---- the Kido Butai: two columns of carriers, the destroyers out round them.
    const KB = { x: 0, z: 0 };
    const cTurns = [[46, -0.03, 18], [70, 0.034, 20], [118, -0.012, 30]];
    const place = (lx, lz, h = HJ) => ({ x: KB.x + lx * Math.cos(h) + lz * Math.sin(h), z: KB.z - lx * Math.sin(h) + lz * Math.cos(h) });
    const ijn = (cls, name, lx, lz, k, i, opts = {}) => {
      const p = place(lx, lz);
      const track = new Track({
        x: p.x, z: p.z, heading: HJ, knots: k,
        turns: cTurns.map(([t, r, d]) => [t + i * 0.8, r, d]),
        speeds: opts.speeds || [],
      });
      return new Hull(cls, track, ocean, wakes, { lod: opts.lod || 0, lodAt: opts.lodAt || 900, name, side: 'ijn' });
    };
    // Hit, each runs on a little, burning, and stops.
    this.akagi = ijn('akagi', 'akagi', 800, 200, 26, 0, { speeds: [[126, 10], [150, 0]], lod: 0.5, lodAt: 800 });
    this.kaga = ijn('akagi', 'kaga', 800, -1700, 26, 1, { speeds: [[124, 8], [150, 0]], lod: 0.5, lodAt: 800 });
    this.hiryu = ijn('soryu', 'hiryu', -900, 100, 28, 2, { speeds: [[262, 12], [285, 0]], lod: 0.5, lodAt: 800 });
    this.soryu = ijn('soryu', 'soryu', -900, -1900, 28, 3, { speeds: [[138, 6], [160, 0]], lod: 0.5, lodAt: 800 });
    this.screen = [[0, 2600], [2600, -800], [-2700, -700], [0, -3600], [1800, 1900], [-1900, 1800]].map(([lx, lz], i) => (
      ijn('yukikaze', `kagero${i}`, lx, lz, 28, 4 + i, { lod: 0.4, lodAt: 650 })
    ));
    this.kidoButai = [this.akagi, this.kaga, this.soryu, this.hiryu];

    // ---- Task Force 16, far to the east, into the wind and launching:
    // Enterprise and Hornet, and Yorktown on her own to the north of them.
    const HU = -1.9;
    // The Hornet model is ranged with the Doolittle raid's B-25s: by June they were long gone.
    const noB25s = (b) => b.group.userData.deckload?.(0);
    this.enterprise = new Hull('enterprise', new Track({ x: 23000, z: -3000, heading: HU, knots: 28 }), ocean, wakes, { lod: 0.5, lodAt: 800, side: 'us' });
    this.hornet = new Hull('hornet', new Track({ x: 25000, z: -5200, heading: HU, knots: 28 }), ocean, wakes, { lod: 0.5, lodAt: 800, side: 'us', prep: noB25s });
    // Yorktown is a Hornet: the same class, three years older.
    const yTrack = new Track({
      x: 9000, z: 8000, heading: HU + 0.3, knots: 26,
      turns: [[168, 0.03, 16], [212, -0.04, 14]],
      // Bombed, she stops; patched up, she gets under way; torpedoed, she stops for good.
      speeds: [[190, 4], [204, 16], [226, 0]],
    });
    this.yorktown = new Hull('hornet', yTrack, ocean, wakes, { lod: 0.5, lodAt: 800, name: 'yorktown', side: 'us', prep: noB25s });
    this.usScreen = [[1300, 300], [-1300, -200], [0, -1500]].map(([lx, lz], i) => {
      const p = yTrack.local(0, lx, 0, lz);
      return new Hull('fletcher', new Track({
        x: p.x, z: p.z, heading: HU + 0.3, knots: 26,
        turns: [[168 + i, 0.03, 16], [212 + i, -0.04, 14]], speeds: [[190, 8], [204, 16], [228, 6]],
      }), ocean, wakes, { lod: 0.4, lodAt: 650, name: `screen${i}`, side: 'us' });
    });

    this.ships = [...this.kidoButai, ...this.screen, this.enterprise, this.hornet, this.yorktown, ...this.usScreen];
    this.gunners = [...this.kidoButai, ...this.screen, this.yorktown, ...this.usScreen];
    this.deckY = ENT_FD;
  }

  // --- the script -------------------------------------------------------

  writeScript() {
    const A = this.akagi.track, K = this.kaga.track, S = this.soryu.track, Hi = this.hiryu.track;
    const Yk = this.yorktown.track, En = this.enterprise.track;
    const fly = (kind, side, pts, opts = {}) => {
      const f = new Flight(kind, pts, { side, ...opts });
      this.flights.push(f);
      return f;
    };

    // ---- the launch: a deck load of Dauntlesses off Enterprise, and Zeros
    // off Akagi for the combat air patrol.
    const deckLoad = (hull, deckY, fwd, kinds, first, side, after) => {
      const T = hull.track;
      const profiles = {};
      for (const k of new Set(kinds)) profiles[k] = launchProfile(AERO[k === 'kate' ? 'b5n' : k], fwd - LAUNCH_Z);
      return kinds.map((kind, i) => {
        const pr = profiles[kind];
        const [x0, z0] = PARK[i];
        const rollAt = first + i * LAUNCH_EVERY;
        const taxiAt = i < 2 ? -10 : first + (i - 2) * LAUNCH_EVERY + 0.5;
        const arriveAt = rollAt - 2.6;
        const endT = rollAt + pr.rows.length * pr.dt;
        const last = pr.rows[pr.rows.length - 1];
        const prev = pr.rows[Math.max(0, pr.rows.length - 13)];
        const climb = (last[1] - prev[1]) / (12 * pr.dt);
        const lift = pr.rows.findIndex((r) => r[3]);
        const p0 = T.local(endT, 0, deckY + last[1], LAUNCH_Z + last[0]);
        const h = T.at(endT).h;
        const vf = T.at(endT).speed + last[4];
        const pts = [
          at(endT, p0, V(Math.sin(h) * vf, climb, Math.cos(h) * vf)),
          at(endT + 8, T.local(endT + 8, 0, deckY + last[1] + 60, LAUNCH_Z + last[0] + last[4] * 8)),
          ...after(i, endT),
        ];
        return fly(kind, side, pts, {
          deck: { track: T, hull, x0, z0, L0: LAUNCH_Z, taxiAt, arriveAt, rollAt, endT, pr, liftAt: rollAt + lift * pr.dt, deckY },
        });
      });
    };
    const ent = deckLoad(this.enterprise, ENT_FD, ENT_FWD, ['dauntless', 'dauntless', 'dauntless', 'dauntless', 'devastator', 'devastator'], 3, 'us', (i, t) => [
      at(t + 24, En.local(t + 24, 600 + i * 40, 420, 1900)),
      at(t + 60, En.local(t + 60, 1800 + i * 60, 1400 + i * 30, 300)),
      at(t + 200, V(En.at(0).x - 16000, 3400, En.at(0).z + 3000 + i * 80)),
    ]);
    this.cast.launch = ent[0];
    this.cast.launch2 = ent[1];
    const cap = deckLoad(this.akagi, AKAGI.FD, AKAGI.FD_FWD, ['zero', 'zero', 'zero'], 21, 'ijn', (i, t) => [
      at(t + 20, A.local(t + 20, -500 - i * 80, 300, 1700)),
      at(t + 44, A.local(t + 44, -1600, 600, 400 - i * 200)),
      at(t + 80, A.local(t + 80, 1200 + i * 200, 900, -1800)),
      at(t + 130, A.local(t + 130, 2500, 1200, 2000)),
    ]);
    this.cast.cap = cap[0];

    // The rest of each deck: spotted aft and waiting, fuelled and armed.
    // When a carrier is hit they go up with her.
    const spotted = (hull, deckY, kinds) => kinds.map((kind, i) => {
      const [x0, z0] = PARK[i];
      const f = fly(kind, null, [at(0, V(0, -100, 0))], {
        deck: { track: hull.track, hull, x0, z0, L0: LAUNCH_Z, taxiAt: 1e9, arriveAt: 1e9, rollAt: 1e9, endT: 1e9, pr: null, liftAt: 1e9, deckY },
      });
      f.parked = hull;
      return f;
    });
    spotted(this.akagi, AKAGI.FD, ['val', 'val', 'val', 'val', 'val', 'val', 'val']);
    spotted(this.kaga, AKAGI.FD, ['val', 'val', 'val', 'val', 'val', 'val', 'val', 'val', 'val']);
    spotted(this.soryu, SORYU.FD, ['val', 'val', 'val', 'val', 'val', 'val']);

    // ---- the torpedo squadrons: Devastators coming in low and slow from the
    // south-east, Zeros all over them, their fish running wide.
    const torpRun = (track, t0, side, lz, slot, k = 1.5) => {
      const L = (dt, lx, ly, z) => at(t0 + dt * k, track.local(t0 + dt * k, side * lx, ly, z));
      return [
        L(-30, 6200, 60, lz + 2600), L(-16, 2700, 45, lz + 1000), L(-8, 1300, 32, lz + 320),
        L(0, 760, 28, lz + 90), L(4, 300, 35, lz + 10), L(8, -80, 60, lz - 80),
        L(14, -900, 110, lz - 320), L(40, -5000, 900, lz - 2600 - slot * 100),
      ];
    };
    // A Zero diving on one of them out of the CAP's height and pulling up past her.
    const bounce = (victim, t0, side, slot) => {
      const pts = [];
      for (const [dt, back, up, off] of [[-14, 2400, 900, 600], [-7, 900, 320, 220], [-2, 230, 70, 40], [0, 70, 15, 8], [1.5, -60, 30, -10], [6, -600, 300, -400], [16, -1200, 900, -1400 - slot * 100]]) {
        const p = victim.path.at(t0 + dt, new THREE.Vector3());
        const q = victim.path.at(t0 + dt + 0.5, new THREE.Vector3());
        const fw = q.sub(p).setY(0).normalize();
        pts.push(at(t0 + dt, V(p.x - fw.x * back - fw.z * off * side, p.y + up, p.z - fw.z * back + fw.x * off * side)));
      }
      return pts;
    };
    const vt = [[0, 1, 40, false, 48], [1, 1, -60, false, 0], [2, -1, 20, false, 56], [3, 1, 120, false, 0], [4, -1, -30, false, 62], [5, 1, 0, false, 0]];
    const devs = vt.map(([i, side, lz, hit, killAt]) => {
      const t0 = 66 + i * 2.2;
      const ship = i % 2 ? this.akagi : this.kaga;
      const f = fly('devastator', 'us', torpRun(ship.track, t0, side, lz, i), {
        kill: killAt ? { t: killAt } : null,
        events: killAt ? [] : [{ t: t0, k: 'torp', track: ship.track, ship, side, lz, hit }],
      });
      return f;
    });
    this.cast.devLead = devs[1];
    this.cast.devA = devs[0];
    devs.forEach((d, i) => {
      if (!d.kill) return;
      const z = fly('zero', 'ijn', bounce(d, d.kill.t, i % 2 ? -1 : 1, i), { events: [{ t: d.kill.t - 2.2, k: 'guns', dur: 2.4 }] });
      if (i === 0) this.cast.zeroA = z;
    });
    // And the Zeros down on the water chasing the survivors out.
    for (let i = 0; i < 4; i++) {
      const d = devs[[1, 3, 5, 1][i]];
      const pts = [];
      for (let t = 70 + i * 3; t <= 128; t += 6) {
        const p = d.path.at(t - 2.5, new THREE.Vector3());
        pts.push(at(t, V(p.x + 60 * Math.sin(i + t * 0.3), p.y + 30 + i * 15, p.z + 60 * Math.cos(i + t * 0.3))));
      }
      fly('zero', 'ijn', pts);
    }

    // ---- the Dauntlesses: in over the cloud at fourteen thousand feet, out
    // of the sun, and down one after another, seventy degrees.
    const leadD = (t) => {
      const k = (t - 78) / 40;
      return V(-7000 + 5600 * k, 4300, -4200 + 3700 * k);
    };
    const VIC = [[0, 0, 0], [-30, -5, -28], [30, -5, -28], [-60, -10, -56], [60, -10, -56], [0, -12, -70]];
    const formation = (lead, t0, t1, i, ox = 0, oz = 0) => {
      const out = [];
      const s = VIC[i % 6];
      const g = Math.floor(i / 6);
      for (let t = t0; t <= t1; t += 8) {
        const p = lead(t), q = lead(t + 1);
        const fw = q.sub(p).setY(0).normalize();
        const back = -s[2] + g * 200, right = s[0] + (g % 2 ? 160 : -160) * Math.min(1, g);
        out.push(at(t, V(p.x - fw.x * back - fw.z * right + ox, p.y + s[1] - g * 40, p.z - fw.z * back + fw.x * right + oz)));
      }
      return out;
    };
    this.leadD = leadD;
    const dive = (track, t0, lx, lz, slot) => {
      const L = (dt, x, y, z) => at(t0 + dt, track.local(t0 + dt, x, y, z));
      return [
        L(-24, -700 + slot * 40, 4250, -4200), L(-16, -200, 4150, -1300), L(-12, -60, 4000, -900),
        L(-6, -20, 2200, -380), L(0, lx * 0.4, 520, lz - 140), L(2.2, lx * 0.2, 250, lz - 10),
        L(5, 0, 120, lz + 280), L(14, 600, 200, lz + 1700), L(40, 2600, 1100, lz + 5200 + slot * 100),
      ];
    };
    const divers = [
      // McClusky's two squadrons on Kaga; Best's three on Akagi; Leslie's VB-3 on Soryu.
      [K, this.kaga, 108, 4, 20, true, true], [K, this.kaga, 111, -4, -50, true], [K, this.kaga, 113.5, 6, 70, false], [K, this.kaga, 116, 0, -10, true],
      [A, this.akagi, 118, 2, 40, false], [A, this.akagi, 120.5, -2, -70, true], [A, this.akagi, 123, 4, 90, false],
      [S, this.soryu, 132, 0, 30, true], [S, this.soryu, 134.5, 3, -40, true], [S, this.soryu, 137, -3, 70, true],
    ];
    divers.forEach(([track, ship, t0, lx, lz, hit, hero], i) => {
      const pts = [...formation(leadD, 78, t0 - 26, i, 0, 0), ...dive(track, t0, lx, lz, i)];
      const deck = ship.cls === 'soryu' ? SORYU.FD : AKAGI.FD;
      const f = fly('dauntless', 'us', pts, { events: [{ t: t0, k: 'bomb', track, ship, lx, lz, hit, hero, y: deck, onHit: () => this.carrierHit(ship, lx, lz) }] });
      if (i === 0) this.cast.diveA = f;
      if (i === 1) this.cast.diveA2 = f;
      if (i === 5) this.cast.diveAk = f;
      if (i === 7) this.cast.diveS = f;
    });
    this.cast.leadD = this.cast.diveA;

    // ---- Hiryu's answer: Vals on Yorktown, Wildcats in among them.
    const leadV = (t) => {
      const k = (t - 150) / 30;
      return Yk.local(t, -5200 + 3000 * k, 3000 - 200 * k, -4500 + 2600 * k);
    };
    const valDive = (t0, lx, lz, slot) => {
      const L = (dt, x, y, z) => at(t0 + dt, Yk.local(t0 + dt, x, y, z));
      return [
        L(-22, -2400 + slot * 60, 2900, -2500), L(-12, -700, 2700, -900), L(-8, -260, 2400, -560),
        L(-3, -60, 1200, -240), L(0, lx * 0.4, 480, lz - 110), L(2.2, lx * 0.2, 230, lz - 10),
        L(5, 0, 110, lz + 260), L(14, 700, 150, lz + 1600), L(40, 3500, 900, lz + 4600),
      ];
    };
    const vals = [[176, 2, 30, true, 0], [179, -4, -20, true, 0], [182, 6, 50, false, 172], [185, 0, -70, true, 0], [188, 4, 80, false, 177], [191, -2, 10, false, 0]];
    vals.forEach(([t0, lx, lz, hit, killAt], i) => {
      const pts = [...formation(leadV, 150, t0 - 22, i, 0, 0), ...valDive(t0, lx, lz, i)];
      const f = fly('val', 'ijn', pts, {
        kill: killAt ? { t: killAt } : null,
        events: killAt ? [] : [{ t: t0, k: 'bomb', track: Yk, ship: this.yorktown, lx, lz, hit, y: HORNET.FD, hero: i === 0, onHit: () => this.carrierHit(this.yorktown, lx, lz, 0.7) }],
      });
      if (i === 0) this.cast.valA = f;
      if (killAt) {
        const w = fly('wildcat', 'us', bounce(f, killAt, i % 2 ? 1 : -1, i), { events: [{ t: killAt - 2.2, k: 'guns', dur: 2.4 }] });
        if (!this.cast.wildcat) this.cast.wildcat = w;
      }
    });
    // Kates: four, low on her port side; two fish into her.
    [[208, 1, 30, true], [209.6, 1, -40, true], [211, 1, 90, false], [212.5, -1, 10, false]].forEach(([t0, side, lz, hit], i) => {
      const f = fly('kate', 'ijn', torpRun(Yk, t0, side, lz, i, 1.1), { events: [{ t: t0, k: 'torp', track: Yk, ship: this.yorktown, side, lz, hit }] });
      if (i === 0) this.cast.kateA = f;
    });

    // ---- and at the end of the day, Enterprise's Dauntlesses find Hiryu.
    const leadH = (t) => Hi.local(t, -3000 + (t - 236) * 30, 4000, -6000 + (t - 236) * 90);
    [[262, 0, 20, true], [264.5, 4, -40, true], [267, -3, 60, true], [269.5, 2, -80, false]].forEach(([t0, lx, lz, hit], i) => {
      const pts = [...formation(leadH, 236, t0 - 26, i), ...dive(Hi, t0, lx, lz, 20 + i)];
      const f = fly('dauntless', 'us', pts, { events: [{ t: t0, k: 'bomb', track: Hi, ship: this.hiryu, lx, lz, hit, y: SORYU.FD, onHit: () => this.carrierHit(this.hiryu, lx, lz) }] });
      if (i === 0) this.cast.diveH = f;
    });

    // ---- what is done to the ships.
    this.events.push({ t: 192, k: 'stack', ship: this.yorktown });
    this.events.push({ t: 222, k: 'list', ship: this.yorktown, to: -0.3, rate: 0.012 });
    this.events.push({ t: 132, k: 'silent', ship: this.kaga });
    this.events.push({ t: 132, k: 'silent', ship: this.akagi });
    this.events.push({ t: 145, k: 'silent', ship: this.soryu });
    this.events.push({ t: 150, k: 'list', ship: this.soryu, to: 0.12, rate: 0.01 });
    this.events.sort((a, b) => a.t - b.t);
  }

  reset() {
    super.reset();
    for (const f of this.flights) f.wrecked = false;
    this.burning = [];
  }

  /**
   * A bomb into a carrier: the flash, the fire, and the aeroplanes fuelled and
   * armed on her deck and in her hangar going up one after another.
   */
  carrierHit(ship, lx, lz, scale = 1) {
    const { effects, bursts } = this.fx;
    const deck = ship.cls === 'soryu' ? SORYU.FD : ship.cls === 'hornet' ? HORNET.FD : AKAGI.FD;
    ship.burn(lx, deck + 2, lz, Math.min(1, 0.8 * scale + 0.2), 26 * scale);
    for (let k = 0; k < Math.round(4 * scale); k++) {
      const ox = sr(-8, 8), oz = lz + sr(-50, 50);
      this.later(0.6 + k * sr(0.5, 1.4), () => {
        if (ship.gone) return;
        const p = ship.world(ox, deck + 2, oz, new THREE.Vector3());
        effects.explosion(p.x, p.y, p.z, 2.2 * scale);
        // Aviation spirit going up with it.
        bursts?.blast(p.x, p.y + 6, p.z, { size: 24 * scale, kind: 'fuel', power: 0.8, plume: true, flash: false, vel: { x: 0, y: 14, z: 0 }, linger: 1.2 });
        ship.burn(ox, deck + 1, oz, 0.7 * scale, 18 * scale);
      });
    }
    // Whatever was spotted on her deck goes with it.
    for (const f of this.flights) if (f.parked === ship && !f.wrecked && Math.abs(f.deck.z0 - lz) < 90) f.wrecked = true;
    if (!this.burning.includes(ship)) this.burning.push(ship);
  }

  onEvent(e) {
    if (e.k === 'stack') this.carrierHit(e.ship, 0, 10, 0.6);
  }

  update(dt, eye = null) {
    super.update(dt, eye);
    // The smoke standing up off every carrier on fire, seen from miles off.
    const { effects } = this.fx;
    this.smokeT = (this.smokeT || 0) - dt;
    if (this.smokeT <= 0 && this.burning.length) {
      this.smokeT = 0.5;
      for (const s of this.burning) {
        if (s.gone) continue;
        const p = s.world(sr(-6, 6), 30, sr(-60, 60), new THREE.Vector3());
        effects.smokeOver(p.x, p.y, p.z, 5, { dark: 0.06, count: 2, life: 26 });
      }
    }
  }
}

export { Midway as Battle };

// ------------------------------------------------------------- the shots --

const ease = (k) => { const c = Math.max(0, Math.min(1, k)); return c * c * (3 - 2 * c); };

/** The camera's script, in the form menu.js plays: [{ t0, t1, glide?, at(t, u, cam) }]. */
export function shots(S) {
  const cast = S.cast;
  const Ak = S.akagi, Ka = S.kaga, So = S.soryu, Hi = S.hiryu, Yk = S.yorktown, En = S.enterprise;
  const _f = new THREE.Vector3(), _r = new THREE.Vector3(), _t = new THREE.Vector3();
  const frame = (f) => {
    _f.set(0, 0, 1).applyQuaternion(f.quat);
    _r.set(-1, 0, 0).applyQuaternion(f.quat);
    return [_f, _r];
  };
  const chase = (f, back, up, side, ahead = 400) => (t, u, c) => {
    const [fw, rt] = frame(f);
    c.pos.copy(f.pos).addScaledVector(fw, -back).addScaledVector(rt, side);
    c.pos.y += up;
    c.look.copy(f.pos).addScaledVector(fw, ahead);
  };
  const follow = (c, p, k = 0.08) => { c.look.lerp(p, k); };
  return [
    // ---- Task Force 16 flying off. From high on Enterprise's island, the
    // first Dauntless away down the deck.
    { t0: 0, t1: 11, at: (t, u, c) => {
      En.world(-15, ENT_FD + 16, -22 + 4 * u, c.pos);
      const aft = En.world(3, ENT_FD, -70, _t);
      if (u < 0.02) c.look.copy(aft);
      const f = cast.launch;
      follow(c, t > 3.6 ? f.pos : aft, 0.035);
      c.fov = 50;
    } },
    // From the deck load aft, the next away over her bow.
    { t0: 11, t1: 20, at: (t, u, c) => {
      En.world(10, ENT_FD + 2, -40 + 6 * u, c.pos);
      En.world(-2, ENT_FD + 6 + 20 * ease((u - 0.4) * 2), 140, c.look);
      c.fov = 56;
    } },
    // ---- the Kido Butai. Akagi putting up her Zeros.
    { t0: 20, t1: 31, at: (t, u, c) => {
      Ak.world(14, AKAGI.FD + 9, -90 + 6 * u, c.pos);
      Ak.world(-2, AKAGI.FD + 4 + 26 * ease((u - 0.45) * 2), 150, c.look);
      c.fov = 54;
    } },
    // The four of them from above, turning together, their screen out round them.
    { t0: 31, t1: 43, at: (t, u, c) => {
      Ka.track.local(t, 1500 - 150 * u, 380 - 60 * u, -1500 + 300 * u, c.pos);
      Ak.track.local(t, -700, 0, -300, c.look);
      c.fov = 50;
    } },
    // ---- the torpedo planes. Low over the sea with them.
    { t0: 43, t1: 56, at: chase(cast.devLead, 30, 5, 10, 500) },
    // A Zero coming down on one of them.
    { t0: 56, t1: 66, at: (t, u, c) => {
      const z = cast.zeroA;
      if (!z.live && t < z.path.t0) { chase(cast.devA, 40, 12, -14, 400)(t, u, c); return; }
      chase(z, 22, 5, 4, 400)(t, u, c);
    } },
    // From Akagi's island: the Devastators crossing, the guns going.
    { t0: 66, t1: 80, at: (t, u, c) => {
      Ak.world(-14, AKAGI.FD + 18, 10, c.pos);
      const f = cast.devLead;
      const p = f.live && !f.down ? f.pos : Ak.world(-1500, 40, 400, _t);
      if (u < 0.02) c.look.copy(p);
      follow(c, p, 0.07);
      c.fov = 52;
    } },
    // Their fish running wide of Kaga as she turns, from low on her quarter.
    { t0: 80, t1: 92, at: (t, u, c) => {
      Ka.track.local(t, 520, 8, -300 + 60 * u, c.pos);
      Ka.track.local(t, 0, 14, 60, c.look);
      c.fov = 40;
    } },
    // ---- the Dauntlesses. With them over the cloud, out of the sun.
    { t0: 92, t1: 100, at: chase(cast.diveA, 45, 9, 22, 900) },
    // The lead pushing over.
    { t0: 100, t1: 107, at: (t, u, c) => {
      const f = cast.diveA;
      const [fw, rt] = frame(f);
      c.pos.copy(f.pos).addScaledVector(rt, 90).addScaledVector(fw, 40);
      c.pos.y += 10;
      if (u < 0.02) c.look.copy(f.pos);
      follow(c, f.pos, 0.25);
      c.fov = 50;
    } },
    // Over his shoulder, seventy degrees down, Kaga filling the windscreen.
    { t0: 107, t1: 108.5, at: chase(cast.diveA, 20, 4.5, 1.5, 500) },
    // And down with the bomb.
    { t0: 108.5, t1: 116, at: (t, u, c) => {
      const B = cast.bomb;
      if (!B) { chase(cast.diveA, 20, 4.5, 1.5, 500)(t, u, c); return; }
      const b = B.b;
      _t.set(b.x1, AKAGI.FD, b.z1);
      if (!B.landed) {
        _f.set(b.x, b.y, b.z).sub(_t);
        if (_f.lengthSq() > 400) B.dir = _f.normalize().clone();
      }
      _f.copy(B.dir || _r.set(0, 1, 0));
      if (!B.landed) {
        c.pos.set(b.x, b.y, b.z).addScaledVector(_f, 10);
        c.pos.y += 1.5;
        c.look.copy(_t);
      } else {
        if (!c.fix) c.fix = _t.clone().addScaledVector(_f, 200).add(new THREE.Vector3(0, 60, 0));
        c.pos.lerp(c.fix, 0.12);
        follow(c, _t, 0.1);
      }
      c.fov = 58;
    } },
    // From Akagi's bridge: Kaga burning ahead, and the bombs coming down on Akagi.
    { t0: 116, t1: 128, at: (t, u, c) => {
      Ak.world(-13, AKAGI.FD + 14, 14, c.pos);
      const p = t < 119 ? Ka.world(0, 30, 0, _t) : Ak.world(0, AKAGI.FD, -40, _t);
      if (u < 0.02) c.look.copy(Ka.world(0, 30, 0, _t));
      follow(c, p, 0.05);
      c.fov = 58;
    } },
    // Soryu from low on the sea as Leslie's squadron comes down on her.
    { t0: 128, t1: 142, at: (t, u, c) => {
      So.track.local(t, -620 + 40 * u, 9, 240 - 40 * u, c.pos);
      So.track.local(t, 0, 30 + 20 * u, -10, c.look);
      c.fov = 42;
    } },
    // Round Kaga and Akagi, the two of them burning.
    { t0: 142, t1: 158, glide: 1.5, at: (t, u, c) => {
      const a = 1.2 + u * 1.2;
      _t.lerpVectors(Ak.track.local(t, 0, 0, 0, _r), Ka.track.local(t, 0, 0, 0, _f), 0.5);
      c.pos.set(_t.x + Math.sin(a) * 1500, 260 - 80 * u, _t.z + Math.cos(a) * 1500);
      c.look.set(_t.x, 30, _t.z);
      c.fov = 42;
    } },
    // ---- Hiryu's strike. The Vals coming in on Yorktown, a Wildcat in among them.
    { t0: 158, t1: 170, at: (t, u, c) => {
      const w = cast.wildcat;
      if (w && t >= w.path.t0 - 1 && w.live) { chase(w, 26, 5, 6, 500)(t, u, c); return; }
      chase(cast.valA, 60, 14, -30, 700)(t, u, c);
    } },
    { t0: 170, t1: 176, at: chase(cast.valA, 22, 5, 2, 500) },
    // From Yorktown's island, the bombs coming down on her.
    { t0: 176, t1: 194, at: (t, u, c) => {
      // From the port deck edge abaft the island, across her flight deck.
      Yk.world(11, HORNET.FD + 7, -60, c.pos);
      const f = cast.valA;
      const aft = Yk.world(0, 700, -1000, _t);
      if (u < 0.02) c.look.copy(aft);
      follow(c, t < 181 && f.live ? f.pos : Yk.world(0, HORNET.FD, 20, _r), 0.06);
      c.fov = 62;
    } },
    // Behind a Kate making her run.
    { t0: 194, t1: 209, at: chase(cast.kateA, 30, 5, 10, 400) },
    // The fish running in, from the sea off her port bow.
    { t0: 209, t1: 226, at: (t, u, c) => {
      Yk.track.local(t, 540, 6, 260 - 60 * u, c.pos);
      Yk.track.local(t, 0, 14, -10, c.look);
      c.fov = 40;
    } },
    // Stopped and listing, the smoke going up off her.
    { t0: 226, t1: 244, glide: 1.5, at: (t, u, c) => {
      const a = -0.8 + u * 1.0;
      Yk.track.local(t, Math.sin(a) * 700, 120 - 50 * u, Math.cos(a) * 700, c.pos);
      Yk.track.local(t, 0, 20, 0, c.look);
      c.fov = 40;
    } },
    // ---- and at the end of it, Hiryu. Down with a Dauntless onto her.
    { t0: 244, t1: 262, at: chase(cast.diveH, 22, 5, 1.5, 500) },
    { t0: 262, t1: 276, at: (t, u, c) => {
      Hi.track.local(t, 600 - 40 * u, 10, 300 - 40 * u, c.pos);
      Hi.track.local(t, 0, 24, 0, c.look);
      c.fov = 40;
    } },
    // Up and away over the four of them burning.
    { t0: 276, t1: LOOP, at: (t, u, c) => {
      const e = ease(u);
      const m = Ak.track.local(276, -900, 0, -1200, _t);
      c.pos.set(m.x + 1800 + 500 * e, 60 + 420 * e, m.z - 2200 - 500 * e);
      c.look.set(m.x, 60, m.z);
      c.fov = 46;
    } },
  ];
}
