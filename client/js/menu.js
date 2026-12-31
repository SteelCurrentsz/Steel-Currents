// The title screen: a battle, filmed. Which one is the captain's choice
// (Options -- see TITLE_SCENES): the American carrier strikes on the Yamato,
// Operation Ten-Go, unless they have chosen the Denmark Strait or Midway.
//
// What follows is about Ten-Go; the other two are scripted and filmed the
// same way, in render/denmark.js and render/midway.js.
//
// The battle itself is the script in render/strike.js -- four Essexes far to
// the east flying off their deck loads, the Yamato in her ring of destroyers
// turning to comb the attacks, and wave after wave of Hellcats, Dauntlesses
// and Avengers coming in over the cloud at her until she rolls over and blows
// up -- and this is the camera that films it: a list of shots, each a way of
// looking at one moment of it, cut or glided between, five minutes long and
// then round again behind a fade.
//
// The ships it needs are fetched behind it (see loadShips). Until they are in,
// the camera drifts low over the sea under the cloud, and the battle starts
// the moment they land.

import * as THREE from '../../vendor/three.module.js';
import { Ocean, OCEAN_PRESETS } from './render/ocean.js';
import { loadShips } from './render/ships.js';
import { Effects } from './render/effects.js';
import { ExplosionSystem, filmScale } from './render/explosion.js';
import { Flak, Bombs } from './render/ordnance.js';
import { Flames } from './render/flames.js';
import { FunnelSmoke } from './render/funnelsmoke.js';
import { getClass } from '../../shared/ships.js';
import { WakeField } from './render/wakefield.js';
import { skyDome } from './render/scene.js';
import { dressSky, skyGrade } from './render/cloudsky.js';
import { Halos } from './render/halos.js';
import { SeaMirror, MIRROR_GRADES } from './render/mirror.js';
import { SkyLight, HOURS, filmLight } from './render/skylight.js';
import { SunShadow, shadowGrade } from './render/sunshadow.js';
import { UltraFX } from './render/ultrafx.js';
import { Strike, LOOP, essexReady } from './render/strike.js';
import { currentQuality, getSettings } from './settings.js';
import { EVENT } from './storesafe.js';

/** Which way the sun is: an afternoon sun, low enough to light the smoke from the side. */
const SUN = new THREE.Vector3(0.62, 0.42, -0.66).normalize();

/** The colour of the air low down: the sky at the horizon, the fog, the sea at its edge. */
const HAZE = 0xaebbc4;

const UPV = new THREE.Vector3(0, 1, 0);

/**
 * The battles the title screen can play, in the order the options list them.
 * `id` is what is stored in the settings; Ten-Go is the default.
 */
export const TITLE_SCENES = [
  { id: 'tengo', name: 'Operation Ten-Go', when: '7 April 1945' },
  { id: 'denmark', name: 'Battle of the Denmark Strait', when: '24 May 1941' },
  { id: 'midway', name: 'Battle of Midway', when: '4 June 1942' },
];

/**
 * Each battle's weather and where it is fetched from. `load` resolves to its
 * module: `{ Battle, shots(battle), LOOP }`.
 */
const SCENARIOS = {
  tengo: {
    ships: ['yamato', 'yukikaze', 'yugumo', 'essex'],
    load: () => essexReady().then(() => ({ Battle: Strike, shots: tenGoShots, LOOP })),
    sun: SUN, top: 0x3e6489, haze: HAZE, fog: 0.000085, sea: 3,
    cloud: 'cloudy',
    light: 0xfff0dc, sky: 0xc4d2dd, ground: 0x3a4852,
    overcast: 0.25, wind: { x: -4, z: 2 },
  },
  // The Denmark Strait at six in the morning: the Arctic half-light under a
  // low grey overcast, a long sea running, the sun a pale smear low in the
  // north-east and the haze thick enough to lose a battleship in at twelve miles.
  denmark: {
    ships: ['hood', 'kgv', 'bismarck', 'hipper'],
    load: () => import('./render/denmark.js'),
    sun: new THREE.Vector3(0.55, 0.2, 0.81).normalize(), top: 0x56626e, haze: 0x97a2aa, fog: 0.00011, sea: 5,
    cloud: 'rain',
    light: 0xe2e6ea, sky: 0xaab4bc, ground: 0x2c363d,
    overcast: 0.85, wind: { x: 6, z: -3 },
  },
  // The Central Pacific a little after ten in the morning: a high sun, a deep
  // blue sky with broken cumulus over the Kido Butai, and a long low swell.
  midway: {
    ships: ['akagi', 'soryu', 'enterprise', 'hornet', 'yukikaze'],
    load: () => import('./render/midway.js'),
    sun: new THREE.Vector3(-0.35, 0.72, 0.6).normalize(), top: 0x2f5f91, haze: 0xa9bfcc, fog: 0.00007, sea: 3,
    cloud: 'sunny',
    light: 0xfff3e0, sky: 0xc9d8e4, ground: 0x34485a,
    overcast: 0.15, wind: { x: 3, z: 4 },
  },
};

