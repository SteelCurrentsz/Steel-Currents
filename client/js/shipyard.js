// The shipyard: one hull at a time, under way in open water, with the camera
// free to walk round her.
//
// This is the screen a captain reaches from the fleet buttons on the briefing.
// It draws into the same canvas as the title and the battle, so the panels over
// it are plain DOM and the ship behind them is the real view-model the battle
// will put on the water — not a picture of one.

import * as THREE from '../../vendor/three.module.js';
import { Underwater } from './render/underwater.js';
import { Ocean } from './render/ocean.js';
import { Breakers } from './render/breakers.js';
import { Wake, WakeField } from './render/wakefield.js';
import { Seakeeping } from './render/seakeeping.js';
import { buildShip, shipReady } from './render/ships.js';
import { RUDDER_MAX } from './render/sternGear.js';
import { skyDome } from './render/scene.js';
import { dressSky, skyGrade } from './render/cloudsky.js';
import { SkyLight } from './render/skylight.js';
import { SunShadow, shadowGrade } from './render/sunshadow.js';
import { currentQuality } from './settings.js';
import { SHIP_CLASSES } from '../../shared/ships.js';
import { MONSTER } from '../../shared/monster.js';

// The stops on the range, as multiples of her own length. The rest range is
// worked out from the field of view instead, so a destroyer and a battleship
// both fill about the same part of whatever frame they are shown in.
const MIN_RANGE = 0.55;
const MAX_RANGE = 3.4;

// Straight down is useless and straight up nearly so, so the pitch stops short
// of both. The lower stop is well under the waterline, which is the point.
const PITCH_MIN = -0.85;
const PITCH_MAX = 0.95;

const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

export class ShipyardScene {
  constructor(renderer) {
    this.renderer = renderer;
    this.scene = new THREE.Scene();
    // A long lens, not a wide one.
    //
    // Every photograph of a warship that reads as a warship was taken from a
    // long way off through a long lens: the perspective is nearly flat, the
    // bow and the stern are the same size, and the eye gets her length. A
    // forty-two degree field is a wide-angle lens held a ship's length away,
    // which foreshortens her hard -- the near quarter swells, the far end
    // falls away, and a two-hundred-and-sixty-metre battleship comes out
    // looking like a launch. `fitRange` takes the field into account, so
    // narrowing it simply stands the camera further off and she fills the
    // frame exactly as before, with her proportions intact.
    this.camera = new THREE.PerspectiveCamera(27, 1, 0.6, 60000);

    this.sky = skyDome('day');
    this.scene.add(this.sky);
    this.clouds = null;

    this.ocean = new Ocean('day', 12000, 180);
    this.ocean.reach = 19700;
    // Deeper and less mirror-bright than the battle sea: a hull is being looked
    // at here, and a blown-out glare path across the frame competes with it.
    const ou = this.ocean.material.uniforms;
    ou.uDeep.value = new THREE.Color(0x07171f);
    ou.uShallow.value = new THREE.Color(0x1c4048);
    ou.uSpecular.value = 0.20;
    // The sun sits abaft the beam rather than over the shoulder, so its path on
    // the water runs away behind her instead of washing out the near field.
    ou.uLightDir.value.set(-0.55, 0.62, -0.55).normalize();
    // Seen from below, a single-sided sea is not there at all — and going under
    // her keel is half the reason for this screen.
    this.ocean.material.side = THREE.DoubleSide;
    // A working sea rather than a millpond: enough wind to put white horses
    // on it.
    this.ocean.setSeaState(2);
    // What keeps the sea out of an open hull, as in a battle: only for a
    // hull floated the way a battle floats her (see floatDown), whose lines
    // the sea's plan of her is drawn to. A landing craft's well is the case.
    this.breakers = new Breakers(this.scene, this.ocean, { intensity: 0.6 });
    this.hullView = null;
    this.scene.add(this.ocean.mesh);
    // Real cloud overhead, and in the water (see cloudsky.js).
    {
      const { mat, clouds } = dressSky(this.sky, {
        preset: 'day', weather: 'cloudy', lightDir: ou.uLightDir.value, overcast: 0.45, grade: skyGrade(currentQuality()),
      });
      this.clouds = clouds;
      // What that sky throws on her.
      this.skyLight = new SkyLight(renderer, this.scene).set({ sky: mat, clouds, haze: ou.uFogColor.value, sea: ou.uShallow.value, strength: 1.5 });
      Object.assign(ou, this.clouds.uniforms);
      this.ocean.material.needsUpdate = true;
    }

    this.hemi = new THREE.HemisphereLight(0xa6b2bb, 0x252e35, 0.55);
    this.scene.add(this.hemi);
    this.sun = new THREE.DirectionalLight(0xf6ecda, 3.3);
    this.sun.position.set(-420, 520, 320);
    this.scene.add(this.sun);
    const fill = new THREE.DirectionalLight(0x8496a6, 0.3);
    fill.position.set(380, 180, -420);
    this.scene.add(fill);

    // Above water she is seen through clear air; below it, through water.
    this.airFog = new THREE.FogExp2(0x8a959c, 0.00008);
    this.scene.fog = this.airFog;
    // And the water itself, thick enough to lose the distance in and thin
    // enough to look her over by.
    this.water = new Underwater(this.scene);
    this.water.setLight({ sun: ou.uLightDir.value, sky: ou.uSkyTint.value });
    this.water.show = 0.8;
    this.water.least = 0.001;

    // What she is doing to that water. She is making way, so she has a wake,
    // and it is the ocean's own surface being moved rather than anything laid
    // on top of it -- exactly as in a battle.
    this.wakes = new WakeField({ size: 1024 });
    this.wake = null;
    this.wakeSpeed = 0;
    // How far she has run since her hull was put on the water. She is drawn
    // where she actually is rather than at the origin, because her wake is
    // laid in the world and has to stay under her.
    this.way = 0;

    this.ship = null;
    this.classId = null;
    this.time = 0;
    this.orbit = { yaw: -0.72, pitch: 0.22, range: 1, target: 1 };
    this.pointers = new Map();
    this.pinch = 0;
    this.under = false;
  }

