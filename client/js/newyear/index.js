// The New Year event in the game itself: fireworks over every battle and over
// the title, and every ship dressed in signal flags and lamps. Only the event's
// site has it (EVENT in storesafe.js, server/event.js); everywhere else nothing
// here is run. It is laid over the scenes from outside, so the live game's own
// files are merged in without touching it.
import * as THREE from '../../../vendor/three.module.js';
import { BattleScene } from '../render/scene.js';
import { TitleScene } from '../menu.js';
import { windAt } from '../../../shared/sea.js';
import { Fireworks } from './fireworks.js';
import { Dressing } from './dressing.js';

const powerOf = (q) => { const p = q?.particles ?? 1; return p < 0.4 ? 0.3 : p < 0.9 ? 0.6 : 1; };
const after = (proto, name, then) => { const was = proto[name]; proto[name] = function patched(...a) { const r = was.apply(this, a); try { then.call(this, ...a); } catch (e) { fault(this, e); } return r; }; };
const before = (proto, name, first) => { const was = proto[name]; proto[name] = function patched(...a) { try { first.call(this, ...a); } catch (e) { fault(this, e); } return was.apply(this, a); }; };
/** Whatever goes wrong with a decoration, the battle goes on without it. */
function fault(on, e) {
  console.warn('Steel Currents: New Year', e);
  try { on.nyFire?.dispose(); on.nyDress?.dispose(); } catch { /* gone */ }
  on.nyFire = on.nyDress = null; on.nyOff = true;
}

/** Drawn with the eye opened wider, as it is on a bright night. */
function openEye(proto) {
  const was = proto.render;
  proto.render = function seen(...a) {
    const r = this.renderer, k = this.nyOff || this.under ? 1 : this.nyBright || 1, e = r.toneMappingExposure;
    r.toneMappingExposure = e * k;
    try { return was.apply(this, a); } finally { r.toneMappingExposure = e; }
  };
}

/** The sea lit by the brightest two, the rest of its four lights kept for the battle's own. */
function lightSea(scene) {
  const o = scene.ocean, was = o.lightBy;
  o.lightBy = function lit(lights, camera) {
    const f = scene.nyFire;
    if (!f || !f.lights.length) return was.call(this, lights, camera);
    const two = f.lights.slice().sort((a, b) => b.light.intensity - a.light.intensity).slice(0, 2);
    const mine = lights.filter((l) => l.light !== f.lamp).sort((a, b) => b.light.intensity - a.light.intensity).slice(0, 2);
    return was.call(this, [...two, ...mine], camera);
  };
}
const SIZE = new THREE.Vector2();

/** Set by the battle's end, for the volley over the result. */
let victory = 0;
export function celebrate(n = 1) { victory = n; }