/** Any of them by moonlight under a clear sky (the event's site alone; see js/newyear/). */
const NIGHT = {
  hour: 'night', cloud: 'sunny', overcast: 0, sun: new THREE.Vector3(0.35, 0.42, -1).normalize(),
  top: 0x0b1626, haze: 0x0b1a2b, fog: 0.00005, light: 0x9fb4d8, sky: 0x44597a, ground: 0x111a26,
};

/** Which battle the title screen plays: the captain's choice, or Ten-Go. */
export function titleSceneId(s = getSettings()) {
  return SCENARIOS[s.titleScene] ? s.titleScene : 'tengo';
}
const ease = (k) => { const c = Math.max(0, Math.min(1, k)); return c * c * (3 - 2 * c); };
const V = (x, y, z) => new THREE.Vector3(x, y, z);

export class TitleScene {
  constructor(renderer) {
    this.renderer = renderer;
    this.quality = currentQuality();
    const q = this.quality;
    this.scene = new THREE.Scene();
    this.scene.fog = new THREE.FogExp2(HAZE, 0.000085);
    this.camera = new THREE.PerspectiveCamera(50, 1, 1.5, 60000);

    // -- sky ---------------------------------------------------------------
    // The battles' own: real cloud, worked out once for each of the title's (see
    // cloudsky.js), hung in weather().
    this.sky = skyDome('day', 30000);
    this.scene.add(this.sky);

    // -- the sea -------------------------------------------------------------
    this.ocean = new Ocean('day', 44000, Math.min(240, q.oceanSegments), { lite: !!q.oceanLite });
    this.ocean.reach = 29500;
    this.ocean.setSeaState(3);
    {
      const u = this.ocean.material.uniforms;
      u.uLightDir.value.copy(SUN);
      u.uFogColor.value.set(HAZE);
      u.uZenith.value.set(0x3e6489).multiplyScalar(0.8);
      // Thick enough that the edge of the sea is lost in the haze however high
      // the camera climbs: from a strike's altitude it would otherwise show.
      u.uFogDensity.value = 0.000085;
      this.ocean.setGlare(SUN.x * 5200, SUN.z * 5200, 3600);
    }
    this.scene.add(this.ocean.mesh);
    // What the ships do to it: their wakes, drawn into a map the sea reads.
    this.wakes = new WakeField({ size: q.wakeMap || 1024 });

    // -- light -------------------------------------------------------------
    const sun = new THREE.DirectionalLight(0xfff0dc, HOURS.day.sun);
    sun.position.copy(SUN).multiplyScalar(4000);
    this.scene.add(sun);
    this.sun = sun;
    this.hemi = new THREE.HemisphereLight(0xc4d2dd, 0x3a4852, HOURS.day.fill);
    this.scene.add(this.hemi);
    // The sky's own light, and the sun's shadows (made with each battle's weather).
    filmLight(sun, this.hemi);
    this.skyLight = new SkyLight(renderer, this.scene);
    this.shadow = null;

    // -- the battle's effects ------------------------------------------------
    this.effects = new Effects(this.scene, q.particles);
    this.halos = new Halos(this.scene, 0.75);
    this.effects.pieces.ocean = this.ocean;
    this.bursts = new ExplosionSystem(this.scene, { film: filmScale(q) });
    this.effects.bursts = this.bursts;
    this.bursts.remains = (x, y, z, k) => this.effects.burstRemains(x, y, z, k);
    this.effects.splashes.setWaves(this.wakes.rings);
    this.effects.splashes.setSea(this.ocean);
    this.effects.splashes.setAtmosphere({ preset: 'day', overcast: 0.25, sunDir: SUN });
    this.effects.blasts.setAtmosphere({ preset: 'day', overcast: 0.25, sunDir: SUN, wind: { x: -4, z: 2 } });
    this.flames = new Flames(this.scene, q.particles);
    this.flames.effects = this.effects;
    // What their funnels make as they steam.
    this.funnelSmoke = new FunnelSmoke(this.scene, 900, { thrift: q.particles < 0.8 });
    this.funnelSmoke.wind = this.flames.wind;
    this.flames.wind.x = -4;
    this.flames.wind.z = 2;
    this.flak = new Flak(this.scene, 1400);
    this.bombs = new Bombs(this.scene, 32);

    // A black card across the lens, for the fades.
    this.fade = new THREE.Mesh(new THREE.PlaneGeometry(4, 4), new THREE.MeshBasicMaterial({
      color: 0x000000, transparent: true, opacity: 1, depthTest: false, depthWrite: false, fog: false,
    }));
    this.fade.renderOrder = 999;
    this.fade.position.set(0, 0, -2);
    this.camera.add(this.fade);
    this.scene.add(this.camera);

    this.time = 0;
    this.strike = null;
    this.shotIx = -1;
    this.cam = { pos: V(0, 30, 0), look: V(0, 30, 1000), fov: 50 };
    this.prev = null;

    this.loop = LOOP;
    this.scenarioId = null;
    this.setScenario(titleSceneId());
    this.ultra = null;
    this.ultraMode = null;
  }