  /** Put a different hull on the water. */
  setShip(classId) {
    // The ship the captain is looking at: one still being got ready for the
    // water that the captain has walked on past is not put there in her place.
    this.asked = classId;
    // Drawn plain because her hull was not in (slow line, no signal): built
    // again, the real one, once it is.
    const plain = this.wanted === undefined && this.classId === classId && this.plainId === classId && shipReady(classId);
    if ((this.wanted ?? this.classId) === classId && !plain) return;
    this.wanted = classId;
    const real = shipReady(classId);
    // The Iowa is drawn off the owner's model of her sister the Missouri,
    // here as in a battle.
    const ship = buildShip(classId);
    // Her shaders made off the screen, all of them at once on the graphics
    // driver's own threads, before she is put on the water: compiled in the
    // first frame that drew her they were made one after another with the
    // page stopped dead -- seconds of a frozen yard for Monster One, whose
    // hide is the heaviest shader in the game. The hull already on the water
    // stays there until she is ready.
    const ready = this.precompile(ship.group);
    const launch = () => {
      if (this.wanted !== classId || this.asked !== classId) {
        // Walked on past before she was ready.
        if (this.wanted === classId) this.wanted = undefined;
        ship.group.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
        return;
      }
      this.wanted = undefined;
      this.plainId = real ? null : classId;
      this.launch(classId, ship);
    };
    if (ready) ready.then(launch);
    else launch();
  }

  /**
   * Compile what `group` is drawn with against this scene as it will be once
   * she is in it -- its lights and fog, and not the lights of the hull she is
   * replacing -- and resolve when it is done; or null where this renderer
   * cannot, and she is compiled as she is first drawn.
   */
  precompile(group) {
    const r = this.renderer;
    if (!r || typeof r.compileAsync !== 'function') return null;
    const old = this.ship ? this.ship.group : null;
    const was = old ? old.visible : false;
    try {
      this.shadow?.tag(group);
      if (old) old.visible = false;
      this.camera.updateMatrixWorld();
      return r.compileAsync(group, this.camera, this.scene).then(() => {}, () => {});
    } catch {
      return null;
    } finally {
      if (old) old.visible = was;
    }
  }