export function install() {
  // ---- a battle --------------------------------------------------------------
  const setUp = (s, time, dim) => {
    const power = powerOf(s.q || s.quality), day = time === 'day' ? 1 : time === 'night' ? 0 : 0.35;
    s.nyFire = new Fireworks(s.scene, { effects: s.effects, power, day, dim, loud: s.q ? 0.55 : 0.4 });
    s.nyDress = new Dressing(s.scene, { time, power });
    s.nyNext = 2.5; s.nyGrand = 0;
    lightSea(s);
    // A New Year's night is a bright one: the ships are to be seen by it.
    s.nyBright = time === 'night' ? 1.75 : 1;
    if (s.nyBright > 1) { s.sun.intensity *= 1.5; s.hemi.intensity *= 1.4; if (s.airHemi) s.airHemi.intensity *= 1.4; }
  };
  after(BattleScene.prototype, 'update', function battle(dt) {
    if (this.nyOff) return;
    if (!this.nyFire) setUp(this, this.time, 0.9);
    const f = this.nyFire, cam = this.camera, foul = !!this.world?.fog || (this.wx?.fog ?? 1) > 2.5;
    this.nyNext -= dt;
    // Not while somebody is looking down a sight or is under the sea; a volley every quarter of a minute or so.
    const busy = this.under || cam.fov < 34;
    if (this.nyNext <= 0 && !busy && !foul) {
      const first = !this.nyBegun; this.nyBegun = true;
      f.volley(cam, first ? 4 : 2 + ((Math.random() * 3) | 0), { wide: 0.85 });
      this.nyNext = 9 + Math.random() * 8;
    }
    if (victory && !foul) {
      if (victory === 1) f.year(cam);
      f.volley(cam, 8, { wide: 0.7, over: 5 });
      victory = 0; this.nyNext = 7;
    }
    f.update(dt, cam, !!this.under);
  });
  before(BattleScene.prototype, 'render', function battle() {
    const d = this.nyDress; if (!d) return;
    const now = performance.now(), dt = Math.min(0.1, (now - (this.nyThen || now)) / 1000); this.nyThen = now;
    if (this.under) { d.hide(); return; }
    this.renderer.getDrawingBufferSize(SIZE); this.nyFire.resize(SIZE.x, SIZE.y);
    const ships = [];
    for (const [key, v] of this.shipViews) {
      if (!v.group.visible || !v.cls || v.cls.monster) continue;
      const down = v.sinking || v.sinkY > 1.5 || v.rupture || v.severed || v.depth > 1.2 || v.going;
      ships.push({ key, id: v.classId, group: v.group, own: v.isSelf, life: down ? 0 : Math.max(0, 1 - (v.log?.length || 0) / 30) });
    }
    d.update(dt, this.camera, ships, windAt(this.world, this.ocean?.clock ?? 0), SIZE.y / 2);
  });
  const end = function end() { this.nyFire?.dispose(); this.nyDress?.dispose(); this.nyFire = this.nyDress = null; this.nyOff = true; };
  before(BattleScene.prototype, 'dispose', end);

  // ---- the title -------------------------------------------------------------
  // One long look at her flagship lying to in her flags and lamps under the
  // fireworks, from low on the water, in place of the battle's cutting about.
  after(TitleScene.prototype, 'begin', function title() {
    const v = new THREE.Vector3();
    this.loop = 58;
    this.shots = [{ t0: 0, t1: 58, at: (t, u, c) => {
      const g = this.strike.ships[0].group, tall = this.camera.aspect < 1, d = tall ? 560 : 400;
      const a = (this.strike.ships[0].pose?.h ?? g.rotation.y) + 0.62 + u * 0.5;
      g.getWorldPosition(v);
      c.pos.set(v.x + Math.sin(a) * d, 15 + u * 9, v.z + Math.cos(a) * d);
      c.look.set(v.x, tall ? 92 : 64, v.z);
      c.fov = tall ? 58 : 44;
    } }];
  });
  after(TitleScene.prototype, 'update', function title(dt) {
    if (this.nyOff) return;
    if (!this.nyFire) setUp(this, 'night', 1);
    const f = this.nyFire, cam = this.camera;
    this.nyNext -= dt;
    if (this.nyNext <= 0) {
      // Every fourth volley has the year in it.
      const k = this.nyGrand++;
      if (k % 4 === 1) f.year(cam);
      f.volley(cam, 3 + ((Math.random() * 3) | 0), { wide: 0.45, high: [0.2, 0.36], size: [220, 370] });
      this.nyNext = 4 + Math.random() * 3;
    }
    if (victory) { f.year(cam); f.volley(cam, 8, { wide: 0.6, over: 5 }); victory = 0; this.nyNext = 7; }
    f.update(Math.min(dt, 0.1), cam);
  });
  before(TitleScene.prototype, 'render', function title() {
    const d = this.nyDress; if (!d) return;
    this.renderer.getDrawingBufferSize(SIZE); this.nyFire.resize(SIZE.x, SIZE.y);
    const ships = [];
    for (const s of this.strike?.ships || []) {
      if (!s.group?.visible && !s.proxy?.visible) continue;
      const down = s.gone || s.sink > 1.5 || Math.abs(s.list || 0) > 0.3;
      ships.push({ key: s.id, id: s.cls, group: s.group, own: false, life: down ? 0 : 1 });
    }
    d.update(this.ultraDt || 1 / 60, this.camera, ships, this.effects.wind || { x: 3, z: 2 }, SIZE.y / 2);
  });
  before(TitleScene.prototype, 'dispose', end);

  openEye(BattleScene.prototype); openEye(TitleScene.prototype);

  // Where a page's clock turns over to the New Year: the lot goes up.
  const turn = new Date(2027, 0, 1).getTime() - Date.now();
  if (turn > 0 && turn < 2 ** 31) setTimeout(() => celebrate(1), turn);
}