  /**
   * Ultra Graphics on the title's battle, put on or taken off there and then,
   * so a captain who ticks the box in Options sees it at once behind the
   * panel: 'full', 'lite', 'high' (the finishing chain alone, for the High
   * quality) or null. The finishing chain, the sea's Ultra shading (its glitter, and the sky in it through a small
   * cube), smoke lit by the sun and fires past white. Throws if the device
   * cannot build it; whatever was built is taken off again first.
   */
  setUltra(mode) {
    mode = mode || null;
    if (mode === this.ultraMode) return;
    this.dropUltra();
    if (!mode) return;
    const lite = mode === 'lite';
    try {
      const fx = new UltraFX(this.renderer, this.scene, this.camera, this.sun, { lite, plain: mode === 'high' });
      this.ultra = fx;
      this.ultraMode = mode;
      fx.sunShow = this.sunShow ?? 1;
      fx.boostAdditive(this.scene, 2.2);
      this.mirror = new SeaMirror(this.renderer, this.scene, this.ocean, MIRROR_GRADES[mode] || MIRROR_GRADES.ultra);
      if (mode === 'high') return;
      const om = this.ocean.material;
      om.defines.ULTRA = '';
      om.uniforms.uUltraSun.value = 0.75 * (this.sunShow ?? 1);
      om.needsUpdate = true;
    } catch (e) {
      this.dropUltra();
      throw e;
    }
  }

  /** Ultra Graphics off the title's battle, everything as it was. */
  dropUltra() {
    this.ultraMode = null;
    if (this.ultra) {
      try { this.ultra.dispose(); } catch { /* half built */ }
      this.ultra = null;
    }
    this.mirror?.dispose();
    this.mirror = null;
    UltraFX.unboostAdditive(this.scene);
    const om = this.ocean.material;
    if ('ULTRA' in om.defines) {
      delete om.defines.ULTRA;
      om.needsUpdate = true;
    }
  }

  /** What throws a shadow: the ships, as each is drawn just now. */
  ultraRoots() {
    const out = [];
    for (const s of this.strike?.ships || []) out.push(s.proxy?.visible ? s.proxy : s.group);
    return out;
  }