  /** Put `ship`, built, on the water in place of whatever is there. */
  launch(classId, ship) {
    this.classId = classId;
    if (this.ship) {
      this.scene.remove(this.ship.group);
      this.ship.group.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
    }
    this.ship = ship;
    this.hullView = { group: this.ship.group, cls: SHIP_CLASSES[classId], classId };
    // Trained a little off the bow so the barrels read as barrels rather than
    // as three dots pointing at the lens.
    // Trained off the centreline so the barrels read as barrels rather than as
    // dots pointing at the lens — but about each turret's own rest bearing, or
    // the after guns would swing round and fire through the bridge.
    const rest = SHIP_CLASSES[classId]?.turrets || [];
    this.ship.turrets.forEach((t, i) => {
      t.rotation.y = (rest[i]?.angle || 0) + (i % 2 ? 0.42 : -0.38);
    });
    this.scene.add(this.ship.group);
    // Her screws and rudders, worked while she is looked over (see workGear).
    this.gear = [];
    this.ship.group.traverse((o) => { if (o.userData.screw || o.userData.rudder) this.gear.push(o); });
    this.addWake();

    this.ranged = false;
    this.orbit.range = this.orbit.target = this.fitRange();
    this.orbit.yaw = -0.72;
    this.orbit.pitch = 0.22;
  }

  /**
   * The white water that says she is making way rather than lying stopped.
   *
   * The same wake the battle draws, and for the same reason: it is not a sheet
   * of painted foam laid over the sea but the sea itself, displaced. She is
   * shown at a steady cruising speed with a track already behind her, so the
   * bow wave is up and the wash astern is settled before anyone looks at her.
   */
  addWake() {
    if (this.wake) this.wakes.remove(this.wake);
    const cls = SHIP_CLASSES[this.classId];
    this.wake = new Wake({ length: this.ship.length, beam: this.ship.beam });
    this.wakes.add(this.wake);
    // Two thirds of her best speed: enough for a proper bow wave, short of the
    // great flat-out wash that would fill the frame behind a destroyer.
    // (Monster One is shown standing in the sea, not under way.)
    this.wakeSpeed = cls?.monster ? 0.4 : (cls?.maxSpeed || 15) * 0.66;
    // Steam her far enough for the wake to have reached its full length before
    // the screen is drawn once, rather than growing out behind her while she
    // is being looked over.
    this.way = 0;
    for (let i = 0; i < 900; i++) this.stepWake(1 / 6);
  }

  /**
   * Turn her screws, slowly enough to be looked at from under her quarter,
   * and put her rudders over a little one way and then the other.
   */
  workGear(dt) {
    const helm = Math.sin(this.time * 0.45) * 0.4;
    for (const o of this.gear || []) {
      if (o.userData.screw) o.rotation.z = (o.rotation.z + 1.9 * (o.userData.screw.hand || 1) * dt) % (Math.PI * 2);
      else o.rotation.y = -helm * RUDDER_MAX;
    }
  }

  /** Carry her forward and lay another piece of her track. */
  stepWake(dt) {
    this.way += this.wakeSpeed * dt;
    this.wake.update(dt, 0, this.way, 0, this.wakeSpeed);
  }

  // ------------------------------------------------------------- camera --