  /** The sun's shadows as the settings have them now. */
  setShadows() {
    this.shadow?.dispose();
    this.shadow = null;
    const grade = shadowGrade(this.quality);
    if (grade && this.sunShow > 0.15) this.shadow = new SunShadow(this.renderer, this.scene, this.camera, this.sun, grade);
  }

  /**
   * Play another of the battles (TITLE_SCENES). The sea, the sky and the
   * effects stay; the weather is changed over, the old battle is taken off
   * the water, and the new one starts when its ships are in -- the camera
   * drifting over the sea under its sky until they are.
   */
  setScenario(id) {
    if (!SCENARIOS[id]) id = 'tengo';
    if (id === this.scenarioId) return;
    this.scenarioId = id;
    // The New Year event's title is at night, for its fireworks.
    const sc = EVENT ? { ...SCENARIOS[id], ...NIGHT } : SCENARIOS[id];
    const token = (this.token = (this.token || 0) + 1);
    this.strike?.dispose();
    this.strike = null;
    this.shots = null;
    this.time = 0;
    this.weather(sc);
    // Settled once this battle is on the water, or could not be: what is only
    // wanted later waits for it rather than sharing the line (see main.js).
    this.ready = Promise.all([sc.load(), loadShips(sc.ships)]).then(([mod]) => {
      if (token !== this.token) return;
      try { this.begin(mod); } catch (e) { console.error('Steel Currents: the title battle would not stage', e); }
    }).catch(() => { /* the sea alone, until they can be fetched */ });
  }

  /** The sky, the sea and the light for a battle. */
  weather(sc) {
    const hour = sc.hour || 'day';
    {
      const u = this.sky.material.uniforms;
      u.top.value.set(sc.top);
      u.bottom.value.set(sc.haze);
      u.haze.value.set(sc.haze);
      this.clouds?.dispose();
      const { mat, clouds } = dressSky(this.sky, {
        preset: hour, weather: sc.cloud, lightDir: sc.sun, overcast: sc.overcast, grade: skyGrade(this.quality),
      });
      this.skyMat = mat;
      this.clouds = clouds;
      this.skyFrames = 0;
      Object.assign(this.ocean.material.uniforms, clouds.uniforms);
      this.ocean.material.needsUpdate = true;
    }
    this.scene.fog.color.set(sc.haze);
    this.scene.fog.density = sc.fog;
    this.ocean.setSeaState(sc.sea);
    const o = this.ocean.material.uniforms;
    o.uLightDir.value.copy(sc.sun);
    o.uFogColor.value.set(sc.haze);
    o.uZenith.value.set(sc.top).multiplyScalar(0.8);
    o.uFogDensity.value = sc.fog;
    this.ocean.setGlare(sc.sun.x * 5200, sc.sun.z * 5200, 3600);
    if (sc.hour) {
      const p = OCEAN_PRESETS[hour];
      o.uDeep.value.set(p.deep); o.uShallow.value.set(p.shallow); o.uSkyTint.value.set(p.sky); o.uLightColor.value.set(p.light);
    }
    filmLight(this.sun, this.hemi, hour);
    this.sun.color.set(sc.light);
    // Under cloud the light is the sky's, not the sun's.
    this.sun.intensity = HOURS[hour].sun * (1 - 0.72 * sc.overcast);
    this.sun.position.copy(sc.sun).multiplyScalar(4000);
    this.hemi.color.set(sc.sky);
    this.hemi.groundColor.set(sc.ground);
    this.hemi.intensity = HOURS[hour].fill;
    this.skyLight.set({
      sky: this.skyMat, clouds: this.clouds, haze: o.uFogColor.value,
      sea: o.uDeep.value.clone().lerp(o.uSkyTint.value, 0.16), strength: HOURS[hour].env * (1 + 0.35 * sc.overcast),
    });
    const atm = { preset: hour, overcast: sc.overcast, sunDir: sc.sun };
    this.effects.splashes.setAtmosphere(atm);
    this.effects.blasts.setAtmosphere({ ...atm, wind: sc.wind });
    this.effects.wind = this.bursts.wind = { x: sc.wind.x, z: sc.wind.z };
    this.flames.wind.x = sc.wind.x;
    this.flames.wind.z = sc.wind.z;
    // How much of the sun shows through this battle's cloud, for Ultra's
    // shafts, flare and glitter.
    this.sunShow = Math.max(0, 1 - (sc.overcast || 0) * 1.1) * (sc.fog > 0.0002 ? 0.3 : 1);
    if (this.ultra) {
      this.ultra.sunShow = this.sunShow;
      this.ocean.material.uniforms.uUltraSun.value = 0.75 * this.sunShow;
    }
    this.setShadows();
  }