  /** Drag to walk round her, wheel or pinch to close and open the range. */
  attach(el) {
    this.el = el;
    const o = this.orbit;

    const down = (e) => {
      this.pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (this.pointers.size === 2) this.pinch = this.spread();
      try { el.setPointerCapture(e.pointerId); } catch { /* not capturable */ }
    };
    const move = (e) => {
      const prev = this.pointers.get(e.pointerId);
      if (!prev) return;
      const dx = e.clientX - prev.x, dy = e.clientY - prev.y;
      this.pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (this.pointers.size === 1) {
        o.yaw -= dx * 0.006;
        o.pitch = clamp(o.pitch + dy * 0.005, PITCH_MIN, PITCH_MAX);
      } else if (this.pointers.size === 2 && this.pinch > 0) {
        const now = this.spread();
        o.target = clamp(o.target * (this.pinch / Math.max(1, now)), this.minRange(), this.maxRange());
        this.ranged = true;
        this.pinch = now;
      }
    };
    const up = (e) => {
      this.pointers.delete(e.pointerId);
      if (this.pointers.size < 2) this.pinch = 0;
      try { el.releasePointerCapture(e.pointerId); } catch { /* already gone */ }
    };

    this.handlers = { down, move, up };
    el.addEventListener('pointerdown', down);
    el.addEventListener('pointermove', move);
    el.addEventListener('pointerup', up);
    el.addEventListener('pointercancel', up);
    el.addEventListener('wheel', this.handlers.wheel = (e) => {
      e.preventDefault();
      o.target = clamp(o.target * (1 + Math.sign(e.deltaY) * 0.12), this.minRange(), this.maxRange());
      this.ranged = true;
    }, { passive: false });
  }

  detach() {
    if (!this.el || !this.handlers) return;
    const { down, move, up, wheel } = this.handlers;
    this.el.removeEventListener('pointerdown', down);
    this.el.removeEventListener('pointermove', move);
    this.el.removeEventListener('pointerup', up);
    this.el.removeEventListener('pointercancel', up);
    this.el.removeEventListener('wheel', wheel);
    this.pointers.clear();
    this.el = null;
  }

  spread() {
    const [a, b] = [...this.pointers.values()];
    return Math.hypot(a.x - b.x, a.y - b.y);
  }

  /** The range at which she just fits the frame across. A phone held upright
   *  has a fifth of the horizontal field a laptop does, so a fixed multiple of
   *  her length would put half the ship outside the picture. */
  fitRange() {
    const L = this.ship?.length || 150;
    const vHalf = (this.camera.fov * Math.PI) / 360;
    const hHalf = Math.atan(Math.tan(vHalf) * this.camera.aspect);
    // Seen on the quarter she is a little shorter than her full length across,
    // and the margin keeps her clear of the frame.
    return Math.max(L * 0.8, ((L * 0.52) / Math.tan(hHalf)) * 1.12);
  }

  minRange() { return (this.ship?.length || 150) * MIN_RANGE; }
  maxRange() { return Math.max((this.ship?.length || 150) * MAX_RANGE, this.fitRange() * 1.6); }

  /** Step the camera round to the next quarter, for the keyboard. */
  nudge(dir) { this.orbit.yaw += dir * 0.35; }
  zoom(dir) {
    this.orbit.target = clamp(this.orbit.target * (1 + dir * 0.12), this.minRange(), this.maxRange());
    this.ranged = true;
  }

  resize(w, h) {
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
    // Turning a phone sideways changes what fits, so the range follows unless a
    // captain has already closed or opened it themselves.
    if (this.ship && !this.ranged) this.orbit.target = this.fitRange();
  }

  update(dt) {
    this.time += dt;
    if (!this.ship) return;

    // She floats on the water she is actually in.
    //
    // She used to move on three sine waves of her own -- a roll, a pitch and a
    // heave, each on her own period -- with no reference at all to the sea
    // under her. That is the wrong kind of wrong: the swell here is the better
    // part of half a kilometre long, so a hull sits on a face of it that is
    // tilted for tens of seconds at a stretch, and a ship that stays level
    // while the water round her lies over reads as a ship trimmed by the
    // stern. In flat calm, which is what a berth is, she looked as though she
    // were down by the head or the stern for no reason at all.
    //
    // So she takes the same water the battle gives her, through the same
    // spring: her attitude is measured off the sea under her ends, and how
    // much of it reaches her is a matter of her size, exactly as at sea.
    const g = this.ship.group;
    const hull = SHIP_CLASSES[this.classId]?.hull
      || { length: 180, beam: 20 };
    if (!this.sea || this.seaFor !== this.classId) {
      this.sea = new Seakeeping(hull);
      this.seaFor = this.classId;
    }
    // Another few metres of her track, and the water she is now in.
    this.stepWake(dt);
    this.workGear(dt);
    // Under her, where she is: at z = way, heading up the z axis. (It was
    // asked of the water at the origin, on a heading of `way` radians, which
    // was nowhere near her -- a big hull rode it out, a small boat rode a
    // metre clear of the swell she was in, or under it.)
    const att = this.ocean.attitude(0, this.way, 0, hull.length, hull.beam);
    const m = this.sea.step(att, dt);
    g.rotation.order = 'YXZ';
    g.rotation.z = m.roll;
    g.rotation.x = m.pitch;
    // A hull drawn with her waterline where the battle floats her -- a metre
    // up, since every hull in a battle is floated a metre down -- says so,
    // and is let down that far here, where nothing else is.
    g.position.set(0, m.heave - (g.userData.floatDown || 0), this.way);
    // The sky is carried along with her, so she never runs out from under it
    // however long the screen is left open. (The sea goes where the eye goes.)
    this.sky.position.z = this.way;
    // Her lifts work while she is being looked at, which is the only way to see
    // the hangar under the flight deck. On wall time, so they run at the same
    // speed however fast the yard happens to be drawing.
    g.userData.step?.(performance.now() / 1000);

    const o = this.orbit;
    o.range += (o.target - o.range) * Math.min(1, dt * 6);

    // The camera looks at her waist, a little above the waterline, so she stays
    // centred whether the view is from the masthead or from under the keel.
    const focusY = this.ship.deckY * 0.5;
    const cp = Math.cos(o.pitch), sp = Math.sin(o.pitch);
    this.camera.position.set(
      Math.sin(o.yaw) * cp * o.range,
      focusY + sp * o.range,
      this.way + Math.cos(o.yaw) * cp * o.range,
    );
    this.camera.lookAt(0, focusY, this.way);

    // Under the surface the water closes in and the light off the sky goes with
    // it, so the hull is lit from above by what is left of it.
    const under = this.camera.position.y < 0;
    if (under !== this.under) {
      this.under = under;
      this.scene.fog = under ? this.water.fog : this.airFog;
      this.sky.visible = !under;
      this.ocean.setUnder(under);
      this.water.set(under);
      // In the water light comes from all round, off the water itself.
      this.hemi.color.set(under ? 0xa9dbe2 : 0xa6b2bb);
      this.hemi.groundColor.set(under ? 0x6fa0ab : 0x252e35);
      this.hemi.intensity = under ? 1.9 : 0.55;
      this.sun.intensity = under ? 1.25 : 3.3;
      this.skyLight.dim(under ? 0 : 1);
    }
    if (under) {
      this.water.update(this.camera, 0, this.ocean.material.uniforms.uTime.value, o.range,
        [{ x: 0, z: this.way, heading: 0, length: this.ship.length, beam: this.ship.beam }]);
    }
    this.ocean.update(dt);
    this.breakers.update(dt, this.camera,
      this.hullView && g.userData.floatDown ? [this.hullView] : []);
  }

  render() {
    // The wake map before the water that reads it, so the surface is displaced
    // by where she is now rather than by where she was last frame.
    this.wakes.render(this.renderer, this.camera);
    this.wakes.bind(this.ocean.material.uniforms);
    this.ocean.prepare(this.renderer);
    this.clouds.prepare(this.renderer, 3);
    this.skyLight.update();
    // As the settings have them now: they may have been changed since the last time he was here.
    const grade = shadowGrade(currentQuality());
    if (grade !== this.shadowGrade) {
      this.shadowGrade = grade;
      this.shadow?.dispose();
      this.shadow = grade && new SunShadow(this.renderer, this.scene, this.camera, this.sun, grade);
    }
    this.shadow?.update(1 / 60, this.ship ? [this.ship.group] : [], []);
    this.water.begin();
    this.renderer.render(this.scene, this.camera);
    this.water.end();
  }
}