  begin(mod) {
    this.strike = new mod.Battle(this.scene, this.ocean, this.wakes, {
      effects: this.effects, flak: this.flak, bombs: this.bombs, flames: this.flames, bursts: this.bursts,
    });
    this.loop = mod.LOOP;
    this.shots = mod.shots(this.strike);
    this.clock = 0;
    this.shotIx = -1;
    this.prev = null;
  }

  // --- every frame ----------------------------------------------------------

  /** Where the camera is before anything is in: low over the sea, drifting. */
  prelude(t, c) {
    c.pos.set(-200 + t * 6, 26 + Math.sin(t * 0.1) * 4, -1800 + t * 14);
    c.look.set(c.pos.x - 4000, 240, c.pos.z + 4000);
    c.fov = 48;
  }

  resize(w, h) {
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
    this.bursts?.resize(h, this.camera.fov);
  }

  update(dt) {
    dt = Math.min(dt, 0.1);
    this.time += dt;
    this.ultraDt = dt;
    this.clouds?.update(dt);
    const c = this.cam;
    let fade = 0;

    if (!this.strike) {
      this.prelude(this.time, c);
      fade = 1 - ease(this.time / 2.5);
    } else {
      this.clock += dt;
      if (this.clock >= this.loop) {
        // Round again: everything put back as it was at the start.
        this.clock = 0;
        this.strike.reset();
        this.funnelSmoke.clear();
        this.shotIx = -1;
      }
      const t = this.clock;
      this.strike.update(dt, c.pos);
      let ix = this.shots.findIndex((s) => t >= s.t0 && t < s.t1);
      if (ix < 0) ix = this.shots.length - 1;
      const shot = this.shots[ix];
      if (ix !== this.shotIx) {
        // A glide starts from wherever the camera was; a cut starts clean.
        this.prev = shot.glide ? { pos: c.pos.clone(), look: c.look.clone(), fov: c.fov } : null;
        this.shotIx = ix;
        c.hold = null;
        c.fix = null;
      }
      const u = (t - shot.t0) / (shot.t1 - shot.t0);
      shot.at(t, u, c);
      if (this.prev) {
        const k = ease((t - shot.t0) / shot.glide);
        c.pos.lerpVectors(this.prev.pos, c.pos, k);
        c.look.lerpVectors(this.prev.look, c.look, k);
        c.fov = this.prev.fov + (c.fov - this.prev.fov) * k;
        if (k >= 1) this.prev = null;
      }
      // In from black at the top, out to black at the end.
      fade = Math.max(1 - ease(t / 2), ease((t - (this.loop - 2.5)) / 2.5));
    }

    // Never under the sea, whatever a shot asks.
    const sea = this.ocean.heightAt(c.pos.x, c.pos.z);
    if (c.pos.y < sea + 2.5) c.pos.y = sea + 2.5;
    this.camera.position.copy(c.pos);
    this.camera.up.set(0, 1, 0);
    this.camera.lookAt(c.look);
    if (Math.abs(this.camera.fov - c.fov) > 0.01) {
      this.camera.fov = c.fov;
      this.camera.updateProjectionMatrix();
    }
    this.camera.updateMatrixWorld(true);
    this.fade.material.opacity = fade;
    this.fade.visible = fade > 0.001;

    const eye = this.camera.position;
    this.sky.position.set(eye.x, 0, eye.z);
    this.ocean.update(dt);
    this.effects.update(dt, this.camera);
    this.bursts.update(dt, this.camera);
    this.flames.update(dt, this.camera);
    for (const s of this.strike?.ships || []) {
      if (!s.gone && s.sink < 2 && Math.abs(s.list) < 0.5) this.funnelSmoke.steam(s.id, getClass(s.cls), s.group, s.pose.speed || 0, s.pose.h || 0, dt, eye);
    }
    this.funnelSmoke.update(dt, this.camera);
    this.flak.update(dt, this.camera);
    this.bombs.update(dt, this.camera);
  }