// ------------------------------------------------------- the datasheets --

const WORDS = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight',
  'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen',
  'Seventeen', 'Eighteen', 'Nineteen', 'Twenty'];

/** "Nine", "Twenty", "80" — a gun count reads as a word until it stops being
 *  shorter than the numeral. */
const count = (n) => WORDS[n] || String(n);

const num = (n) => n.toLocaleString('en-US');

/** Inch guns for the navies that ordered them that way, millimetres for the
 *  ones that did not. The Kriegsmarine and the Imperial Japanese Navy both
 *  ordered in centimetres, so neither of them gets an inch figure: a Yamato's
 *  main battery is a forty-six, not an eighteen-inch. The Regia Marina ordered
 *  in millimetres. */
function gunLabel(caliber, nation) {
  if (nation === 'ger' || nation === 'jpn' || nation === 'fra' || nation === 'sov' || nation === 'ita' || nation === 'chn' || nation === 'arg' || nation === 'ned' || caliber < 100) return `${caliber}mm`;
  const inches = caliber / 25.4;
  const shown = Math.abs(inches - Math.round(inches)) < 0.06
    ? Math.round(inches) : inches.toFixed(1);
  return `${shown}"`;
}

const barrels = (cls) => cls.turrets.reduce((n, t) => n + t.guns, 0);
const tubes = (cls) => (cls.torpedoes?.mounts || []).reduce((n, m) => n + m.tubes, 0);

/** Weight, speed, aircraft and how thick she is where it counts. */
export function hullSheet(cls, group = null, troops = null) {
  if (cls.monster) return monsterBody(cls);
  const d = cls.datasheet;
  const rows = [
    ['Displacement', `${num(d.displacement)} t`],
    ['Top speed', `${Math.round(cls.maxSpeed / 0.5144)} kn`],
  ];
  // A carrier's group is hers to balance; a cruiser's floatplanes are simply
  // what she has, so a class with aircraft and no hangar to re-stow says so.
  const spec = cls.planes && cls.planes.group;
  const g = spec ? (group || spec.default) : null;
  const air = g ? g.fighters + g.dive + g.torpedo : d.aircraft;
  rows.push(['Aircraft', air
    ? (spec && spec.total === 1 ? `1 ${cls.planes.slots?.torpedo?.label || 'helicopter'}`
      : `${air} ${spec ? 'carrier aircraft' : 'sea planes'}`)
    : 'None embarked']);
  rows.push(
    ['Belt', `${cls.armor.belt} mm`],
    ['Deck', `${cls.armor.deck} mm`],
    ['Citadel', `${cls.armor.citadel} mm`],
    ['Bow', `${cls.armor.bow} mm`],
  );
  // A merchantman's holds: what she can carry, which nothing embarks yet.
  if (cls.cargo) {
    if (cls.cargo.adjustable) {
      // A landing craft's well: as many soldiers as her captain embarks.
      const n = troops ?? cls.cargo.troops;
      rows.push(['Soldiers', `${num(n)} of ${num(cls.cargo.troops)}`
        + (cls.cargo.ready ? '' : ' (future update)'), 'troops']);
      // Or a tank, in a well built for one: loaded on the plotting board.
      if (cls.cargo.vehicles && cls.cargo.vehicles.tons >= 20) {
        rows.push(['Or a tank', `${num(cls.cargo.vehicles.slots.length)} of up to ${num(cls.cargo.vehicles.tons)} t, on the plotting board`]);
      }
    } else if (cls.cargo.vehicles && !cls.cargo.troops) {
      // A tank landing craft's well: tanks, loaded on the order-of-battle chart.
      rows.push(['Well deck', `${num(cls.cargo.vehicles.slots.length)} medium tanks, `
        + `${num(cls.cargo.vehicles.tons)} t each at most`]);
    } else {
      rows.push(['Cargo', `${num(cls.cargo.tanks)} tanks or ${num(cls.cargo.troops)} troops`
        + (cls.cargo.ready ? '' : ' (future update)')]);
    }
  }
  return rows;
}

/** Monster One's sheet, which is not a ship's: what she is. */
function monsterBody(cls) {
  const S = MONSTER.speed;
  return [
    ['Height', '100 m to the tips of her plates'],
    ['Length', `${cls.hull.length} m, nose to tail`],
    ['Speed', `${S.deep} kn deep · ${S.swim} kn swimming · ${S.stand} kn standing`],
    ['Dives', `to ${MONSTER.deep} m, for as long as she likes`],
    ['Hide', 'Shells do her half what they would a ship; nothing in her burns or floods'],
    ['Healing', 'Heals when left alone, faster deep'],
  ];
}
function monsterArms() {
  const B = MONSTER.breath;
  return [
    ['Atomic breath', `${B.kt} kilotons · ${B.range / 1000} km reach`],
    ['Windup', `${B.climb + B.throat} s: plates light tail to head`],
    ['Cooldown', `${Math.floor(B.cooldown / 60)}:${String(B.cooldown % 60).padStart(2, '0')}`],
    ['Tail', 'Smashes ships beside and behind her'],
    ['Hands', 'Seize any ship ahead of her, crush it and throw it'],
    ['Jaws', 'Bite the ship in her hands, or one in front of her'],
  ];
}

/**
 * How far a mounting can be trained off its rest bearing, in words.
 *
 * `arc` is the half-angle either side, so a mount with PI can be laid anywhere
 * on the horizon. The narrowest mounting on a ship is the one that decides
 * whether she can fight without turning, so that is the one quoted.
 */
function traverse(cls) {
  const tightest = cls.turrets.reduce((a, t) => Math.min(a, t.arc), Math.PI);
  if (tightest >= Math.PI - 0.01) return '360°';
  return `${Math.round((tightest * 180) / Math.PI) * 2}°`;
}