  render() {
    this.wakes.render(this.renderer, this.camera);
    this.wakes.bind(this.ocean.material.uniforms);
    this.ocean.prepare(this.renderer);
    this.ocean.lightBy(this.effects.lights, this.camera);
    this.halos.update(this.effects.lights, this.camera, !!this.ultra);
    this.clouds?.prepare(this.renderer, (this.skyFrames = (this.skyFrames || 0) + 1) < 24 ? 8 : 2);
    this.skyLight.update();
    this.shadow?.update(this.ultraDt || 1 / 60, this.ultraRoots());
    if (this.ultra) {
      const set = this.mirror?.render(this.camera, this.ultraRoots(), [], { shadow: this.shadow });
      this.scene.matrixWorldAutoUpdate = !set;
      try { this.ultra.render(); } finally { this.scene.matrixWorldAutoUpdate = true; }
      return;
    }
    this.renderer.render(this.scene, this.camera);
  }

  dispose() {
    this.dropUltra();
    this.shadow?.dispose();
    this.skyLight.dispose();
    this.clouds?.dispose();
    // What is in the scene off the card before the battle takes its ships and
    // aeroplanes out of it: taken out first they were never found, and an
    // Essex (35 MB) stayed on the card for every battle fought.
    const free = (o) => {
      o.geometry?.dispose();
      if (o.isInstancedMesh || o.isBatchedMesh) o.dispose();
    };
    this.scene.traverse(free);
    this.wakes.scene.traverse(free);
    this.strike?.dispose();
    // The sea's own maps, and the wakes'.
    this.ocean.dispose();
    this.wakes.dispose();
    this.scene.clear();
  }
}

// --- the shots ----------------------------------------------------------

/**
 * Every shot: from when to when, how it moves (`at(t, u, cam)` sets the
 * camera's position, what it looks at and its field of view), and how long
 * it takes to glide in from the shot before -- none, and it is a cut.
 */
function tenGoShots(S) {
  const Y = S.yamatoTrack, C = S.cvTrack;
  const Ya = S.yamato, CV = S.carriers[0];
  const FD = S.deckY;
  const cast = S.cast;
  const _f = new THREE.Vector3(), _r = new THREE.Vector3(), _t = new THREE.Vector3();
  const _q = new THREE.Quaternion();
  // The way an aeroplane is facing, and her right.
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
  // Eased onto a moving thing from wherever the camera was looking.
  const follow = (c, p, k = 0.08) => { c.look.lerp(p, k); };
  return [
    // ---- the carriers.
    // From high on the Essex's island, over her deck load spotted aft with
    // wings folded: the first Hellcat taxies up, spreads her wings, runs up
    // and goes away down the deck under the lens and off the bow.
    { t0: 0, t1: 10, at: (t, u, c) => {
      CV.world(-15, FD + 17, -24 + 4 * u, c.pos);
      const aft = CV.world(3, FD, -72, _t);
      if (u < 0.02) c.look.copy(aft);
      const f = cast.launch;
      follow(c, t > 3.8 ? f.pos : aft, 0.035);
      c.fov = 50;
    } },
    // From among the deck load aft, the next one away up the deck and off.
    { t0: 10, t1: 20, at: (t, u, c) => {
      CV.world(10.5, FD + 2.0, -40 + 6 * u, c.pos);
      CV.world(-2, FD + 6 + 20 * ease((u - 0.5) * 2), 140, c.look);
      c.fov = 56;
    } },
    // The task group from above: the carriers in their box, each flying off.
    { t0: 20, t1: 31, at: (t, u, c) => {
      C.local(t, -900 + 150 * u, 300 - 80 * u, -1300 + 200 * u, c.pos);
      C.local(t, 600, 0, 900, c.look);
      c.fov = 40;
    } },
    // ---- the strike.
    // Out over the cloud with the formation.
    { t0: 31, t1: 41, at: chase(cast.lead, 60, 14, 26, 700) },
    // And the whole of it going over the lens.
    { t0: 41, t1: 51, at: (t, u, c) => {
      if (!c.fix) c.fix = cast.lead.path.at(47, new THREE.Vector3()).add(_t.set(-40, -90, -60));
      c.pos.copy(c.fix);
      if (u < 0.02) c.look.copy(cast.lead.pos);
      follow(c, cast.lead.pos, 0.06);
      c.fov = 52;
    } },
    // ---- the Yamato.
    // From high on her quarter, her ring of destroyers about her.
    { t0: 51, t1: 60, at: (t, u, c) => {
      Y.local(t, -560 + 160 * u, 260 - 120 * u, -820 + 260 * u, c.pos);
      Y.local(t, 0, 20, 160, c.look);
      c.fov = 46;
    } },
    // Down on the water off her bow, her turrets training round and up.
    { t0: 60, t1: 67.5, at: (t, u, c) => {
      Y.local(t, 58 + 6 * u, 9, 118 - 10 * u, c.pos);
      Ya.world(0, 22, 18, c.look);
      c.fov = 52;
    } },
    // Over the back of No.2 turret, along her barrels, as the main battery fires.
    { t0: 67.5, t1: 74, at: (t, u, c) => {
      const m = Ya.turrets[1];
      m.getWorldPosition(_t);
      m.getWorldQuaternion(_q);
      _f.set(0, 0, 1).applyQuaternion(_q).setY(0).normalize();
      c.pos.copy(_t).addScaledVector(_f, -30 + 4 * u);
      c.pos.y += 9;
      c.pos.x += -_f.z * 7;
      c.pos.z += _f.x * 7;
      c.look.copy(_t).addScaledVector(_f, 300);
      c.look.y += 110;
      c.fov = 60;
    } },
    // Her Type 3 shell bursting in among the dive bombers.
    { t0: 74, t1: 84, at: (t, u, c) => {
      const f = cast.diveA;
      const [fw, rt] = frame(f);
      c.pos.copy(f.pos).addScaledVector(rt, 240 - 60 * u).addScaledVector(fw, -220 + 80 * u);
      c.pos.y += 40;
      c.look.copy(f.pos).addScaledVector(fw, 330);
      c.fov = 54;
    } },
    // A Hellcat going in ahead of them, guns going.
    { t0: 84, t1: 92, at: chase(cast.strafeA, 24, 4, 5, 500) },
    // Over the shoulder of a Dauntless, seventy degrees down, the Yamato
    // filling the windscreen.
    { t0: 92, t1: 103.6, at: chase(cast.diveA, 20, 4.5, 1.5, 500) },
    // And down with her bomb.
    { t0: 103.6, t1: 110, at: (t, u, c) => {
      const B = cast.bomb;
      if (!B) { chase(cast.diveA, 20, 4.5, 1.5, 500)(t, u, c); return; }
      const b = B.b;
      // Where it is going in, and the camera riding down the line to it.
      _t.set(b.x1, 14, b.z1);
      if (!B.landed) {
        _f.set(b.x, b.y, b.z).sub(_t);
        if (_f.lengthSq() > 400) B.dir = _f.normalize().clone();
      }
      _f.copy(B.dir || UPV);
      if (!B.landed) {
        c.pos.set(b.x, b.y, b.z).addScaledVector(_f, 10);
        c.pos.y += 1.5;
        c.look.copy(_t);
      } else {
        // It is in: the camera thrown back and up off the blast, looking at the fire.
        if (!c.fix) c.fix = _t.clone().addScaledVector(_f, 170).add(new THREE.Vector3(0, 50, 0));
        c.pos.lerp(c.fix, 0.12);
        follow(c, _t, 0.1);
      }
      c.fov = 58;
    } },
    // From her own upperworks, the next ones coming down out of the sun.
    { t0: 110, t1: 122, at: (t, u, c) => {
      Ya.world(11, 30, -36, c.pos);
      const f = cast.diveA2;
      const aft = Ya.world(0, 700, -900, _t);
      if (u < 0.02) c.look.copy(aft);
      follow(c, f.live && !f.down ? f.pos : aft, 0.06);
      c.fov = 64;
    } },
    // Down on the sea behind an Avenger making her run.
    { t0: 122, t1: 138, at: chase(cast.torpA, 32, 5, 11, 400) },
    // The fish running in, from the sea off her port beam.
    { t0: 138, t1: 154, at: (t, u, c) => {
      Y.local(t, 560, 5, -220 + 80 * u, c.pos);
      Y.local(t, 0, 16, 30, c.look);
      c.fov = 40;
    } },
    // Round her, burning, every gun she has firing.
    { t0: 154, t1: 168, glide: 1.5, at: (t, u, c) => {
      const a = 2.4 + u * 1.6;
      Y.local(t, Math.sin(a) * 520, 90 - 40 * u, Math.cos(a) * 520, c.pos);
      Y.local(t, 0, 24, 0, c.look);
      c.fov = 40;
    } },
    // One of her destroyers going past at thirty knots, a Hellcat on her.
    { t0: 168, t1: 179, at: (t, u, c) => {
      const E = S.escorts[3];
      if (!c.fix) c.fix = E.track.local(173.5, 46, 5, 0, new THREE.Vector3());
      c.pos.copy(c.fix);
      E.world(0, 6, 0, _t);
      if (u < 0.02) c.look.copy(_t);
      follow(c, _t, 0.15);
      c.fov = 48;
    } },
    // The main battery again, from low on her quarter.
    { t0: 179, t1: 190, at: (t, u, c) => {
      Y.local(t, -230 - 20 * u, 8, -270 + 60 * u, c.pos);
      Y.local(t, 0, 34, 90, c.look);
      c.fov = 48;
    } },
    // A second dive, and the bombs going in, from overhead.
    { t0: 190, t1: 197, at: chase(cast.diveB, 22, 5, -2, 500) },
    { t0: 197, t1: 208, at: (t, u, c) => {
      Y.local(t, 180, 760 - 160 * u, -260, c.pos);
      Y.local(t, 0, 0, 10, c.look);
      c.fov = 42;
    } },
    // The Avengers again, from high astern, as she turns to comb them.
    { t0: 208, t1: 222, at: (t, u, c) => {
      Y.local(t, -140, 380 - 60 * u, -980 + 140 * u, c.pos);
      Y.local(t, 0, 0, 380, c.look);
      c.fov = 42;
    } },
    // An Avenger shot up over her, going in.
    { t0: 222, t1: 234, at: (t, u, c) => {
      const f = cast.downed;
      Y.local(t, 560, 14, -520 + 60 * u, c.pos);
      if (f.live && !(f.down && f.down.gone)) c.hold = f.pos.clone();
      follow(c, c.hold || Y.local(t, 0, 30, 0, _t), 0.2);
      c.fov = 40;
    } },
    // Listing, burning, low on the water off her port bow.
    { t0: 234, t1: 248, at: (t, u, c) => {
      Y.local(t, 520 - 60 * u, 9, 330 - 40 * u, c.pos);
      Y.local(t, 0, 12, -20, c.look);
      c.fov = 38;
    } },
    // From her starboard side as she stops and rolls over.
    { t0: 248, t1: 263, at: (t, u, c) => {
      Y.local(t, -470 + 40 * u, 7, 120 - 40 * u, c.pos);
      Y.local(t, 0, 12 + 10 * u, 0, c.look);
      c.fov = 40;
    } },
    // Her magazines, from two miles off.
    { t0: 263, t1: 284, at: (t, u, c) => {
      if (!c.fix) c.fix = Y.local(263, 1500, 16, 950, new THREE.Vector3());
      c.pos.copy(c.fix);
      Y.local(263, 0, 60 + 160 * ease((u - 0.35) / 0.65), 0, c.look);
      c.fov = 38;
    } },
    // And up and away over the column as the last of them go home.
    { t0: 284, t1: LOOP, at: (t, u, c) => {
      const e = ease(u);
      Y.local(263, 1500 - 200 * e, 16 + 600 * e, 950 + 700 * e, c.pos);
      Y.local(263, 0, 220 - 120 * e, 0, c.look);
      c.fov = 36 + 6 * e;
    } },
  ];
}