/** Every barrel she carries, with the magazine behind it. */
export function armsSheet(cls, group = null, vls = null) {
  if (cls.monster) return monsterArms();
  const d = cls.datasheet;
  const rows = [];
  // A hull with no guns at all -- the Landing Craft Mechanized -- says so.
  if (!cls.turrets.length && !d.secondary && !(d.tertiary || []).length && !(d.missiles || []).length) {
    return [['Guns', 'None']];
  }
  if (cls.turrets.length) {
    rows.push([`${count(barrels(cls))} ${gunLabel(cls.gun.caliber, cls.nation)} main`,
      `${num(d.mainRounds)} rds`]);
    rows.push(['Main battery training', traverse(cls)]);
  }
  if (d.secondary) {
    rows.push([`${count(d.secondary.barrels)} ${d.secondary.label} secondary`,
      `${num(d.secondary.rounds)} rds`]);
  }
  // Light guns are anti-aircraft unless the sheet says they are dual-purpose
  // (`role: 'dp'`), as the Leviathan's 76 mm are: they fire at ships too.
  for (const t of d.tertiary || []) {
    // A mounting counted as itself rather than its barrels: four Phalanx, not
    // twenty-four of something.
    if (t.mounts) {
      rows.push([`${count(t.mounts)} ${t.label}`, `${num(t.rounds)} rds`]);
      continue;
    }
    rows.push([`${count(t.barrels)} ${t.label} ${t.role === 'dp' ? 'DP' : 'AA'}`, `${num(t.rounds)} rds`]);
  }
  // Her missiles, each kind with its count. A VLS is loaded as her captain
  // likes, so its rows open the panel that loads it, and say how it is loaded.
  for (const m of d.missiles || []) {
    if (!m.vls) { rows.push([m.label, `${num(m.rounds)} missiles`]); continue; }
    rows.push([m.label, `${num(m.rounds)} cells`, 'vls']);
    const K = cls.missiles?.kinds || {};
    const load = vls || Object.fromEntries(Object.entries(K)
      .filter(([, k]) => k.launch === 'vls').map(([k, k2]) => [k, k2.rounds]));
    rows.push(['VLS loadout', Object.entries(load).filter(([, n]) => n > 0)
      .map(([k, n]) => `${n} ${K[k]?.short || k}`).join(' &middot; ') || 'Empty', 'vls']);
  }
  if (cls.torpedoes) {
    // Twenty-one inch unless she says otherwise. The Surcouf is the one boat
    // that carries two calibres of fish -- six 55 cm and four 40 cm -- and
    // calling all ten of them twenty-one inch is simply wrong.
    rows.push([`${count(tubes(cls))} ${cls.torpedoes.tubeLabel || '21"'} tubes`,
      `${num(d.torpedoesCarried ?? tubes(cls))} fish`]);
  }
  if (cls.kaiten) {
    // The manned torpedoes on her deck, steered in by hand and not reloaded.
    rows.push([`${count(cls.kaiten.carried)} Kaiten`, 'on deck']);
  }
  if (cls.planes && cls.planes.group) {
    // Both of these open the air group panel: what she is carrying is the one
    // thing on a carrier's sheet a captain gets to decide.
    const g = group || cls.planes.group.default;
    const air = g.fighters + g.dive + g.torpedo;
    // A destroyer's or a cruiser's one helicopter is not a strike squadron.
    const one = cls.planes.group.total === 1;
    if (!one) rows.push([`${cls.planes.squadrons} strike squadrons`, `${air} aircraft`, 'airgroup']);
    // And a deckload over her flight deck, outside her hangar: the Hornet's
    // B-25s, as many of them as she sails with.
    const DL = cls.planes.deckload;
    const dl = DL ? (g.deckload ?? DL.count) : 0;
    const SL = cls.planes.slots;
    if (SL) {
      // Her types by name, and what each is armed with.
      const short = { f18: 'F/A-18', f35: 'F-35C', e2d: 'E-2D', sh60: 'MH-60', ka27: 'Ka-27', rafale: 'Rafale M', nh90: 'NH90', su33: 'Su-33', mig29k: 'MiG-29K', su25: 'Su-25', ka52: 'Ka-52K' };
      // A type flown among another's machines (`of`) -- the Ford's F-35Cs
      // among her Super Hornets -- is counted out of that type's number.
      const subs = (k) => Object.values(SL).filter((q) => q.of === k);
      rows.push([one ? 'Helicopter' : 'Air group', ['fighters', 'dive', 'torpedo'].filter((k) => SL[k])
        .flatMap((k) => [
          `${g[k] - subs(k).reduce((a, q) => a + q.n, 0)} ${short[SL[k].type] || SL[k].label}`,
          ...subs(k).map((q) => `${q.n} ${short[q.type] || q.label}`),
        ]).join(' &middot; '), 'airgroup']);
      for (const k of Object.keys(SL)) {
        const sl = SL[k];
        if (!sl.loadouts) continue;
        const L = sl.loadouts[(g.load && g.load[k]) || sl.default];
        rows.push([one ? 'Load out' : `${sl.label}s`, L.name, 'airgroup']);
      }
    } else {
      rows.push(['Air group',
        `${g.fighters}F &middot; ${g.dive}D &middot; ${g.torpedo}T${DL ? ` &middot; ${dl}B` : ''}`, 'airgroup']);
    }
    if (DL) rows.push(['B-25 Mitchells on deck', `${dl} / ${DL.count}`, 'airgroup']);
  } else if (cls.planes) {
    // How she gets them off. Every cruiser and battleship in the game shoots
    // hers off a catapult; the Surcouf hasn't got one, and craning a floatplane
    // over the side of a surfaced submarine is a different proposition
    // entirely -- so a ship may say what she launches from.
    const rig = cls.planes.launcher || 'catapult';
    rows.push([`${cls.planes.squadrons} ${rig}${cls.planes.squadrons === 1 ? '' : 's'}`,
      `${d.aircraft} sea planes`]);
  }
  return rows;
}
