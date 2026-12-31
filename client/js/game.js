// The battle client: prediction for your own hull, interpolation for everyone
// else, camera rig, effects and the loop that ties them together.

import { GUN_PARTS, GUN_PART_NAMES, gunReport } from '../../shared/gunparts.js';
import * as THREE from '../../vendor/three.module.js';
import { findSeats, holeSeats } from './render/fireseats.js';
import { BattleScene, markOf } from './render/scene.js';
import { glide } from './render/mounts.js';
import { loadShips, shipReady } from './render/ships.js';
import { recoilAt } from './render/gunfire.js';
import { BATTERIES, batteryGun } from '../../shared/batteries.js';
import { nukeScale, NUKE } from '../../shared/nuke.js';
import { Hud, readTarget, THROTTLE_MAX, MISSILE_KEYS } from './hud.js';
import { DamageBoard, MARK_KIND } from './render/damageboard.js';
import { hologram, forgetHolograms } from './render/boardhull.js';
import { HitBook, damageBySource, whereOf, whatOf } from './hitbook.js';
import { ROW } from '../../shared/hitlog.js';
import { compartmentsOf } from '../../shared/bulkheads.js';
import { TargetingView, wantModel, forgetModels } from './render/targetview.js';
import { PlaneBoard, PART_NAME } from './render/planeboard.js';
import { kitLoadFor } from './render/kitPlane.js';
import { holeRadius } from './render/plating.js';
import { blastPower } from './render/rupture.js';
import { Airborne, AERO, HEAVY_AERO, stallSpeed, Pilot, flightAttitude, weathercock, instruct, alphaFor, hovers }
  from './render/aero.js';
import { waterTrim, unstickSpeed } from '../../shared/alight.js';
import { startManeuver, pathOf, upOf } from '../../shared/pilot.js';
import { VIC, vicAt } from '../../shared/formation.js';
import {
  ROLE_TYPE, typeOf, slotAt, gunsOf, unpackHoles, CUT, segGone, storeOf, rearGunOf, rearSeatOf,
} from './render/planes.js';
import { breakCut, piecesOf, Pieces } from './render/breakup.js';
import { stepFall, fallFromWire } from '../../shared/crash.js';
import { HEAVY, HEAVY_KINDS, heavyBomber } from './render/planekit.js';
import { walkStep } from './render/bomberInterior.js';
import { insideReady, loadInside } from './render/kitHeavy.js';
import { Gore } from './render/airman.js';

// Scratch for the camera aboard a heavy.
const CABIN_E = new THREE.Euler();
const CABIN_Q = new THREE.Quaternion();
import { bombOf } from './render/bombModel.js';
import { BOMBERS } from '../../shared/bombers.js';
import { GUNSHIP_ARC } from '../../shared/sim.js';
import { audio } from './audio.js';
import { installTroops } from './troops.js';
import { installImmersion } from './immersion.js';
import { footing } from '../../shared/infantry.js';
import { getSettings, setSettings, qualityName } from './settings.js';
import { Director } from './director.js';
import { SHIP_CLASSES, getClass, AIR_MISSILES } from '../../shared/ships.js';
import { readMonsterWire, readLump, MONSTER, monsterHelmHeld } from '../../shared/monster.js';
import { MonsterBar } from './monsterhud.js';
import { stepLock, nextLock, lockLabel, rackLabel, hasRack } from './lockon.js';
import { readStores, mergeStores, firstStore, nextStore, stationOf, releaseCount, STORE_KIND } from './stores.js';
import {
  createState, addShip, applyInput, predictShip, MIN_NOTCH, MAX_NOTCH, solveBallistic,
  steerToWaypoint, PENETRATING, SECTIONS, sectionAt, gunLimits, layFloor, DT,
  freeboardOf, BOMB_SHIELD, cutLoses, dpMounts, bombThrow, seabedRoom, SMOKE_DRIFT, samKinds, MISSILE_CODE, missileHits, missileRole, RAMP_RUN,
  driveHull, ROCKET_SPEED,
} from '../../shared/sim.js';
import { Held } from './predict.js';
import { windAt, rideOf } from '../../shared/sea.js';
import { freshLamps, LAMP_PITCH } from '../../shared/searchlights.js';
import { lampPlan, planImage } from './render/searchlights.js';
import { PenCam } from './render/pencam.js';
import { Lens } from './render/lens.js';
import { buildBridge } from './render/bridgeroom.js';
import { bridgeKitReady, kitMaterial, KIT_UNIFORMS, loadBridgeKit, loadLampKit, paintNear, superAtOf } from './render/bridgeKit.js';
import { PeriscopeView } from './periscope.js';
import { onTap, onHold } from './tap.js';
import {
  MAN, manFov, freshMan, stepDeck, stepWater, deckAt, onPlan, roughPlan, placeOn,
} from './walker.js';
import {
  clamp, lerp, wrapAngle, angleDelta, dist, worldToLocal, localToWorld,
  MPS_TO_KNOTS,
} from '../../shared/math.js';
import { groundHeight, drawnGround, applyCrater, applyGouge, getWeather } from '../../shared/world.js';
import {
  applyRuin, cityPlans, cityToWorld, worksFloor, surfaceAt, wallAt, SURF, solidHit, worksHard,
  worksTarget, worksTargets, wallMiddle, isWorksTarget, buildingById,
} from '../../shared/works.js';
import { MISSILE_SHAPES } from './render/missiles.js';
import { launchOfKind } from '../../shared/launch.js';
import { rocketKind } from './render/rockets.js';
import { rippleAt } from '../../shared/rockets.js';
import { EventLog } from './eventlog.js';
import { ShellFlight } from './shellflight.js';
import { muzzleWorld } from './render/mounts.js';
import { airGun, dispersionOf, handGun } from '../../shared/dispersion.js';

/** What each missile code is called on the banner. */
const MISSILE_NAMES = Object.fromEntries(Object.entries(MISSILE_SHAPES).map(([k, S]) => [k, S.name]));

// How far behind the server everybody else is drawn, in the server's own
// seconds. A little over two snapshots at fifteen a second, so one of them can
// arrive late without the picture running out of road.
const INTERP_DELAY = 0.15;
/** How near a ship has to be, in metres, for the lids over her missiles to be worth opening. */
const LIDS_SEEN = 3500;
/**
 * The losses that are held until the picture reaches the moment they happened
 * at; see lateEvents.
 */
// Under this, metres a second, a ship is lying stopped and lays no wake.
const WAKE_MIN_SPEED = 0.6;
const LATE_EVENTS = new Set([
  'planeDown', 'planesLost', 'bomberDown', 'bomberOut', 'wreckHit', 'wreckIn', 'midAir',
  'planeCrash', 'ram', 'trap', 'nuke',
  // A round striking a ship. The rounds are drawn a moment behind the battle,
  // like everything else; a burst played the moment the word came in went off
  // in the air a hundred metres short of her, with the shell still on its way.
  'hit',
  // A missile's lid, its going and its end, for the same reason: it does a
  // hundred metres and more in that moment.
  // A gun going off, and a rocket off its rail: with the round, which is drawn
  // from the moment it leaves the barrel (see shellflight.js).
  'muzzle', 'gsFire', 'rocket', 'arFire',
  'mslOrder', 'mslLaunch', 'mslHit', 'mslDown', 'samBurst', 'asrocDrop',
]);
const SHELL_END = {};
const AA_AT = new THREE.Vector3();
const AA_LIST = [];
/** Tracer from a ship that is not drawn with guns of her own. */
const AA_PLAIN = { m: 2.2, aim: 6, v: 850 };
/** Which side of a helicopter, as she is drawn, a burst out of her door came from: -1 or 1. */
function doorSide(m, ev) {
  const e = m.elements;
  return (ev.tx - e[12]) * e[0] + (ev.ty - e[13]) * e[1] + (ev.tz - e[14]) * e[2] >= 0 ? 1 : -1;
}
/** Of those, the ones that go with a round drawn at the picture's own moment, whoever is flying her. */
const GUNS_LATE = new Set(['muzzle', 'gsFire', 'rocket', 'arFire']);
/** What a loss is called on the alert line, by how she went. */
function downSay(ev, what) {
  switch (ev.hw) {
    case 'pilot': return `${what} down, pilot killed`;
    case 'wing': return `${what} down, wing shot off`;
    case 'tail': return `${what} down, tail shot off`;
    case 'broke': return `${what} down, broke in two`;
    case 'blown': return `${what} blown up`;
    default: return ev.why === 'fire' ? `${what} down in flames` : `${what} down`;
  }
}

// What a pilot did wrong putting a seaplane down (see shared/alight.js).
const SEA_FAULT = {
  'dropped in': 'Crashed, came down too hard: settle her on gently',
  'too fast': 'Crashed, too fast onto the water: under 200 knots, nose level',
  'wing in': 'Crashed, a wing down: put her on wings level',
  'nose in': 'Crashed, nose in: hold her nose level or up as she touches',
};
// What the batsman saw, for a captain watching one of his own go round.
const WAVE_OFF = {
  launch: 'Aircraft waved off, launch on deck',
  deck: 'Aircraft waved off, deck fouled',
  fire: 'Aircraft waved off, fire on the flight deck',
  holed: 'Aircraft waved off, flight deck holed',
  lineup: 'Aircraft waved off, not lined up',
  long: 'Aircraft waved off, too high, going round',
};
// And when one is later than that, how far a ship is carried on past the last
// snapshot on her own course and speed before she is held where she is. She
// is a ship: she does not stop dead in the water because a packet did.
const EXTRAPOLATE = 0.3;
// How long our own hull takes to be eased back onto the server's track when
// the two disagree. Quick enough that she never wanders far from where the
// authority has her, slow enough that nobody sees her being put back.
const CORRECT_TAU = 0.3;
// How many seconds of snapshots the server's clock rate is measured over.
const CLOCK_WINDOW = 4;
/** Scratch for where a fire stands this frame. */
const FIRE_AT = new THREE.Vector3();
/** How long an aeroplane fresh off the deck takes to settle onto her own track, in seconds. */
const HANDOVER = 1.6;
/** How long an aeroplane just off a deck is drawn flying on by herself, waiting for her flight to come on the wire. */
const CLIMB_OUT_MAX = 12;
/** What a squadron is, for its card: a gunship, a jet or a heavy bomber. */
function heavyRole(B) {
  if (!B) return 'Heavy bomber';
  if (B.gunship) return 'Gunship';
  if (B.cannon) return B.stores ? 'Ground-attack jet' : 'Jet fighter';
  return 'Heavy bomber';
}

/** A snapshot's aeroplanes by id, worked out once for each snapshot. */
function planeMap(snap) {
  if (!snap) return null;
  if (!snap.planeIds) snap.planeIds = new Map((snap.planes || []).map((q) => [q.i, q]));
  return snap.planeIds;
}
/** The fastest the battle may be run, in times as fast as life. See Room.timeScale. */
const MAX_WARP = 5;
/** And the slow motion a captain may watch it in, slowest last. See Room.SLOW_TIME_SCALES. */
const SLOW_WARPS = [0.75, 0.5, 0.25];
/** What the plot's attack mode can order into an attack. */
const ATTACKERS = ['ship', 'plane', 'bomber', 'battery'];
// The rate a director's stopped battle is drawn at. See onWarp.
const PAUSED = 1e-4;

/**
 * Where a ship is between two snapshots of her.
 *
 * `prev` is her in the later snapshot and `t` how far toward it; with no later
 * snapshot she is carried `ahead` seconds on along her own heading at her own
 * speed instead -- unless she is no longer afloat, in which case she is where
 * she was last seen.
 */
export function poseBetween(s, prev, t, ahead = 0) {
  if (prev) {
    return {
      x: lerp(s.x, prev.x, t),
      z: lerp(s.z, prev.z, t),
      h: s.h + angleDelta(s.h, prev.h) * t,
      v: lerp(s.v || 0, prev.v || 0, t),
    };
  }
  const run = s.a ? (s.v || 0) * ahead : 0;
  return {
    x: s.x + Math.sin(s.h) * run,
    z: s.z + Math.cos(s.h) * run,
    h: s.h,
    v: s.v || 0,
  };
}

/**
 * How hard your own guns kick the camera, `t` seconds after they went off: up
 * to the top of it in a few hundredths of a second and settled back inside a
 * quarter of one, with nothing after.
 *
 * `cal` is the bore in millimetres. A sixteen-inch salvo is the whole kick and
 * a five-inch barely a nudge: the secondaries go off every few seconds, and a
 * view that jumps every time they do is one nobody can lay a gun in.
 */
export function recoilKick(t, cal) {
  if (t < 0) return 0;
  const size = Math.min(1, Math.pow(Math.max(0, cal) / 406, 1.3));
  const u = t / (0.045 + 0.025 * size);
  return u > 12 ? 0 : size * u * Math.exp(1 - u);
}

// How far the view has to be walked before it lets go of the ship it is
// watching. Screen pixels, and about a fingertip's width.
const PAN_TO_LET_GO = 26;

// Scratch for reading a mounting's place in the world off the scene graph.
/** How high over a heavy's own origin a lookout's eye clears her back by a good three metres. */
const OVER_HER = {
  lancaster: 7, fortress: 7.8, silverplate: 5, heinkel: 7, junkers: 7, stratofortress: 8.5,
  ac130: 8.5, a10: 6.6, me262: 5.2, me262u4: 5.2, p51: 5.2,
};
const GUN_EYE = new THREE.Vector3();
// Scratch for the rear gunner: see `rearGun`.
const RG_M = new THREE.Matrix4();
const RG_M2 = new THREE.Matrix4();
const RG_V = new THREE.Vector3();
const RG_V2 = new THREE.Vector3();
const RG_ONE = new THREE.Vector3(1, 1, 1);
const RG_Q = new THREE.Quaternion();
const RG_Q2 = new THREE.Quaternion();
const RG_E = new THREE.Euler();
const RG_FLIP = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), Math.PI);
// Scratch for the parts of an aeroplane in the sea: see `seaSkim`.
const SKIM_P = new THREE.Vector3();
const SKIM_PTS = [[0, 0.5, 0], [0, 1, -4.5]];
const SKIM_M = new THREE.Matrix4();
const SKIM_E = new THREE.Euler();
// Where a heavy of the vic is, and her attitude, drawn the way heavies.js
// draws her: heading first, then pitch, then bank.
const HEAVY_AT = { x: 0, y: 0, z: 0 };
const HEAVY_E = new THREE.Euler(0, 0, 0, 'YXZ');
// A funnel top on a ship, carried into the world.
const FUNNEL_P = new THREE.Vector3();

/**
 * Where a ship's funnels come out, as [across, along, up] in her own frame,
 * metres. Off her datasheet (hull.funnels, measured off her model); a ship
 * that has none -- a submarine runs on diesels -- makes what smoke she makes
 * from a generator on her quarter.
 */
function funnelsOf(cls) {
  const f = cls.hull.funnels;
  if (f && f.length) return f;
  return [[0, -cls.hull.length * 0.44, 3]];
}

// A hole off the wire, and where it is in the world.
const LEAK_H = { k: 'tanks', x: 0, y: 0, z: 0 };
const LEAK_P = new THREE.Vector3();
// Scratch for a burning aeroplane's fire: where it is, how she is moving, and
// where the flame ends.
const FIRE_H = { k: 'tanks', x: 0, y: 0, z: 0 };
const FIRE_P = new THREE.Vector3();
const FIRE_V = new THREE.Vector3();
const FIRE_T = new THREE.Vector3();
const WRECK_M = new THREE.Matrix4();
const EYE_UP = new THREE.Vector3();
const EYE_TOP = new THREE.Vector3();
const EYE_BACK = new THREE.Vector3();
const EYE_RAY = new THREE.Raycaster();
/** How wide the battery's sight is to begin with, in degrees. */
const BAT_FOV = 30;
const EYE_HITS = [];
/**
 * What a ray strikes of one mesh, as mesh.raycast finds it, without asking every
 * triangle of a big one: its triangles are boxed once in runs of RUN, in the order they
 * are drawn, and only the runs whose box the ray goes through are asked. A battleship's
 * hull is three hundred thousand of them, and a layer's eye takes a dozen rays a degree.
 */
const RUN = 192;
const RUN_BOX = new THREE.Box3();
const RUN_AT = new THREE.Vector3();
const RUN_RAY = new THREE.Ray();
const RUN_INV = new THREE.Matrix4();
const runBoxes = new WeakMap();
function rayNear(mesh, rc, hits) {
  const geo = mesh.geometry;
  const pos = geo.attributes.position;
  const count = geo.index ? geo.index.count : pos ? pos.count : 0;
  if (count < 9000 || mesh.isInstancedMesh || mesh.isSkinnedMesh || geo.morphAttributes.position
    || geo.drawRange.start !== 0 || geo.drawRange.count !== Infinity) { mesh.raycast(rc, hits); return; }
  const stamp = `${pos.version || 0}:${geo.index ? geo.index.version : -1}:${count}`;
  let kept = runBoxes.get(geo);
  if (!kept || kept.stamp !== stamp || kept.pos !== pos) {
    const runs = Math.ceil(count / 3 / RUN);
    const box = new Float32Array(runs * 6);
    for (let r = 0; r < runs; r++) {
      RUN_BOX.makeEmpty();
      for (let i = r * RUN * 3, end = Math.min(count, i + RUN * 3); i < end; i++) {
        RUN_BOX.expandByPoint(RUN_AT.fromBufferAttribute(pos, geo.index ? geo.index.getX(i) : i));
      }
      box.set([RUN_BOX.min.x, RUN_BOX.min.y, RUN_BOX.min.z, RUN_BOX.max.x, RUN_BOX.max.y, RUN_BOX.max.z], r * 6);
    }
    kept = { stamp, pos, box, runs };
    runBoxes.set(geo, kept);
  }
  // In the mesh's own frame, as far along as the ray is asked to look.
  RUN_RAY.copy(rc.ray).applyMatrix4(RUN_INV.copy(mesh.matrixWorld).invert());
  const { origin: o } = RUN_RAY;
  const scale = mesh.matrixWorld.getMaxScaleOnAxis() || 1;
  const { box, runs } = kept;
  const d = [RUN_RAY.direction.x, RUN_RAY.direction.y, RUN_RAY.direction.z];
  const at = [o.x, o.y, o.z];
  const PAD = 0.02 / scale;
  const far = rc.far / scale;
  let from = -1;
  for (let r = 0; r <= runs; r++) {
    let through = r < runs;
    if (through) {
      let t0 = 0;
      let t1 = far * 1.001 + PAD;
      for (let k = 0; k < 3; k++) {
        const lo = box[r * 6 + k] - PAD - at[k];
        const hi = box[r * 6 + 3 + k] + PAD - at[k];
        if (Math.abs(d[k]) < 1e-9) { if (lo > 0 || hi < 0) { through = false; break; } continue; }
        const a = lo / d[k];
        const b = hi / d[k];
        t0 = Math.max(t0, Math.min(a, b));
        t1 = Math.min(t1, Math.max(a, b));
        if (t0 > t1) { through = false; break; }
      }
    }
    if (through && from < 0) from = r;
    if (!through && from >= 0) {
      geo.setDrawRange(from * RUN * 3, (r - from) * RUN * 3);
      mesh.raycast(rc, hits);
      from = -1;
    }
  }
  geo.setDrawRange(0, Infinity);
}
const INPUT_HZ = 20;

const CAMERAS = ['chase', 'bridge', 'tactical'];

/**
 * The set pieces a pilot can throw from the keyboard: a roll either way under
 * Q and E, a barrel roll either way under Z and X, and a loop, an Immelmann
 * and a split-S under V, B and N. The glass has buttons for the same.
 */

/** Turn a vector about a unit axis, in place (Rodrigues). */
function rotate(v, ax, ang) {
  const c = Math.cos(ang), sn = Math.sin(ang);
  const d = (v.x * ax.x + v.y * ax.y + v.z * ax.z) * (1 - c);
  const cx = ax.y * v.z - ax.z * v.y, cy = ax.z * v.x - ax.x * v.z, cz = ax.x * v.y - ax.y * v.x;
  const x = v.x * c + cx * sn + ax.x * d;
  const y = v.y * c + cy * sn + ax.y * d;
  const z = v.z * c + cz * sn + ax.z * d;
  v.x = x; v.y = y; v.z = z;
  return v;
}

/** Make a vector unit length, in place. */
function norm3(v) {
  const l = Math.hypot(v.x, v.y, v.z) || 1;
  v.x /= l; v.y /= l; v.z /= l;
  return v;
}

const ATT_Q = new THREE.Quaternion();
const ATT_M = new THREE.Matrix4();
const ATT_X = new THREE.Vector3();
const ATT_Y = new THREE.Vector3();
const ATT_Z = new THREE.Vector3();
/**
 * The whole attitude of an aeroplane under a pilot, as a quaternion: her nose
 * and the way up through her canopy, off the flight model's own frame. Drawn
 * this way she goes over the top of a loop and round a roll as one smooth
 * motion, which three angles -- folding at the vertical -- never managed.
 */
/** The first station of a formation still flying, off its mask of them: her leading machine. */
function leadStation(mask) {
  return mask ? 31 - Math.clz32(mask & -mask) : 0;
}

function attitudeOf(p, out = ATT_Q) {
  const b = p.body();
  ATT_Z.set(b.n.x, b.n.y, b.n.z);
  ATT_Y.set(b.u.x, b.u.y, b.u.z);
  ATT_X.crossVectors(ATT_Y, ATT_Z).normalize();
  ATT_Y.crossVectors(ATT_Z, ATT_X).normalize();
  ATT_M.makeBasis(ATT_X, ATT_Y, ATT_Z);
  return out.setFromRotationMatrix(ATT_M);
}

const PLANE_E = new THREE.Euler(0, 0, 0, 'YXZ');
const PLANE_V = new THREE.Vector3();
const PLANE_S = new THREE.Vector3(1, 1, 1);
/** An aeroplane's world matrix off her place and three angles, as she is drawn. */
function planeMatrix(x, y, z, heading, bank, pitch, out = new THREE.Matrix4()) {
  PLANE_E.set(-pitch, heading, -bank);
  ATT_Q.setFromEuler(PLANE_E);
  return out.compose(PLANE_V.set(x, y, z), ATT_Q, PLANE_S);
}
// How deep the camera may go. The bottom, not the surface: the orbit is allowed
// under the water, and the only thing down there it must not get inside is the
// ground.
const SEABED = -34;

/** What to call a flight on screen: the machine, not the job she is on. */
const FLIGHT_NAME = {
  seafire: 'her Seafires',
  corsair: 'her Corsairs',
  a5m: 'her A5Ms',
  b4y: 'her B4Ys',
  d373: 'her D.373s',
  ln401: 'her LN.401s',
  pl7: 'her PL.7s',
  re2001: 'her Re.2001s',
  re2001g: 'her Re.2001s',
  val: 'her Vals',
  tenzan: 'her Tenzans',
  firefly: 'her Fireflies',
  hellcat: 'her Hellcats',
  wildcat: 'her fighters',
  dauntless: 'her dive bombers',
  avenger: 'her torpedo bombers',
  devastator: 'her Devastators',
  mitchell: 'her B-25s',
  f18: 'her Super Hornets',
  f35: 'her Lightnings',
  e2d: 'her Hawkeye',
  sh60: 'her Seahawks',
  rafale: 'her Rafales',
  nh90: 'her Caimans',
  su33: 'her Su-33s',
  mig29k: 'her MiG-29Ks',
  su25: 'her Su-25s',
  ka52: 'her Katrans',
  ka27: 'her Ka-27',
  arado: 'her Arados',
  kingfisher: 'her Kingfishers',
  besson: 'her Besson',
  loire: 'her Loires',
  walrus: 'her Walruses',
  kor1: 'her KOR-1s',
  ro43: 'her Ro.43s',
  cxiw: 'her Fokkers',
  bf109: 'her Messerschmitts',
  ju87c: 'her Stukas',
  ju87d: 'her torpedo Stukas',
};

/** The order the parts come in on the wire and on the pilot's board. */
const PART_ORDER = ['engine', 'tanks', 'wings', 'tail', 'crew', 'body'];

/** What the aeroplane herself is called, for the pilot's own corner. */
const PLANE_NAME = {
  seafire: 'Supermarine Seafire', firefly: 'Fairey Firefly', corsair: 'Vought Corsair',
  d373: 'Dewoitine D.373', ln401: 'Loire-Nieuport LN.401', pl7: 'Levasseur PL.7',
  re2001: 'Reggiane Re.2001 OR', re2001g: 'Reggiane Re.2001 G',
  a5m: 'Mitsubishi A5M', b4y: 'Yokosuka B4Y1', val: 'Aichi D3A1 Val', tenzan: 'Nakajima B6N2 Tenzan',
  hellcat: 'F6F Hellcat', wildcat: 'F4F Wildcat', dauntless: 'SBD Dauntless', avenger: 'TBF Avenger',
  devastator: 'TBD-1 Devastator', mitchell: 'B-25B Mitchell',
  f18: 'F/A-18 Super Hornet', f35: 'F-35C Lightning', e2d: 'E-2D Hawkeye', sh60: 'MH-60 Seahawk', ka27: 'Ka-27 Helix',
  rafale: 'Dassault Rafale M', nh90: 'NH90 Caiman',
  su33: 'Sukhoi Su-33', mig29k: 'MiG-29K', su25: 'Sukhoi Su-25', ka52: 'Ka-52K Katran',
  arado: 'Arado 196', kingfisher: 'OS2U Kingfisher', besson: 'Besson MB.411', loire: 'Loire 130',
  walrus: 'Supermarine Walrus', kor1: 'Beriev KOR-1', ro43: 'IMAM Ro.43', cxiw: 'Fokker C.XI-W',
  zero: 'A6M Zero',
  suisei: 'D4Y Suisei', b5n: 'B5N2 Type 97', jake: 'E13A Jake',
  bf109: 'Bf 109T', ju87c: 'Ju 87C Stuka', ju87d: 'Ju 87D Stuka',
};

/** What she has been sent to do, as the plate in the corner says it. */
const ROLE_NAME = {
  fighter: 'Fighter', dive: 'Dive bomber', torpedo: 'Torpedo bomber', scout: 'Scout', aew: 'Early warning',
  level: 'Bomber',
};

/** What each machine's forward guns are, so the tracer is the right tracer. */
const GUN_CALIBRE = {
  seafire: 20,        // two Hispanos and four Brownings in the wings
  corsair: 20,        // four 20 mm in her wings (the F4U-1C the model is)
  a5m: 7.7,           // two Type 89s in the top of her fuselage
  b4y: 7.7,           // her gunner's Type 92: she has no gun forward
  d373: 7.5,          // two MAC 1934s in each wing and two in the cowling
  ln401: 20,          // the Hispano firing through her airscrew hub
  pl7: 7.7,           // her gunners' Lewis guns
  re2001: 12.7,       // two Bredas in the cowling
  re2001g: 12.7,
  val: 7.7,           // two Type 97s in the top of her cowling
  tenzan: 7.7,        // a Type 97 in her port wing
  firefly: 20,        // four Hispanos in the wings
  hellcat: 12.7,      // six fifties in the wings
  wildcat: 12.7,      // six fifties in the wings (the F4F-4)
  dauntless: 12.7,    // two in the cowling
  avenger: 12.7,      // one in each wing
  devastator: 7.62,   // one thirty in the cowling
  mitchell: 12.7,     // the fifty in her nose
  f18: 20,            // her M61 in the nose
  f35: 25,            // the GAU-22/A in her gun pod
  sh60: 7.62,         // the door gun
  rafale: 30,         // her GIAT 30M791 in her starboard side
  nh90: 12.7,         // her door guns, two a side
  su33: 30,           // her GSh-30-1 in her starboard wing root
  mig29k: 30,         // her GSh-30-1 in her port wing root
  su25: 30,           // her twin-barrelled GSh-30-2 under her nose
  ka52: 30,           // her 2A42 on her starboard side
  ka27: 7.62,         // the door gun
  arado: 20,          // two MG FF in the wings and an MG 17 over the engine
  kingfisher: 7.62,   // the one thirty she had
  // The Besson has nothing forward at all. Her one gun is the observer's
  // flexible Darne aft, which is a 7.5 mm and which is not a forward gun --
  // but a machine with no entry here fires nothing and shows nothing, and she
  // does shoot back, so this is the round she shoots back with.
  besson: 7.5,
  // And the Loire 130 has none forward either: two flexible Darnes, one in
  // the bow cockpit and one aft, and it is the one in the bow that fires on
  // what is ahead of her.
  loire: 7.5,
  // And the Walrus's are the Vickers K in her bow cockpit: .303 inch.
  walrus: 7.7,
  // And the KOR-1's ShKAS firing through her airscrew: 7.62 mm.
  kor1: 7.62,
  // And the Ro.43's Breda-SAFAT firing through her airscrew: 7.7 mm.
  ro43: 7.7,
  // And the Fokker's FN-Browning firing through her airscrew: 7.9 mm.
  cxiw: 7.92,
  bf109: 20,          // two MG FF in the wings and two MG 17 over the engine
  ju87c: 7.92,        // an MG 17 in each wing
  ju87d: 7.92,
};

/**
 * And how many of them she fires forward.
 *
 * Written down rather than counted off the model, because the arsenal panel
 * can be asked what she carries before anything of her has been built: the
 * muzzles are read out of the welded geometry (see `gunsOf`) and until that has
 * happened every aeroplane in the game answers with the one fallback muzzle at
 * her nose. What she carries is a fact about the aeroplane, not about whether
 * we have got round to drawing her.
 */
const GUN_COUNT = {
  seafire: 2, firefly: 4, corsair: 4, a5m: 2, b4y: 1, val: 2, tenzan: 1,
  d373: 6, ln401: 1, pl7: 1, re2001: 2, re2001g: 2,
  hellcat: 6, wildcat: 6, dauntless: 2, avenger: 2, devastator: 1, mitchell: 1, f18: 1, f35: 1, rafale: 1, nh90: 1, su33: 1, mig29k: 1, su25: 2, ka52: 1, sh60: 1, ka27: 1, arado: 3, kingfisher: 1, besson: 1, loire: 1, walrus: 1, kor1: 1, ro43: 1, cxiw: 1,
  zero: 4, suisei: 2, b5n: 1, jake: 1,
  bf109: 4, ju87c: 2, ju87d: 2,
};

/**
 * What each kind of aeroplane attacks with, and what the key says.
 *
 * The weapon a machine actually carried, rather than one key labelled DROP on
 * everything in the air. A fighter is not on this table at all: she has
 * nothing on a rack, her guns are her weapon, and a drop key that does nothing
 * when it is pressed is worse than no drop key, because it says she is
 * carrying something.
 *
 * `near` is how close she has to be before letting go is worth anything --
 * a torpedo has to be dropped where the target cannot comb it, and a bomb has
 * to be released from the dive rather than lobbed from four thousand yards.
 */
/**
 * Rounds aboard for her forward guns, all of them together -- what the
 * number over the trigger counts down from. Her real loads near enough: a
 * Wildcat's four fifties at four hundred a gun, a Zero's two cannon and two
 * rifle-calibre, a scout's one gun and a few belts.
 */
// Every aeroplane's guns are bottomless: bullets never run out (bombs,
// rockets, torpedoes and missiles still do).
/**
 * But not all at once: a belt per gun, and when it is shot out
 * the guns are dead while it is changed. The belts themselves never run out.
 */
const BELT_PER_GUN = 250;
/** Seconds to put a new belt in her guns. */
const RELOAD_S = 5;
/** A jet's cannon: rounds a belt and rounds a minute, per gun, by bore. */
/**
 * An A-10's pylons off the wire (`st`: Mavericks, bombs, rockets) as the
 * release selector reads a carrier aeroplane's. An older server sends none:
 * then she is read as loaded as she was sent out.
 */
function hogWire(st, B) {
  const S = B && B.stores;
  const [mav, bm, rp] = Array.isArray(st) ? st : S ? [S.mav, S.bombs.length, S.rkt] : [0, 0, 0];
  return { bm, rp, rk: { agm65: mav } };
}

/**
 * A gunship's guns as her sight steps through them: guns of one bore are one
 * station (her two 105s, fired turn about), each with the gun indices in it.
 */
function gunshipStations(kind) {
  const G = BOMBERS[kind]?.gunship;
  if (!G) return [];
  const out = [];
  G.guns.forEach((g, i) => {
    const st = out.find((q) => q.bore === g.bore);
    if (st) st.guns.push(i);
    else out.push({ name: g.name, bore: g.bore, v: g.v, guns: [i] });
  });
  return out;
}

/** Her sight's glass, degrees across: wide to find the target, narrow to hit it. */
const GS_ZOOM = [48, 24, 12, 6];

function jetBelt(C) {
  // A rotary gun (the A-10's GAU-8): her whole drum, 1,174 rounds, at the
  // low rate of 3,900 a minute.
  if ((C.barrels || 1) > 1) return { per: 1174, rpm: 3900, n: C.guns || 1 };
  // A fighter's fifties (the P-51's): about three hundred rounds a gun.
  if ((C.bore || 30) < 15) return { per: 313, rpm: 800, n: C.guns || 1 };
  const big = (C.bore || 30) >= 50;
  return { per: big ? 22 : 100, rpm: big ? 150 : 660, n: C.guns || 1 };
}
/** Rounds a minute out of one gun: about seven hundred, for all of them. */
const GUN_RPM = 720;
/**
 * Where her wing guns are laid to meet, in metres, and so where the ring is
 * drawn. A long way out, so the rounds go out in a tight bundle down the
 * line of sight instead of crossing and spreading.
 */
// Twelve hundred metres: the chase camera stands a few metres above her, and
// the further out the ring is laid the less the line from the camera through
// it parts from the line the rounds go down -- under eight metres anywhere
// out to the end of their reach, against thirty with the ring at four hundred.
const GUN_CONVERGE = 1200;
/** How far the rounds are worth anything, for the lead and the far warning. */
const GUN_REACH = 2400;
/** How fast they go, for the lead: muzzle velocity, plus her own speed. */
const GUN_V = 810;

/** Why a missile off an aeroplane's rail did not go, as the pilot is told it. */
const NOMSL = {
  range: 'Out of reach, fly closer',
  cone: 'Lost it off the nose, hold her on it',
  lost: 'Target gone',
  kind: 'Wrong missile for that target',
  none: 'No missiles of that kind left',
  wait: 'Rail not ready',
  gone: 'Missile did not go',
};

const LOAD = {
  dive: { key: 'BOMBS', name: 'bombs', near: 1200, away: 'Bombs away' },
  scout: { key: 'BOMBS', name: 'bombs', near: 1200, away: 'Bombs away' },
  torpedo: { key: 'TORPEDO', name: 'torpedoes', near: 1600, away: 'Torpedoes away' },
  // One of a deckload, bombing on the level: a B-25 off the Hornet.
  level: { key: 'BOMBS', name: 'bombs', near: 1200, away: 'Bombs away' },
  // A Firefly's sixteen RP-3s, fired down her dive along her nose.
  rockets: { key: 'ROCKETS', name: 'rockets', near: 950, away: 'Rockets away' },
};


/**
 * What a flight off the wire has on her rack to drop: her torpedoes or her
 * bombs, whatever her role -- a Hornet on a multi-role load is a fighter with
 * two bombs under her, and her drop key is there for them. A flight the wire
 * says nothing about falls back on her role, as before.
 */
function flightLoad(pl, role) {
  if (pl.rp > 0) return LOAD.rockets;
  if (pl.tq > 0) return LOAD.torpedo;
  if (pl.bm > 0) return role === 'level' ? LOAD.level : LOAD.dive;
  if (pl.tq === undefined && pl.bm === undefined && pl.rp === undefined && !pl.rk) return LOAD[role] || null;
  return pl.d ? (LOAD[role] || null) : null;
}

/** The store a flight the wire says nothing about was sent out with, by her role. */
function fallbackStore(role) {
  const L = LOAD[role];
  return !L ? null : L.key === 'TORPEDO' ? 'torpedo' : L.key === 'ROCKETS' ? 'rockets' : 'bombs';
}

/**
 * The name of the load her captain chose for her in the yard, off her ship's
 * class: "Multi-Role Load Out", "Rocket Load Out". Empty for a type that has
 * only the one load.
 */
function loadoutName(cls, kind, ld) {
  const slots = cls && cls.planes && cls.planes.slots;
  if (!slots || !ld) return '';
  const all = Object.values(slots).filter((q) => q.loadouts && q.loadouts[ld]);
  const sl = all.find((q) => q.type === kind) || all[0];
  return sl ? sl.loadouts[ld].name : '';
}

/** Gravity, for the pipper: the same pull the simulation drops her bombs under. */
const BOMB_G = 9.81;

/**
 * Where a ripple of rockets fired now strikes: down her nose at her speed and
 * the rocket's own, falling under gravity, to the sea or the ground -- the
 * flight the simulation gives each one (see fireRockets). Null if it never
 * comes down within its reach.
 */
export function rocketPipper(p, ground = () => 0) {
  const v = Math.max(40, p.v || 0) + ROCKET_SPEED;
  const pitch = p.pitch || 0;
  const vx = Math.sin(p.heading) * Math.cos(pitch) * v, vz = Math.cos(p.heading) * Math.cos(pitch) * v;
  let vy = Math.sin(pitch) * v;
  let x = p.x, y = (p.y || 0) - 1.2, z = p.z;
  const dt = 0.05;
  for (let t = 0; t < 8; t += dt) {
    x += vx * dt; z += vz * dt; y += vy * dt; vy -= 9.81 * dt;
    const g = Math.max(0, ground(x, z) || 0);
    if (y <= g) return { x, y: g, z, t: t + dt };
  }
  return null;
}

/**
 * Where a bomb let go now lands: off her own flight path at her own speed,
 * fallen under gravity to the sea or the ground -- the throw the simulation
 * gives it (see freeBombs). `ground(x, z)` is the height of whatever is under
 * a point. Returns { x, y, z, t } or null if it never comes down ahead of her.
 */
export function bombPipper(p, ground = () => 0) {
  const v = Math.max(30, p.v || 0);
  const vy = Math.sin(p.pitch || 0) * v;
  const flat = Math.cos(p.pitch || 0) * v;
  const y0 = (p.y || 0) - 1.5;
  const sx = Math.sin(p.heading), sz = Math.cos(p.heading);
  // Solved against the sea first, then walked in for ground that is higher
  // than it: two passes are plenty for a hill under a bomb.
  let h = 0;
  let out = null;
  for (let pass = 0; pass < 3; pass++) {
    const drop = y0 - h;
    if (drop <= 0) return null;
    const t = (vy + Math.sqrt(vy * vy + 2 * BOMB_G * drop)) / BOMB_G;
    const x = p.x + sx * flat * t, z = p.z + sz * flat * t;
    out = { x, y: h, z, t };
    const g = Math.max(0, ground(x, z) || 0);
    if (Math.abs(g - h) < 1) break;
    h = g;
  }
  return out;
}

/**
 * Everything an aeroplane carries, in the shape the arsenal panel wants.
 *
 * A carrier machine has her forward guns and nothing else to choose between,
 * so she gets one row and it is not a mounting anybody sits in -- a fighter's
 * guns are bolted to her wings and aimed by pointing the aeroplane. A heavy
 * has three or four powered turrets, each with its own cone, and those are
 * rows you can press: press one and you are in it.
 *
 * The turret figures are the model's own -- the same table that builds the
 * cupolas and clamps them when they train, so what the panel says a turret
 * will do is what the turret does.
 */
const AIR_ARMS = new Map();

export function airArsenal(kind) {
  // Worked out once per type and kept. What an aeroplane carries does not
  // change during an action -- it is her armament, not her state -- and this
  // is asked for on every frame that anything is being watched or flown.
  const had = AIR_ARMS.get(kind);
  if (had) return had;
  const rows = buildAirArsenal(kind);
  AIR_ARMS.set(kind, rows);
  return rows;
}

/**
 * A gun mounting on an aeroplane, carried from her own frame into the world:
 * rolled and pitched with her, because a gunner in a banked aeroplane is
 * banked.
 */
function mountWorld(at, spec) {
  const [lx, ly, lz] = spec ? [spec.x || 0, spec.y || 0, spec.z || 0] : [0, 0, 0];
  const cb = Math.cos(at.bank), sb = Math.sin(at.bank);
  const rx = lx * cb - ly * sb;
  const ry = lx * sb + ly * cb;
  const cp = Math.cos(at.pitch), sp = Math.sin(at.pitch);
  const rz = lz * cp - ry * sp;
  const y2 = lz * sp + ry * cp;
  const ch = Math.cos(at.heading), sh = Math.sin(at.heading);
  return {
    x: at.x + rx * ch + rz * sh,
    y: at.y + y2,
    z: at.z - rx * sh + rz * ch,
    heading: at.heading,
    bank: at.bank,
    pitch: at.pitch,
  };
}

/** The gun positions of a heavy that have been shot out, off her `tg` bits. */
function postsOut(kind, tg) {
  const posts = (BOMBERS[kind] || BOMBERS.lancaster).posts || [];
  return posts.filter((_, k) => tg & (1 << k));
}

function buildAirArsenal(kind) {
  if (HEAVY_KINDS.includes(kind)) {
    const spec = HEAVY[kind] || HEAVY.lancaster;
    const book = BOMBERS[kind] || BOMBERS.lancaster;
    const deg = (r) => Math.round(r);
    // A gunship's guns fire out of her port side, no turret to them: one row
    // a bore, as her gun sight's stations group them.
    if (book.gunship && !(spec.turrets || []).length) {
      const byBore = new Map();
      for (const g of book.gunship.guns) {
        if (!byBore.has(g.bore)) byBore.set(g.bore, { g, n: 0 });
        byBore.get(g.bore).n++;
      }
      return [...byBore.values()].map(({ g, n }) => ({
        name: `${g.name} side-firing ${n === 1 ? 'gun' : 'guns'}`,
        caliber: g.bore,
        barrels: n,
        mounts: n,
        role: g.air ? 'aa' : 'main',
        band: 'Side-firing armament',
        note: `${n} ${n === 1 ? 'gun' : 'guns'} · out of her port side · ${g.reload} s a round`,
        arcs: book.arcs,
      }));
    }
    return (spec.turrets || []).map((t) => ({
      name: `${TURRET_NAME[t.name] || t.name} turret`,
      // Her guns are quoted in metres across the bore on the model, which is
      // how everything else in the toolkit is measured; the panel wants
      // millimetres, like a ship's.
      caliber: Math.round((t.cal || 0.04) * 1000),
      barrels: t.guns || 1,
      mounts: 1,
      role: 'aa',
      band: 'Defensive armament',
      // What she will bear on, which is the whole of what a turret is: a cone
      // either side of her line, and how far up and down inside it.
      note: `${t.guns || 1} ${(t.guns || 1) === 1 ? 'gun' : 'guns'} · `
        + `${deg(t.arc ?? 180) * 2}° traverse · +${deg(t.up ?? 60)}/-${deg(t.down ?? 30)}°`,
      arcs: book.arcs,
      turret: t.name,
    }));
  }
  const n = GUN_COUNT[kind] ?? gunsOf(kind).length;
  const cal = GUN_CALIBRE[kind] ?? 12.7;
  const rows = [{
    name: `${cal} mm forward guns`,
    caliber: cal,
    barrels: n,
    mounts: n,
    role: 'aa',
    band: 'Fixed armament',
    note: `${n} ${n === 1 ? 'gun' : 'guns'} · fired by pointing her`,
  }];
  // And the man in the back seat, whose gun is a mounting you can sit at.
  const rear = rearSeatOf(kind);
  if (rear) {
    rows.push({
      name: kind === 'avenger' ? 'Ball turret' : 'Rear gun',
      caliber: Math.round(rear.cal * 10000) / 10,
      barrels: rear.guns,
      mounts: 1,
      role: 'aa',
      band: 'Defensive armament',
      note: `${rear.guns} ${rear.guns === 1 ? 'gun' : 'guns'} · ${rear.arc * 2}° astern · `
        + `+${rear.up}/-${rear.down}° · B to man`,
      turret: 'rear',
    });
  }
  return rows;
}

/** What a turret is called, rather than where the model puts it. */
const TURRET_NAME = {
  nose: 'Nose', chin: 'Chin', dorsal: 'Mid-upper', ball: 'Ball',
  tail: 'Tail', gondola: 'Ventral', beam: 'Beam', waist: 'Waist', rear: 'Rear',
  // A Superfortress's four remote barbettes, two over her and two under.
  upper: 'Forward upper', lower: 'Forward lower', aftupper: 'Aft upper', aftlower: 'Aft lower',
};

/** Which mountings look astern when they are trained on their centreline. */
const AFT_POSTS = new Set(['tail', 'gondola', 'rear']);

/**
 * Which of the ship's batteries a row of the arsenal belongs to.
 *
 * The simulation keeps state for her main and secondary mountings and her
 * tubes one at a time; her close-range guns are a battery rather than a list
 * of mountings, but a man can still stand at one of them.
 */
function batteryKind(row) {
  if (!row) return null;
  if (row.cond === 'gc') return 'main';
  if (row.cond === 'sc') return 'sec';
  if (row.band === 'Torpedo tubes') return 'torp';
  if (row.band === 'Light battery') return 'aa';
  // Her anti-submarine rocket launchers, laid by hand like a gun and fired on
  // the trigger: a ripple across the point the layer holds.
  if (row.band === 'ASW rockets') return 'rbu';
  // The depth charge gear. Nobody stands at a rack: it is worked from the
  // quarterdeck by a party with a pinch bar, and what the captain does is give
  // the word. See dropCharges.
  if (row.charges) return 'dc';
  // And the Kaiten on her deck: the word is given and the next goes off.
  if (row.kaiten) return 'kaiten';
  // Her AA rocket launchers: nobody is put at one from here.
  if (row.aaRockets) return 'ar';
  return null;
}

/**
 * The gale an aeroplane is flying in at a moment, or null when there is none
 * worth the name. The same wind the server is blowing (see shared/sea.js).
 */
/** Another ship's lit lamps off the wire: [index, yaw, pitch] in hundredths. */
function unpackLamps(lp) {
  if (!lp || !lp.length) return null;
  const out = [];
  for (const [k, y, p] of lp) out[k] = { on: true, yaw: y / 100, pitch: p / 100 };
  return out;
}

/** The kinds of hit that got into her and burst inside. */
const PENETRATING_KINDS = new Set(['pen', 'citadel', 'overpen', 'he']);

/** What a round on a tank is called, by the one who fired it and the one it struck. */
const TANK_HIT = { pen: 'PENETRATION', overpen: 'OVERPENETRATION', he: 'HIT', blast: 'HIT', shatter: 'NO PENETRATION', ricochet: 'RICOCHET' };
const TANK_TAKEN = { pen: 'Penetrated', overpen: 'Shot through', he: 'Hit', blast: 'Hit', shatter: 'Hit · no penetration', ricochet: 'Ricochet' };

/** What broke in a tank, as one line: 'Gunner killed · Engine knocked out'. */
function tankBroke(br) {
  const men = { driver: 'Driver', codriver: 'Co-driver', gunner: 'Gunner', commander: 'Commander', loader: 'Loader' };
  const parts = {
    engine: 'Engine knocked out', transmission: 'Transmission wrecked', trackL: 'Left track off', trackR: 'Right track off',
    breech: 'Gun knocked out', ring: 'Turret jammed', fuelL: 'Fuel tank holed', fuelR: 'Fuel tank holed',
    ammoL: 'Ammunition hit', ammoR: 'Ammunition hit',
  };
  return [...new Set(br.map((k) => (men[k] ? `${men[k]} killed` : parts[k] || k)))].join(' · ');
}

/** A part of a gun ashore, as her crew call it. */
function gunPartName(id, k) {
  const n = GUN_PART_NAMES[GUN_PARTS[id]?.[k]] || 'gun';
  return n[0].toUpperCase() + n.slice(1);
}
/** The worst of what a hit on her broke, or null. */
function gunSaid(id, br) {
  const bad = (br || []).filter(([, l]) => l >= 2).sort((a, b) => b[1] - a[1])[0];
  return bad ? `${gunPartName(id, bad[0])} ${bad[1] === 3 ? 'wrecked' : 'hit'}` : null;
}

/** What a tank's own crew report about it, off the snapshot's `td` (see tankReport in protocol.js). */
function tankState(td, fi, crew = 5) {
  if (!td) return [];
  const [m, c, mend] = td;
  const out = [];
  if (fi === 2) out.push('AMMUNITION BURNING');
  else if (fi) out.push('ON FIRE');
  if (m & 1) out.push('Engine out');
  else if (m & 64) out.push('Engine damaged');
  if (m & 2) out.push('Transmission out');
  if (m & 12) out.push(`${(m & 12) === 12 ? 'Both tracks' : (m & 4) ? 'Left track' : 'Right track'} off${mend ? ` · back on in ${mend} s` : ''}`);
  if (m & 16) out.push('Gun out');
  else if (m & 256) out.push('Gun damaged');
  if (m & 32) out.push('Turret jammed');
  else if (m & 128) out.push('Turret ring damaged');
  let n = 0;
  for (let b = c; b; b >>= 1) n += b & 1;
  if (n < crew) out.push(`Crew ${n}/${crew}`);
  return out;
}

/**
 * How big the explosion of a round that got in is drawn, off the damage it
 * did: a five-inch round that did two thousand is a modest burst, a
 * sixteen-inch citadel hit is a fireball half the height of her mast.
 */
export function blastScale(dmg = 0) {
  return Math.max(0.25, Math.min(2.4, 0.25 + 1.6 * Math.sqrt(Math.max(0, dmg) / 16000)));
}

/** How she is floating, between two snapshots: each figure in proportion. */
export function floatBetween(a, b, t) {
  if (!a) return a;
  if (!b || b.length !== a.length) return a;
  return a.map((v, i) => v + ((b[i] ?? v) - v) * t);
}

function galeOf(world, t) {
  const wx = getWeather(world?.weather);
  if (!wx.blow) return null;
  const w = windAt(world, Number.isFinite(t) ? t : 0);
  return { x: w.x, z: w.z, rough: w.blow * (w.speed / 36) };
}

export class Battle {
  constructor({
    renderer, net, input, world, shipId, team, classId, roster, mode, onExit,
    director = false, stage = null, replay = null, title = '', mp = false,
  }) {
    this.renderer = renderer;
    this.net = net;
    this.input = input;
    this.world = world;
    this.shipId = shipId;
    this.team = team;
    this.classId = classId;
    this.cls = getClass(classId);
    // Which objective is being fought: the server decides, the client reports it.
    this.mode = mode || 'domination';
    this.onExit = onExit;
    this.roster = roster || [];
    this.names = new Map(this.roster.map((r) => [r.id, r.name]));

    this.scene = new BattleScene(renderer, world, qualityName());
    if (this.scene.worksView) this.scene.worksView.shatter.heard = (at, k) => audio.glass(at, k);
    // A bomb arrives where the scene flew it to, so the scene is what says
    // when. See bombThrough.
    this.scene.bombs.onHit = (x, y, z) => this.bombThrough(x, y, z);
    // Whether the Monster Ones nobody is conning, his side's and the enemy's,
    // may use their atomic breath (see the settings).
    this.sendMonsterRules();
    // Water on the glass the battle is watched through: thrown on it by
    // splashes close aboard and by the weather. See lens.js.
    this.lens = new Lens(document.getElementById('screen-battle'));
    this.scene.effects.onSplash = (x, z, cal, opts) => this.splashOnGlass(x, z, cal, opts);
    {
      const wx = this.scene.wx || {};
      this.lens.setRain(wx.fall === 'rain' ? 5 + 4 * (wx.drop || 1) : 0);
    }
    this.hud = new Hud({ team, world, onLeave: () => this.leave() });
    this.hud.buildFor(classId);
    // The event log in the corner: what is done to ships, aircraft and guns ashore.
    this.eventLog = new EventLog({ team, who: (id) => this.whoIs(id), planes: PLANE_NAME, missiles: MISSILE_NAMES });
    this.hud.setSelected(shipId);
    // The damage board is made ready behind the loading screen (prebuild), and
    // is fed her compartments while the panel is up.
    this.hud.onDamageBoard?.((canvas) => {
      // A fresh canvas every time the panel opens, and the same board put up
      // on it: made again each time she was half a second of work and a
      // hundred megabytes, and that is when an iPad closed the page.
      if (this.board) this.board.moveTo(canvas);
      else this.board = new DamageBoard(canvas, classId, { lazy: true });
      this.board.select(0);
      this.hitPicked = 0;
      this.reportKey = null;
      this.board.onHit((id) => this.pickHit(id, false));
    });
    this.hud.onHitRow?.((id) => this.pickHit(id, true));
    // The targeting panel's picture of her: her own model in a fixed view. A
    // fresh canvas each time the panel is raised, so a fresh renderer on it.
    this.hud.onTargetingBoard?.((canvas) => {
      this.targetView?.dispose();
      this.targetView = new TargetingView(canvas);
    });
    this.hud.onTargetingPick?.((pick) => this.targetView?.select(pick));
    // A gun dropped on an enemy's box: put on her by name, or given back.
    this.hud.onTargetingAssign?.((t, target) => {
      const ashore = target ? (this.snapshots[this.snapshots.length - 1]?.batteries || []).find((g) => g.i === target) : null;
      if (ashore && t.kind === 'torp') {
        this.hud.alert('A torpedo cannot be sent at a gun ashore');
        return;
      }
      const works = target ? worksTarget(this.scene.world, target) : null;
      if (works && works.kind === 'town' && t.kind === 'torp') {
        this.hud.alert('A torpedo cannot be sent into a town');
        return;
      }
      this.net.send({ t: 'assign', ship: this.conned(), k: t.kind, i: t.i, target });
      audio.click();
      const what = works ? works.name : ashore ? BATTERIES[ashore.b]?.name : this.names.get(target);
      if (target) this.hud.alert(`${t.label} on ${what || 'target'}`);
      else this.hud.alert(`${t.label} back to fire control`);
    });
    // A gun's key double-tapped: that mounting switched off, or back on.
    this.hud.onTargetingOff?.((t, off) => {
      this.net.send({ t: 'gunoff', ship: this.conned(), k: t.kind, i: t.i, off });
      audio.click();
      this.hud.alert(`${t.label} ${off ? 'switched off' : 'switched on'}`);
    });
    // And the arsenal's own hologram: the same hull with no damage on it, and
    // the battery that was pressed lit up where it stands on her.
    this.hud.onArsenalBoard?.((canvas, specs, row) => {
      if (!this.armsBoard) this.armsBoard = new DamageBoard(canvas, classId, { plain: true, lazy: true });
      this.armsRow = row;
      this.armsBoard.markMounts(specs, this.mountCondition(row));
      // Pressing one of the circles on her is asking to stand at that gun.
      // A row's mountings are numbered from that row; the ship numbers her
      // close-range mountings across the whole battery. See lightMounts.
      this.armsBoard.onPick((i) => (batteryKind(row) === 'dc'
        ? this.dropCharges(i)
        : batteryKind(row) === 'kaiten' ? this.launchKaiten()
          : batteryKind(row) === 'ar' ? this.hud.alert('Laid and fired by her own crews')
            : this.manGun(batteryKind(row), i, row)));
    });
    // And an aeroplane's own armament: pressing a turret puts you in it, and
    // pressing the one you are in gets you out again.
    this.hud.onAirArsenal?.((row) => this.manTurret(row));
    // The depth charge gear, which is ordered rather than laid: the word to
    // let go, what the pistols are wound to, and whether her own
    // anti-submarine officer may attack a sonar contact without being asked.
    // What a battery is loaded with. Her main battery's order and her
    // secondary's are separate, because what is worth firing at a destroyer
    // from a five-inch is not what is worth firing at a battleship from her
    // sixteen-inch.
    this.hud.onShell?.((battery, kind) => {
      const ship = this.conned();
      const order = battery === 'sec' ? { secShell: kind } : { shellType: kind };
      if (ship === this.shipId && this.localShip) applyInput(this.localShip, order);
      this.net.send({ t: 'input', ship, ...order });
      const what = kind === 'he' ? 'high explosive' : 'armour-piercing';
      this.hud.alert(`${battery === 'sec' ? 'Secondaries' : 'Main battery'} loading ${what}`);
      audio.click();
    });
    // The Kaiten: the next off her deck, and ride it in.
    this.hud.onKaiten?.(() => this.launchKaiten());
    this.hud.onDepthCharges?.((msg) => {
      const ship = this.conned();
      if (msg.k === 'drop') this.dropCharges(null);
      else if (msg.k === 'set') {
        this.net.send({ t: 'dcset', ship, d: msg.d });
        this.hud.alert(`Charges set to ${msg.d} m`);
        audio.click();
      } else if (msg.k === 'auto') {
        this.net.send({ t: 'dcauto', ship, on: msg.on ? 1 : 0 });
        this.hud.alert(msg.on ? 'Racks released to the sonar' : 'Racks held');
        audio.click();
      }
    });
    // Every hit on every ship, off the battle's own damage books: what it
    // was, where on her it struck and what it did. The damage board and the
    // targeting panel's picture of her both read it. See hitbook.js.
    this.hitBook = new HitBook();
    // The three conn keys, and what each of their panels does.
    // Every one of these is given to whichever ship is being conned -- your
    // own, or whoever you have picked off the plot and are watching.
    this.hud.onConn?.((k, v) => {
      const ship = this.conned();
      if (k === 'notch') this.setNotch(v);
      else if (k === 'air') this.net.send({ t: 'strike', ship });
      else if (k === 'auto') {
        const on = !this.hud.autoOn;
        this.hud.autoWant = on;
        this.hud.autoHold = performance.now() + 900;
        this.hud.autoOn = on;
        this.net.send({ t: 'autolaunch', ship, on });
      }
      else if (k === 'plane') this.togglePilotView();
      else if (k === 'repair') this.net.send({ t: 'repair', ship });
      else if (k === 'smoke') this.net.send({ t: 'smoke', ship });
      else if (k === 'dock') this.toggleDock();
      else if (k === 'party') this.net.send({ t: 'party', ship, i: v.i, job: v.job });
      audio.click();
    });

    // The dive, which only a boat has.
    //
    // One key and three states, cycled: on the surface, at periscope depth
    // where she can still see and still shoot, and deep where she cannot do
    // either. The order goes to the server and to our own local hull at the
    // same moment, so the needle starts moving on the press rather than on the
    // next snapshot -- a dive takes the better part of half a minute and a
    // captain who cannot see it start does not know he gave the order.
    this.hud.onDiveOrder?.(() => {
      // Monster One goes down and comes up by her own orders.
      if (this.conningMonster()) { this.monsterKey('KeyX'); return; }
      // The boat under orders: her own, or one being watched and conned.
      const id = this.conned();
      if (id !== this.shipId) {
        const s = this.shownShip();
        const cls = s && getClass(s.c);
        if (!cls || !cls.dive) return;
        const D = cls.dive;
        const at = s.d || 0;
        const next = at < 0.5 ? D.periscope : at < D.periscope + 0.5 ? D.max : 0;
        this.net.send({ t: 'input', ship: id, depth: next });
        audio.click();
        return;
      }
      const ls = this.localShip;
      const cls = getClass(ls.classId);
      if (!cls.dive) return;
      const D = cls.dive;
      const at = ls.depthCmd;
      const next = at < 0.5 ? D.periscope : at < D.periscope + 0.5 ? D.max : 0;
      applyInput(ls, { depth: next });
      this.net.send({ t: 'input', ship: this.shipId, depth: next });
      audio.click();
    });

    // Local mirror of our own hull, stepped with the shared simulation.
    this.local = createState(world, {});
    this.localShip = addShip(this.local, { id: shipId, name: 'You', classId, team, index: 0 });
    this.localShip.notch = 1;

    this.entities = new Map();
    this.snapshots = [];
    // The server's clock as we read it -- the recent snapshots, when each
    // arrived, and how fast it is running against ours -- and the moment on it
    // the picture is being drawn at. See syncClock and stepRenderClock.
    this.clockPts = [];
    this.clockRate = 1;
    this.clockOff = null;
    this.renderST = null;
    this.renderAt = 0;
    // Where our own hull was predicted to be over the last two seconds, on the
    // server's clock, so a snapshot can be compared with where we had her at
    // the same moment; the moment on that clock she has been predicted to;
    // and what is left of the last correction to be taken up. See correctOwn.
    this.ownTrack = [];
    this.ownST = null;
    this.ownAtWall = 0;
    this.fix = null;
    // Last heading seen for each flight, so a turn can be read off as bank.
    this.planeTurn = new Map();
    // And how far her nose is up, eased the same way. See syncEntities.
    this.planePitch = new Map();
    // How hard each flight's wing is working, eased (see the pitch below), and
    // when each one last went over from being drawn off her turn to being
    // drawn off her real attitude.
    this.planeLoad = new Map();
    this.planeFlownAt = new Map();
    // A seaplane's drawn height as she goes onto or off the water: see seaEase.
    this.seaLift = new Map();
    // And what each has lost -- a wing panel, a tail -- which stays lost.
    this.planeCut = new Map();
    // How far each flight's bomb bay is open and how far her weapon has
    // fallen clear of her. See `bayTrim`.
    this.planeTrim = new Map();
    // Where each flight's machines were last drawn, slot by slot, and how fast
    // they were going: what a bomb is let go from. See `releaseOf`.
    this.planeDrawn = new Map();
    // What each flight's rear gunner is on, off the wire. See `rearGun`.
    this.rearAim = new Map();
    this.snapTime = 0;
    this.serverTime = 0;
    this.shellTrails = new Map();

    this.camMode = 'chase';
    // The aeroplane the player has taken, if any: see takeFlight.
    this.flight = null;
    // And the turret on her he is sitting in, if any: see manTurret. Null is
    // the pilot's own seat, which is where everybody starts.
    this.turret = null;
    // A gunship's gun sight, if he is at it: see openGunSight.
    this.gsSight = null;
    // The bomb aimer's view out of a heavy's bomb bay, while DROP has been
    // pressed once and not yet followed through: see openBombSight.
    this.bombSight = null;
    // What the camera is looking at, when it is not looking at your own hull:
    // {kind:'ship'|'battery', id, name}, set by tapping a contact on the plot.
    // You still have the con while you are watching — the helm and the
    // telegraph answer, the guns hold whatever bearing they were left on.
    this.watching = null;
    // Which ship the server has been told the camera is on, so the word only
    // goes up the wire when it changes.
    this.watchSent = 0;
    // Which of our own the plot is conning. Your own hull until you say
    // otherwise, so the first course you lay off goes to her.
    this.selected = shipId;
    // When each damaged flight last put up a puff of smoke.
    this.planeSmoke = new Map();
    // The same for each heavy squadron's burning machines.
    this.heavySmoke = new Map();
    // Aeroplanes just off a deck, and how far the deck model was from where
    // the simulation put them. See flyLaunched.
    this.handover = new Map();
    // Those a deck has just put up, and since when: see newlyUp.
    this.fresh = new Map();
    // Where the camera is standing when it has been walked off its ship: a
    // point on the sea it orbits instead. Null means it is on whatever it is
    // following -- your own hull, or a mark picked off the chart.
    this.roam = null;
    // Which of your division the flag has shifted to, once your own ship has
    // gone. It is the ship the chart conns from then on, and it is not the
    // same thing as the ship the camera is watching -- see `conned`.
    this.flag = null;
    // Whether the free camera is up. It is the one way the camera comes off a
    // ship, it has a key of its own in the corner, and picking anything on the
    // plot puts it away again. See freeCamera.
    this.freeCam = false;
    // What is left of the ones that were shot down, on their way into the sea.
    this.wrecks = [];
    // Losses the picture has not caught up with yet. The simulation reports a
    // machine going down the tick it happens; the picture is drawn a little
    // behind the newest snapshot, so the aeroplane is still flying on the
    // screen when the word arrives. Played then, she was drawn twice -- once
    // flying on in her formation and once falling out of it a few metres
    // ahead -- so the word is held until the picture gets to that moment.
    this.lateEvents = [];
    // Machines lost out of each formation, and when: which stations to leave
    // out of a snapshot drawn from before it happened. See drawnMask.
    this.downs = new Map();
    // And flights gone altogether, and when.
    this.goneAt = new Map();
    // Flights reported flown into the ground, so the loss that follows is not
    // given a second splash of its own.
    this.crashSeen = new Set();
    // The pieces that have come off aeroplanes, on their own way down: a wing,
    // a tail, an airscrew. See breakup.js.
    this.pieces = new Pieces();
    // The same for the heavies: a tail, a wing, half a tailplane coming off
    // a bomber is a piece thirty metres of aeroplane has to show.
    this.heavyPieces = new Pieces(36);
    this.heavyPieces.big = true;
    // What each machine had lost the last time she was drawn, by
    // `${id}/${station}`: what is new since is thrown off her.
    this.cutSeen = new Map();
    // Which flights have their guns going, and until when: their flashes are
    // drawn on them every frame of the burst. See airFx.
    this.airBursts = new Map();
    this.watchYaw = 0;
    this.watchPitch = 0.06;

    // The mounting a captain has gone down to and is laying himself, and where
    // he is looking. The sight is fixed in the middle of the screen and the
    // gun comes round to it, which is the way round a gun sight works: a
    // layer's eye is quicker than the training gear and the barrels follow him
    // into the target. See manGun.
    this.gun = null;              // { kind, index, name }
    this.gunYaw = 0;
    this.gunPitch = 0.02;
    this.gunFire = false;
    // Aboard her, or standing off her. A captain who taps a contact wants to
    // see what she can see; a captain watching a strike go in wants to see the
    // ship it is going into. C swaps between the two.
    this.watchPov = true;
    // The spectator's own glass and his own legs: how far out the orbit stands
    // and how high above her it is, and what field of view he is looking
    // through when he is aboard. All three are worked by the wheel or a pinch.
    this.watchDist = 3.2;      // multiples of her length
    this.watchEl = 0.30;       // orbit elevation, radians above the horizontal
    this.watchFov = 52;
    // What the camera is actually on this frame, chasing the numbers above, so
    // a notch of the wheel is a glass being wound rather than a cut.
    this.watchFovNow = 52;
    this.watchDistNow = 3.2;
    this.yaw = 0;
    this.pitch = 0.22;
    this.camDistance = this.cls.hull.length * 1.5;
    this.scoped = false;
    this.fov = 58;
    this.shake = 0;
    // Your own salvos, as the camera feels them. See kick().
    this.recoils = [];
    this.recoilClock = 0;
    this.aimPoint = new THREE.Vector3();
    this.sunk = false;
    this.mapBig = false;
    this.showScores = false;
    this.lastInputSent = 0;
    this.result = null;
    // The shell camera. `shellCam` is whether it is switched on, `shellFrom`
    // is whose rounds it is following, and `shellWas` is where the camera was
    // before it was pressed, so turning it off puts the view back.
    this.shellCam = false;
    this.shellFrom = 0;
    // Whether what it is following is a ship's salvo or a squadron's stick:
    // a bomb has no gun and no ship behind it, so it is matched differently.
    this.shellIsBomb = false;
    this.shellWas = null;
    this.shellsNow = [];
    this.shellFlight = new ShellFlight();
    // Where the machines of a formation were last drawn, by formation: a jet's guns are on them.
    this.heavyDrawn = new Map();

    // Tapping a hull or a gun on the plot puts the camera on it; tapping it
    // again, or tapping open water, brings the view back to your own bridge.
    this.hud.onPick = (hit, at) => this.workPlot(hit, at);
    // The cockpit: one button to take an aeroplane, and the stick, throttle
    // and triggers once you are in her.
    this.hud.bindCockpit({
      take: () => this.takeFlight(),
      gunner: () => this.toggleGunner(),
      leave: () => this.leaveFlight(),
      drop: () => this.letGo(),
      pickStore: (id) => this.pickStore(id),
      salvo: () => this.toggleSalvo(),
      lock: () => this.cycleLock(),
      missile: () => this.fireLockedMissile(),
      chaff: () => this.dropChaff(),
      bombCam: () => this.toggleShellCam(),
      brakes: () => this.toggleBrakes(),
      hover: () => this.toggleHover(),
      move: (kind) => this.flyMove(kind),
      walk: () => this.enterCabin(),
    });
    // The shell camera, beside the target plate: ride the rounds this ship is
    // firing.
    this.hud.bindShellCam(() => this.toggleShellCam());
    this.hud.bindMissiles?.({
      fire: (k) => this.fireMissile(k),
      next: () => this.nextMissileTarget(),
      ride: (id) => this.rideMissile(id),
      aegis: () => this.toggleAegis(),
      target: (id) => {
        // A ship tapped on the scope: riding a missile, that one is laid on
        // her; otherwise the next one is.
        const m = this.watching?.kind === 'missile'
          ? (this.missilesNow || []).find((q) => q.i === this.watching.id) : null;
        if (m) {
          this.net.send({ t: 'mslt', ship: this.conned(), i: m.i, tg: id });
          m.tg = id;
        } else this.mslTarget = id;
        audio.click();
      },
    });
    // And the speed key beside it: how many times faster than life the battle
    // runs. The battle service says what it is running at, and the key shows
    // that rather than what was last asked for.
    this.timeScale = 1;
    this.hud.setTimeWarp?.(1);
    this.hud.bindTimeWarp?.(() => this.cycleWarp());
    // And the slow key beside that: three quarters, half and a quarter of life.
    this.hud.bindTimeSlow?.(() => this.cycleSlow());
    // And AI Control: off, the captain has both lines to himself. Only in a
    // battle of his own -- not a multiplayer one, a director's or a replay --
    // and the battle service has the last word (see 'aiCtl' in room.js).
    this.aiMode = 'on';
    this.aiShown = !mp && !director && !replay;
    // Multiplayer: the plot orders only our own side's units into an attack.
    this.mp = !!mp;
    this.hud.setAiControl?.('on', this.aiShown);
    this.hud.bindAiControl?.(() => this.toggleAi());
    this.hud.onToggleMap = () => this.toggleMap();
    // Fleets and squadrons, formed off the plot.
    this.hud.bindGrouping?.({
      toggle: () => this.toggleGrouping(),
      form: () => this.sendGroup(false),
      split: () => this.sendGroup(true),
    });
    // And attacks, ordered off the same plot: see toggleAttack.
    this.hud.bindAttack?.({
      toggle: () => this.toggleAttack(),
      cease: () => this.sendAttack(null),
    });
    // The page's own buttons outlive the battle: what is put on them here
    // comes off again in dispose, all at once.
    this.abort = new AbortController();
    const mine = { signal: this.abort.signal };
    document.getElementById('watch-back')?.addEventListener('click', () => this.cameraHome(), mine);
    // Fighter escort for the heavy squadron under the camera: see toggleEscort.
    document.getElementById('watch-escort')?.addEventListener('click', () => this.toggleEscort(), mine);
    document.getElementById('free-cam')?.addEventListener('click', () => this.freeCamera(), mine);
    document.getElementById('gun-leave')?.addEventListener('click', () => this.manGun(null), mine);
    // The battery ashore in hand, if any: see takeBattery.
    this.commandBat = null;
    // And the soldier, if any: see troops.js.
    this.bindTroops(mine);
    this.bindImmersion();
    document.getElementById('bat-leave')?.addEventListener('click', () => this.leaveBattery(), mine);
    // A gunship's sight: its trigger is held, its glass stepped, and the
    // key on the flying screen goes into it.
    {
      const fire = document.getElementById('gs-fire');
      onHold(fire, () => { this.gsFireHeld = true; }, () => { this.gsFireHeld = false; }, mine);
      document.getElementById('gs-leave')?.addEventListener('click', () => this.closeGunSight(), mine);
      document.getElementById('gs-zoom')?.addEventListener('click', () => this.gunSightZoom(0), mine);
      document.getElementById('gs-take')?.addEventListener('click', () => this.openGunSight(), mine);
    }
    document.getElementById('bat-fire')?.addEventListener('pointerdown', (e) => {
      e.preventDefault();
      this.fireBattery();
    }, mine);
    // The penetration camera, over the whole battle screen.
    {
      const host = document.getElementById('screen-battle');
      this.penCam = host && typeof document !== 'undefined'
        ? new PenCam(host, (id) => this.scene.shipViews.get(id)) : null;
    }
    // Her searchlights: the plan on the panel, and the two keys behind one.
    this.hud.onLampPlan = () => this.lampPanel();
    this.hud.onLampPick = (k) => this.enterLamp(k);
    document.getElementById('lamp-switch')?.addEventListener('click', () => this.switchLamp(), mine);
    document.getElementById('lamp-leave')?.addEventListener('click', () => this.leaveLamp(), mine);
    // The human view: a pin in her plan, and you on your own two feet there.
    this.man = null;
    // Aboard one of the heavies, on foot: see enterCabin.
    this.cabin = null;
    this.hud.onHumanPlan = () => this.humanPanel();
    this.hud.onHumanDeploy = (x, z) => this.deployMan(x, z);
    this.hud.onHumanBridge = () => this.deployBridge();
    this.hud.onHumanAshore = (where) => this.deployAshore(where);
    this.hud.bindHumanStick(() => { this.jumpAsked = true; });
    onTap(document.getElementById('human-leave'), () => (this.cabin ? this.leaveCabin() : this.leaveMan()), mine);
    const fireKey = document.getElementById('gun-fire');
    if (fireKey) {
      fireKey.addEventListener('pointerdown', (e) => { e.preventDefault(); this.pullTrigger(); }, mine);
      fireKey.addEventListener('click', (e) => e.preventDefault(), mine);
    }
    document.getElementById('watch-swap')?.addEventListener('click', () => {
      if (!this.watching) return;
      this.watchPov = !this.watchPov;
      this.hud.setWatchBanner(this.watching, this.watchPov);
      audio.click();
    }, mine);

    this.raycaster = new THREE.Raycaster();
    this.seaPlane = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0);

    this.bindNet();
    this.bindInput();
    audio.startAmbience();

    // A staged battle's director, or a replay: nobody aboard anything. He is
    // a captain whose ship was never there -- every control that would con
    // her is taken away by `sunk` -- with the director's bar in place of the
    // conning keys. See director.js.
    if (director) {
      this.sunk = true;
      this.flag = null;
      this.selected = -1;
      this.hud.setSelected(-1);
      this.camDistance = 1400;
      this.director = new Director(this, { stage, replay, title });
    }
  }

  // ---------------------------------------------------------------- net ----

  bindNet() {
    this.off = [
      this.net.on('snap', (s) => this.onSnapshot(s)),
      this.net.on('ev', (m) => this.onEvents(m.ev)),
      // A ship's damage book, whole, asked for because this screen's was short.
      this.net.on('dlog', (m) => { if (m && m.rows) this.hitBook.fill(m.ship, m.rows); }),
      this.net.on('roster', (m) => { this.roster = m.roster; m.roster.forEach((r) => this.names.set(r.id, r.name)); }),
      this.net.on('result', (m) => this.onResult(m)),
      this.net.on('warp', (m) => this.onWarp(m.s)),
      this.net.on('aiCtl', (m) => this.onAiControl(m.on, m.mode)),
      // The simulation refusing a drop. She is still carrying it, so the key
      // comes back live and the pilot is told why nothing happened rather than
      // being left pressing a dead button.
      this.net.on('nodrop', (m) => {
        const f = this.flight;
        if (!f || f.id !== m.i) return;
        f.asked = 0;
        this.hud.alert(f.load?.alcm ? 'Lock lost, no missile away'
          : f.hog ? 'Nothing away, no target for it, or nothing left' : 'She could not drop, press home');
      }),
      // A missile off her rail that did not go: the simulation says why, and
      // the count goes back to what the wire says.
      this.net.on('nochaff', (m) => {
        const f = this.flight;
        if (!f || f.id !== m.i) return;
        f.chaffHeld = 0;
        this.hud.alert(f.chaff > 0 ? 'Dispenser reloading' : 'No chaff left');
      }),
      this.net.on('nomsl', (m) => {
        const f = this.flight;
        if (!f || f.id !== m.i) return;
        f.rackHeld = 0;
        this.hud.alert(NOMSL[m.why] || 'Missile did not go');
      }),
      // A launch ordered while the last one is still going off her deck: it
      // goes when that one is up, and the key does nothing till then.
      this.net.on('nostrike', (m) => {
        this.hud.alert(m && m.why === 'launching' ? 'Deck busy, a launch is still going off'
          : 'Deck not ready to launch');
      }),
      // And the racks refusing. Either there is nothing left in the stowage or
      // the party has not finished reloading, and a captain who pressed the
      // key and saw nothing go over the stern is entitled to be told which.
      // Monster One, saying why not.
      this.net.on('nomo', (m) => {
        const why = { cooling: 'not ready yet', busy: 'busy', none: m?.a === 'crush' ? 'nothing in her hands' : 'nothing in reach', close: 'too close',
          far: 'out of reach, close in first', ashore: 'not on land',
          bad: 'cannot', dead: 'cannot' }[m?.why] || 'cannot';
        const what = { breath: 'Atomic breath', tail: 'Tail', grab: 'Grab', throw: 'Throw', pose: 'Posture', roar: 'Roar', bite: 'Bite', crush: 'Crush', mark: 'Mark', gnaw: 'Gnaw', spit: 'Throw' }[m?.a] || 'Order';
        this.hud.alert(`${what}: ${why}`);
      }),
      // A Kaiten gone off her deck at our word: ride it in and steer it.
      this.net.on('kaitenGo', (m) => { if (m && m.i) this.rideKaiten(m.i); }),
      this.net.on('nokaiten', (m) => {
        this.hud.alert(m && m.why === 'empty' ? 'No Kaiten left on deck'
          : m && m.why === 'busy' ? 'Kaiten still going over the side' : 'Cannot launch a Kaiten');
      }),
      // A heavy squadron's call for fighters, answered.
      this.net.on('escorted', (m) => {
        if (!m) return;
        if (m.ok) this.hud.alert(m.on ? 'Escort called · fighters launching' : 'Escort stood down');
        else this.hud.alert(m.why === 'nocarrier' ? 'No carrier with fighters to send an escort'
          : 'Squadron not available');
        if (!m.ok) this.escortAsked = null;
        this.paintEscort();
      }),
      // An attack ordered off the plot, and how many took it.
      this.net.on('attacked', (m) => {
        if (m.cease) this.hud.alert(m.n ? 'Ceased · back to their own officers' : 'Nothing to cease');
        else this.hud.alert(m.n ? `Attacking · ${m.n} ${m.n === 1 ? 'unit' : 'units'} on it`
          : 'None of those can attack that');
      }),
      // A fleet or a squadron formed, or broken up, off the plot.
      this.net.on('grouped', (m) => {
        const what = m.k === 'ship' ? 'Fleet' : 'Squadron';
        this.hud.alert(m.split ? `${what} split up` : m.g ? `${what} formed`
          : `Pick two or more of your own ${m.k === 'ship' ? 'ships' : 'aircraft'}`);
      }),
      // A battery refusing: somebody else has its guns, or the pin was put
      // further off than the mortar can throw.
      this.net.on('nobat', (m) => {
        this.hud.alert(m && m.why === 'range' ? 'Out of the battery\'s range'
          : 'Somebody else has those guns');
        if (m && m.why === 'taken' && this.commandBat && this.commandBat.id === m.i) this.leaveBattery(true, false);
      }),
      // A soldier somebody else already has.
      this.net.on('nosol', (m) => {
        this.hud.alert('Somebody else has that man');
        if (this.troop && m && this.troop.id === m.i) this.leaveSoldier(true, false);
      }),
      this.net.on('nodc', () => {
        const own = this.ownSnap;
        this.hud.alert(own && own.dcl <= 0 ? 'Depth charge stowage empty'
          : 'Racks still reloading');
      }),
    ];
  }

  /** Press the speed key: one, two, three, four, five times as fast, and round again. */
  cycleWarp() {
    const k = this.timeScale || 1;
    // Out of slow motion it goes back to life first.
    const next = k < 1 ? 1 : k >= MAX_WARP ? 1 : k + 1;
    this.net.send({ t: 'warp', s: next });
    audio.click();
  }

  /**
   * Press the AI Control key: round from on, to off for the ships only (they
   * go where they are sent; everything else fights itself), to off completely
   * (nothing acts unless it is ordered), and back on.
   */
  toggleAi() {
    if (!this.aiShown) return;
    const next = { on: 'ships', ships: 'all', all: 'on' }[this.aiMode] || 'on';
    this.aiAsked = next;
    this.net.send({ t: 'aiCtl', mode: next, on: next === 'on' });
    audio.click();
  }

  /** The battle service saying which AI Control setting the battle is on. */
  onAiControl(on, mode) {
    const was = this.aiMode;
    this.aiMode = mode === 'ships' || mode === 'all' ? mode : on === 0 || on === false ? 'ships' : 'on';
    const asked = this.aiAsked;
    this.aiAsked = undefined;
    this.hud.setAiControl?.(this.aiMode, this.aiShown);
    // Answered for somebody else's battle: nobody here asked.
    if (asked === undefined || !this.aiShown) return;
    if (asked !== 'on' && this.aiMode === 'on') this.hud.alert('AI Control cannot be turned off in this battle');
    else if (was !== this.aiMode) {
      this.hud.alert(this.aiMode === 'on' ? 'AI Control on: everything fights itself again'
        : this.aiMode === 'ships' ? 'AI Control off for ships: every ship goes only where you send her'
          : 'AI Control off completely: nothing acts unless you order it');
    }
  }

  /** Press the slow key: three quarters, half, a quarter of life, and back to life. */
  cycleSlow() {
    const k = this.timeScale || 1;
    const at = SLOW_WARPS.indexOf(k);
    const next = at < 0 ? SLOW_WARPS[0] : at === SLOW_WARPS.length - 1 ? 1 : SLOW_WARPS[at + 1];
    this.net.send({ t: 'warp', s: next });
    audio.click();
  }

  /**
   * The battle running at a new rate. The clock the picture is drawn on is
   * told at once rather than left to find out over the next few seconds of
   * snapshots: measured, it lagged the change and the whole sea was held back
   * and then thrown forward to catch up.
   */
  onWarp(s) {
    // A director runs it slow and stops it; a captain hurries it along or
    // watches it in slow motion, but never stops it.
    // Stopped is kept as a crawl rather than nought, because a great deal of
    // the clock divides by it and reads nought as "not set".
    const asked = Number(s);
    const k = this.director
      ? Math.max(PAUSED, clamp(asked || 0, 0, MAX_WARP))
      : SLOW_WARPS.includes(asked) ? asked : clamp(Math.round(asked || 1), 1, MAX_WARP);
    this.director?.heard(k > PAUSED ? k : 0);
    if (k === this.timeScale) return;
    this.timeScale = k;
    const pts = this.clockPts;
    if (pts && pts.length) pts.splice(0, pts.length - 1);
    this.clockRate = k;
    this.hud.setTimeWarp?.(k);
  }

  onSnapshot(snap) {
    const now = performance.now() / 1000;
    // When, on the server's own clock, this is a picture of. The tick, not the
    // moment it happened to arrive: the battle service steps on a timer that
    // runs late whenever the machine is busy, catches up two or three steps at
    // a time, and sends a snapshot only on an even tick -- so snapshots arrive
    // bunched and gapped, and interpolating on arrival time ran every ship on
    // the sea fast, slow and stopped by turns, ten times a second. On the tick
    // the positions are exactly as far apart as the time between them.
    const st = Number.isFinite(snap.tick) ? snap.tick * DT : (snap.time || 0);
    const newest = this.snapshots[this.snapshots.length - 1];
    this.noteLateness(now, st);
    // A clock that has gone backwards is a new battle on the same screen.
    if (newest && st < newest.st - 1) {
      this.snapshots = [];
      this.clockPts = [];
      this.clockRate = 1;
      this.clockOff = null;
      this.renderST = null;
      this.ownST = null;
      this.ownTrack = [];
      this.shellFlight.clear();
    }
    this.shellFlight.read(snap.shells, st, this.renderST ?? st);
    this.snapshots.push({ ...snap, at: now, st });
    while (this.snapshots.length > 12) this.snapshots.shift();
    this.paintEscort();
    // A director starts over the middle of the action, there being no bridge
    // of his own to start on.
    if (this.director && !this.roam && !this.watching && snap.ships.length) {
      let x = 0, z = 0;
      for (const q of snap.ships) { x += q.x; z += q.z; }
      this.roam = { x: x / snap.ships.length, z: z / snap.ships.length };
    }
    this.serverTime = snap.time;
    this.syncClock(now, st);

    // Her damage book, if this screen has missed any of it: on coming in, on
    // taking over another ship, or a message lost on the way.
    for (const q of snap.ships) {
      if ((q.i === this.shipId || q.i === this.watching) && this.hitBook.wants(q.i, q.lg || 0, now)) this.net.send({ t: 'dlog', ship: q.i });
    }
    // Who is lying alongside a quay, or on the way in: the dock key is
    // "dock" or "cast off" by it.
    this.docked = new Map(snap.ships.filter((q) => q.dk).map((q) => [q.i, q.dk]));
    const own = snap.ships.find((s) => s.i === this.shipId);
    if (own) {
      const ls = this.localShip;
      // In harbour her own prediction lies still with her, and once she is
      // made fast her telegraph is rung down to stop: the next order rung up
      // on it is what casts her off.
      const dk = own.dk || 0;
      if (dk === 2 && (ls.dockSt || 0) !== 2) { ls.notch = 1; this.hud.setNotch?.(1); }
      ls.dockSt = dk;
      // (On the tugs, in or out, she lies still under her own prediction:
      // they move her, not her engines.)
      ls.dock = dk === 2 ? { st: 'moored' } : dk === 3 ? { st: 'off' } : dk === 4 ? { st: 'tugs' } : dk === 1 ? { st: 'approach' }
        : dk === 5 ? { st: 'off', leg: 1 } : null;
      // (Under way in harbour, the same engines and the same wheel as hers.)
      if (ls.dock && own.dp) { ls.dock.pace = own.dp[0]; ls.dock.twist = own.dp[1]; ls.dock.wheel = own.dp[2]; }
      // An order given to her fleet from another ship of it: her helm and her
      // telegraph take it up, or her own prediction would steer against it.
      if ((own.fq || 0) !== (this.fleetSeq || 0)) {
        this.fleetSeq = own.fq || 0;
        if (typeof own.notch === 'number') ls.notch = own.notch;
        this.wayX = own.wx ?? null;
        this.wayZ = own.wz ?? null;
      }
      // Authority wins, but by being eased into rather than snapped to.
      this.correctOwn(own, st);
      ls.hp = own.hp;
      ls.alive = !!own.a;
      ls.fires = own.f; ls.flooding = own.fl;
      // A piece of her gone: her own prediction loses what went with it --
      // her screws, her machinery, her rudder -- as the battle does.
      if (own.ct && !ls.cut) {
        ls.cut = { at: own.ct[0], keep: own.ct[1] };
        for (const k of cutLoses(own.ct[0], own.ct[1])) ls.sections[k].lost = true;
      }
      // Going down: her own prediction slows her as the battle does.
      ls.sinking = Number.isFinite(own.sn) ? { t: own.sn, T: 1 } : null;
      if (own.cd) own.cd.forEach((cd, i) => { if (ls.turrets[i]) ls.turrets[i].cooldown = cd; });
      if (own.dis) own.dis.forEach((d, i) => { if (ls.turrets[i]) ls.turrets[i].disabled = d ? 1 : 0; });
      if (own.tp) own.tp.forEach((cd, i) => { if (ls.torpMounts[i]) ls.torpMounts[i].cooldown = cd; });
      own.maxHp = this.cls.hp;
      if (!own.a && !this.sunk) this.onOwnSunk();
      this.ownSnap = own;
    }
  }

  /**
   * Keep track of the server's clock: where it is, and how fast it runs.
   *
   * It does not always run at one second a second. The battle a standalone
   * page hosts in its own tab steps on a timer that the drawing starves: on a
   * slow machine it gets through a second of battle in two or three seconds,
   * and it drops time outright whenever the tab stalls. The picture used to be
   * drawn on our own clock less a fixed offset, so it ran on ahead of every
   * snapshot there was, held, and was then thrown back a second at a time when
   * the offset was put right -- every ship on the sea sailing backwards -- and
   * our own hull, predicted at a second a second, was dragged back onto a
   * server that had not got that far.
   *
   * So the rate is measured, off the snapshots of the last few seconds, and
   * the server's clock is read at any moment as the best of what the recent
   * snapshots say: each one's time, carried on at that rate for as long as it
   * has been here. One that came late says less than one that did not, so the
   * best is the latest reading, the same way the earliest arrival was before.
   */
  syncClock(now, st) {
    const pts = this.clockPts || (this.clockPts = []);
    pts.push({ at: now, st });
    while (pts.length > 2 && pts[0].at < now - CLOCK_WINDOW) pts.shift();
    const first = pts[0];
    const span = now - first.at;
    if (span > 0.5) {
      const r = clamp((st - first.st) / span, 0.05, Math.max(1.5, (this.timeScale || 1) * 1.25));
      this.clockRate = (this.clockRate ?? 1) + (r - (this.clockRate ?? 1)) * 0.2;
    }
    // Still kept for anything that wants the plain offset.
    this.clockOff = now - this.serverNow(now);
  }

  /**
   * How late snapshots are arriving, over a real network.
   *
   * Fifteen a second off a server across the internet, to a phone, do not come
   * evenly: a cell connection holds them for a quarter of a second and hands
   * over three at once. Drawn a fixed 0.15 s behind, the picture ran out of
   * snapshots in every such gap -- ships stopped, then were carried on past the
   * last one and put back when the late ones came in. So the delay is the
   * worst lateness of the last few seconds, and falls back slowly once the
   * connection steadies. A battle in this tab never waits on a network, and
   * keeps the fixed delay.
   */
  noteLateness(now, st) {
    if (this.net?.local) return;
    const est = this.serverNow(now);
    const late = est === null ? 0 : Math.max(0, est - st) / (this.timeScale || 1);
    const was = this.lateness || 0;
    const since = Math.max(0, now - (this.latenessAt || now));
    this.latenessAt = now;
    this.lateness = Math.max(Math.min(late, 1), was * Math.exp(-since / 6));
  }

  /** How far behind the server everybody else is drawn, in real seconds. */
  interpDelay() {
    return clamp(0.1 + (this.lateness || 0) * 1.2, INTERP_DELAY, 0.8);
  }

  /** The server's clock, at a moment on ours. See syncClock. */
  serverNow(now) {
    const pts = this.clockPts;
    if (!pts || !pts.length) return null;
    const rate = this.clockRate ?? 1;
    let best = -Infinity;
    for (const p of pts) best = Math.max(best, p.st + (now - p.at) * rate);
    // Never further past the newest snapshot than a ship is carried on past one.
    // Both in the server's seconds, so run fast they stretch with it: the
    // snapshots come no oftener, and each one is that much more battle apart.
    const k = this.timeScale || 1;
    return Math.min(best, pts[pts.length - 1].st + (EXTRAPOLATE + this.interpDelay()) * k);
  }

  /**
   * The moment on the server's clock the picture is drawn at, this frame.
   *
   * Run at the server's rate and pulled gently toward where it ought to be,
   * rather than set from the newest snapshot: a clock that jumped every time
   * a packet came in would put the jump into every ship on the screen. And it
   * never goes back. A ship drawn a little slow for a moment is a ship; one
   * drawn sailing astern is a glitch. Only a picture more than a second behind
   * is jumped, and only forward.
   */
  stepRenderClock(now = performance.now() / 1000) {
    const est = this.serverNow(now);
    if (est === null) return this.renderST;
    const want = est - this.interpDelay() * (this.timeScale || 1);
    // Real time, not the frame's capped step: on a slow machine the capped
    // step runs short and the picture would fall steadily behind.
    const step = Math.min(0.5, Math.max(0, now - this.renderAt));
    this.renderAt = now;
    if (this.renderST === null || want - this.renderST > (this.timeScale || 1)) {
      this.renderST = want;
    } else {
      const was = this.renderST;
      let next = was + step * (this.clockRate ?? 1);
      next += (want - next) * Math.min(1, step * 2);
      this.renderST = Math.max(was, next);
    }
    return this.renderST;
  }

  /**
   * How far, on the server's clock, our own hull is to be predicted on this
   * frame -- the same pacing as the picture, without the delay: she is drawn
   * where the server has her now. On a server running at half speed she is
   * sailed at half speed, rather than run on ahead of it and pulled back.
   */
  stepOwnClock(now, dt) {
    const est = this.serverNow(now);
    if (est === null) { this.ownAtWall = now; return dt; }
    const step = Math.min(0.5, Math.max(0, now - (this.ownAtWall || now)));
    this.ownAtWall = now;
    if (this.ownST === null || this.ownST === undefined
      || Math.abs(est - this.ownST) > (this.timeScale || 1)) {
      this.ownST = est;
      return Math.min(dt, step * (this.clockRate ?? 1));
    }
    const was = this.ownST;
    let next = was + step * (this.clockRate ?? 1);
    next += (est - next) * Math.min(1, step * 2);
    this.ownST = Math.max(was, next);
    return this.ownST - was;
  }

  /**
   * The two snapshots either side of a moment on the server's clock, how far
   * between them it falls, and -- past the newest -- how far beyond it.
   */
  snapshotPair(renderTime) {
    const snaps = this.snapshots;
    let a = null, b = null;
    for (let i = snaps.length - 1; i >= 0; i--) {
      if (snaps[i].st <= renderTime) { a = snaps[i]; b = snaps[i + 1] || null; break; }
    }
    // Older than anything held: hold at the oldest, toward the next.
    if (!a) { a = snaps[0] || null; b = snaps[1] || null; }
    if (!a) return null;
    const t = b ? clamp((renderTime - a.st) / Math.max(0.0001, b.st - a.st), 0, 1) : 0;
    // Past the newest snapshot there is nothing to interpolate toward, and a
    // ship held there until the next one lands stops dead and then jumps.
    // She is carried on along her heading at her speed instead, for a short
    // while -- which is where she will turn out to have been, near enough, so
    // when the next snapshot comes in she is already there.
    const ahead = b ? 0 : clamp(renderTime - a.st, 0, EXTRAPOLATE * (this.timeScale || 1));
    return { a, b, t, ahead };
  }

  /**
   * Take up a frame's worth of the last correction, and note where our own
   * hull has got to for the next snapshot to be held up against.
   */
  /**
   * Monster One, for a frame: where the battle has her, how she is going
   * about and what she is doing, off her wire; her rig does the rest (see
   * render/monster.js). A stand-in hull, before her model is in, is only
   * put where she is.
   */
  driveMonster(view, s, a, x, z, h, speed, isSelf, dt, heard) {
    const rig = view.group.userData.monster;
    const w = readMonsterWire(s.mo) || {};
    const sea = this.scene.ocean.attitude(x, z, h, 60, 30);
    view.group.rotation.set(0, h, 0, 'YXZ');
    // What is under her feet: the sea bed, or the land she is walking on --
    // her feet are put down on it, and on land the swell is nothing to her.
    const world = this.scene?.world || this.world;
    let ground = -1e3;
    if (world) {
      const fx = Math.sin(h) * 8, fz = Math.cos(h) * 8;
      ground = Math.max(groundHeight(world, x + fx, z + fz), groundHeight(world, x - fx, z - fz));
    }
    const wet = clamp((-ground - 4) / 30, 0, 1);
    // She swims in the sea, not on it: the swell lifts her a little.
    view.group.position.set(x, (sea.heave || 0) * 0.35 * wet, z);
    view.marker.visible = !isSelf && this.camMode === 'tactical';
    if (!rig) { view.group.visible = !!s.a; return; }
    rig.driven = true;
    // A Monster One in the battle: the switches for her breath, on either
    // side, where he can reach them.
    if (s.a) this.monsterRules();
    // How fast she is swinging, off how her heading moves.
    const yr = view.monsterH == null || dt <= 0 ? 0 : angleDelta(view.monsterH, h) / dt;
    view.monsterH = h;
    view.monsterYaw = (view.monsterYaw || 0) + (clamp(yr, -0.5, 0.5) - (view.monsterYaw || 0)) * (1 - Math.exp(-dt / 0.4));
    // Dead: her last roar and her going over and down, timed on this screen.
    if (!s.a) view.monsterDie = (view.monsterDie || 0) + dt;
    view.group.updateMatrixWorld(true);
    const toLocal = (wx, wy, wz) => view.group.worldToLocal(new THREE.Vector3(wx, wy, wz));
    // Into the hillside, where an island stopped it short (see stepCharge).
    const beamTo = w.beam && !w.beam.up
      ? toLocal(w.beam.x, Math.max(6, world ? groundHeight(world, w.beam.x, w.beam.z) : 0), w.beam.z) : null;
    // What she looks at: where her breath is going, or the nearest enemy
    // ship in sight of her.
    let look = beamTo;
    if (!look && s.a) {
      let best = null, bd = 2500;
      for (const q of a.ships) {
        if (!q.a || q.tm === s.tm || q.i === s.i) continue;
        const d = Math.hypot(q.x - x, q.z - z);
        if (d < bd) { bd = d; best = q; }
      }
      if (best) look = toLocal(best.x, 15, best.z);
    }
    // How far into what she is doing, run on this screen's own clock: the
    // wire has it in tenths and only as often as a snapshot comes, and a
    // throw stepped along like that judders. Kept to the wire's, pulled
    // gently back toward it, and started afresh with each new act.
    if (view.moAct !== w.act || Math.abs((view.moActT ?? 0) - (w.actT || 0)) > 0.35) {
      view.moAct = w.act;
      view.moActT = w.actT || 0;
    } else {
      view.moActT += dt;
      view.moActT += ((w.actT || 0) - view.moActT) * (1 - Math.exp(-dt / 0.5));
    }
    // Where her jaws and her free hand go into the ship she is at: points on
    // its hull, worked out here so they are put into it and not short of it.
    const reach = s.a ? this.monsterReach(s, w, x, z, h, a.ships, rig) : null;
    rig.update(dt, {
      reach,
      pose: s.a ? w.pose : 'swim',
      speed: Math.abs(speed || 0),
      yawRate: view.monsterYaw,
      act: s.a ? w.act : 'die',
      actT: s.a ? view.moActT : view.monsterDie,
      side: w.side,
      charge: w.charge,
      glow: w.glow,
      look,
      beamTo: w.act === 'fire' && !w.beam?.up ? beamTo : null,
      // Her breath from below: the glow under the ship while she gathers it,
      // the beam straight up through her when it goes.
      column: s.a && w.beam?.up ? { x: w.beam.x, z: w.beam.z, charge: w.charge, firing: w.act === 'fire' && w.beam.live ? 1 : 0 } : null,
      holding: !!w.holdId || !!w.lump,
      pinned: !!w.pin,
      // Where her head is turned for her jaws: her own captain's as he moves
      // it, everybody else's off the wire.
      aim: s.i === this.conned() && this.moAim ? this.moAim : w.aim,
      ground,
    });
    // Gone under, she is not drawn.
    view.group.visible = !s.un && !(!s.a && view.monsterDie > 45);
    // What she has of the works ashore, in her hands.
    this.monsterLump(view, s.a ? w.lump : null, rig, h);
    // Her wake: swimming on the surface she throws one; down, or standing
    // in the water, she does not.
    if (s.a && w.pose === 'swim' && ground < -20 && Math.abs(speed) > 1) view.wake.update(dt, x, z, h, speed);
    else view.wake.stop(dt);
    if (view.group.visible) {
      heard.push({ id: s.i, x, z, load: clamp(Math.abs(speed) / 14, 0, 1), len: 120, sub: true,
        depth: w.pose === 'deep' ? 40 : 0, alive: !!s.a, sinking: !s.a });
    }
    // Her own ability bar, when she is the one being conned, and the ships
    // marked for her breath ringed on the plot.
    if (isSelf || s.i === this.conned()) {
      this.monsterBar().update(w, s);
      this.moMarks = w.marks || [];
      this.hud.setBreathMarks?.(s.a ? this.moMarks : null);
    }
  }

  /**
   * A building, a piece of one or a slab of sea wall in Monster One's hands:
   * made when she takes hold of it (and again when a bite has taken some of
   * it), carried where her hands are, and turned as she turns.
   */
  monsterLump(view, L, rig, h) {
    const key = L ? `${L.k}${L.id}:${L.whole ? 1 : 0}:${L.h}` : '';
    if (view.lumpKey !== key) {
      if (view.lumpMesh) {
        view.lumpMesh.parent?.remove(view.lumpMesh);
        view.lumpMesh.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
      }
      view.lumpMesh = null;
      const same = L && view.lumpKey && view.lumpKey.startsWith(`${L.k}${L.id}:`);
      view.lumpKey = key;
      const works = this.scene.worksView;
      if (L && works) {
        try { view.lumpMesh = works.lumpMesh(L); } catch (e) { console.warn('Steel Currents: lump', e); }
        if (view.lumpMesh) this.scene.scene.add(view.lumpMesh);
        // Taken up as it stood, and turned with her from then on.
        if (!same) view.lumpTurn = h;
      }
    }
    const M = view.lumpMesh;
    if (!M) return;
    // (Not for a moment after it has left her hands, while the wire catches up.)
    M.visible = view.group.visible && !(view.lumpHide > performance.now());
    const p = rig.gripPoint(new THREE.Vector3());
    // Hung from between her hands by its middle, a little below them.
    M.position.set(p.x, p.y - L.h * 0.15, p.z);
    M.rotation.set(0, angleDelta(view.lumpTurn ?? h, h), 0);
  }

  /** What Monster One has thrown of the works, on its way: on this screen's own clock, off the throw. */
  stepMonsterLumps(dt) {
    const list = this.moFlights;
    if (!list || !list.length) return;
    for (let k = list.length - 1; k >= 0; k--) {
      const f = list[k];
      f.t += dt;
      const u = clamp(f.t / f.T, 0, 1);
      f.mesh.position.set(f.x0 + (f.x1 - f.x0) * u, f.y0 * (1 - u) + f.y1 * u + 4 * f.h * u * (1 - u), f.z0 + (f.z1 - f.z0) * u);
      f.mesh.rotation.set(f.spin * f.t * 0.8, f.turn, f.spin * f.t * 0.35);
      if (f.t > f.T + 0.6) this.dropMonsterLump(f.i);
    }
  }

  dropMonsterLump(i) {
    const list = this.moFlights || [];
    const k = list.findIndex((q) => q.i === i);
    if (k < 0) return null;
    const f = list[k];
    list.splice(k, 1);
    f.mesh.parent?.remove(f.mesh);
    f.mesh.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
    return f;
  }

  /**
   * Monster One's keys: F (or Space) her breath, U her breath from below
   * (under a ship and up through her), T her tail, G to take hold
   * of the ship in front of her or throw the one she has, C to crush it, B to
   * bite, X down / up / standing, R to roar, ` (backquote) to fold her bar away. True when the key was hers.
   */
  monsterKey(code) {
    const pose = readMonsterWire(this.shownShip()?.mo)?.pose || 'swim';
    switch (code) {
      case 'KeyF': case 'Space': this.monsterOrder({ a: 'breath' }); return true;
      case 'KeyU': this.monsterOrder({ a: 'under' }); return true;
      case 'KeyT': this.monsterOrder({ a: 'tail' }); return true;
      case 'KeyG': this.monsterOrder({ a: 'grab' }); return true;
      case 'KeyX': this.monsterOrder({ a: 'pose', pose: { deep: 'swim', swim: 'stand', stand: 'deep' }[pose] }); return true;
      case 'KeyR': this.monsterOrder({ a: 'roar' }); return true;
      case 'KeyB': this.monsterOrder({ a: 'bite' }); return true;
      case 'KeyC': this.monsterOrder({ a: 'crush' }); return true;
      case 'Backquote': this.monsterBar().toggleHidden(); return true;
      default: return false;
    }
  }

  /** Her own controls: made the first time she is conned. */
  monsterBar() {
    if (!this.moBar) {
      this.moBar = new MonsterBar(document.body, (o) => this.monsterOrder(o), (x, y) => this.monsterAim(x, y));
    }
    return this.moBar;
  }

  /** An order to Monster One, from her bar or a key. */
  monsterOrder(o) {
    const ship = this.conned();
    if (o.a === 'breath' || o.a === 'under') {
      // At the ship picked off the plot, if an enemy is; at where the
      // captain is looking, if not.
      // Marked ships first (the Attack key), in the order marked.
      const snap = this.snapshots[this.snapshots.length - 1];
      // Her enemies, not his: a Monster One of the other side, conned off the
      // plot, breathes at his own ships.
      const side = snap?.ships?.find((q) => q.i === ship)?.tm ?? this.team;
      const marked = (this.moMarks || []).find((id) => snap?.ships?.some((q) => q.i === id && q.a));
      const sel = this.selected && this.selected !== ship ? snap?.ships?.find((q) => q.i === this.selected && q.a) : null;
      if (marked) o = { ...o, target: marked };
      else if (sel && sel.tm !== side) o = { ...o, target: sel.i };
      else {
        // Where the captain is looking -- and the enemy ship nearest that,
        // if there is one close to it, so a breath laid near a ship is laid
        // on her and not on the water beside her.
        const at = this.aimPoint;
        let best = null, bd = 1500;
        for (const q of snap?.ships || []) {
          if (!q.a || q.tm === side || getClass(q.c)?.monster) continue;
          const d = Math.hypot(q.x - at.x, q.z - at.z);
          if (d < bd) { bd = d; best = q; }
        }
        o = best ? { ...o, target: best.i } : { ...o, x: at.x, z: at.z };
      }
    }
    if (o.a === 'throw') o = { ...o, x: this.aimPoint.x, z: this.aimPoint.z };
    // Her head where her captain has turned it, before her jaws go in.
    if (o.a === 'bite') this.flushMonsterAim(true);
    this.net.send({ t: 'monster', ship, o });
    audio.click();
  }

  /**
   * Turn Monster One's head for her jaws: x -1 her left to 1 her right, y -1
   * low (at her waterline and under it) to 1 high (her upperworks). Sent no
   * more than ten times a second, and the last of a movement always.
   */
  monsterAim(x, y) {
    const a = this.moAim || (this.moAim = { x: 0, y: 0, sent: 0, sx: 0, sy: 0 });
    a.x = clamp(x, -1, 1);
    a.y = clamp(y, -1, 1);
    if (this.moBar) this.moBar.aimNow = a;
    this.flushMonsterAim();
  }

  flushMonsterAim(force = false) {
    const a = this.moAim;
    if (!a || (a.x === a.sx && a.y === a.sy)) return;
    const now = performance.now();
    if (!force && now - a.sent < 100) return;
    a.sent = now;
    a.sx = a.x; a.sy = a.y;
    this.net.send({ t: 'monster', ship: this.conned(), o: { a: 'head', hx: Math.round(a.x * 100) / 100, hy: Math.round(a.y * 100) / 100 } });
  }

  /**
   * Monster One's reach this frame: { mouth, hand: { side, p } }, world
   * points on the hull of the ship in her hands (or the one in front of her
   * jaws), where her captain's aim (or the wire's) puts them -- the same aim
   * the battle uses to say what is torn out. One hand holds a ship she has
   * lifted (rig.holdSide, +1 her left) and the other is the one that rips;
   * which is which is settled when she takes hold, by which side she is
   * aimed at then. Also leaves on the ship's view where her free hand is
   * going (view.ripLocal), for the way the ship hangs from the other.
   */
  monsterReach(s, w, x, z, h, ships, rig) {
    const aim = (s.i === this.conned() && this.moAim) ? this.moAim : (w.aim || { x: 0, y: 0 });
    let tv = null;
    // A piece of the town in her hands: her jaws go into the top of it.
    if (!w.holdId && w.lump) {
      rig.holdSide = 0; rig.holdFor = 0;
      if (w.act !== 'bite') return null;
      const p = rig.gripPoint(new THREE.Vector3());
      p.y += w.lump.h * 0.3;
      return { mouth: p };
    }
    if (w.holdId) tv = this.scene.shipViews.get(w.holdId);
    else if (w.act === 'bite') {
      const jx = x + Math.sin(h) * MONSTER.bite.head.stand, jz = z + Math.cos(h) * MONSTER.bite.head.stand;
      let bd = 140;
      for (const q of ships) {
        if (!q.a || q.i === s.i || getClass(q.c)?.monster) continue;
        const d = Math.hypot(q.x - jx, q.z - jz) - (getClass(q.c)?.hull.length || 0) / 2;
        if (d < bd) { bd = d; tv = this.scene.shipViews.get(q.i); }
      }
    }
    if (!w.holdId) { rig.holdSide = 0; rig.holdFor = 0; }
    else if (rig.holdFor !== w.holdId) {
      // Aimed off to her right: her right hand is the one that rips, and her
      // left holds. (Aim +x is her right; the rig's +x, and side +1, her left.)
      rig.holdSide = aim.x >= 0 ? 1 : -1;
      rig.holdFor = w.holdId;
    }
    if (!tv || !tv.group.parent) return null;
    const fx = Math.sin(h), fz = Math.cos(h), rx = -Math.cos(h), rz = Math.sin(h);
    const base = w.holdId ? rig.gripPoint(new THREE.Vector3())
      : new THREE.Vector3(x + fx * MONSTER.bite.head.stand, 0, z + fz * MONSTER.bite.head.stand);
    const spot = (span, jaws) => {
      tv.group.updateMatrixWorld(true);
      const L = tv.group.worldToLocal(new THREE.Vector3(base.x + rx * aim.x * span, base.y, base.z + rz * aim.x * span));
      const me = tv.group.worldToLocal(new THREE.Vector3(x, 10, z));
      const cls = tv.cls;
      const half = cls.hull.length / 2 * 0.88, beam = cls.hull.beam / 2;
      const fb = freeboardOf(cls);
      const side = me.x >= 0 ? 1 : -1;
      L.z = clamp(L.z, -half, half);
      L.y = aim.y >= 0 ? fb * 0.55 + aim.y * (fb * 0.45 + (jaws ? 5 : 0)) : fb * 0.55 + aim.y * (fb * 0.55 + cls.hull.draft * 0.35);
      L.x = side * beam * (jaws && L.y > fb + 1 ? 0.4 : 0.9);
      // Onto her plating there, if there is plating there.
      const near = tv.plating ? tv.plating.nearest(L.x, L.y, L.z, 10) : null;
      if (near) L.set(near[0], near[1], near[2]);
      return { local: L, world: tv.group.localToWorld(L.clone()) };
    };
    const out = {};
    if (w.act === 'bite') out.mouth = spot(MONSTER.bite.swing, true).world;
    if (w.holdId) {
      const r = spot(MONSTER.grab.rip, false);
      tv.ripLocal = r.local;
      // Held down: the hand on that side of her. Lifted: the one not holding.
      const side = w.pin ? (rig.group.worldToLocal(r.world.clone()).x >= 0 ? 1 : -1) : -(rig.holdSide || 1);
      out.hand = { side, p: r.world };
    }
    return out;
  }

  /**
   * An event that happened to a ship Monster One has up in her hand, or has
   * thrown: the battle has her where she floats, on the water, and it is
   * there that its bursts, fires and splashes would go off -- under the hull,
   * in the sea. Moved, in her own frame, to where she is drawn. A copy: the
   * event itself is left as it came (a replay goes over it again).
   */
  liftEvent(ev) {
    if (!ev || ev.lifted || !Number.isFinite(ev.x) || !Number.isFinite(ev.z)) return ev;
    const id = ev.victim || (ev.e && ev.e.startsWith('mo') ? ev.at : 0) || ev.ship;
    const view = id ? this.scene.shipViews.get(id) : null;
    const P = view && view.lifted ? view.liftPose : null;
    if (!P || !Number.isFinite(P.x) || !Number.isFinite(P.h)) return ev;
    const dx = ev.x - P.x, dz = ev.z - P.z;
    const lx = dx * Math.cos(P.h) - dz * Math.sin(P.h);
    const lz = dx * Math.sin(P.h) + dz * Math.cos(P.h);
    const w = view.group.localToWorld(new THREE.Vector3(lx, Number.isFinite(ev.y) ? ev.y : 4, lz));
    // (Marked, so an event held back and drawn later is not moved twice.)
    return { ...ev, x: w.x, y: w.y, z: w.z, lifted: 1 };
  }

  /** A point of a ship's own model (`lx`, `ly`, `lz`), out in the world where she is drawn; null if she is not. */
  pointOn(id, l) {
    const view = this.scene.shipViews.get(id);
    if (!view) return null;
    const p = view.group.localToWorld(new THREE.Vector3(l.lx, l.ly, l.lz));
    return Number.isFinite(p.x + p.y + p.z) ? p : null;
  }

  /**
   * Something that struck a ship, put on her where she is drawn. The battle
   * says where on her it met her steel, in her own frame (shared/hitbox.js):
   * put back out through her model that is the plating it struck, whatever
   * the sea has done with her on this screen, and wherever a moment's lag has
   * our own ship. Placed off the battle's world point it could go off a few
   * metres off her side.
   */
  strikeEvent(ev) {
    if (!ev || !Number.isFinite(ev.ly) || !Number.isFinite(ev.lx) || !Number.isFinite(ev.lz)) return ev;
    const p = this.pointOn(ev.victim ?? ev.ship, ev);
    return p ? { ...ev, x: p.x, y: p.y, z: p.z } : ev;
  }

  /** The settings' word on Monster One's breath, left to her own mind, to the battle. */
  sendMonsterRules() {
    const st = getSettings();
    this.net.send({ t: 'moAI', ally: st.moBreathAlly !== false, enemy: st.moBreathEnemy !== false });
  }

  /**
   * Two small switches at the side of the screen, shown while there is a
   * Monster One in the battle: whether his own side's and the enemy's, left
   * to their own minds, use their atomic breath. The same as the settings.
   */
  monsterRules() {
    if (this.moRules) return;
    const el = document.createElement('div');
    el.className = 'mo-rules';
    el.style.cssText = 'position:fixed;left:12px;top:92px;z-index:39;display:flex;flex-direction:column;gap:4px;'
      + 'font-size:0.72rem;user-select:none;-webkit-user-select:none;';
    const make = (key, label) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.style.cssText = 'padding:5px 9px;border-radius:9px;cursor:pointer;color:#dff6ff;text-align:left;'
        + 'background:rgba(6,14,24,0.72);border:1px solid rgba(88,214,255,0.35);font:inherit;touch-action:manipulation;';
      const show = () => {
        const on = getSettings()[key] !== false;
        b.textContent = `${label} breath: ${on ? 'ON' : 'OFF'}`;
        b.style.opacity = on ? '1' : '0.6';
        b.title = `Whether ${label.toLowerCase()} Monster One, left to her own mind, uses her atomic breath`;
      };
      b.addEventListener('pointerdown', (e) => e.stopPropagation());
      b.addEventListener('click', (e) => {
        e.stopPropagation();
        setSettings({ [key]: getSettings()[key] === false });
        show();
        this.sendMonsterRules();
        audio.click();
      });
      show();
      el.appendChild(b);
    };
    make('moBreathAlly', 'Allied M1');
    make('moBreathEnemy', 'Enemy M1');
    document.body.appendChild(el);
    this.moRules = el;
    // And the battle told again, now that he is surely in it.
    this.sendMonsterRules();
  }

  /** Whether a ship off the snapshot is Monster One. */
  isMonsterId(id) {
    const snap = this.snapshots[this.snapshots.length - 1];
    const q = snap?.ships?.find((s) => s.i === id);
    return !!(q && getClass(q.c)?.monster);
  }

  /** Is the ship being conned Monster One? */
  conningMonster() {
    const id = this.conned();
    // What the battle says she is, first: her own prediction can be another
    // hull's for a moment while the battle is being joined.
    const shown = this.shownShip();
    if (shown && shown.i === id && getClass(shown.c)?.monster) return true;
    const s = id === this.shipId ? { c: this.localShip.classId } : shown;
    return !!(s && getClass(s.c)?.monster);
  }

  /**
   * Ships in Monster One's hands: a small one carried in them, eased up into
   * them from where they closed on her; a big one held down where she lies.
   * Ships she has thrown: up in the air on the arc the battle has them on,
   * rolled over and back as they go, and, once down, into the water and back
   * up out of it in the same place. Everything here is drawn between the
   * snapshots either side of the moment on screen (`b`, `t`), and leaves her
   * hands where they were, so nothing about her jumps.
   */
  holdInHands(ships, dt, b = null, t = 0) {
    const at = new THREE.Vector3();
    for (const s of ships) {
      const view = this.scene.shipViews.get(s.i);
      if (!view) continue;
      const next = b ? b.ships.find((q) => q.i === s.i) : null;
      const g = view.group;
      // Up out of the water, in her hand or in the air: where the battle
      // puts anything that happens to her has to be moved up to where she
      // is drawn (see liftEvent).
      view.lifted = !!((s.hb && s.hl) || s.ly || s.fu != null);
      view.liftPose = view.lifted ? { x: s.x, z: s.z, h: s.h } : null;
      if (s.hb && s.hl) {
        const mv = this.scene.shipViews.get(s.hb);
        const rig = mv?.group.userData.monster;
        if (rig) {
          rig.gripPoint(at);
          const cls = getClass(s.c);
          // Where the hull sits in her hands once she has it up: her palms
          // under her keel, a little up from it.
          const rest = cls.hull.draft * 0.6;
          // Taken from where her hands closed on her and lifted with them:
          // at the moment they close the hull is wherever it was against
          // them (her palms on its rail, in the water), and it goes where
          // they go from then on -- what was between them and where it
          // rests in them taken up as she straightens with it, so it neither
          // floats up ahead of her hands nor sinks through them.
          // Held by where her hand closed on her (`hg`: along her and across
          // her, in her own frame), not by her middle: that point of her is
          // in her hand, and the rest of her stands out from it as she lay --
          // she is not turned about in it. She hangs from one hand (see
          // MonsterRig.gripPoint), and the end of her that hand is not under
          // sags: the end her free hand is working at goes down, and the
          // other comes up.
          const ga = s.hg ? s.hg[0] || 0 : 0, gc = s.hg ? s.hg[1] || 0 : 0;
          view.heldSway = (view.heldSway || 0) + dt;
          const k0 = view.carryK || 0;
          const kk = k0 * k0 * (3 - 2 * k0);
          // A gentle sway in her hand: rolled no further than keeps her
          // masts out of her face.
          view.carryRoll = 0.06 * Math.sin(view.heldSway * 1.7) * kk;
          view.carryPitch = 0.05 * Math.sin(view.heldSway * 1.1) * kk;
          // The sag: toward the end her free hand is at, the further from
          // her grip the more; +x on her pitch puts her bow down.
          let droopWant = 0;
          if (view.ripLocal && rig.oneHand > 0.2) {
            const dz = view.ripLocal.z - ga;
            droopWant = Math.sign(dz) * 0.2 * clamp(Math.abs(dz) / 14, 0, 1) * rig.oneHand;
          }
          view.droop = (view.droop || 0) + (droopWant - (view.droop || 0)) * (1 - Math.exp(-dt / 0.6));
          g.rotation.z += view.carryRoll;
          g.rotation.x += view.carryPitch + view.droop;
          // Her middle, put where that point of her is in her hand, whatever
          // way she is turned and tipped.
          const G0 = new THREE.Vector3(gc, -rest, ga).applyQuaternion(new THREE.Quaternion().setFromEuler(g.rotation));
          const mx = at.x - G0.x, my = at.y - G0.y, mz = at.z - G0.z;
          if (!view.carryFrom) {
            view.carryFrom = { x: g.position.x - mx, y: g.position.y - my, z: g.position.z - mz };
            view.carryK = 0;
          }
          view.carryK = Math.min(1, view.carryK + dt / 0.9);
          const k = view.carryK * view.carryK * (3 - 2 * view.carryK);
          const f = view.carryFrom;
          g.position.set(mx + f.x * (1 - k), my + f.y * (1 - k), mz + f.z * (1 - k));
          // Kept, so that when her hand lets go the hull goes on from where
          // it had it and not from where the battle reckons it.
          view.carryAt = { x: g.position.x, y: g.position.y, z: g.position.z, r: view.carryRoll, p: view.carryPitch + view.droop };
          view.carryOff = null;
        }
        view.wake.stop(dt);
      } else {
        view.carryK = 0;
        view.carryFrom = null;
        view.droop = 0;
        view.ripLocal = null;
        if (s.hb) view.wake.stop(dt);
      }
      const lerpOf = (key, other) => (next ? (s[key] || 0) + ((next[key] ?? other) - (s[key] || 0)) * t : (s[key] || 0));
      if (s.fu != null || s.su != null || s.ly) {
        // How high she is, between the two snapshots, not stepped from one
        // to the next.
        g.position.y += lerpOf('ly', 0);
        view.wake.stop(dt);
      }
      if (s.fu != null) {
        // In the air: rolled over to one side and back, nose up as she
        // climbs and down as she falls, and level again as she comes down.
        const u = next && next.fu != null ? lerpOf('fu', 1) : next ? s.fu + (1 - s.fu) * t : s.fu;
        const arc = Math.sin(Math.PI * u);
        g.rotation.z += (Number.isFinite(s.flr) ? s.flr : 1) * 0.55 * arc;
        g.rotation.x += 0.22 * arc * (1 - 2 * u);
      } else if (s.su != null) {
        // Back up out of the water she went into: a roll that dies away.
        const u = next && next.su != null ? lerpOf('su', 1) : s.su;
        g.rotation.z += (s.so ?? 1) * 0.14 * Math.sin(Math.PI * 2.5 * u) * (1 - u);
        g.rotation.x += -0.06 * Math.sin(Math.PI * u) * (1 - u);
      }
      // Just out of her hands: what was between where she was drawn in them
      // and where the battle now has her, taken up over a quarter of a
      // second or so.
      if (view.carryAt && !(s.hb && s.hl)) {
        const c = view.carryAt;
        view.carryOff = { x: c.x - g.position.x, y: c.y - g.position.y, z: c.z - g.position.z, r: c.r, p: c.p };
        view.carryAt = null;
        view.carryAge = 0;
      }
      if (view.carryOff) {
        view.carryAge += dt;
        const d = Math.exp(-view.carryAge / 0.28);
        const o = view.carryOff;
        g.position.x += o.x * d; g.position.y += o.y * d; g.position.z += o.z * d;
        g.rotation.z += o.r * d; g.rotation.x += o.p * d;
        if (d < 0.01) view.carryOff = null;
      }
    }
  }

  takeUpFix(dt, now) {
    const ls = this.localShip;
    const f = this.fix;
    if (f) {
      const k = 1 - Math.exp(-dt / CORRECT_TAU);
      ls.x += f.x * k;
      ls.z += f.z * k;
      ls.heading = wrapAngle(ls.heading + f.h * k);
      ls.speed += f.v * k;
      ls.yawRate = (ls.yawRate || 0) + (f.w || 0) * k;
      f.w = (f.w || 0) - (f.w || 0) * k;
      f.x -= f.x * k;
      f.z -= f.z * k;
      f.h -= f.h * k;
      f.v -= f.v * k;
    }
    // On the server's clock, so a snapshot is held up against the same moment.
    const t = this.ownST ?? now;
    const tr = this.ownTrack;
    if (tr.length && t <= tr[tr.length - 1].t) tr.pop();
    tr.push({ t, x: ls.x, z: ls.z, h: ls.heading, v: ls.speed, w: ls.yawRate || 0 });
    while (tr.length > 1 && tr[0].t < t - 2) tr.shift();
  }

  /**
   * Where we had our own hull at a moment just past, off the record of it.
   */
  ownAt(t) {
    const tr = this.ownTrack;
    const ls = this.localShip;
    if (!tr.length || t >= tr[tr.length - 1].t) {
      return { x: ls.x, z: ls.z, h: ls.heading, v: ls.speed, w: ls.yawRate || 0 };
    }
    if (t <= tr[0].t) return tr[0];
    let i = tr.length - 1;
    while (i > 0 && tr[i - 1].t > t) i--;
    const p = tr[i - 1];
    const q = tr[i];
    const k = (t - p.t) / Math.max(1e-6, q.t - p.t);
    return {
      x: lerp(p.x, q.x, k), z: lerp(p.z, q.z, k),
      h: p.h + angleDelta(p.h, q.h) * k, v: lerp(p.v, q.v, k),
      w: lerp(p.w || 0, q.w || 0, k),
    };
  }

  /**
   * Bring the hull we are predicting into line with the server's.
   *
   * She is steered here by the same code the server steers her with, so the
   * two hardly ever disagree by more than a little. She used to be pulled a
   * tenth of the way toward the last snapshot every frame -- but the last
   * snapshot is a position she has already sailed past, and goes on getting
   * staler until the next arrives, so she was dragged back a metre and let go
   * fifteen times a second: a ship that shuddered along instead of sailing.
   *
   * Now the snapshot is compared with where we had her at the moment it was
   * taken, which is like with like, and only the difference is taken up --
   * spread over a third of a second, from wherever she has got to since.
   */
  correctOwn(own, st) {
    const ls = this.localShip;
    // Monster One's best speed is her posture's, and her posture is the
    // server's: carried over, so the prediction runs her at the same speed.
    if (own.mo) ls.mo = readMonsterWire(own.mo);
    const was = this.ownAt(st);
    const ex = own.x - was.x;
    const ez = own.z - was.z;
    // Out by more than she could ever drift: she was put somewhere. Take it.
    if (Math.hypot(ex, ez) > 60) {
      ls.x = own.x;
      ls.z = own.z;
      ls.heading = own.h;
      ls.speed = own.v;
      if (Number.isFinite(own.yr)) ls.yawRate = own.yr;
      this.ownTrack = [];
      this.fix = null;
      this.ownST = st;
      return;
    }
    this.fix = {
      x: ex, z: ez, h: angleDelta(was.h, own.h), v: own.v - was.v,
      w: Number.isFinite(own.yr) ? own.yr - (was.w || 0) : 0,
    };
  }

  /**
   * Go down to one mounting and lay it yourself.
   *
   * Everything else aboard goes on being fought by her own fire control. This
   * one gun comes off it: it trains where you look, and -- for anything but
   * her close-range battery -- it fires when you say so and not before. An
   * automatic gun has no trigger here because it does not have one aboard
   * either: a Bofors gunner holds it down and lays, and the only decision he
   * makes is when to stop.
   *
   * Called with no battery, or with the one already being held, it hands the
   * gun back.
   */
  manGun(kind, index = 0, row = null) {
    const off = !kind || (this.gun && this.gun.kind === kind && this.gun.index === index);
    if (off) {
      if (!this.gun) return;
      const ship = this.conned();
      this.gun = null;
      this.gunFire = false;
      this.net.send({ t: 'man', ship, k: null });
      this.hud.setGunSight(null);
      this.input.orbiting = false;
      this.hud.alert('Gun handed back to the director');
      audio.click();
      return;
    }
    const cls = getClass(this.shownShip()?.c || this.cls.id);
    const spec = row && row.specs ? row.specs[index] : null;
    if (!spec) return;
    // A mounting that is finished is not a mounting anybody can stand at.
    const cond = this.mountCondition(row);
    if (cond && cond[index] >= 3) {
      this.hud.alert('That mounting is out of action');
      return;
    }
    // The battery it belongs to, for its stops.
    const battery = kind === 'main' ? cls.gun
      : kind === 'sec' ? cls.secondary
        : kind === 'aa' ? ((cls.aa && cls.aa.guns) || []).find((g) => g.mounts === row.specs)
          : null;
    this.gun = {
      kind, index, spec,
      // Whose it is: the camera comes off watching her, and he is still aboard.
      ship: this.conned(),
      // What the ship calls this mounting. Her main and secondary batteries
      // and her tubes are numbered the way the arsenal lists them; her
      // close-range mountings are numbered across the whole light battery, so
      // a row's third Bofors is not the ship's third light gun.
      id: kind === 'aa' ? (row.lightAt || 0) + index : index,
      name: row.name || 'gun',
      auto: kind === 'aa',
      range: row.range || cls.gun.range,
      guns: spec.guns || 1,
      stops: battery ? gunLimits(battery) : null,
      // How far out a bank's muzzles are: its sight is past them.
      reach: kind === 'torp' && cls.torpedoes ? cls.torpedoes.reach : undefined,
    };
    // She starts laid where the mounting is already pointing, so taking a gun
    // does not swing the view.
    const own = this.shownShip();
    const head = own ? own.h : this.localShip.heading;
    this.gunYaw = wrapAngle(head + this.gunStartBearing());
    this.gunPitch = 0.02;
    this.watching = null;
    this.hud.setWatching(null);
    this.hud.setWatchBanner(null);
    this.freeCamera(false);
    // The panel goes down. Standing at a gun is a view, and a list of guns
    // over the middle of it is the one thing in the way of the one thing you
    // came for.
    if (this.hud.panel) this.hud.togglePanel(this.hud.panel);
    this.hud.setGunSight(this.gun);
    this.hud.alert(`${this.gun.name}: drag to lay, ${this.gun.auto ? 'she fires herself' : 'press FIRE'}`);
    this.net.send({ t: 'man', ship: this.conned(), k: kind, i: this.gun.id });
    audio.click();
  }

  /**
   * Put a pattern in the water.
   *
   * `only` is one rack or one thrower by its number in the arsenal, or null
   * for the whole battery -- which is what a captain ordering a pattern means:
   * both racks and all six throwers at once, eight charges across the boat's
   * track.
   *
   * The order goes up the wire and nothing happens locally, because whether
   * there is anything left in the stowage and whether the racks have been
   * reloaded are the simulation's to answer. It says no by sending `nodc`.
   */
  // ------------------------------------------------------------ missiles ----

  /** The ship on whose bridge the missile keys are worked, if she carries any. */
  missileShip() {
    const shown = this.shownShip();
    const cls = getClass(shown?.c || this.cls.id);
    return cls.missiles ? { shown, cls } : null;
  }

  /**
   * What her missiles can be laid on: every enemy her side can see that one
   * of her missiles is built to go for -- ships on the sea, and guns ashore
   * or aeroplanes only if she carries something for them -- nearest first.
   * What the N key steps through. A boat under the sea is an ASROC's, and is
   * not here.
   */
  missileTargets() {
    const snap = this.snapshots[this.snapshots.length - 1];
    const own = this.missileShip();
    if (!snap || !own || !own.shown) return [];
    const me = own.shown;
    const team = me.tm ?? this.team;
    const out = snap.ships.filter((q) => q.a && q.tm !== team && !q.d)
      .map((q) => ({ q, d: Math.hypot(q.x - me.x, q.z - me.z) }));
    const can = new Set(Object.values(own.cls.missiles.kinds).filter((K) => missileRole(K) !== 'asroc')
      .flatMap((K) => missileHits(K)));
    if (can.has('b')) for (const b of snap.batteries || []) {
      if (!b.al || b.tm === team) continue;
      out.push({ q: { i: b.i, x: b.x, z: b.z, tk: 'b', name: 'Ground target' }, d: Math.hypot(b.x - me.x, b.z - me.z) });
    }
    if (can.has('a')) for (const p of this.planesNow || []) {
      if (p.tm === team) continue;
      out.push({ q: { i: p.i, x: p.x, z: p.z, tk: 'a', name: 'Aircraft' }, d: Math.hypot(p.x - me.x, p.z - me.z) });
    }
    if (can.has('a')) for (const h of snap.bombers || []) {
      if (h.tm === team) continue;
      out.push({ q: { i: h.i, x: h.x, z: h.z, tk: 'a', name: (BOMBERS[h.b] || {}).name || 'Bomber' }, d: Math.hypot(h.x - me.x, h.z - me.z) });
    }
    return out.sort((a, b) => a.d - b.d);
  }

  /**
   * The ship her next missile goes for: the one her captain picked with N if
   * it is still there to be seen, and otherwise none -- which tells the
   * simulation to lay it on whatever is nearest.
   */
  missileTarget() {
    const list = this.missileTargets();
    const got = list.find((e) => e.q.i === this.mslTarget);
    if (got) return got;
    this.mslTarget = 0;
    return null;
  }

  /** Step the target on to the next enemy in sight, then back to automatic. */
  nextMissileTarget() {
    if (!this.missileShip()) return;
    // Riding one of her own missiles in: N lays that one on the next ship.
    if (this.watching?.kind === 'missile') { this.retargetRidden(); return; }
    const list = this.missileTargets();
    if (!list.length) { this.mslTarget = 0; return; }
    const at = list.findIndex((e) => e.q.i === this.mslTarget);
    this.mslTarget = at < 0 ? list[0].q.i : at + 1 < list.length ? list[at + 1].q.i : 0;
    audio.click();
  }

  /**
   * Let one go, by its code ('t' a Tomahawk, 'h' a Harpoon, 'a' an ASROC,
   * 's'/'e'/'b' a Standard), at her target or the nearest. A Standard goes at
   * whatever is coming at her side out of the sky.
   */
  fireMissile(k) {
    const own = this.missileShip();
    if (!own) return;
    const tg = this.missileTarget();
    this.net.send({ t: 'msl', ship: this.conned(), k, tg: tg ? tg.q.i : 0 });
  }

  /** The kind of hers that answers to a missile key, by its code, if she carries one. */
  fireMissileKey(key) {
    const own = this.missileShip();
    if (!own) return;
    const kind = Object.keys(own.cls.missiles.kinds).find((k) => MISSILE_KEYS[k] === key);
    if (kind) this.fireMissile(MISSILE_CODE[kind]);
  }

  /** Let her own fire control put up her surface-to-air missiles on its own, or hold them for her captain. */
  toggleAegis() {
    const own = this.missileShip();
    if (!own || !samKinds(own.cls).length) return;
    const on = !(own.shown?.ma ?? 1);
    this.net.send({ t: 'msla', ship: this.conned(), on });
    if (own.shown) own.shown.ma = on ? 1 : 0;
    audio.click();
  }

  /** Her missiles in the air, oldest first: what the radar lists and J rides. */
  ownMissiles() {
    const id = this.conned();
    return (this.missilesNow || []).filter((m) => m.o === id).sort((a, b) => a.i - b.i);
  }

  /**
   * Ride one of her missiles in: the given one, or the next in the air after
   * the one being ridden, or back to her bridge when there are no more.
   */
  rideMissile(id = null) {
    const mine = this.ownMissiles();
    if (!mine.length) {
      if (this.watching?.kind === 'missile') this.cameraHome();
      return;
    }
    let m = id ? mine.find((q) => q.i === id) : null;
    if (!m) {
      const at = this.watching?.kind === 'missile' ? mine.findIndex((q) => q.i === this.watching.id) : -1;
      m = at >= 0 && at + 1 < mine.length ? mine[at + 1] : at >= 0 ? null : mine[mine.length - 1];
    }
    if (!m) { this.cameraHome(); return; }
    if (this.shellCam) this.toggleShellCam();
    const was = this.watching?.kind === 'missile' ? this.mslWas : this.watching;
    this.mslWas = was && was.kind !== 'missile' ? was : null;
    this.missileHold = null;
    this.watching = { kind: 'missile', id: m.i, name: this.missileName(m) };
    this.watchPov = false;
    this.hud.setWatching(this.watching);
    this.hud.setWatchBanner(this.watching, false);
    audio.click();
  }

  /** What a missile in the air is called on the banner: what it is and where it is going. */
  missileName(m) {
    const snap = this.snapshots[this.snapshots.length - 1];
    const t = snap ? snap.ships.find((q) => q.i === m.tg) : null;
    const other = !t && m.tg ? this.missileTargets().find((e) => e.q.i === m.tg) : null;
    const to = t ? getClass(t.c).name : other ? other.q.name : '';
    return `${MISSILE_NAMES[m.k] || 'Missile'}${to ? ` \u2192 ${to}` : ''}`;
  }

  /** Lay the missile being ridden on the next enemy in sight. */
  retargetRidden() {
    const m = (this.missilesNow || []).find((q) => q.i === this.watching?.id);
    if (!m) return;
    const list = this.missileTargets();
    if (!list.length) return;
    const at = list.findIndex((e) => e.q.i === m.tg);
    const next = list[(at + 1) % list.length].q;
    this.net.send({ t: 'mslt', ship: this.conned(), i: m.i, tg: next.i });
    m.tg = next.i;
    this.watching.name = this.missileName(m);
    this.hud.setWatching(this.watching);
    this.hud.setWatchBanner(this.watching, false);
    audio.click();
  }

  /**
   * Keep the ride going: when the missile being ridden has gone in and the
   * camera has held on the spot long enough, on to the next one of hers in
   * the air, or home. And the radar in the corner, redrawn.
   */
  stepMissiles(dt, snap) {
    if (this.missileHold && this.missileHold.t > 0) this.missileHold.t -= dt;
    if (this.watching?.kind === 'missile') {
      const m = (this.missilesNow || []).find((q) => q.i === this.watching.id);
      if (m) {
        const name = this.missileName(m);
        if (name !== this.watching.name) {
          this.watching.name = name;
          this.hud.setWatching(this.watching);
          this.hud.setWatchBanner(this.watching, false);
        }
      } else if (!this.missileHold || this.missileHold.t <= 0) {
        const mine = this.ownMissiles().filter((q) => !q.a);
        if (mine.length) this.rideMissile(mine[0].i);
        else this.cameraHome();
      }
    }
    const own = this.missileShip();
    this.mslDue = (this.mslDue || 0) - dt;
    if (!own || this.flight) { this.hud.setMissiles?.(null); return; }
    if (this.mslDue > 0) return;
    this.mslDue = 1 / 15;
    const me = own.shown;
    const tg = this.missileTarget();
    const riding = this.watching?.kind === 'missile'
      ? (this.missilesNow || []).find((q) => q.i === this.watching.id) : null;
    this.hud.setMissiles?.({
      cls: own.cls, me, snap, team: me?.tm ?? this.team,
      left: me?.mq || null, cool: me?.mc || null, auto: me ? me.ma !== 0 : true,
      target: tg ? tg.q : null, targetRange: tg ? tg.d : 0,
      mine: this.ownMissiles(), all: this.missilesNow || [],
      others: this.missileTargets().filter((e) => e.q.tk).map((e) => e.q),
      riding,
    });
  }

  dropCharges(only = null) {
    const cls = getClass(this.shownShip()?.c || this.cls.id);
    if (!cls.depthCharges) return;
    const msg = { t: 'dc', ship: this.conned() };
    if (Number.isInteger(only)) msg.i = only;
    this.net.send(msg);
    audio.click();
  }

  /**
   * Let the next Kaiten go off her deck. The simulation answers with the one
   * it let go (`kaitenGo`), and the camera goes with it; or why not.
   */
  launchKaiten() {
    const cls = getClass(this.shownShip()?.c || this.cls.id);
    if (!cls.kaiten) return;
    this.net.send({ t: 'kaiten', ship: this.conned() });
    audio.click();
  }

  /**
   * Into a Kaiten of hers: the camera rides close behind it, and the driving
   * keys and the stick are its pilot's hands -- A and D (or the stick across)
   * to put it left and right, S to take it down and W to bring it up as far as
   * the surface. Escape or H back to her bridge; it runs on as it was left.
   */
  rideKaiten(id) {
    if (this.shellCam) this.toggleShellCam();
    this.kaitenLast = null;
    // The word that it has gone can come a snapshot before the Kaiten does:
    // a moment's grace before the ride is given up for want of it.
    this.kaitenWait = 2;
    this.kaitenDrive = { st: 0, dv: 0, at: 0 };
    this.watching = { kind: 'kaiten', id, name: 'Kaiten' };
    this.watchPov = false;
    // Close behind it and a little above, looking the way it goes: the
    // fourteen metres of it filling the lower middle of the picture.
    const own = this.shownShip();
    this.watchYaw = own ? own.h : this.yaw;
    this.watchPitch = 0.06;
    this.watchEl = 0.12;
    this.watchDist = 0.85;
    this.watchDistNow = 0.85;
    this.watchFov = 52;
    this.watchFovNow = 52;
    this.hud.setWatching(this.watching);
    this.hud.setWatchBanner(this.watching, false);
  }

  /** Whether the camera is riding one of her Kaiten. */
  ridingKaiten() {
    return this.watching?.kind === 'kaiten';
  }

  /** A Kaiten of the ship under this captain's orders, by id. */
  ownKaiten(id) {
    const k = (this.torpsNow || []).find((q) => q.i === id && q.k === 'kaiten');
    return k && (k.o === this.shipId || k.o === this.conned()) ? k : null;
  }

  /**
   * The Kaiten being ridden, every frame: its pilot's hands sent up the wire
   * when they move, and every so often while they are held, so a lost word
   * does not leave it turning; and once it has gone in, a moment on the
   * spot and back to her bridge.
   */
  stepKaiten(dt) {
    // One of hers picked off the plot, or followed in on the torpedo camera,
    // is ridden like one just let go: its pilot's hands go with the camera.
    if (this.watching?.kind === 'torp' && this.ownKaiten(this.watching.id)) this.rideKaiten(this.watching.id);
    if (!this.ridingKaiten()) {
      if (this.kaitenStick) { this.kaitenStick = false; this.hud.setTankStick(false); }
      return;
    }
    const k = (this.torpsNow || []).find((q) => q.i === this.watching.id);
    if (!k) {
      if (!this.kaitenLast && this.kaitenWait > 0) { this.kaitenWait -= dt; return; }
      if (this.kaitenLast) this.kaitenLast.t -= dt;
      if (!this.kaitenLast || this.kaitenLast.t <= 0) this.cameraHome();
      return;
    }
    if (!this.kaitenStick && !this.commandBat && !this.man) { this.kaitenStick = true; this.hud.setTankStick(true); }
    // What its pilot sees on the banner: how deep it is, and whether it is
    // running in on a ship by itself.
    const said = `Kaiten \u00b7 ${k.kp ? 'going over the side' : `${Math.max(0, Math.round(-(k.y ?? 0)))} m${k.hm ? ' \u00b7 homing' : ''}`}`;
    if (said !== this.watching.name) {
      this.watching.name = said;
      this.hud.setWatchBanner(this.watching, false);
    }
    // Still going over her side: nothing to steer yet.
    if (k.kp) return;
    const st = this.hud.stick || { x: 0, y: 0 };
    const keys = this.input;
    const key = (...codes) => (codes.some((x) => keys.down(x)) ? 1 : 0);
    const steer = clamp(st.x + key('KeyD', 'ArrowRight') - key('KeyA', 'ArrowLeft'), -1, 1);
    // Up on the stick or W is up, toward the surface; down or S takes it deeper.
    const dive = clamp(-st.y + key('KeyS', 'ArrowDown') - key('KeyW', 'ArrowUp'), -1, 1);
    const q = (v) => Math.round(v * 20) / 20;
    const d = this.kaitenDrive || (this.kaitenDrive = { st: 0, dv: 0, at: 0 });
    const now = performance.now();
    const changed = q(steer) !== d.st || q(dive) !== d.dv;
    if (!changed && now - d.at < (steer || dive ? 700 : 4000)) return;
    d.st = q(steer);
    d.dv = q(dive);
    d.at = now;
    this.net.send({ t: 'kdrive', i: k.i, st: d.st, dv: d.dv });
  }

  /**
   * Where the layer is holding, in the world.
   *
   * A gun layer lays on a ship. He does not lay on a patch of water at a range
   * he worked out from how far below the horizon his eye is -- which is what
   * the sea intersection alone amounts to, and it is unusable: from ten metres
   * up, a hundredth of a radian of depression is a thousand yards and a
   * thousandth is ten thousand, so the whole useful band of the sight is
   * half a degree wide and nothing can be held on.
   *
   * So the sight looks for a hull under it first, out to the gun's own
   * maximum, and lays on her. That is what a layer does and it is what makes
   * the sight hold: put the crosshair on a ship and you are on her, and she
   * stays on her while both ships move.
   *
   * Failing that -- an empty horizon, or a close-range mounting pointed at the
   * sky -- it falls back to where the line meets the sea, and to the gun's
   * maximum when it never does.
   */
  gunAimPoint() {
    if (!this.gun) return null;
    const eye = this.gunEye();
    if (!eye) return null;
    const cp = Math.cos(this.gunPitch);
    const dir = {
      x: Math.sin(this.gunYaw) * cp,
      y: -Math.sin(this.gunPitch),
      z: Math.cos(this.gunYaw) * cp,
    };
    const reach = Math.max(600, this.gun.range || 12000);
    const mine = this.conned();
    // The land, and the town on it, are in the way of anything behind them:
    // the line is followed out to where it first meets a hillside or a wall
    // of a house, short of where it meets the water.
    const w = this.scene?.world || this.world;
    let sea = reach;
    if (dir.y < -1e-4) sea = Math.min(reach, Math.max(1, eye.y / -dir.y));
    const land = w ? solidHit(w, eye.x, eye.y, eye.z,
      eye.x + dir.x * sea, eye.y + dir.y * sea, eye.z + dir.z * sea, 6) : null;
    const landT = land ? land.f * sea : Infinity;
    const landFlat = landT * cp;
    // The nearest hull the sight is on. Generous, because a ship at fifteen
    // thousand yards is a few pixels wide and a layer has a spotting glass:
    // half a degree of tolerance, widening with range so it is a ship's
    // breadth rather than a fixed angle.
    let best = null;
    let bestD = Infinity;
    for (const sh of this.visibleShips()) {
      if (!sh || sh.i === mine || !sh.a) continue;
      const dx = sh.x - eye.x;
      const dz = sh.z - eye.z;
      const d = Math.hypot(dx, dz);
      if (d < (this.gun.kind === 'rbu' ? 100 : 200) || d > reach || d > landFlat) continue;
      const off = Math.abs(angleDelta(Math.atan2(dx, dz), this.gunYaw));
      // A hull's own half-breadth, seen from here, plus a layer's allowance.
      const wide = Math.atan2(getClass(sh.c).hull.length * 0.32, d) + 0.006;
      if (off > wide) continue;
      if (d < bestD) { bestD = d; best = sh; }
    }
    if (best) {
      return {
        x: best.x, y: 4, z: best.z, range: bestD, onSea: true,
        on: best.i, name: best.n,
      };
    }
    // The hill or the house the sight is on: laid on it, at its height.
    if (land) {
      return {
        x: land.x, y: land.y, z: land.z, range: landT, onSea: true, land: true,
        on: 0, name: land.b ? 'Town' : null,
      };
    }
    // Nothing under the sight: where the line meets the water, and the gun's
    // own maximum when it never does.
    let t = reach;
    // A rocket launcher's bombs go a kilometre at the most, and a few hundred
    // metres off her side is as much its business as the horizon is a gun's.
    const near = this.gun.kind === 'rbu' ? 60 : 400;
    if (dir.y < -1e-4) t = Math.min(reach, Math.max(near, eye.y / -dir.y));
    return {
      x: eye.x + dir.x * t,
      y: eye.y + dir.y * t,
      z: eye.z + dir.z * t,
      range: t,
      onSea: dir.y < -1e-4 && t < reach,
      on: 0,
    };
  }

  /**
   * Where the layer's eye is: on his own mounting, in the world.
   *
   * Off the scene graph rather than off the datasheet, so it carries
   * everything between the gun and the sea -- how far the mounting has
   * trained, how deep the water in her has put her, and how far over she is
   * lying. A sight that does not roll with the ship is not a sight.
   */
  gunEye() {
    const id = this.conned();
    const v = this.scene.shipViews.get(id);
    if (!v) return null;
    const m = this.gunMount(v);
    if (!m) {
      // No model for that mounting: stand where her datasheet puts it.
      const own = this.shownShip();
      if (!own) return null;
      const sp = this.gun.spec;
      const w = localToWorld(sp.x || 0, sp.z || 0, own.h);
      return { x: own.x + w.x, y: (sp.my ?? 12) + 1.6, z: own.z + w.z };
    }
    m.updateWorldMatrix(true, false);
    GUN_EYE.setFromMatrixPosition(m.matrixWorld);
    const sx = Math.sin(this.gunYaw);
    const sz = Math.cos(this.gunYaw);
    // A bank of tubes is laid off a sight at its muzzles, out through the
    // opening in her side it fires through. From abaft it, what there is to
    // see is the backs of four tubes and the deckhead of the passage they
    // stand in.
    if (this.gun.kind === 'torp') {
      const cls = getClass(v.group.userData.classId);
      const sp = this.gun.spec || {};
      const out = (this.gun.reach ?? (cls && cls.torpedoes && cls.torpedoes.reach) ?? 4) + 1.0;
      // A battleship's tube is under her waterline, and a sight at its
      // muzzle is a sight in the sea. Hers is laid from the deck over it --
      // the torpedo officer stands on her forecastle and points the ship --
      // so the eye is over the door the fish goes out of, a man's height and
      // more above her deck. (A submarine's layer is at her periscope, and
      // under water is where her tubes are meant to be looked out of.)
      const inHull = sp.inHull ?? (cls && cls.torpedoes && cls.torpedoes.inHull);
      if (inHull && cls && cls.type !== 'SS' && (sp.my ?? 0) < 0) {
        const yaw = this.gunYaw - v.group.rotation.y;
        GUN_EYE.set((sp.x || 0) + Math.sin(yaw) * out, (v.group.userData.deckY ?? 8) + 2.4,
          (sp.z || 0) + Math.cos(yaw) * out);
        v.group.localToWorld(GUN_EYE);
        return { x: GUN_EYE.x, y: GUN_EYE.y, z: GUN_EYE.z };
      }
      return { x: GUN_EYE.x + sx * out, y: GUN_EYE.y + 0.6, z: GUN_EYE.z + sz * out };
    }
    // A gun in a casemate is laid from its port. Its mounting is inside her,
    // under her deck, and an eye stood up off it and stepped back is an eye in
    // her messdeck looking at the back of her side plating: so it is carried
    // out along the line of sight to where that line goes out through her
    // side, a pace beyond, and a little over the bore -- where the layer's
    // telescope looks out through the embrasure.
    const cm = m.userData.casemate;
    if (cm) {
      const yaw = this.gunYaw - v.group.rotation.y;
      const lx = Math.sin(yaw);
      const lz = Math.cos(yaw);
      const out = lx * Math.sign(cm.x) > 0.2 ? (cm.x - m.position.x) / lx : Math.abs(cm.x - m.position.x);
      GUN_EYE.set(m.position.x + lx * (out + 0.6), cm.y + 1.1, m.position.z + lz * (out + 0.6));
      v.group.localToWorld(GUN_EYE);
      return { x: GUN_EYE.x, y: GUN_EYE.y, z: GUN_EYE.z };
    }
    const { up, back } = this.eyeOffsets(v, m);
    return { x: GUN_EYE.x - sx * back, y: GUN_EYE.y + up, z: GUN_EYE.z - sz * back };
  }

  /** The model of the mounting being held, on her view. */
  gunMount(v) {
    const k = this.gun.kind;
    const list = k === 'main' ? v.turrets
      : k === 'sec' ? v.secMounts
        : k === 'torp' ? v.torpMounts
          : k === 'rbu' ? v.rbuMounts : v.aaMounts;
    return (list && list[this.gun.id]) || null;
  }

  /**
   * How far the layer's eye stands up off his mounting and back along his
   * line of sight, on the bearing he is laid on.
   *
   * Worked out once a degree of bearing and kept, because it is a handful of
   * rays through her whole model and the answer only changes as he trains.
   */
  eyeOffsets(v, m) {
    const local = wrapAngle(this.gunYaw - v.group.rotation.y);
    const key = Math.round(local / (Math.PI / 180));
    const cache = this.gun.eyes || (this.gun.eyes = new Map());
    const now = performance.now();
    const hit = cache.get(key);
    // Not for long, though: the turret in front trains too, and a sight clear
    // of its barrels a moment ago need not be now.
    if (hit && now - hit.t < 1000) return hit;
    // Over the gunhouse and a little abaft the trunnions.
    //
    // A sight put at the mounting's own origin is inside the mounting: the
    // roof is over it and the barrels are across it, and what a layer got was
    // a screen full of the back of his own turret. So the eye is carried up
    // clear of the roof and stepped back along the line of sight, which is
    // where a director's eye is and what he can actually see the sea from.
    // How far the layer's eye stands off his own mounting: clear of the roof
    // and abaft the trunnions, scaled to the gun. A battleship's step back put
    // the eye at a Bofors seven metres astern of it, which on a mounting
    // bracketed out over the side is seven metres of somebody else's
    // superstructure -- so a light gun gets a light gun's allowance.
    const k = this.gun.kind;
    let up = k === 'main' ? 4.4 : k === 'sec' ? 2.4 : 1.5;
    let back = k === 'main' ? 7.0 : k === 'sec' ? 3.4 : 1.8;
    // And never through anything of hers. A turret low at the foot of her
    // bridge, with another superfiring over it, had its layer's eye stepped
    // back into the next gunhouse. So the eye goes up off the mounting only
    // as far as whatever is over it, and back only as far as whatever is
    // behind -- a few hands short of either.
    // (Looked for from a metre up: the pivot a mounting trains about is down
    // in the ring it stands on.)
    const sx = Math.sin(this.gunYaw);
    const sz = Math.cos(this.gunYaw);
    EYE_UP.set(0, 1, 0);
    // (And a superfiring turret's from over its own trunnions: its ring is deep
    // in its barbette, and a metre up from there is still under the barbette's
    // lid. The Atlanta's No.2 was laid from inside it.)
    const cradle = m.userData.gunNode;
    const bored = cradle && cradle !== m ? cradle.position.y : 0;
    const sill = Math.min(k === 'main' ? Math.max(1.0, bored + 0.3) : 1.0, up);
    EYE_TOP.copy(GUN_EYE).addScaledVector(EYE_UP, sill);
    const over = this.structureAlong(v.group, m, EYE_TOP, EYE_UP, up - sill + 0.4);
    if (over < up - sill + 0.4) up = Math.max(sill, sill + over - 0.4);
    // But never below his own trunnions, which are inside his own gunhouse.
    // A mounting cut with the trunk of its barbette under it (the Baltimore's
    // 5-inch, trunnions four metres over its seat) had his eye 2.4 m up,
    // under the barbette's lid and inside its shell. (Not a main gun: its eye
    // starts well up, and one in a casemate is kept under the deck over it.)
    if (k !== 'main' && cradle && cradle !== m) up = Math.max(up, cradle.position.y + (k === 'sec' ? 1.0 : 0.2));
    EYE_TOP.copy(GUN_EYE).addScaledVector(EYE_UP, up);
    EYE_BACK.set(-sx, 0, -sz);
    const behind = this.structureAlong(v.group, m, EYE_TOP, EYE_BACK, back + 0.6);
    if (behind < back + 0.6) back = Math.max(0, behind - 0.6);
    // And he can see down his line of sight. No.1 trained round on her
    // quarter had the next turret's barrels, reaching out over her, right
    // across the sight. Where something of hers stands in the way close
    // aboard -- on the line of sight or a few degrees either side of it,
    // which is the middle of what a sight's telescope shows -- the eye goes
    // up, a metre at a time, until it sees over it. If only the line itself
    // can be cleared, that; if not even that (a turret laid in to her own
    // bridge), it stays where it was, looking at what is in the way.
    const SIGHT = 40;
    const clear = (turn) => {
      EYE_BACK.set(Math.sin(this.gunYaw + turn), 0, Math.cos(this.gunYaw + turn));
      return this.structureAlong(v.group, m, EYE_TOP, EYE_BACK, SIGHT) >= SIGHT;
    };
    // How far he has to go up, standing `aft` back along the line of sight,
    // to see down it -- and whether he can at all from there.
    const rising = (aft) => {
      EYE_TOP.copy(GUN_EYE).addScaledVector(EYE_UP, up);
      EYE_TOP.x -= sx * aft;
      EYE_TOP.z -= sz * aft;
      let lift = 0;
      let line = -1;
      for (let rise = 0; rise <= 5; rise++) {
        if (rise > 0) {
          if (this.structureAlong(v.group, m, EYE_TOP, EYE_UP, 1.4) < 1.4) break;
          EYE_TOP.y += 1;
        }
        if (!clear(0)) continue;
        if (line < 0) line = rise;
        if (clear(0.07) && clear(-0.07)) return { lift: rise, sees: true };
      }
      return line >= 0 ? { lift: line, sees: true } : { lift, sees: false };
    };
    let { lift, sees } = rising(back);
    // Stepped back under something of hers -- the overhang of the deck above
    // a mounting at the foot of her superstructure -- he cannot go up to see
    // over what is in the way. Nearer his own mounting there may be sky over
    // him, so he tries there before he settles for the view he has.
    for (const aft of [back * 0.5, 0]) {
      if (sees || back <= 0) break;
      const there = rising(aft);
      if (there.sees) { ({ lift, sees } = there); back = aft; }
    }
    // Shut in whichever way he stands -- a gun behind an embrasure of the
    // model's own, or one with a searchlight across its sight: he looks out
    // from its muzzles, along the bore, where the gun itself sees out.
    const mouths = cradle && cradle.userData.muzzles || m.userData.muzzles;
    if (!sees && mouths && mouths.length) {
      const out = (cradle && cradle !== m ? cradle.position.z : 0) + Math.max(...mouths.map((q) => q.z)) + 0.5;
      const high = (bored || mouths[0].y) + 0.3;
      EYE_TOP.copy(GUN_EYE).addScaledVector(EYE_UP, high);
      EYE_TOP.x += sx * out;
      EYE_TOP.z += sz * out;
      if (clear(0)) { up = high; lift = 0; back = -out; }
    }
    const out = { up: up + lift, back, t: now };
    cache.set(key, out);
    return out;
  }

  /**
   * Where a mounting just taken is laid: where it is already pointing -- or,
   * if that is somewhere it cannot fire, the nearest bearing inside its arc
   * that it can. No.3 on the Takao is stowed facing aft into her own bridge,
   * and taking it put a telescope on the face of the bridge from a few metres
   * off.
   */
  gunStartBearing() {
    const { spec } = this.gun;
    const mid = spec.angle || 0;
    const arc = spec.arc ?? Math.PI;
    const v = this.scene.shipViews.get(this.conned());
    const m = v && this.gunMount(v);
    const b = m ? wrapAngle(m.rotation.y + (m.userData.rest || 0)) : mid;
    const fires = (x) => Math.abs(angleDelta(mid, x)) <= arc && layFloor(spec.mask, x) < 0.1;
    if (fires(b)) return b;
    for (let d = 1; d <= 180; d++) {
      for (const s of [1, -1]) {
        const x = wrapAngle(b + (s * d * Math.PI) / 180);
        if (fires(x)) return x;
      }
    }
    return b;
  }

  /**
   * How far along a line from `from` the nearest of her own structure is --
   * anything of the ship's but the mounting `own` -- out to `far`.
   */
  structureAlong(group, own, from, dir, far) {
    EYE_RAY.set(from, dir);
    EYE_RAY.far = far;
    let best = far;
    // Her meshes only, and only the ones that are there: not a line of her
    // rigging a metre off, not a sprite of smoke, not a boat that has gone.
    const walk = (o) => {
      if (o === own || o.visible === false) return;
      // Nor her railings, nets and wires, which are seen through (krissShip.js).
      if (o.isMesh && o.name !== 'cards') {
        EYE_HITS.length = 0;
        rayNear(o, EYE_RAY, EYE_HITS);
        for (const h of EYE_HITS) if (h.distance < best) best = h.distance;
      }
      for (const c of o.children) walk(c);
    };
    walk(group);
    return best;
  }

  /**
   * A world bearing, brought inside the arc the mounting being held trains
   * through. A pair of hands on the training gear does not move the stops:
   * the layer's head turns as far as the gun does and no further, and as she
   * turns under him the stops come round with her.
   */
  gunArcYaw(yaw) {
    const spec = this.gun && this.gun.spec;
    if (!spec || !(spec.arc < Math.PI)) return yaw;
    const v = this.scene.shipViews.get(this.conned());
    const own = this.shownShip();
    const head = v ? v.group.rotation.y : own ? own.h : this.localShip.heading;
    const mid = spec.angle || 0;
    const off = angleDelta(mid, wrapAngle(yaw - head));
    return wrapAngle(head + mid + clamp(off, -spec.arc, spec.arc));
  }

  /** Pull the trigger on the gun being held. */
  pullTrigger() {
    if (!this.gun || this.gun.auto) return;
    this.net.send({ t: 'shoot', ship: this.conned() });
    this.gunFire = true;
    audio.click();
  }

  /**
   * What condition each mounting of one battery is in, as the wire has it.
   *
   * Her main and secondary batteries come through mounting by mounting,
   * because the simulation lays and fires each of them separately and knows
   * exactly what state each is in. Her close-range guns do not: flak is a
   * share of a whole battery and there is no state for any one 40 mm mounting
   * -- so their condition is read off the piece of the ship each one stands
   * on, which is the same thing the simulation itself does when it decides
   * whether a mounting can still put anything up.
   */
  mountCondition(row) {
    if (!row || !row.specs) return null;
    const snap = this.shownShip();
    if (!snap) return null;
    if (row.cond) return snap[row.cond] || null;
    if (!snap.wt || !snap.sk) return null;
    const cls = getClass(snap.c);
    const half = Math.max(1, cls.hull.length * 0.5);
    // A light gun a bomb has burst on, off the third part of `gs`.
    const bombed = (snap.gs || '').split('/')[2] || '';
    const light = ((cls.aa && cls.aa.guns) || []).flatMap((g) => g.mounts);
    return row.specs.map((m) => {
      const b = Number(bombed[light.indexOf(m)]) || 0;
      return Math.max(b, this.mountByDeck(snap, half, m));
    });
  }

  /** A light gun's condition off the piece of her it stands on. */
  mountByDeck(snap, half, m) {
    const k = sectionAt(Math.max(-1, Math.min(1, (m.z || 0) / half)));
    const i = SECTIONS.findIndex((q) => q.k === k);
    if (i < 0) return 0;
    // Half her magazine under is the hoists stopped, and the wire carries
    // the water in ninths.
    if ((snap.wt[i] || 0) >= 50) return 3;
    const hp = (snap.sk[i] || 0) / 9;
    if (hp <= 0) return 3;
    return hp < 0.3 ? 2 : hp < 0.62 ? 1 : 0;
  }

  /**
   * Your own ship has gone down. The battle has not.
   *
   * It used to put a full-screen curtain over everything with a button on it
   * to go back to port -- which is the battle ending because the flagship
   * sank, with half a division still in action. A fleet action ends when one
   * fleet is on the bottom. So the notice is a notice, the screen stays yours,
   * and the camera goes to whatever is left of your side: you still have the
   * chart, you still have the con, and you fight her out with what is afloat.
   */
  /** Her lamps, as her own bridge has them. */
  ownLamps() {
    if (!this.myLamps) this.myLamps = freshLamps(this.cls);
    return this.myLamps;
  }

  /** What the searchlight panel draws: her plan, and her lamps on it. */
  lampPanel() {
    if (this.sunk) return null;
    const view = this.scene.shipViews.get(this.shipId);
    if (!view || !view.lamps) return null;
    const plan = lampPlan(view, this.scene.renderer);
    const lamps = this.ownLamps();
    const half = plan.map
      ? { halfX: plan.map.halfX, halfZ: plan.map.halfZ }
      : { halfX: this.cls.hull.beam * 0.5 + 2, halfZ: this.cls.hull.length * 0.5 + 2 };
    return {
      ...half,
      image: planImage(plan),
      lamps: plan.lamps.map((p, k) => ({ x: p.x, z: p.z, side: p.side, name: p.name, on: !!lamps[k]?.on })),
    };
  }

  /** The plan a man walks her deck on: her own, or a rough one if her model gave none. */
  manPlan(view) {
    if (view.manMap) return view.manMap;
    const plan = lampPlan(view, this.scene.renderer);
    const cls = view.cls || this.cls;
    view.manMap = plan.map || roughPlan(cls.hull.length, cls.hull.beam, freeboardOf(cls) + 1);
    return view.manMap;
  }

  /**
   * Which ship the human view puts you on: the one you are standing on, if
   * you are; otherwise the ship you are spectating -- picked off the plot, or
   * the one the flag went to after yours went down -- and your own otherwise.
   */
  manShipId() {
    if (this.man) return this.man.ship ?? this.shipId;
    if (this.watching && this.watching.kind === 'ship' && this.scene.shipViews.get(this.watching.id)) {
      return this.watching.id;
    }
    if (this.sunk && this.flag && this.scene.shipViews.get(this.flag)) return this.flag;
    return this.shipId;
  }

  /**
   * Where on a ship something struck her, in her own frame: as the battle
   * gave it (`lx`, `lz`), or worked back off the world point.
   */
  struckAt(ev, id, view) {
    if (Number.isFinite(ev.lx) && Number.isFinite(ev.lz)) return { x: ev.lx, y: ev.ly ?? ev.y ?? 0, z: ev.lz };
    if (view) {
      view.group.updateMatrixWorld(true);
      return view.group.worldToLocal(new THREE.Vector3(ev.x, ev.y ?? 0, ev.z));
    }
    const l = this.localOn(id, ev.x, ev.z);
    return l ? { x: l.x, y: ev.y ?? 0, z: l.z } : null;
  }

  /** A world point in ship `id`'s own frame, off the latest snapshot of her. */
  localOn(id, wx, wz) {
    const sh = this.snapShip(id);
    if (!sh || !Number.isFinite(sh.x) || !Number.isFinite(sh.h)) return null;
    return worldToLocal(wx - sh.x, wz - sh.z, sh.h);
  }

  /** The latest word on ship `id` off the wire, or null. */
  snapShip(id) {
    const snap = this.snapshots[this.snapshots.length - 1];
    return snap ? (snap.ships || []).find((q) => q.i === id) || null : null;
  }

  /** Whether ship `id` has gone: nothing of her left to stand on. */
  shipGone(id) {
    if (id === this.shipId) return this.sunk;
    const sh = this.snapShip(id);
    return !this.scene.shipViews.get(id) || (sh ? !sh.a : false);
  }

  /** Her class, for the ship `id`. */
  manClsOf(id) {
    if (id === this.shipId) return this.cls;
    const view = this.scene.shipViews.get(id);
    const sh = this.snapShip(id);
    return (view && view.cls) || (sh && getClass(sh.c)) || this.cls;
  }

  /** Where ship `id` is on the sea. */
  shipAt(id) {
    if (id === this.shipId && this.localShip) return this.localShip;
    const sh = this.snapShip(id);
    if (sh) return { x: sh.x, z: sh.z };
    const v = this.scene.shipViews.get(id);
    return v ? { x: v.group.position.x, z: v.group.position.z } : this.localShip;
  }

  /** What the human view panel draws: her plan, and whether a place is on it. */
  humanPanel() {
    // Her bridge is one key away from here: have it ready.
    loadBridgeKit().catch(() => {});
    const id = this.manShipId();
    if (this.shipGone(id)) return null;
    const view = this.scene.shipViews.get(id);
    if (!view) return null;
    const plan = lampPlan(view, this.scene.renderer);
    const map = this.manPlan(view);
    const cls = this.manClsOf(id);
    const w = this.scene.world;
    return {
      halfX: map.halfX, halfZ: map.halfZ,
      image: planImage(plan),
      onShip: (x, z) => onPlan(map, x, z),
      describe: (x, z) => placeOn(cls.hull.length, cls.hull.beam, x, z),
      town: !!w?.works?.cities?.length,
      land: !!(w && ((w.islands || []).length || (w.land || []).length)),
    };
  }

  /**
   * Put a man ashore: in the middle of the nearest town, on its square, or on the
   * nearest dry land to her -- an island's beach, or the coast. He walks
   * there as he does anywhere off her, on the ground as the simulation has
   * it: kerbs, the walkway of a sea wall, the heaps where houses were.
   */
  deployAshore(where) {
    const w = this.scene.world;
    const sid = this.manShipId();
    const view = this.scene.shipViews.get(sid);
    const ls = this.shipAt(sid);
    if (!w || !ls) return;
    let at = null;
    if (where === 'town') {
      // The nearest town first, and the next if there is nowhere in it to stand.
      const plans = cityPlans(w).slice()
        .sort((a, b) => Math.hypot(a.city.x - ls.x, a.city.z - ls.z) - Math.hypot(b.city.x - ls.x, b.city.z - ls.z));
      if (!plans.length) { this.hud.alert('There is no town on this battlefield'); return; }
      for (const plan of plans) {
        at = standInTown(w, plan);
        if (at) break;
      }
    } else {
      // The nearest land to her, walked a few metres up the beach.
      outer: for (let r = 40; r < 30000; r *= 1.12) {
        const n = Math.max(16, Math.round(r / 30));
        for (let k = 0; k < n; k++) {
          const a = (k / n) * Math.PI * 2;
          const x = ls.x + Math.sin(a) * r;
          const z = ls.z + Math.cos(a) * r;
          if (groundHeight(w, x, z) <= 0.8) continue;
          // A little further in, off the waterline.
          for (let s = 0; s < 60; s += 3) {
            const qx = x + Math.sin(a) * s;
            const qz = z + Math.cos(a) * s;
            if (groundHeight(w, qx, qz) > 1.2 && !worksFloor(w, qx, qz).blocked) {
              at = { x: qx, z: qz, yaw: a + Math.PI };
              break outer;
            }
          }
        }
      }
    }
    if (!at) { this.hud.alert(where === 'town' ? 'Nowhere in the town to stand' : 'No land within reach'); return; }
    // Seated the way he is on her, then put down ashore instead.
    const map = view ? this.manPlan(view) : roughPlan(this.cls.hull.length, this.cls.hull.beam, freeboardOf(this.cls) + 1);
    if (view) this.standMan(view, map, 0, 0, false, sid);
    else {
      this.man = freshMan(map, 0, 0, 0);
      this.man.map = map;
      this.hud.setHumanSight({ where: '' });
    }
    const m = this.man;
    m.aboard = false;
    m.room = false;
    m.x = at.x;
    m.z = at.z;
    m.y = groundHeight(w, at.x, at.z) + worksFloor(w, at.x, at.z).rise;
    m.vy = 0;
    m.yaw = at.yaw;
    m.pitch = 0;
    m.grounded = true;
    m.swimming = false;
    this.manSaid = null;
    this.hud.setHumanSight({ where: this.manWhere() });
    this.hud.alert(where === 'town' ? 'Ashore in the town' : 'Ashore');
  }

  /** Stand on her deck at (x, z) in her frame, facing her bow. */
  deployMan(x, z) {
    const id = this.manShipId();
    const view = this.scene.shipViews.get(id);
    if (this.shipGone(id) || !view) return;
    const map = this.manPlan(view);
    if (!onPlan(map, x, z)) return;
    this.standMan(view, map, x, z, false, id);
  }

  /** Her bridge, built the first time anybody goes up to it. */
  shipBridge(view) {
    if (!view.bridge) {
      const cls = view.cls || this.manClsOf(this.manShipId());
      const at = superAtOf(view.group);
      const seat = buildBridge.seat(cls, at);
      const br = buildBridge(cls, at, { paint: paintNear(view, seat ? [seat] : []) });
      view.bridge = br;
      view.group.add(br.group);
      // A searchlight out on the wing is in a man's way like anything else.
      const m = br.walk, near = (view.lamps?.lamps || []).filter((l) => Math.abs(l.p.y - br.spot.floor) < 1.2);
      if (near.length) {
        for (let j = 0; j < m.h; j++) for (let i = 0; i < m.w; i++) {
          const x = m.cx - ((i + 0.5) / m.w * 2 - 1) * m.halfX, z = m.cz + ((j + 0.5) / m.h * 2 - 1) * m.halfZ;
          if (near.some((l) => Math.hypot(l.p.x - x, l.p.z - z) < l.size.D * 0.6 + 0.3) && br.where(x, z) !== 'house') m.heights[j * m.w + i] = br.spot.floor + 20;
        }
      }
    }
    return view.bridge;
  }

  /** Up to her bridge: stood behind the helmsman, looking out over the bow. */
  deployBridge() {
    const id = this.manShipId();
    const view = this.scene.shipViews.get(id);
    if (this.shipGone(id) || !view) return;
    if (!bridgeKitReady()) {
      // What stands on a bridge is fetched the first time one is wanted.
      if (this.goingUp) return;
      this.goingUp = true;
      this.hud.alert('Going up to the bridge…');
      loadBridgeKit().then(() => {
        this.goingUp = false;
        if (!this.disposed && this.manShipId() === id) this.deployBridge();
      }, () => {
        this.goingUp = false;
        if (!this.disposed) this.hud.alert('Her bridge could not be loaded');
      });
      return;
    }
    const br = this.shipBridge(view);
    this.standMan(view, br.walk, br.stand.x, br.stand.z, true, id);
  }

  /**
   * Show her bridge, or put it away. While it is up, her own model is cut
   * away round it -- her bridge on the outside is a solid block, and a man
   * stood in the room would otherwise be stood inside that block.
   */
  showBridge(view, on) {
    const br = view && view.bridge;
    if (!br || br.shown === on) return;
    br.shown = on;
    br.group.visible = on;
    const r = this.scene.renderer;
    if (on) r.localClippingEnabled = true;
    if (!br.cut) {
      // Facing out of the room: what is inside them all is cut away.
      br.local = br.planes.map(([x, y, z, d]) => new THREE.Plane(new THREE.Vector3(x, y, z), d));
      br.cut = br.local.map((p) => p.clone());
    }
    if (on) this.cutBridge(view);
    else {
      for (const m of br.cutIn || []) { m.clippingPlanes = null; m.clipIntersection = false; m.needsUpdate = true; }
      br.cutIn = null;
    }
    if (on) this.placeBridge(view, this.manShipId());
  }

  /**
   * Every paint of hers cut away round the room. Looked over again as he
   * stands there: a hit gives her plating, and the insides that show through
   * it, paints she had not got when he came in, and they stood across his windows.
   */
  cutBridge(view) {
    const br = view.bridge, own = kitMaterial();
    const cutIn = br.cutIn || (br.cutIn = new Set());
    const walk = (o) => {
      if (o === br.group) return;
      if (o.isMesh && o.material) {
        for (const m of Array.isArray(o.material) ? o.material : [o.material]) {
          // The fittings and her searchlights are drawn with a paint of their
          // own, shared by every ship: nothing is cut out of that.
          if (m === own || m.clippingPlanes === br.cut) continue;
          m.clippingPlanes = br.cut;
          m.clipIntersection = true;
          m.needsUpdate = true;
          cutIn.add(m);
        }
      }
      for (const c of o.children) walk(c);
    };
    walk(view.group);
  }

  /** Her bridge's cut, where she is this frame, and her wheel, telegraphs and dials on her. */
  placeBridge(view, id = this.shipId) {
    const br = view.bridge;
    if (br.shown) this.cutBridge(view);
    view.group.updateWorldMatrix(true, false);
    br.local.forEach((p, k) => br.cut[k].copy(p).applyMatrix4(view.group.matrixWorld));
    KIT_UNIFORMS.uKitNight.value = this.scene.world?.time === 'night' ? 1 : 0;
    const said = { depth: view.depth || 0, scopesUp: this.periscope?.up || null };
    if (id !== this.shipId) {
      // Another ship's bridge: her wheel and her heading off the wire. Her
      // telegraph is her own bridge's business, so it is read off her way.
      const sh = this.snapShip(id);
      if (sh) br.set({ ...said, rudder: sh.rud || 0, throttle: clamp((sh.v || 0) / 15, -1, 1), heading: sh.h || 0, speed: sh.v || 0 });
      return;
    }
    const ls = this.localShip;
    // Her telegraph runs astern, stop, then four speeds ahead.
    const ahead = ls.notch <= MIN_NOTCH ? -1 : (ls.notch - MIN_NOTCH - 1) / Math.max(1, MAX_NOTCH - MIN_NOTCH - 1);
    br.set({ ...said, rudder: ls.rudder || 0, throttle: ahead, heading: ls.heading || 0, speed: ls.speed || 0 });
  }

  /** Put a man on her at (x, z) on `map`, facing her bow. */
  standMan(view, map, x, z, room, ship = this.shipId) {
    // Spectating another ship: you go aboard her, and coming away puts you
    // back to watching her.
    const back = ship !== this.shipId && this.watching && this.watching.kind === 'ship' ? this.watching : null;
    if (this.man) this.leaveMan(true);
    if (this.gun) this.manGun(null);
    if (this.lamp) this.leaveLamp(true);
    if (this.flight) this.leaveFlight();
    if (this.shellCam) this.toggleShellCam();
    this.man = freshMan(map, x, z, 0);
    this.man.map = map;
    this.man.room = room;
    this.man.ship = ship;
    this.man.back = back;
    this.showBridge(view, room);
    if (room && view.bridge.scopes.length) this.periscope = new PeriscopeView(this, view);
    this.jumpAsked = false;
    this.watching = null;
    this.hud.setWatching(null);
    this.hud.setWatchBanner(null);
    this.freeCamera(false);
    this.roam = null;
    if (this.hud.panel) this.hud.togglePanel(this.hud.panel);
    this.hud.setHumanSight({ where: this.manWhere() });
    this.hud.alert(this.input?.touch ? 'Left side walks, right side looks' : 'WASD to walk, drag to look');
    audio.click();
  }

  /** Back to the bridge from wherever you have walked or swum to. */
  leaveMan(quiet = false) {
    if (!this.man) return;
    this.periscope?.dispose();
    this.periscope = null;
    const back = this.man.back;
    this.showBridge(this.scene.shipViews.get(this.man.ship ?? this.shipId), false);
    this.man = null;
    this.manSaid = null;
    this.hud.setHumanSight(null);
    this.input.orbiting = false;
    const cam = this.scene.camera;
    cam.near = 2;
    cam.updateProjectionMatrix();
    // Off another ship: back to spectating her, where you were.
    if (!quiet && back && !this.watching && this.scene.shipViews.get(back.id)) {
      this.watching = back;
      this.hud.setWatching(this.watching);
      this.hud.setWatchBanner(this.watching, this.watchPov);
    }
    if (!quiet) audio.click();
  }

  /** Where the man is, in a word or two, for the line over the screen. */
  manWhere() {
    const m = this.man;
    if (!m) return '';
    const mid = m.ship ?? this.shipId;
    const mcls = this.manClsOf(mid);
    // Aboard somebody else's ship, her name goes with it.
    const her = mid !== this.shipId ? ` · ${this.names.get(mid) || this.snapShip(mid)?.n || mcls.name}` : '';
    if (m.aboard && m.room) {
      const view = this.scene.shipViews.get(mid);
      const w = view && view.bridge ? view.bridge.where(m.x, m.z) : 'house';
      if (w === 'house') return (view?.bridge?.title || 'Bridge') + her;
      if (w === 'aft') return `Abaft the bridge${her}`;
      return `Bridge wing, ${w} side${her}`;
    }
    if (m.aboard) return placeOn(mcls.hull.length, mcls.hull.beam, m.x, m.z) + her;
    if (m.swimming) return 'In the water';
    if (this.scene.world?.works) {
      const w = this.scene.world;
      if (wallAt(w, m.x, m.z)) return 'On the sea wall';
      if (surfaceAt(w, m.x, m.z) !== SURF.none) return 'In the town';
    }
    if (m.grounded) return 'Ashore';
    return 'Overboard';
  }

  /** Over the side: out of her frame and into the world's, falling. */
  manOverboard(view) {
    const m = this.man;
    if (view) {
      const p = view.group.localToWorld(new THREE.Vector3(m.x, m.y, m.z));
      m.x = p.x; m.y = p.y; m.z = p.z;
      m.yaw = wrapAngle(m.yaw + view.group.rotation.y);
    }
    this.periscope?.dispose();
    this.periscope = null;
    m.aboard = false;
    m.grounded = false;
    m.swimming = false;
    m.held = 0;
    // Out of her wheelhouse, if that is where he was: it is hers, not the sea's.
    if (m.room) {
      m.room = false;
      m.map = view ? this.manPlan(view) : m.map;
      this.showBridge(view, false);
    }
  }

  /** One frame of the man: his head off the drag, his feet off the stick and keys. */
  stepMan(dt) {
    const m = this.man;
    // At the periscope, the drag trains it and he stands where he is.
    if (this.periscope && this.periscope.step(dt)) return;
    const look = this.input.takeMouse();
    if (!this.hud.stickMouse) {
      // Dragging right looks right; dragging up looks up.
      m.yaw = wrapAngle(m.yaw - look.x);
      m.pitch = clamp(m.pitch - look.y, -1.35, 1.35);
    }
    const k = this.input;
    const key = (...c) => (c.some((x) => k.down(x)) ? 1 : 0);
    const st = this.hud.stick || { x: 0, y: 0 };
    const move = {
      fwd: clamp(key('KeyW', 'ArrowUp') - key('KeyS', 'ArrowDown') + st.y, -1, 1),
      side: clamp(key('KeyD', 'ArrowRight') - key('KeyA', 'ArrowLeft') + st.x, -1, 1),
      run: !!key('ShiftLeft', 'ShiftRight') || Math.hypot(st.x, st.y) > 0.96,
      jump: !!this.jumpAsked,
    };
    this.jumpAsked = false;
    const mid = m.ship ?? this.shipId;
    const view = this.scene.shipViews.get(mid);
    const gone = this.shipGone(mid);
    // The server is told which ship you are aboard, the same as one you are
    // watching, so she keeps coming through in full while you stand on her.
    if (mid !== this.shipId && this.watchSent !== mid) {
      this.watchSent = mid;
      this.net.send({ t: 'watch', ship: mid });
    }
    const map = m.map;
    if (m.aboard) {
      if (!view || gone) this.manOverboard(view);
      else if (stepDeck(m, move, dt, map) === 'overboard') {
        this.manOverboard(view);
        this.hud.alert('Man overboard!');
      }
    }
    if (!m.aboard) {
      const ocean = this.scene.ocean;
      const local = new THREE.Vector3();
      // Her plan under a point in the world, and how far over his feet her
      // deck is there; null where she is not.
      const her = (x, z) => {
        if (!view || gone) return null;
        view.group.worldToLocal(local.set(x, m.y, z));
        const d = deckAt(map, local.x, local.z);
        return Number.isFinite(d) ? { x: local.x, z: local.z, rise: d - local.y, deck: d } : null;
      };
      // The ground, and on it whatever has been built: a kerb, a lawn, the
      // heap a house came down into. A standing wall is in his way.
      const works = this.world?.works;
      const ground = (x, z) => (this.world
        ? groundHeight(this.world, x, z) + (works ? worksFloor(this.world, x, z).rise : 0) : -100);
      const r = stepWater(m, move, dt, {
        sea: (x, z) => ocean.heightAt(x, z),
        ground,
        // Her side is a wall to a man in the water -- unless it is low enough
        // to haul himself up on, which a boat's is.
        blocked: (x, z) => {
          if (works && worksFloor(this.world, x, z).blocked) return true;
          const h = her(x, z); return !!h && h.rise > MAN.climb;
        },
        // A quay and a sea wall each have their steps and ladders: he can get
        // up out of the sea, or off the beach, onto the town or the walkway.
        ladder: (x, z) => !!works && worksHard(this.world, x, z),
      });
      if (r === 'splash') { audio.splash(60, null); this.hud.alert('In the water, swim'); }
      if (r === 'climbed') this.hud.alert('Up the steps');
      const h = her(m.x, m.z);
      if (h && h.rise <= MAN.climb && (move.fwd || move.side)) {
        // Up her side and onto her deck.
        m.aboard = true;
        m.x = h.x; m.z = h.z; m.y = h.deck;
        m.yaw = wrapAngle(m.yaw - view.group.rotation.y);
        m.vy = 0; m.grounded = true; m.swimming = false;
        this.hud.alert('Back aboard');
      } else if (h && h.rise > 0) {
        // She has come down on him: he is shoved out from under her side.
        const out = Math.sign(h.x) || 1;
        let lx = h.x;
        for (let n = 0; n < 200 && onPlan(map, lx, h.z); n++) lx += out * 0.4;
        const p = view.group.localToWorld(new THREE.Vector3(lx, 0, h.z));
        m.x = p.x; m.z = p.z;
      }
    }
    const where = this.manWhere();
    if (where !== this.manSaid) {
      this.manSaid = where;
      this.hud.setHumanSight({ where });
    }
  }

  /** Where his eye is in the world and which way he is looking. */
  manEye(out = new THREE.Vector3(), dir = new THREE.Vector3()) {
    const m = this.man;
    const view = this.scene.shipViews.get(m.ship ?? this.shipId);
    let yaw = m.yaw;
    if (m.aboard && view) {
      view.group.updateMatrixWorld(true);
      out.set(m.x, m.y + MAN.eye, m.z);
      view.group.localToWorld(out);
      yaw = m.yaw + view.group.rotation.y;
    } else out.set(m.x, m.y + MAN.eye, m.z);
    const c = Math.cos(m.pitch);
    dir.set(Math.sin(yaw) * c, Math.sin(m.pitch), Math.cos(yaw) * c);
    return { pos: out, dir };
  }

  /** Go and stand behind one of her searchlights, and switch it on. */
  enterLamp(k) {
    const view = this.scene.shipViews.get(this.shipId);
    if (this.sunk || !view || !view.lamps || !view.lamps.lamps[k]) return;
    if (this.gun) this.manGun(null);
    const l = this.ownLamps()[k];
    if (!l) return;
    this.lamp = { k, name: view.lamps.plan.lamps[k].name, sentAt: 0 };
    // Trained out on her own side to start with, which is where a lamp on
    // that wing is looking when it is not looking at anything.
    if (!l.on && Math.abs(l.yaw) < 1e-3) {
      l.yaw = view.lamps.lamps[k].rest;
      l.pitch = -0.04;
    }
    l.on = true;
    view.lamps.held = k;
    this.sendLamp(k);
    this.watching = null;
    this.hud.setWatching(null);
    this.hud.setWatchBanner(null);
    this.freeCamera(false);
    if (this.hud.panel) this.hud.togglePanel(this.hud.panel);
    this.hud.setLampSight({ name: this.lamp.name, on: true });
    this.hud.alert(`${this.lamp.name}: drag to train`);
    audio.click();
  }

  /** Come away from the searchlight. It stays as it was left: lit, if it was. */
  leaveLamp(quiet = false) {
    if (!this.lamp) return;
    this.lamp = null;
    const own = this.scene.shipViews.get(this.shipId);
    if (own?.lamps) own.lamps.held = -1;
    this.hud.setLampSight(null);
    this.input.orbiting = false;
    if (!quiet) audio.click();
  }

  /** The switch on the lamp you are behind. */
  switchLamp() {
    if (!this.lamp) return;
    const l = this.ownLamps()[this.lamp.k];
    if (!l) return;
    l.on = !l.on;
    this.sendLamp(this.lamp.k);
    this.hud.setLampSight({ name: this.lamp.name, on: l.on });
    audio.click();
  }

  /** The drag, on the lamp: round and up and down, told to the ship a few times a second. */
  trainLamp() {
    const m = this.input.takeMouse();
    const l = this.ownLamps()[this.lamp.k];
    if (!l) return;
    if (m.x || m.y) {
      // Dragging right looks right, which is to starboard: her -x, a smaller
      // yaw. Dragging up looks up.
      l.yaw = wrapAngle(l.yaw - m.x);
      l.pitch = clamp(l.pitch - m.y, LAMP_PITCH.min, LAMP_PITCH.max);
      this.lampDirty = true;
    }
    const now = performance.now();
    if (this.lampDirty && now - (this.lamp.sentAt || 0) > 120) {
      this.lamp.sentAt = now;
      this.lampDirty = false;
      this.sendLamp(this.lamp.k);
    }
  }

  sendLamp(k) {
    const l = this.ownLamps()[k];
    if (!l) return;
    this.net.send({ t: 'lamp', k, on: l.on, yaw: l.yaw, pitch: l.pitch });
    this.hud.setLampsLit(this.ownLamps());
  }

  onOwnSunk() {
    this.leaveLamp(true);
    this.sunk = true;
    this.hud.setSunk(true);
    this.hud.alert('Abandon ship');
    this.input.releaseLock();
    // The camera stays with her.
    //
    // It used to be put straight onto whatever of the division was still
    // afloat, and onto the chart two thousand metres up if nothing was -- so
    // the one ship in the action a captain could not watch go down was his
    // own, and the chart view answered a drag by sliding a map about. She is
    // the thing worth watching at that moment, so the camera is put on her and
    // left there; every other mark on the plot is still one tap away.
    // And it is left exactly where it was: no cut, no zoom, no orbit put on
    // her from somewhere else. She is going down in front of you.
    // The flag shifts anyway, because the fight goes on -- but shifting the
    // flag and moving the camera are two different things and used to be one.
    // Her helm answers the chart from here; see `conned`.
    const next = this.nextAfloat();
    if (next) {
      this.flag = next.i;
      this.selected = next.i;
      this.hud.setSelected(this.selected);
      this.hud.alert(`Flag transferred to ${next.n}`);
    }
  }

  /**
   * Two ships have met.
   *
   * Steel on steel, not an explosion: a deep grinding crash, a sheet of spray
   * thrown up between them and plating going in where each of them was
   * struck. Where it went in is in each ship's own frame, so the hole is in
   * her stem or her side wherever she has moved to by the time it is drawn.
   */
  onCollide(ev, d) {
    const fx = this.scene.effects;
    const big = clamp((ev.v || 0) / 10, 0.2, 1.6);
    // Steel into steel. Nothing in a collision burns unless something
    // explodes, and a collision only sets off what it breaks into -- which
    // the battle settles and sends as its own detonation (see ram in sim.js).
    // What is seen here is the sea thrown up between them, plating torn off
    // and falling cold into the water, and the sparks of it grinding.
    if (ev.kind === 'rise' || ev.kind === 'keel') {
      // Under her keel: what comes up is sea, thrown up round her by a boat's
      // buoyancy or by her bottom going over one, and the wreckage of a boat
      // that broke on her.
      fx.splash(ev.x, ev.z, 200 + big * 260, { kind: 'bow' });
      if ((ev.out || []).some((o) => o.what === 'split')) this.scene.debris.burst(ev.x, 1, ev.z, 2 + big * 3, 0.4, 0);
    } else {
      fx.splash(ev.x, ev.z, 90 + big * 160, { kind: 'bow' });
      if (big > 0.35) this.scene.debris.burst(ev.x, 4, ev.z, 1 + big * 3, 0.35, 0);
      fx.sparks?.shower(ev.x, 5, ev.z, Math.round(12 + big * 30), { speed: 18 + big * 16, life: 0.9, ny: 0.5, spread: 1 });
    }
    if (ev.kind === 'rise' || ev.kind === 'keel') audio.slam({ x: ev.x, y: -2, z: ev.z }, 0.4 + big * 0.5);
    audio.crash({ x: ev.x, y: 3, z: ev.z }, ev.v || 0);
    for (const o of ev.out || []) {
      const view = this.scene.shipViews.get(o.ship);
      // A cut or a lost bow is drawn by the cut itself (see onCut).
      if (!view || o.what === 'cut' || o.what === 'chop' || o.what === 'split') continue;
      const cls = view.cls;
      const fb = freeboardOf(cls);
      // Her stem goes in at and above her waterline; a gash in her side runs
      // down below it, which is where the water comes in; a boat run over or
      // come up under her is along her bottom.
      const y = o.what === 'keel' ? -cls.hull.draft * 0.85
        : o.what === 'crush' ? 0
          : o.what === 'gash' || o.what === 'scrape' ? 0.5 : fb * 0.4;
      // The same tear on every client: shaped by where on her it was.
      const seed = Math.round(o.lx * 7 + o.lz * 13 + (ev.x || 0) * 3 + (ev.z || 0) * 5 + o.ship * 31);
      if (o.what === 'scratch') {
        // Scraped, not holed: a streak along her as long as she was moving.
        view.scrapeAt(o.lx, y, o.lz, 1.5 + (ev.v || 0) * 0.35, Math.max(0.3, o.r || 0.3), seed);
        continue;
      }
      view.stove(o.lx, y, o.lz, Math.max(0.8, o.r || 1.5), seed, o.what);
    }
    // Who hit whom, for the people who were there.
    const mine = ev.a === this.shipId || ev.b === this.shipId;
    if (mine) {
      const other = ev.a === this.shipId ? ev.b : ev.a;
      const name = this.names.get(other) || 'another ship';
      const me = (ev.out || []).find((o) => o.ship === this.shipId);
      const what = me ? me.what : 'scrape';
      const rose = ev.kind === 'rise';
      this.hud.alert(what === 'scratch' ? `Collision with ${name}, plating scraped`
        : what === 'smash' ? `Collision with ${name}, our bow is stove in`
        : what === 'gash' ? `Rammed by ${name}, holed`
          : what === 'dent' ? `We have rammed ${name}`
            : what === 'split' ? (rose ? `Surfaced under ${name}, our hull has broken in two` : `Run down by ${name}, our hull has broken in two`)
              : what === 'crush' ? (rose ? `Surfaced under ${name}, tower and casing crushed` : `Run down by ${name}, tower and casing crushed`)
                : what === 'keel' ? (rose ? `${name} surfaced under us, bottom holed` : `We have run over ${name}, bottom holed`)
                  : `Collision with ${name}`);
      this.shake = Math.max(this.shake, 0.4 + big * 0.5);
      audio.alarm();
    } else {
      const ours = [ev.a, ev.b].some((i) => {
        const v = this.scene.shipViews.get(i);
        return v && v.team === this.team;
      });
      if (ours && d < 1) this.hud.ribbon('COLLISION');
    }
  }

  /**
   * A piece of a ship has been cut off her: another ship's stem right through
   * her, or her own bow torn away on something it could not go through.
   *
   * She is torn open where it happened (see cutHer in scene.js), and the piece
   * that went is let go into the sea beside her.
   */
  onCut(ev) {
    const view = this.scene.shipViews.get(ev.ship);
    const fx = this.scene.effects;
    if (view) {
      view.cutHer(ev.at, ev.keep, { v: ev.v || 0, h: ev.h ?? view.group.rotation.y });
      // Where she parted, in the world.
      view.group.updateMatrixWorld(true);
      const p = new THREE.Vector3(0, 2, ev.at * view.cls.hull.length / 2);
      view.group.localToWorld(p);
      const size = 0.5 + view.cls.hull.length / 320;
      const near = this.distanceFade(p.x, p.z);
      // Cut by a stem, she is torn, not blown: plating and the sea, and no
      // fire. Anything else that parts her went off to do it.
      const rammed = ev.why === 'ram';
      this.scene.debris.burst(p.x, 6, p.z, (rammed ? 3 : 6) + size * (rammed ? 3 : 6), rammed ? 0.5 : 0.9, rammed ? 0 : 1);
      fx.splash(p.x, p.z, (rammed ? 260 : 420) + size * (rammed ? 200 : 300), { kind: rammed ? 'bow' : 'bomb' });
      if (!rammed) fx.splash(p.x + (Math.random() - 0.5) * 12, p.z + (Math.random() - 0.5) * 12, 300, { kind: 'shell' });
      // And everything in her bunkers on that length of her, onto the sea.
      this.scene.oil.spill(p.x, p.z, 40 + view.cls.hull.length * 0.6, false);
      audio.tear({ x: p.x, y: 3, z: p.z }, size);
      this.shake = Math.max(this.shake, ev.ship === this.shipId ? 1.2 : 0.4 * near);
    }
    const lost = cutLoses(ev.at, ev.keep);
    const ends = lost.length === 1 && (lost[0] === 'bow' || lost[0] === 'stern');
    const who = ev.ship === this.shipId ? 'We have' : `${this.names.get(ev.ship) || 'A ship'} has`;
    const whose = ev.ship === this.shipId ? 'our' : 'her';
    this.hud.alert(ends ? `${who} lost ${whose} ${lost[0]}` : `${who} been cut in two`);
    if (ev.by === this.shipId && ev.ship !== this.shipId) this.hud.ribbon(ends ? 'BOW TORN OFF' : 'CUT IN TWO', 'cit');
  }

  /**
   * What a ship does on the way down that the rest of the battle has to hear.
   *
   * The model works out what is happening to her -- her back going, the
   * magazine the fire finally reached, the oil coming up out of her bunkers --
   * because that follows from her damage and her attitude and nothing else
   * knows those. What it cannot do is make a noise, throw wreckage, or put
   * oil on the sea, because none of those belong to one ship. So it puts what
   * happened into a list in its own frame and this empties it.
   */
  deathThroes(view, s, x, z, h) {
    const fx = this.scene.effects;
    const near = this.distanceFade(x, z);
    view.group.updateMatrixWorld(true);
    for (const t of view.throes) {
      // Her own frame into the world: she is heeled, trimmed and half under,
      // and a thing that happened forty metres abaft her bridge happened where
      // her bridge actually is.
      // (What a piece of her does on its own is put in the world already.)
      const p = new THREE.Vector3(t.x || 0, 2, t.z || 0);
      if (!Number.isFinite(t.x)) view.group.localToWorld(p);
      const wx = Number.isFinite(p.x) ? p.x : x;
      const wz = Number.isFinite(p.z) ? p.z : z;
      if (t.kind === 'break') {
        // Steel parting under its own weight: not an explosion, a tearing --
        // and then a great deal of the ship falling into the sea at once.
        this.scene.debris.burst(wx, 6, wz, 5 + (t.size || 0) * 5, 0.8);
        fx.splash(wx, wz, 340);
        audio.tear({ x: wx, y: 3, z: wz }, t.size || 1);
        this.shake = Math.max(this.shake, s.i === this.shipId ? 0.9 : 0.35 * near);
        const who = this.names.get(s.i) || 'A ship';
        if (t.whole !== false) this.hud.alert(`${who}: broken in two`);
      } else if (t.kind === 'blast') {
        // The fire got to what was left of her ammunition.
        this.scene.holdLinks?.(4);
        fx.magazine(wx, 8, wz, t.size || 1);
        this.scene.debris.burst(wx, 14, wz, 9 + (t.size || 1) * 8, 1, 0);
        fx.splash(wx, wz, 800);
        // Heard everywhere, like any magazine.
        audio.magazine({ x: wx, y: 8, z: wz });
        this.shake = Math.max(this.shake, s.i === this.shipId ? 1.5 : 0.8);
        const who = this.names.get(s.i) || 'A ship';
        this.hud.alert(`${who}: blown up`);
        // And her oil goes up with her.
        this.scene.oil.spill(wx, wz, 90 + (t.size || 1) * 120, true);
      } else if (t.kind === 'slam') {
        // The half that came up falling back flat into the sea: thousands of
        // tonnes of steel arriving at once, and the biggest splash of the day.
        fx.splash(wx, wz, 520 + (t.size || 1) * 380, { kind: 'bomb' });
        fx.splash(wx + (Math.random() - 0.5) * 30, wz + (Math.random() - 0.5) * 30,
          380 + (t.size || 1) * 200, { kind: 'shell' });
        audio.slam({ x: wx, y: 0, z: wz }, t.size || 1);
        this.shake = Math.max(this.shake, s.i === this.shipId ? 0.7 : 0.25 * near);
      } else if (t.kind === 'flotsam') {
        this.scene.debris.flotsam(s.x, s.z, view.cls.hull.length * 0.8, s.h || 0, t.n);
      } else if (t.kind === 'oil') {
        this.scene.oil.spill(wx, wz, t.volume || 30, !!t.burning);
      }
    }
    view.throes.length = 0;
  }

  /**
   * Whether the last of a ship going down has been seen: she is well under,
   * with no bottom there for her to come to rest on, nothing of hers still in
   * the air or on the water, and nobody's camera on her.
   */
  lostUnder(view, s, isSelf) {
    return !view.group.visible && !isSelf && !view.going.rest && view.going.floor === Infinity
      && !view.severed && !(view.tossed && view.tossed.live?.length) && !view.wake.mesh.visible
      && !(this.watching && this.watching.id === s.i) && this.selected !== s.i;
  }

  /** Her oil, still coming up from a ship that has gone (see ShipView.stepFounder). */
  seep(u, s, dt) {
    u.t += dt;
    u.oil -= dt;
    if (u.oil > 0) return;
    u.oil = 1.1;
    this.scene.oil.spill(s.x, s.z, u.len * u.len * 0.0075 * (0.35 + u.wrecked) * Math.max(0.12, 1 - u.t / 45),
      (s.fr ? Math.max(...s.fr) / 9 : 0) > 0.28);
  }

  /** The nearest of your side still afloat, for the flag to shift to. */
  nextAfloat() {
    const snap = this.snapshots[this.snapshots.length - 1];
    if (!snap) return null;
    let best = null;
    let near = Infinity;
    for (const s of snap.ships) {
      if (s.tm !== this.team || !s.a || s.i === this.shipId) continue;
      const d = dist(this.localShip.x, this.localShip.z, s.x, s.z);
      if (d < near) { near = d; best = s; }
    }
    return best;
  }

  /** A ship in the battle by her id: her captain, her name, her side. */
  whoIs(id) {
    if (id == null) return null;
    const r = (this.roster || []).find((q) => q.id === id);
    if (!r) return null;
    return { captain: r.name, ship: SHIP_CLASSES[r.cls]?.name || r.cls, team: r.team, cls: r.cls };
  }

  /** What fired from a gun position ashore, for the damage book. */
  batteryName(id) {
    const snap = this.snapshots && this.snapshots[this.snapshots.length - 1];
    const g = snap && (snap.batteries || []).find((q) => q.i === id);
    return g ? (BATTERIES[g.b]?.name || 'Shore battery') : null;
  }

  /**
   * What happened, seen and heard. Each on its own: one that goes wrong is one
   * splash missing, not the rest of a broadside, and the sinking that came
   * after it, with it.
   */
  onEvents(events, late = false) {
    const one = [null];
    for (const ev of events) {
      one[0] = ev;
      try { this.drawEvents(one, late); } catch (e) {
        this.fault(ev && ev.e, e);
      }
    }
  }

  /** Something that would not draw. It is left out; the rest of the frame goes on. */
  fault(what, e) {
    this.faults = (this.faults || 0) + 1;
    if (this.faults <= 5) console.error(`Steel Currents: ${what} would not draw`, e);
  }

  drawEvents(events, late = false) {
    const fx = this.scene.effects;
    // The bridge you are standing on.
    const bridge = this.conned();
    for (let ev of events) {
      // An entry in a ship's damage book: nothing to see or hear.
      if (ev.e === 'dmg') { this.hitBook.add(ev.ship, ev.h); continue; }
      // Who hurt what, for the event log alone (see shared/battlelog.js).
      if (ev.e === 'blow' || ev.e === 'lost') { this.eventLog?.note(ev); continue; }
      ev = this.strikeEvent(this.liftEvent(ev));
      // Where a round struck and when, for the round itself: it is flown on
      // to that point and put out there (see the shells in syncEntities).
      if (!late && ev.e === 'hit' && ev.si != null && Number.isFinite(ev.tk)) {
        (this.shellImpacts || (this.shellImpacts = new Map()))
          .set(ev.si, { x: ev.x, y: ev.y ?? 8, z: ev.z, st: ev.tk * DT,
            // And on whom, where on her: she may be drawn a little off where
            // the battle has her -- our own ship is drawn where she is now.
            on: ev.victim, l: Number.isFinite(ev.ly) ? ev : null });
      }
      if (!late && this.holdBack(ev)) continue;
      this.eventLog?.note(ev);
      // Felt, close to the man or the tank in hand: see immersion.js.
      if (!late || GUNS_LATE.has(ev.e)) this.feelEvent(ev);
      const d = this.distanceFade(ev.x, ev.z);
      switch (ev.e) {
        // The word a second before a weapon goes: nothing is heard of it.
        case 'order': break;
        // The soldiers ashore: see troops.js.
        case 'rf': case 'wd': case 'kia': case 'ping': case 'gren': case 'barracks': case 'barracksDown':
        case 'troopsAshore': case 'squadOrders': case 'jump':
          this.troopEvent(ev);
          break;
        case 'muzzle': {
          // On the muzzles, one flash a barrel.
          //
          // The simulation says which ship fired and which mounting; where the
          // barrels of that mounting are is the model's business, and it is
          // the only thing that knows -- with the turret trained, the guns
          // elevated, and the ship herself rolling and down by the head. It
          // used to be put at the middle of the barbette at a height guessed
          // from her superstructure, so a battleship's salvo went off inside
          // her own turret roof.
          const view = this.scene.shipViews.get(ev.ship);
          let lit = false;
          let heard = null;
          if (view) {
            // `dp` is a dual-purpose gun of her light battery, which the
            // model holds with the rest of her light mountings.
            const kind = ev.t != null ? 'turret' : ev.s != null ? 'sec' : ev.dp != null ? 'aa' : null;
            const which = ev.t != null ? ev.t : ev.s != null ? ev.s : ev.dp;
            // And it is laid where it fired, not on whatever aeroplane is
            // nearest: a dual-purpose gun shooting at a ship points at her.
            if (ev.dp != null) view.holdLight(ev.dp, ev.b, ev.up ?? ev.el ?? null, 4);
            if (kind) {
              // And which way each barrel is laid, elevation and all: the
              // blast goes out along the bore, and a gun cocked up at twenty
              // degrees for a long shot throws its smoke up into the air.
              const aims = [];
              const pts = view.muzzles(kind, which, [], aims);
              this.shellFlight.fired(ev.sh, pts, (ev.tk ?? 0) * DT);
              for (let i = 0; i < pts.length; i++) {
                const p = pts[i];
                fx.muzzle(p.x, p.y, p.z, ev.b, ev.cal, aims[i]);
                if (!heard) heard = { x: p.x, y: p.y, z: p.z };
                lit = true;
              }
            }
          }
          // A coast gun: out of the muzzles of its model, which run back.
          const shore = !lit && ev.battery ? this.scene.batteryViews.get(ev.battery) : null;
          if (shore && shore.guns?.length) {
            const ends = [];
            for (let gi = 0; gi < shore.guns.length; gi++) {
              const gun = shore.guns[gi];
              // Shot off, or split: that one says nothing any more.
              if (gun.dead || (ev.br && !ev.br[gi])) continue;
              const bore = gun.mouth || gun.node;
              bore.updateWorldMatrix(true, false);
              const p = new THREE.Vector3(0, 0, gun.muzzleZ).applyMatrix4(bore.matrixWorld);
              const d = new THREE.Vector3(0, 0, 1).transformDirection(bore.matrixWorld);
              const up = ev.up ?? Math.asin(clamp(d.y, -1, 1)), c = Math.cos(up);
              fx.muzzle(p.x, p.y, p.z, ev.b, ev.cal, { x: Math.sin(ev.b) * c, y: Math.sin(up), z: Math.cos(ev.b) * c });
              heard ||= { x: p.x, y: p.y, z: p.z };
              ends.push(p);
            }
            this.shellFlight.fired(ev.sh, ends, (ev.tk ?? 0) * DT);
            shore.fired = 0;
            shore.laid = ev.up;
            lit = true;
          }
          // A mounting the scene has not built falls back on where the
          // simulation says the muzzle is, which is the same point, less the roll.
          if (!lit && ev.battery && ev.up > 0.6) {
            // A mortar cocked up at sixty degrees and more: the blast goes up
            // the bore, out of the muzzle five metres over the carriage.
            const c = Math.cos(ev.up);
            const aim = { x: Math.sin(ev.b) * c, y: Math.sin(ev.up), z: Math.cos(ev.b) * c };
            fx.muzzle(ev.x + aim.x * 5, (ev.y ?? 18) + aim.y * 3, ev.z + aim.z * 5, ev.b, ev.cal, aim);
          } else if (!lit) fx.muzzle(ev.x, ev.y ?? 18, ev.z, ev.b, ev.cal);
          audio.gun(ev.cal, heard || { x: ev.x, y: ev.y ?? 18, z: ev.z }, ev.b || 1);
          if (ev.ship === this.shipId && getSettings().recoil) this.kick(ev.cal);
          if (this.commandBat && this.commandBat.tank && ev.battery === this.commandBat.id) {
            this.tankFired(ev);
            const own = this.scene.batteryViews.get(ev.battery);
            if (own) own.fired = 0;
          }
          break;
        }
        case 'rocket': {
          // A rocket off a launcher's rail: the backblast thrown back off the
          // rear of the rail it left, and the dust it tears off the ground
          // behind the lorry. Out of the model when there is one, because only
          // the model knows which rail that was and where it is pointing.
          const view = this.scene.batteryViews.get(ev.battery);
          const L = view && view.launcher;
          const at = { x: ev.x, y: ev.y, z: ev.z };
          if (L) {
            const r = L.rockets[L.order[(ev.n || 0) % L.order.length]];
            r.node.updateMatrixWorld(true);
            const p = r.node.getWorldPosition(new THREE.Vector3());
            const back = new THREE.Vector3(0, 0, -1).transformDirection(r.node.matrixWorld);
            // It starts from where it lay on its rail, and is seen to run up it.
            this.shellFlight.fired(ev.sh, [p], (ev.tk ?? 0) * DT);
            p.addScaledVector(back, 0.7);
            fx.rocketBlast(p.x, p.y, p.z, back.x, back.y, back.z, 1.5, ev.y - 2);
            at.x = p.x; at.y = p.y; at.z = p.z;
          } else {
            const c = Math.cos(ev.el || 0.4);
            fx.rocketBlast(ev.x, ev.y, ev.z, -Math.sin(ev.b) * c, -Math.sin(ev.el || 0.4), -Math.cos(ev.b) * c, 1.5, ev.y - 2);
          }
          audio.rocket(at);
          break;
        }
        case 'aa': {
          // The light battery opening up: tracer reaching out to the squadron
          // and, from the heavy mountings, the black puffs bursting round it.
          // Where the squadron is in the sky is the client's business -- the
          // simulation flies a squadron on the water plane -- so the height
          // comes off the aeroplane the scene is already drawing.
          const pl = (this.planesNow || []).find((q) =>
            Math.abs(q.x - ev.tx) < 260 && Math.abs(q.z - ev.tz) < 260);
          // Or a formation of heavies, which does carry its own height. Five
          // thousand feet of tracer looks nothing like the two hundred metres
          // a torpedo bomber gets, and drawing the one for the other put every
          // burst meant for a bomber stream into the sea alongside the ship.
          const hv = pl ? null : (this.bombersNow || []).find((q) =>
            Math.abs(q.x - ev.tx) < 400 && Math.abs(q.z - ev.tz) < 400);
          // A missile carries its own height on the event: it is ten metres
          // over the sea, not where an aeroplane would be.
          const ty = ev.ty != null ? ev.ty : pl ? this.planeHeight(pl) : (hv ? hv.y : 220);
          const view = this.scene.shipViews.get(ev.ship);
          // Out of the guns that are actually pointing at her.
          //
          // The simulation counts the barrels that bear and works out what
          // they do to the squadron; the model knows which mountings those
          // are. Her battery is put on what the word names, and each mounting
          // that is round on it sends its tracer down its own barrels, as close
          // and as fast as that gun shoots. One still coming round fires nothing
          // yet, rather than out of the side of its shield.
          if (view) {
            const missile = ev.ty != null ? (this.missilesNow || []).find((q) => Math.hypot(q.x - ev.tx, q.y - ty, q.z - ev.tz) < 320) : null;
            const at = this.markFinder(missile ? 'm' : pl ? 'p' : hv ? 'b' : null, (missile || pl || hv || {}).i, { x: ev.tx, y: ty, z: ev.tz });
            const E = view.engage(missile ? `m${missile.i}` : pl ? `p${pl.i}` : hv ? `b${hv.i}` : 'at', at, 1.4);
            const mark = E.at();
            // The automatic guns only. A dual-purpose mounting fires its own
            // rounds, a reload at a time, and they come on their own events, and
            // a close-in weapon's come on its own as well.
            view.notAuto ||= new Set([...dpMounts(view.cls).map((q) => q.i),
              ...view.aaGuns.flatMap((g, k) => (g.ciws || /Phalanx|Kashtan|AK-630/.test(g.name || '') ? [k] : []))]);
            const on = mark ? view.lightOn(mark, 0.16, [], view.notAuto) : [];
            let bores = 0;
            for (const k of on) bores += view.aaMounts[k].userData.muzzles.length;
            // So many rounds a burst and no more, however many guns are up.
            const each = clamp(Math.round(36 / Math.max(1, bores)), 1, 4), part = Math.min(1, 44 / Math.max(1, bores));
            const aim = { x: mark?.x, y: mark?.y, z: mark?.z }, way = { x: mark?.vx || 0, y: mark?.vy || 0, z: mark?.vz || 0 };
            let fired = 0;
            for (const k of on) {
              if (part < 1 && Math.random() > part) continue;
              const m = view.aaMounts[k], g = view.aaGuns[k];
              // A gun the sea has closed over fires nothing, whatever it was laid on.
              if (muzzleWorld(m, 0, AA_AT).y < 0.4) continue;
              this.scene.flak.salvo((q, out) => muzzleWorld(m, q, out), aim, dispersionOf(g), {
                cal: g?.caliber || ev.cal, barrels: m.userData.muzzles.length, each, gap: 0.28 / each, way, drop: true, effects: fx,
              }, m.userData.wander ||= {});
              fired++;
            }
            // A ship with no light guns of her model's own still puts it up.
            if (!fired && !view.aaMounts.some((m) => m?.userData.muzzles?.length) && view.group.position.y + 14 > 1) {
              this.scene.flak.fire(ev.x, view.group.position.y + 14, ev.z, ev.tx, ty, ev.tz, AA_PLAIN, ev.cal, clamp(Math.round(ev.n / 3), 2, 12), fx);
            } else if (!fired) break;
          } else this.scene.flak.fire(ev.x, 16, ev.z, ev.tx, ty, ev.tz, AA_PLAIN, ev.cal, clamp(Math.round(ev.n / 3), 2, 12), fx);
          audio.aa(ev.cal, ev.n, { x: ev.x, y: view ? view.group.position.y + 14 : 16, z: ev.z });
          break;
        }
        // A missile's launcher getting ready: on her own bridge, the word.
        case 'mslOrder': {
          // A trainable launcher swings onto the bearing it is firing on.
          const v = this.scene.shipViews.get(ev.ship);
          v?.group.userData.trainLauncher?.(ev.at, ev.b, ev.hold);
          v?.hatches?.bear.set(`${ev.k}${ev.at}`, ev.b);
          v?.hatches?.cell.set(`${ev.k}${ev.at}`, ev.c || 0);
          // And the lid over it opens, if there is anybody near enough to see.
          if (v?.hatches && v.group.position.distanceTo(this.scene.camera.position) < LIDS_SEEN) {
            v.hatches.open(ev.k, ev.at, ev.hold || 0.3, ev.b);
          }
          this.scene.missiles.onLight ||= (x, y, z) => audio.rocket({ x, y, z });
          if (ev.ship === bridge) {
            audio.click();
            if (ev.ship === this.shipId) this.hud.missileOrdered?.(ev);
          }
          break;
        }
        case 'mslLaunch': {
          // Off the rail: the booster lighting, and the cloud it leaves the
          // box in.
          const v = this.scene.shipViews.get(ev.ship);
          // Off an aeroplane there is nothing but its own motor, when it
          // lights (see missiles.js).
          if (ev.air || ev.hv) {
            if (!ev.hv) audio.rocket({ x: ev.x, y: ev.y, z: ev.z });
            break;
          }
          // A box-launched Tomahawk goes from the mouth of its box as the
          // box stands now; anything out of a cell, a canister or off an arm
          // from where it is on the ship as she is drawn.
          const box = ev.k === 'tomahawk' && !ev.v && v && v.launcherMouth ? v.launcherMouth(ev.at) : null;
          const where = () => (box ? { o: v.launcherMouth(ev.at), d: v.launcherLine(ev.at), len: 6.2 }
            : v?.hatches?.exit(ev.k, ev.at, v.hatches.bear.get(`${ev.k}${ev.at}`) || 0));
          const from = where() || { o: { x: ev.x, y: ev.y, z: ev.z }, d: { x: 0, y: 1, z: 0 } };
          if (box) v.boxCell(ev.at);
          v?.hatches?.gone(ev.k, ev.at);
          this.scene.missiles.launch(ev.k, from.o, from.d, from, where);
          const cold = !!launchOfKind(ev.k).eject;
          // Lit aboard, it is the motor; thrown out, a thump of gas, and the
          // motor is heard when it lights.
          if (cold) audio.torpedo({ x: ev.x, y: ev.y, z: ev.z });
          else {
            audio.rocket({ x: ev.x, y: ev.y, z: ev.z });
            audio.explosion(0.22, { x: ev.x, y: ev.y, z: ev.z });
          }
          break;
        }
        case 'mslHit': {
          // Into her: a fireball on her deck or against her side, and the
          // plating opened where it went in.
          const big = ev.k === 'tomahawk' ? 500 : 380;
          // (Only a missile for ships ever hits one.)
          fx.hit(ev.x, ev.y, ev.z, 'he', big);
          fx.debris(ev.x, ev.y, ev.z, big / 14);
          const v = this.scene.shipViews.get(ev.victim);
          if (v) v.punch(ev.x, ev.y, ev.z, holeRadius('bomb', ev.k === 'tomahawk' ? 454 : 220), 0.5);
          audio.explosion(Math.min(1, 0.55 + big / 1500), { x: ev.x, y: ev.y, z: ev.z });
          if (ev.owner === this.shipId && ev.i === this.watching?.id) this.missileHold = { x: ev.x, y: ev.y, z: ev.z, t: 2.5 };
          break;
        }
        case 'mslDown':
          // Shot down, or into the sea: a burst in the air and the pieces of
          // it falling.
          if (ev.why === 'ciws' || ev.why === 'flak' || ev.why === 'sam') {
            fx.flakBurst(ev.x, ev.y, ev.z, 180);
            fx.debris(ev.x, ev.y, ev.z, 8);
            audio.explosion(0.35, { x: ev.x, y: ev.y, z: ev.z });
          }
          if (this.watching?.kind === 'missile' && this.watching.id === ev.i) {
            this.missileHold = { x: ev.x, y: Math.max(4, ev.y), z: ev.z, t: 2.5 };
          }
          break;
        // A Standard's warhead going off by what it was sent for: a dirty
        // black-and-orange burst high in the sky, and, if it got it, the
        // pieces of whatever it was coming down.
        // A salvo of flares and chaff off a modern aeroplane.
        case 'chaff':
          fx.flares(ev.x, ev.y, ev.z, ev.f);
          if (this.flight && this.flight.id === ev.i) audio.click();
          break;
        // A missile pulled off its mark by one of them: said to the pilot it
        // was coming for.
        case 'decoyed':
          if (this.flight && this.flight.id === ev.pl) this.hud.alert('Missile decoyed, it went for the flares');
          break;
        case 'samBurst':
          fx.flakBurst(ev.x, ev.y, ev.z, 260);
          if (ev.hit) fx.debris(ev.x, ev.y, ev.z, 10);
          audio.explosion(0.3, { x: ev.x, y: ev.y, z: ev.z });
          if (this.watching?.kind === 'missile' && this.watching.id === ev.i) {
            this.missileHold = { x: ev.x, y: Math.max(4, ev.y), z: ev.z, t: 2.5 };
          }
          break;
        // An ASROC over its mark: the motor falling away and the torpedo
        // going on down under its parachute.
        case 'asrocDrop':
          fx.flakBurst(ev.x, ev.y, ev.z, 60);
          if (this.watching?.kind === 'missile' && this.watching.id === ev.i) {
            this.missileHold = { x: ev.tx, y: 4, z: ev.tz, t: 3.5 };
          }
          break;
        case 'ciws': {
          // A Phalanx at work: a solid rod of tracer from its barrels to the
          // missile it is on, laid on it while it fires.
          const view = this.scene.shipViews.get(ev.ship);
          if (!view) break;
          const at = this.markFinder('m', ev.i, ev);
          view.trackLight(ev.m, at, 0.5);
          const m = view.aaMounts[ev.m], mark = at();
          if (!m || !mark || !m.userData.muzzles?.length) break;
          // Not till it is round on it: the rod of tracer leaves its barrels.
          if (!view.lightOn(mark, 0.12, AA_LIST).includes(ev.m)) break;
          const n = m.userData.muzzles.length;
          let k = 0;
          this.scene.flak.salvo((q, out) => muzzleWorld(m, k++ % n, out), mark, dispersionOf(view.aaGuns[ev.m]), {
            cal: view.aaGuns[ev.m]?.caliber || 20, each: 8, gap: 0.015, first: true,
            way: { x: mark.vx || 0, y: mark.vy || 0, z: mark.vz || 0 }, drop: true, effects: fx,
          }, m.userData.wander ||= {});
          audio.aa(20, 30, muzzleWorld(m, 0, AA_AT));
          break;
        }
        case 'alcmAway': {
          // One of a B-52's cruise missiles away, and what it is going for.
          const ours = ev.tm === this.team;
          const at = { s: 'ship', b: 'ground target', g: 'ground target', a: 'aircraft', m: 'missile' }[ev.tk] || 'target';
          this.hud.alert(ours ? `Nuclear cruise missile away, ${at} (${ev.left} left)`
            : 'Enemy B-52, nuclear cruise missile launched');
          break;
        }
        case 'nukeAway': {
          // The one weapon of a Silverplate formation, gone from her bay.
          const ours = ev.tm === this.team;
          this.hud.alert(ours ? 'Atomic bomb away' : 'Enemy B-29, atomic bomb away');
          break;
        }
        case 'nuke': {
          // The bomb. Seen from everywhere on the map and heard everywhere,
          // late, the further off the later; see nuke.js for what it looks
          // like and the simulation's stepNukes for what it does.
          // On the battle's clock, which the sea runs on: the cloud, the
          // shock and the wave in the water all keep that time.
          const t0 = Number.isFinite(ev.t) ? ev.t
            : (Number.isFinite(this.scene.ocean.clock) ? this.scene.ocean.clock : null);
          // How big: the B-29's bomb is 1, the B-52's warheads a good deal less.
          const k = nukeScale(ev.kt);
          // Drawn no bigger than two and a half times the B-29's, whatever
          // the yield: a bigger cloud hangs a sheet over every kilometre of
          // sea in sight.
          const kv = Math.min(k, 2.5);
          this.scene.nukes.add(ev.x, ev.y, ev.z, !!ev.land, t0, kv);
          this.scene.nukeBlast.add(ev.x, ev.z, !!ev.land, k);
          // Its wave is the sea from here on (see burstSwell).
          if (!ev.land && t0 != null) this.scene.ocean.addBurst(ev.x, ev.z, t0, k);
          (this.nukeAt || (this.nukeAt = new Map())).set(ev.i, { x: ev.x, z: ev.z, k, land: !!ev.land });
          const eye = this.scene.camera.position;
          const far = Math.hypot(eye.x - ev.x, eye.z - ev.z);
          // The flash, as bright as the burst is big and near.
          this.whiteOut(Math.min(1, (0.55 + 0.45 * k) * Math.max(0.45, 1 - far / (26000 * k))), !!ev.land);
          this.shake = Math.max(this.shake, (ev.land ? 3 : 2.2) * Math.max(0.35, 1 - far / 12000) * (0.6 + 0.4 * k));
          if (!ev.land) fx.splash(ev.x, ev.z, 4000 * kv, { kind: 'bomb' });
          audio.nuke({ x: ev.x, y: Math.max(10, ev.y), z: ev.z });
          this.hud.alert('Atomic detonation');
          break;
        }
        case 'nukeHit': {
          // What the blast has done to her, there to be seen: charred on the
          // side it came from, dished in, stripped of what was loose on deck.
          // Worked a little a frame (see stepBlasts).
          const view = this.scene.shipViews.get(ev.ship);
          const at = this.nukeAt && this.nukeAt.get(ev.i);
          // Close in, taken apart: her hull in pieces and her guns scattered.
          if (!view && ev.sh) {
            // Not drawn yet -- the shock got to her before the first sight of
            // her did: she is taken apart the moment she is (see syncEntities).
            (this.pendingShatter || (this.pendingShatter = new Map())).set(ev.ship, { ev, until: performance.now() + 30000 });
          }
          if (view && ev.sh && view.shatter) {
            // Taken apart one ship a frame (see stepBlasts): a fleet inside
            // the lethal ring all cut up in the one frame was the hitch of a
            // second or more just as the shock came through.
            (this.shatterQ || (this.shatterQ = [])).push(() => {
            const p = view.group.position;
            const from = at || { x: p.x + 300, z: p.z };
            // How far in she was: 1 inside the fireball, nothing at the edge
            // of what takes a ship apart at all.
            const k = at ? at.k || 1 : 1;
            const reach = at && at.land ? NUKE.landReach : 1;
            const d = Math.hypot(p.x - from.x, p.z - from.z);
            const f0 = NUKE.fireball * k * reach, f1 = NUKE.lethal * k * reach;
            const force = at ? Math.max(0, Math.min(1, 1 - (d - f0) / Math.max(1, f1 - f0))) : 0.5;
            if (view.shatter(from.x, from.z, force)) {
              fx.explosion(p.x, p.y + 10, p.z, 4 + force * 1.5);
              this.scene.debris.burst(p.x, p.y + 12, p.z, 26 + force * 14, 1.6 + force * 0.8);
              fx.splash(p.x, p.z, 900 + force * 1400);
              // And all along her, the nearer in the more of it: what was in
              // her going up as the shock goes through her.
              const len = view.cls.hull.length;
              const h = view.group.rotation.y;
              const bursts = Math.round(force * Math.min(3, 1 + len / 80));
              for (let i = 0; i < bursts; i++) {
                const z = (i / Math.max(1, bursts - 1) - 0.5) * len * 0.8;
                const bx = p.x + Math.sin(h) * z, bz = p.z + Math.cos(h) * z;
                fx.explosion(bx, p.y + 6, bz, 1.5 + force);
                this.scene.debris.burst(bx, p.y + 8, bz, 6 + force * 6, 1 + force * 0.5);
              }
            }
            });
          } else if (view && at && view.blastSteps) {
            const q = this.blasts || (this.blasts = []);
            // Her own first: it is the ship the captain is looking at.
            const g = view.blastSteps(at.x, at.z, ev.b || 0);
            if (ev.ship === this.shipId) { g.own = true; q.unshift(g); } else q.push(g);
            // And the first of it now, in the frame the shock gets to her.
            // On the clock: a whole fleet is struck in the same tick.
            const until = performance.now() + 1.5;
            try {
              for (let k = 0; k < 4 && (k === 0 || performance.now() < until); k++) {
                if (g.next().done) { q.splice(q.indexOf(g), 1); break; }
              }
            } catch { /* the rest a frame at a time */ }
          }
        }
          // The shock has reached one of ours.
          if (ev.ship === this.shipId) {
            this.shake = Math.max(this.shake, 1.8);
            this.hud.alert(ev.b >= 1 ? 'Caught in the blast' : 'Blast wave, heavy damage');
          }
          break;
        case 'nukeWave':
          // The third thing it does: the sea it shoved aside, coming back.
          if (ev.ship === this.shipId) {
            this.shake = Math.max(this.shake, Math.min(1.6, 0.3 + ev.h / 16));
            this.hud.alert(ev.cap === 2 ? `Capsized by the wave, ${Math.round(ev.h)} m sea`
              : ev.cap === 1 ? `Laid on her beam ends, ${Math.round(ev.h)} m sea`
                : `Wave from the burst, ${Math.round(ev.h)} m sea`);
          } else if (ev.cap === 2) {
            const who = this.names.get(ev.ship);
            if (who) this.hud.alert(`${who} capsized by the wave`);
          }
          break;
        case 'airburst':
          // A heavy round's time fuse running out in the sky.
          fx.flakBurst(ev.x, ev.y, ev.z, ev.cal);
          audio.explosion(Math.min(0.5, 0.12 + ev.cal / 600), { x: ev.x, y: ev.y, z: ev.z });
          break;
        case 'splash': fx.splash(ev.x, ev.z, ev.cal, { kind: ev.bomb ? 'bomb' : 'shell' }); audio.splash(ev.cal, { x: ev.x, y: 1, z: ev.z }, !!ev.bomb); break;
        // Monster One. Her breath gathering is told to everybody: there is
        // nobody on the sea who would not see her plates lighting up.
        case 'moUnder': {
          if (ev.tm === this.team) this.hud.alert('Monster One is going in under her');
          break;
        }
        case 'moCharge': {
          const ours = ev.tm === this.team;
          if (ev.up) this.hud.alert(ours ? 'Monster One is under her keel, gathering her breath' : 'Blue light under the water, Monster One is beneath us');
          else this.hud.alert(ours ? 'Monster One is gathering her atomic breath' : 'Monster One is charging her atomic breath, take cover');
          const v = this.scene.shipViews.get(ev.ship);
          if (v) audio.breathCharge({ x: v.group.position.x, y: ev.up ? -20 : 60, z: v.group.position.z }, ev.up ? MONSTER.under.charge : MONSTER.breath.climb + MONSTER.breath.throat);
          break;
        }
        case 'moFire': {
          this.hud.alert(ev.up ? 'Atomic breath, up through her keel' : 'Atomic breath');
          // Up through a ship: the sea over her thrown up around the beam.
          if (ev.up) fx.splash(ev.x, ev.z, 1400, { kind: 'bomb' });
          const v = this.scene.shipViews.get(ev.ship);
          if (v) audio.breathFire({ x: v.group.position.x, y: 60, z: v.group.position.z });
          this.shake = Math.max(this.shake || 0, 0.6);
          break;
        }
        case 'moRoar': audio.roar({ x: ev.x, y: 60, z: ev.z }); break;
        case 'moTail': {
          if (ev.land) {
            // Her tail come down on the land: earth and whatever stood there
            // thrown up, and the ground shaking.
            const g = groundHeight(this.scene.world, ev.x, ev.z);
            fx.debris(ev.x, g + 4, ev.z, 26);
            fx.dust(ev.x, g + 2, ev.z, 6);
            this.scene.worksView?.blast(ev.x, ev.z, 600);
            audio.slam({ x: ev.x, y: g + 1, z: ev.z }, 1.6);
            break;
          }
          fx.splash(ev.x, ev.z, ev.at ? 900 : 600, { kind: 'bomb' });
          audio.slam({ x: ev.x, y: 1, z: ev.z }, 2);
          if (ev.at) audio.crash({ x: ev.x, y: 4, z: ev.z }, 12);
          break;
        }
        case 'moGrab': {
          audio.crash({ x: ev.x, y: 4, z: ev.z }, 9);
          // Where her claws close on the hull it is dented in.
          {
            const tv = ev.at ? this.scene.shipViews.get(ev.at) : null;
            const mv = this.scene.shipViews.get(ev.ship);
            if (tv && mv) {
              const rig = mv.group.userData.monster;
              let palms = rig && rig.palms ? rig.palms() : null;
              if (!palms) {
                const g = mv.group, h = g.rotation.y;
                const fx = Math.sin(h), fz = Math.cos(h), rx = -Math.cos(h), rz = Math.sin(h);
                const y = tv.group.position.y + 6;
                palms = [-9, 9].map((s) => new THREE.Vector3(g.position.x + fx * 38 + rx * s, y, g.position.z + fz * 38 + rz * s));
              }
              palms.forEach((w, k) => tv.clawDents(w.x, w.y, w.z, (ev.ship * 31 + ev.at * 7 + k) >>> 0));
              // Her plating's corners numbered now, on a frame of their own,
              // so the first piece she tears out of her does not wait on it.
              if (tv.plating) (tv.jobs || (tv.jobs = [])).push(() => tv.plating && tv.plating.cornerIds());
            }
          }
          fx.splash(ev.x, ev.z, 500, { kind: 'bomb' });
          if (ev.at === this.shipId) this.hud.alert('Monster One has you in her hands');
          break;
        }
        // Her hands into the works ashore: a building, or a slab of wall,
        // torn up out of the ground.
        case 'moRip': {
          const g = groundHeight(this.scene.world, ev.x, ev.z);
          const L = readLump(ev.l);
          fx.debris(ev.x, g + 6, ev.z, 30);
          for (let k = 0; k < 4; k++) fx.dust(ev.x + (Math.random() - 0.5) * (L?.w || 12), g + 2, ev.z + (Math.random() - 0.5) * (L?.d || 12), 5);
          this.scene.worksView?.blast(ev.x, ev.z, 400);
          audio.crash({ x: ev.x, y: g + 6, z: ev.z }, 16);
          break;
        }
        // Out of her hands, thrown or let fall: drawn on its way on this
        // screen, off where it left them and where it comes down.
        case 'moToss': {
          const L = readLump(ev.l);
          const works = this.scene.worksView;
          if (!L || !works) break;
          let mesh = null;
          try { mesh = works.lumpMesh(L); } catch (e) { mesh = null; }
          if (!mesh) break;
          this.scene.scene.add(mesh);
          // From where it is drawn in her hands, if she is in sight.
          const mv = this.scene.shipViews.get(ev.ship);
          const held = mv?.lumpMesh;
          const x0 = held ? held.position.x : ev.x0, z0 = held ? held.position.z : ev.z0;
          const y0 = held ? held.position.y : ev.y0;
          (this.moFlights || (this.moFlights = [])).push({
            i: ev.i, mesh, t: 0, T: ev.T, x0, z0, y0, x1: ev.x1, z1: ev.z1, h: ev.h,
            // Down onto the ground where it lands, or into the sea, by its middle.
            y1: Math.max(0, groundHeight(this.scene.world, ev.x1, ev.z1)) + (L.h || 6) * 0.3,
            spin: ev.drop ? 0.4 : 2.2 * (ev.i % 2 ? 1 : -1), turn: held ? held.rotation.y : 0,
          });
          if (mv) mv.lumpHide = performance.now() + 500;
          if (!ev.drop) audio.roar({ x: ev.x0, y: 60, z: ev.z0 }, { level: 0.45, dur: 0.8 });
          break;
        }
        case 'moLand': {
          this.dropMonsterLump(ev.i);
          const g = Math.max(0, groundHeight(this.scene.world, ev.x, ev.z));
          if (ev.land) {
            fx.hit(ev.x, g + 4, ev.z, 'he', 300 * (ev.big || 1));
            fx.debris(ev.x, g + 4, ev.z, 30 + 20 * (ev.big || 1));
            for (let k = 0; k < 3; k++) fx.dust(ev.x + (Math.random() - 0.5) * 20, g + 2, ev.z + (Math.random() - 0.5) * 20, 6 + 3 * (ev.big || 1));
            this.scene.worksView?.blast(ev.x, ev.z, 500 * (ev.big || 1));
          } else {
            fx.splash(ev.x, ev.z, 900 * (ev.big || 1), { kind: 'bomb' });
          }
          audio.slam({ x: ev.x, y: g + 1, z: ev.z }, 1.2 + 0.6 * (ev.big || 1));
          audio.crash({ x: ev.x, y: g + 4, z: ev.z }, 14);
          if (this.hud && Math.hypot(ev.x - (this.localShip?.x ?? 1e9), ev.z - (this.localShip?.z ?? 1e9)) < 200) this.shake = Math.max(this.shake || 0, 0.8);
          break;
        }
        // Crushed to pieces in her hands, and rained down under them.
        case 'moShred': {
          const L = readLump(ev.l);
          const mv = this.scene.shipViews.get(ev.ship);
          const held = mv?.lumpMesh;
          const p = held ? held.position : { x: ev.x, y: MONSTER.grab.release.up, z: ev.z };
          if (mv) mv.lumpHide = performance.now() + 500;
          this.scene.worksView?.shred(L, p.x, p.y, p.z);
          fx.debris(p.x, p.y, p.z, 40);
          if (!ev.land) fx.splash(ev.x, ev.z, 500, { kind: 'bomb' });
          audio.crash({ x: p.x, y: p.y, z: p.z }, 18);
          audio.roar({ x: ev.x, y: 60, z: ev.z }, { level: 0.5, dur: 1 });
          break;
        }
        case 'moSlam': {
          fx.splash(ev.x, ev.z, ev.big ? 1400 : 700, { kind: 'bomb' });
          audio.slam({ x: ev.x, y: 1, z: ev.z }, ev.big ? 2 : 1.2);
          audio.crash({ x: ev.x, y: 4, z: ev.z }, 14);
          break;
        }
        // Her hands closed on a hull, and her jaws in one: torn plating and
        // whatever was on deck coming away, where the ship is now.
        case 'moCrush': case 'moBite': {
          const bite = ev.e === 'moBite';
          const v = ev.at ? this.scene.shipViews.get(ev.at) : null;
          const p = v ? v.group.position : { x: ev.x, y: 6, z: ev.z };
          // What came away in her teeth or her fingers: a rent in the hull,
          // and slabs of it flung off.
          if (v && ev.tr) {
            const mo = this.scene.shipViews.get(ev.ship);
            const from = mo ? mo.group.position : { x: ev.x, z: ev.z };
            const r = ev.tr.r;
            // Where her teeth, or the fingers of her free hand, actually are
            // on the hull as drawn: the hole is torn there and nowhere else.
            // (The battle's own point, off the same aim, if they are not on
            // her plating.)
            const mrig = mo?.group.userData.monster;
            if (mrig) {
              const p0 = bite ? mrig.mouthPoint(new THREE.Vector3())
                : mrig.palmPoint(mrig.ripSide || -(mrig.holdSide || 1), new THREE.Vector3());
              v.group.updateMatrixWorld(true);
              const L = v.group.worldToLocal(p0);
              const near = v.plating ? v.plating.nearest(L.x, L.y, L.z, 9) : null;
              if (near) ev = { ...ev, tr: { ...ev.tr, lx: near[0], ly: near[1], lz: near[2] } };
            }
            v.tearOut(ev.tr.lx, ev.tr.ly, ev.tr.lz, r, ev.tr.sd || 0,
              p.x - from.x, p.z - from.z, !bite, bite ? mo?.group.userData.monster : null, {
                // Each claw going in: a burst of paint and splinters, and the
                // steel giving.
                dig: (w) => {
                  fx.debris(w.x, w.y, w.z, 4 + r * 0.6);
                  audio.crash({ x: w.x, y: w.y, z: w.z }, 5);
                },
                // And the piece coming away.
                broke: (w) => {
                  fx.debris(w.x, w.y, w.z, 14 + r * 1.5);
                  audio.crash({ x: w.x, y: w.y, z: w.z }, 15);
                },
              });
          }
          if (!ev.at && (ev.st || ev.lump)) {
            // Her jaws in a building or a wall ashore, or in what she has of
            // one in her hands: a mouthful of it torn away.
            const g = groundHeight(this.scene.world, ev.x, ev.z);
            const mrig = this.scene.shipViews.get(ev.ship)?.group.userData.monster;
            const w = mrig ? mrig.mouthPoint(new THREE.Vector3()) : { x: ev.x, y: ev.y ?? g + 15, z: ev.z };
            const b = ev.st && ev.k === 'b' ? buildingById(this.scene.world, ev.id) : null;
            const L = ev.lump ? readLump(ev.l) : null;
            this.scene.worksView?.shred(L || (b ? { k: 'b', id: b.id, w: 6, d: 6, h: 6 } : { k: 'w', id: 0, w: 5, d: 5, h: 5 }), w.x, w.y, w.z);
            fx.debris(w.x, w.y, w.z, 22);
            if (ev.st) fx.dust(ev.x, g + 3, ev.z, 5);
            audio.crash({ x: w.x, y: w.y, z: w.z }, 13);
          } else if (ev.at) {
            // Where her jaws or her fingers went in, and only there -- not a
            // burst in the middle of the ship as though the whole of her had
            // been hit.
            let w = { x: p.x, y: (p.y || 0) + 8, z: p.z };
            if (v && ev.tr) {
              v.group.updateMatrixWorld(true);
              w = v.group.localToWorld(new THREE.Vector3(ev.tr.lx, ev.tr.ly, ev.tr.lz));
            }
            // Steel tearing, not a shell bursting: sparks and splinters off
            // the plate, no fireball.
            fx.hit(w.x, w.y, w.z, 'shatter', bite ? 220 : 406);
            fx.debris(w.x, w.y, w.z, bite ? 14 : 30);
            audio.crash({ x: w.x, y: w.y, z: w.z }, bite ? 11 : 16);
          } else {
            fx.splash(ev.x, ev.z, 450, { kind: 'bomb' });
          }
          if (bite) audio.roar({ x: ev.x, y: 60, z: ev.z }, { level: 0.5, dur: 0.9 });
          if (ev.at === this.shipId) {
            this.hud.alert(bite ? 'Monster One has her jaws in you' : 'Monster One is crushing your hull');
            this.shake = Math.max(this.shake || 0, bite ? 0.9 : 1.2);
          }
          break;
        }
        case 'moDie': {
          this.hud.alert('Monster One has fallen');
          audio.roar({ x: ev.x, y: 60, z: ev.z }, { level: 1, dur: 4.5 });
          break;
        }
        case 'landhit': {
          const g = groundHeight(this.scene.world, ev.x, ev.z);
          fx.hit(ev.x, g + 4, ev.z, 'he', ev.cal);
          fx.debris(ev.x, g + 3, ev.z, Math.max(6, ev.cal / 12));
          audio.explosion(Math.min(ev.bomb ? 1 : 0.6, 0.12 + ev.cal / (ev.bomb ? 400 : 700)), { x: ev.x, y: g + 3, z: ev.z });
          // In the town: lamp-posts and trees knocked flat, cars thrown over.
          this.scene.worksView?.blast(ev.x, ev.z, ev.cal, g, !!ev.bomb);
          break;
        }
        case 'bldghit':
          // A round into a building: it bursts on the wall, and the wall comes
          // out across the street.
          fx.hit(ev.x, ev.y, ev.z, 'he', ev.cal);
          fx.debris(ev.x, ev.y, ev.z, Math.max(6, ev.cal / 10));
          audio.explosion(Math.min(0.7, 0.15 + ev.cal / 700), { x: ev.x, y: ev.y, z: ev.z });
          this.scene.worksView?.hit(ev);
          break;
        case 'ruin':
          // What has been done to the town and its walls: the state first,
          // which is what the ground and the buildings are drawn from, and
          // then the sight of it happening.
          applyRuin(this.scene.world, ev);
          this.scene.worksView?.ruin(ev);
          if (ev.k === 'w' && ev.d >= 1) {
            audio.explosion(1.2, { x: ev.x ?? 0, y: 4, z: ev.z ?? 0 });
            if (this.hud) this.hud.ribbon('SEA WALL BREACHED', 'miss');
          } else if (ev.k === 'b' && (ev.s === 3 || ev.s === 4)) {
            audio.explosion(0.9, { x: ev.x, y: 6, z: ev.z });
          }
          break;
        case 'crater':
          // The hole it made. By its own number, so a standalone build -- where
          // the client is handed the very world the simulation is digging into
          // -- does not dig it a second time. See applyCrater.
          applyCrater(this.scene.world, ev.c);
          break;
        case 'gouge': {
          // Her keel cutting the ground: the trench it leaves, and what it
          // throws up -- sand off a beach, the sea where it is still under.
          applyGouge(this.scene.world, ev.g);
          const sz = Math.min(1.6, 0.35 + (ev.v || 0) / 6) * Math.max(0.6, (ev.w || 8) / 12);
          if (ev.y > -0.5) {
            fx.dust(ev.x, Math.max(0.5, ev.y + 0.5), ev.z, sz);
          } else if ((ev.v || 0) > 0.8) {
            fx.splash(ev.x, ev.z, 60 + sz * 90);
          }
          break;
        }
        case 'collapse': {
          // Ground giving way. Not a burst: a slide, with the dust of it going
          // up where the hillside was.
          applyCrater(this.scene.world, ev.c);
          const g = groundHeight(this.scene.world, ev.x, ev.z);
          fx.debris(ev.x, g + 6, ev.z, Math.min(60, ev.r));
          audio.explosion(1.1, { x: ev.x, y: g, z: ev.z });
          if (this.hud) this.hud.ribbon('GROUND GAVE WAY', 'miss');
          break;
        }
        case 'batteryFell':
          // A gun going down with the ground it was standing on. The mounting
          // itself follows the snapshot every frame and needs nothing here --
          // but the earthwork round it was cut to fit a hill that is no longer
          // that shape, so the view is thrown away and built again against the
          // ground as it is now.
          this.scene.removeBatteryView(ev.id);
          fx.debris(ev.x, ev.y + 4, ev.z, 14);
          break;
        case 'gunHit': {
          const id = this.scene.batteryViews.get(ev.id)?.batteryId || (this.snapshots[this.snapshots.length - 1]?.batteries || []).find((q) => q.i === ev.id)?.b;
          if (id) this.scene.gunBlow(ev, id);
          const V = this.scene.batteryViews.get(ev.id);
          if (V?.wreck && ev.cal >= 30) {
            const { p } = V.wreck.place(ev.s || 0, ev.at);
            // Bits of her, not a cloud: more the harder she was hurt.
            fx.wreckage(p.x, p.y + 0.4, p.z, Math.min(26, 5 + (ev.br?.length || 0) * 5), { speed: 24, size: Math.min(1, 0.35 + ev.cal / 500), up: 0.8 });
          }
          if (this.commandBat && ev.id === this.commandBat.id && ev.cal >= 30) {
            this.shake = Math.max(this.shake, 0.5);
            const said = gunSaid(this.commandBat.b, ev.br);
            if (said) this.hud.ribbon(said, 'miss');
          }
          break;
        }
        case 'gunAmmo': {
          const V = this.scene.batteryViews.get(ev.id);
          if (V?.wreck) V.wreck.burn = Math.max(V.wreck.burn, 45);
          fx.magazine(ev.x, ev.y + 0.5, ev.z, Math.min(0.5, 0.12 + ev.cal / 1500));
          fx.wreckage(ev.x, ev.y + 1, ev.z, 18, { speed: 34, size: 0.6, up: 1 });
          audio.explosion(2, { x: ev.x, y: ev.y, z: ev.z });
          if (this.commandBat && ev.id === this.commandBat.id) this.hud.ribbon('Ready ammunition gone up', 'miss');
          break;
        }
        case 'gunMended':
          if (this.commandBat && ev.id === this.commandBat.id) this.hud.ribbon(`${gunPartName(this.commandBat.b, ev.p)} back in action`);
          break;
        case 'batterySilenced':
          fx.explosion(ev.x, (ev.y || 0) + 3, ev.z, 1.6);
          if (this.scene.batteryViews.get(ev.id)?.wreck) this.scene.batteryViews.get(ev.id).wreck.burn = 70;
          audio.explosion(1.6, { x: ev.x, y: (ev.y || 0) + 6, z: ev.z });
          break;
        case 'tankBrewUp':
          // Its ammunition going up: the turret lifted off it on the flash.
          fx.magazine(ev.x, (ev.y || 0) + 2, ev.z, 0.3);
          fx.debris(ev.x, (ev.y || 0) + 2.5, ev.z, 12, 0.5);
          audio.explosion(2.2, { x: ev.x, y: (ev.y || 0) + 2, z: ev.z });
          if (this.commandBat && ev.id === this.commandBat.id) this.hud.ribbon('Ammunition explosion', 'miss');
          break;
        case 'tankHarm':
          if (this.commandBat && ev.id === this.commandBat.id && ev.br?.length) {
            this.hud.ribbon(tankBroke(ev.br), 'miss');
            this.shake = Math.max(this.shake, 0.4);
          }
          break;
        case 'tankMended':
          if (this.commandBat && ev.id === this.commandBat.id) this.hud.ribbon('Track back on');
          break;
        case 'hit': {
          // A round on a tank: a flash and a puff where it struck, and a word
          // for whoever fired it and whoever took it. There is no section to
          // cut to and no plating to mark -- see shared/tankarmor.js.
          if (ev.tank) {
            fx.hit(ev.x, ev.y ?? 2, ev.z, PENETRATING_KINDS.has(ev.kind) ? 'pen' : 'shatter', Math.min(ev.cal || 75, 120));
            audio.hit(ev.kind === 'blast' ? 'he' : ev.kind, ev.cal, { x: ev.x, y: ev.y ?? 2, z: ev.z });
            const label = TANK_HIT[ev.kind] || 'HIT';
            const what = ev.br?.length ? `  ${tankBroke(ev.br)}` : '';
            const mine = ev.owner === this.shipId || (this.commandBat && ev.owner === this.commandBat.id);
            if (mine) this.hud.ribbon(`${label}${what}`, (ev.kind === 'shatter' || ev.kind === 'ricochet') ? 'miss' : '');
            if (this.commandBat && ev.victim === this.commandBat.id) {
              this.shake = Math.max(this.shake, PENETRATING_KINDS.has(ev.kind) ? 0.8 : 0.4);
              if (this.commandBat.tank) this.tankStruck(ev, PENETRATING_KINDS.has(ev.kind));
              this.hud.ribbon(`${TANK_TAKEN[ev.kind] || 'Hit'}${what}`, 'miss');
            }
            break;
          }
          // A round that got into her goes off inside her: an explosion, as
          // big as the damage it did. One that did not get in is a flash and
          // a puff against her armour. Neither leaves a mark on the ship.
          if (PENETRATING_KINDS.has(ev.kind)) {
            this.scene.shipBurst(ev.x, ev.y ?? 8, ev.z, blastScale(ev.dmg));
          } else {
            fx.hit(ev.x, ev.y ?? 8, ev.z, ev.kind, ev.cal);
          }
          // And what it did to her plating, where it struck: a hole for a
          // round that got in, a gouge, a dent or a scrape for one that did
          // not. See ShipView.hitMark.
          // Not drawn at the moment (not sighted, or not built yet): kept,
          // in her own frame, and put on her when she is.
          {
            const hv = this.scene.shipViews.get(ev.victim);
            if (Number.isFinite(ev.lx) && Number.isFinite(ev.lz)) {
              // (`ly`: the height on her model it met; see strikeEvent.)
              const y = ev.ly ?? ev.y ?? 8;
              this.scene.logDamage(ev.victim, ['hit', { ...ev, at: [ev.lx, y, ev.lz] }]);
            } else if (hv) {
              hv.hitMark(ev);
            }
          }
          // Heard from wherever it struck, whoever's it was.
          audio.hit(ev.kind, ev.cal, { x: ev.x, y: ev.y ?? 8, z: ev.z });
          // Our own round: cut to her section and watch it go in, if the
          // captain wants to.
          // Only while riding a salvo down: the rounds of the ship being
          // followed, ours or anybody's, are shown going into whatever they
          // struck -- and outside the shell camera the battle is left alone.
          if (this.penCam && getSettings().penCam !== false && this.shellCam && !this.shellIsBomb
            && ev.owner === this.shellFrom) {
            this.penCam.offer(ev, true);
          }
          if (ev.owner === this.shipId) {
            const label = { citadel: 'CITADEL', pen: 'PENETRATION', overpen: 'OVERPENETRATION', he: 'HIT', splash: 'SPLASH', shatter: 'SHATTER', ricochet: 'RICOCHET' }[ev.kind] || 'HIT';
            // Which of her guns it was. A battleship's secondaries shattering
            // on an enemy's belt read exactly like her main battery doing it,
            // and made it look as if nothing she fired would go through.
            const sec = ev.cal && this.cls?.gun?.caliber && ev.cal < this.cls.gun.caliber ? ` (${ev.cal} mm)` : '';
            this.hud.ribbon(`${label}${sec}${ev.dmg ? `  ${ev.dmg}` : ''}`, ev.kind === 'citadel' ? 'cit' : (ev.kind === 'shatter' || ev.kind === 'ricochet') ? 'miss' : '');
          } else if (ev.victim === this.shipId) {
            this.shake = Math.max(this.shake, 0.5);
          }
          break;
        }
        case 'torpLaunch':
          audio.torpedo({ x: ev.x, y: 4, z: ev.z });

          // A bank whose fish are drawn leaving it throws them out now.
          this.scene.shipViews.get(ev.ship)?.group.userData.fireTubes?.(ev.mount, this.time);
          break;
        case 'rbu': {
          // A ripple off one of her RBU-1200s: the launcher laid on its
          // bearing and elevation, and the flash and smoke off its tubes. The
          // bombs themselves are drawn as rockets, off the wire.
          const view = this.scene.shipViews.get(ev.ship);
          const at = { x: ev.x, y: ev.y, z: ev.z };
          if (view) {
            view.holdRbu(ev.m, ev.b, ev.el, 3);
            const p = view.rbuMounts?.[ev.m]?.getWorldPosition(new THREE.Vector3());
            if (p) { at.x = p.x; at.y = p.y + 1; at.z = p.z; }
          }
          // A Hedgehog's spigots going off in pairs, a tenth of a second between
          // them: a spit of flame and a cough of smoke at the foot of each bomb
          // from the charge in its tail, and no motor to light it after that.
          const R = view?.cls?.rbu;
          if (R?.ring) {
            const sb = Math.sin(ev.b), cb = Math.cos(ev.b), up = Math.sin(ev.el || 0.7), out = Math.cos(ev.el || 0.7);
            for (let j = 0; j < R.tubes / 2; j++) {
              fx.later(j * R.ripple, () => {
                const p = view.rbuMounts?.[ev.m]?.getWorldPosition(new THREE.Vector3()) || at;
                // Four cradles of six across the bed, worked from the front aft.
                const f = (1 - Math.floor(j / 3)) * 0.35, w = 0.25 + (j % 3) * 0.32;
                for (const q of [-w, w]) {
                  const x = p.x + cb * q + sb * f, y = p.y + 0.9, z = p.z - sb * q + cb * f;
                  this.scene.rockets.origin(x + sb * out * 0.6, y + up * 0.6, z + cb * out * 0.6);
                  fx.spigot(x, y, z, sb * out, up, cb * out);
                }
                if (j % 2 === 0) audio.gun(47, at, 1);
              });
            }
            break;
          }
          for (let j = 0; j < (R?.tubes || 5); j++) {
            const c = Math.cos(ev.el || 0.4);
            fx.later(j * (R?.ripple || 0.2), () => {
              this.scene.rockets.origin(at.x, at.y, at.z);
              fx.rocketBlast(at.x, at.y, at.z, -Math.sin(ev.b) * c, -Math.sin(ev.el || 0.4), -Math.cos(ev.b) * c, 1.2);
              if (j) audio.rocket(at);
            });
          }
          audio.rocket(at);
          break;
        }
        case 'arFire': {
          // A salvo off one of her anti-aircraft rocket launchers (the Hood's
          // UP, the Hyuga's 12 cm): the launcher laid on its bearing and
          // elevation, and its tubes going off one after another, each with
          // its flash and a gout of smoke out of the back. The rockets are
          // drawn off the wire.
          const view = this.scene.shipViews.get(ev.ship);
          const AR = view?.cls?.aaRockets;
          const mount = view?.rocketMounts?.[ev.m];
          const place = () => {
            const p = mount?.getWorldPosition(new THREE.Vector3());
            return p ? { x: p.x, y: p.y + 1.1, z: p.z } : { x: ev.x, y: ev.y, z: ev.z };
          };
          const cu = Math.cos(ev.up || 0.7), su = Math.sin(ev.up || 0.7);
          const sb = Math.sin(ev.b), cb = Math.cos(ev.b), dx = sb * cu, dy = su, dz = cb * cu;
          const reach = AR?.reach || 1, cols = AR?.cols || 4, n = AR?.tubes || 20, pitch = AR?.pitch || 0.2;
          for (let j = 0; j < n; j++) {
            fx.later(AR ? rippleAt(AR, j) : j * 0.06, () => {
              // Out of its own tube, the box as it lies now with the ship under
              // it: the flame out of the back of that tube, and a gout of smoke.
              const at = place(), h = ((j % cols) - (cols - 1) / 2) * pitch;
              const v = (Math.floor(j / cols) - (Math.ceil(n / cols) - 1) / 2) * pitch;
              const x = at.x + cb * h - sb * su * v, y = at.y + cu * v, z = at.z - sb * h - cb * su * v;
              this.scene.rockets.origin(x + dx * reach, y + dy * reach, z + dz * reach);
              fx.rocketBlast(x - dx * reach, y - dy * reach, z - dz * reach, -dx, -dy, -dz, j % 3 ? 0 : 0.8);
              if (j % 5 === 0) audio.rocket(at);
            });
          }
          break;
        }
        case 'thermite':
          // A 12 cm rocket's burst: its pellets thrown on, burning, in a cone
          // of white streaks. Heard only close to.
          fx.thermite(ev.x, ev.y, ev.z, ev.dx, ev.dy, ev.dz, ev.s || 150);
          if (Math.random() < 0.2) audio.explosion(0.12, { x: ev.x, y: ev.y, z: ev.z });
          break;
        case 'upOpen':
          // The UP's head blown off at the top of its climb and the mine's
          // parachute out of it: a small puff, and the rocket's case falling.
          fx.bursts?.flash(ev.x, ev.y, ev.z, 0.9, { life: 0.07 });
          fx.bursts?.card({ kind: 'air', x: ev.x, y: ev.y, z: ev.z, w: 1.1, life: 2.6, fire: 0, tone: 0.8, thick: 0.6 });
          break;
        case 'upSnag':
          // An aeroplane caught on a mine's wire, and the mine dragged down
          // onto her and going off.
          fx.flakBurst(ev.x, ev.y, ev.z, 90);
          fx.debris(ev.x, ev.y, ev.z, 5, 0.6);
          audio.explosion(0.3, { x: ev.x, y: ev.y, z: ev.z });
          break;
        case 'torpKill':
          // A torpedo broken up by a bomb going off beside it: a column of
          // white water, and no fish under it any more.
          fx.underwaterBlast(ev.x, -3, ev.z, ev.kg || 23);
          fx.splash(ev.x, ev.z, 260, { kind: 'bomb' });
          audio.explosion(0.3, { x: ev.x, y: 0, z: ev.z });
          if (ev.ship === this.shipId) this.hud.ribbon('TORPEDO DESTROYED');
          break;
        case 'torpBeach':
          // A fish run up onto the shore: a little white water where it left
          // the sea, and no burst -- it does not go off on the sand.
          fx.splash(ev.x, ev.z, 40, { kind: 'bow' });
          break;
        case 'torpDud':
          // Struck her inside its first second in the water, before its pistol
          // had armed: a thump against her side, and it goes to the bottom.
          this.scene.torpedoes.founder(ev.i, ev.x, ev.z, ev.h || 0, ev.k);
          fx.splash(ev.x, ev.z, 90, { kind: 'bow' });
          audio.hit('ricochet', 203, { x: ev.x, y: 0, z: ev.z });
          if (ev.owner === this.shipId) this.hud.ribbon('TORPEDO NOT ARMED');
          if (ev.victim === this.shipId) this.hud.alert('Torpedo struck us before it armed, no damage');
          break;
        case 'torpGlance':
          // Too slantwise for its pistol: it slides off along her and runs on.
          fx.splash(ev.x, ev.z, 60, { kind: 'bow' });
          audio.hit('ricochet', 203, { x: ev.x, y: 0, z: ev.z });
          if (ev.owner === this.shipId) this.hud.ribbon('TORPEDO GLANCED OFF');
          if (ev.victim === this.shipId) this.hud.alert('Torpedo glanced off our side, no damage');
          break;
        case 'bombhit':
          // On a ship: what it does to her is bombPen's to show. On a wreck, or
          // on one of its own side it may not hurt, it goes off all the same.
          if (!ev.spent) break;
          fx.explosion(ev.x, ev.y + 0.5, ev.z, 1.5);
          this.scene.debris.burst(ev.x, ev.y + 1, ev.z, 3, 0.5);
          audio.explosion(1.2, { x: ev.x, y: ev.y, z: ev.z });
          break;
        case 'torpHit':
          // Under her side, not on it: what shows is the column of water it
          // throws up, not a fireball.
          // A torpedo opens a hole the better part of ten metres across, under
          // the waterline, and throws a good deal of the side of the ship into
          // the air with it.
          {
            const v = this.scene.shipViews.get(ev.victim);
            // Where on her it struck: she is drawn a moment ahead of the
            // battle or behind it, and a world point misses her by that.
            const l = this.struckAt(ev, ev.victim, v);
            if (l) this.scene.logDamage(ev.victim, ['torp', [l.x, l.z]]);
          }
          // A torpedo goes off under the water, so what is seen from a bridge
          // is not the fireball but the column it throws up alongside -- taller
          // than anything a gun makes, which is why one hit ends an argument.
          fx.splash(ev.x, ev.z, 620, { kind: 'torp' });
          // And under the water, the gas of the warhead venting up her side.
          fx.underwaterBlast(ev.x, -4, ev.z, ev.kg || 300);
          audio.torpHit({ x: ev.x, y: -1, z: ev.z });
          if (ev.owner === this.shipId) this.hud.ribbon('TORPEDO HIT', 'cit');
          if (ev.victim === this.shipId) {
            this.hud.alert('Torpedo hit');
          }
          break;
        // The depth charge gear. A pattern going over is a row of splashes off
        // her quarter and the arbors of the throwers going out on either beam;
        // a charge firing is a great white dome of water standing up out of a
        // flat sea a long way astern of whoever dropped it.
        case 'dcDrop':
          if (ev.ship === this.shipId) {
            // And the one warning that matters. A charge set shallow goes off
            // ten metres under a ship that has not got out from over it, and
            // what that does to her own stern is the reason the book says
            // fifteen knots.
            const own = this.ownSnap;
            const slow = own && Math.abs(own.v || 0) < 5;
            const shallow = own && (own.dcs ?? 99) <= 20;
            this.hud.alert(slow && shallow
              ? `Pattern away, ${ev.n} charges. GET WAY ON HER`
              : `Pattern away, ${ev.n} charges`);
          }
          // The cans going over the stern and the throwers' charges into the sea.
          audio.splash(80, { x: ev.x, y: 1, z: ev.z });
          break;
        case 'swamp': {
          // A sea over one of her own mountings: out until it has run off.
          if (ev.ship !== this.shipId) break;
          const now = performance.now();
          if (now - (this.swampSaid || 0) < 4000) break;
          this.swampSaid = now;
          const row = ev.k === 'main' ? this.cls.turrets?.[ev.i] : null;
          this.hud.alert(row && row.name
            ? `${row.name} turret swamped`
            : ev.k === 'main' ? 'Turret swamped' : 'Secondary mounting swamped');
          break;
        }
        case 'saved': {
          // Her parties got enough of the sea out of her in time: she has
          // come back up and she steams on.
          const who = ev.ship === this.shipId ? 'We have' : `${this.names.get(ev.ship) || 'A ship'} has`;
          this.hud.alert(`${who} been saved, ship stabilised`);
          break;
        }
        case 'sinking': {
          // She is going. Not gone: whatever is still above the water goes on
          // fighting, and she has as long as the sea gives her.
          const who = ev.ship === this.shipId ? 'We are' : `${this.names.get(ev.ship) || 'A ship'} is`;
          const mins = Math.max(1, Math.round((ev.T || 60) / 60));
          this.hud.alert(`${who} sinking${ev.kind === 'capsize' ? ' and capsizing' : ''}, ${mins} min`);
          break;
        }
        case 'break': {
          // Her back has gone: off a magazine, or going down so hard by one end
          // that the middle of her could not carry it. From where she is, not
          // from level -- see Rupture.snapHer.
          const view = this.scene.shipViews.get(ev.ship);
          // Off a magazine she is not broken, she is blown apart, and the
          // detonation that comes with this in the same tick does that.
          if (view && ev.why !== 'magazine') view.breakHer(ev.at);
          break;
        }
        case 'collide':
          this.onCollide(ev, d);
          break;
        case 'cut':
          this.onCut(ev);
          break;
        case 'dcAttack':
          if (ev.ship === this.shipId) this.hud.ribbon('DEPTH CHARGE ATTACK');
          break;
        case 'dcBurst': {
          // Water does not compress, so what a charge makes is not a fireball
          // but a mound: the sea goes white over an acre of itself and then
          // stands up in a column with the shock ring running out from under
          // it. Bigger the shallower it went off, because that is how much of
          // the energy reaches the surface at all.
          // A Hedgehog's bomb or an RBU's is a fraction of a drum's charge,
          // and throws up the cube root of that much water.
          const deep = Math.max(0, -(ev.y || 0));
          const kg = ev.kg || 136;
          const size = 780 * Math.cbrt(kg / 136) * Math.max(0.28, 1 - deep / 70);
          fx.splash(ev.x, ev.z, size, { kind: 'dc' });
          // And under the water: the flash, the shock and the gas bubble,
          // pulsing as it climbs.
          fx.underwaterBlast(ev.x, Math.min(-1, ev.y ?? -15), ev.z, kg);
          audio.depthCharge({ x: ev.x, y: -deep * 0.3, z: ev.z }, deep);
          this.shake = Math.max(this.shake, 0.3 * Math.max(0, 1 - d));
          break;
        }
        case 'dcHit':
          if (ev.owner === this.shipId) this.hud.ribbon('DEPTH CHARGE HIT', 'cit');
          if (ev.victim === this.shipId) {
            this.hud.alert('Depth charge alongside');
            audio.alarm();
          }
          break;
        case 'fire':
          if (ev.ship === this.shipId) {
            const where = SECTIONS.find((q) => q.k === ev.at)?.name;
            this.hud.alert(ev.re ? `Fire has flared up again${where ? `: ${where.toLowerCase()}` : ''}`
              : where && ev.at !== 'works' ? `Fire: ${where.toLowerCase()}` : 'Fire on deck');
          }
          break;
        case 'flash': {
          // A fire that has got down into her has set something off below: a
          // paint store, oil, gas bottles. Not a cook-off -- the ship is
          // hardly marked -- but the deck over it heaves, smoke comes up out
          // of every opening, and the gun standing there is knocked out.
          const view = this.scene.shipViews.get(ev.ship);
          const cls = getClass(ev.cls);
          const lz = ev.lz || 0;
          const fb = cls ? freeboardOf(cls) : 8;
          const deckAt = (dz) => {
            const q = new THREE.Vector3(0, fb + 0.4, lz + dz);
            return view ? view.group.localToWorld(q) : q.set(ev.x, fb, ev.z);
          };
          if (view) view.group.updateMatrixWorld(true);
          const at = deckAt(0);
          fx.explosion(at.x, at.y + 1, at.z, 0.9);
          fx.smokeOver(at.x, at.y + 2, at.z, 0.8, { dark: 0.3, count: 5, life: 6 });
          this.scene.debris.burst(at.x, at.y + 1.5, at.z, 2.2, 0.5);
          audio.explosion(0.9, { x: at.x, y: at.y, z: at.z });
          // The ripple: the deck heaving outward from it along her, a puff
          // thrown up off her planking at each step as it goes.
          if (view && cls) {
            const step = cls.hull.length * 0.045;
            for (let j = 1; j <= 4; j++) {
              for (const sgn of [-1, 1]) {
                fx.later(j * 0.06, () => {
                  if (!view.group.parent) return;
                  view.group.updateMatrixWorld(true);
                  const q = deckAt(sgn * j * step);
                  fx.dust(q.x, q.y, q.z, 0.55 - j * 0.07);
                });
              }
            }
            const big = Math.max(0.35, Math.min(1.4, 160 / cls.hull.length));
            view.shudder = { t: 0, a: 0.22 * big, p: 0.006 * big * Math.sign(lz || 1), r: 0.004 * big };
          }
          this.shake = Math.max(this.shake, ev.ship === this.shipId ? 0.45 : 0.15);
          if (this.board && this.hud.panel === 'dmg' && ev.ship === this.conned()) this.board.flash(ev.at, lz);
          if (ev.ship === this.shipId) {
            let gun = '';
            if (ev.g && cls) {
              gun = ev.g[0] === 'main'
                ? ` · ${cls.turrets?.[ev.g[1]]?.name || 'turret'} out of action`
                : ' · secondary mount out of action';
            }
            this.hud.alert(`Explosion below decks${gun}`);
          }
          break;
        }
        case 'flood': if (ev.ship === this.shipId) { this.hud.alert('Flooding'); audio.alarm(); } break;
        // Made out of her funnels for as long as she is making it, off the
        // ship's own `sm` (see makeSmoke) -- not set down beside her once.
        case 'smoke': break;
        // Into harbour and out of it, and her stores struck down.
        case 'dock':
          if (ev.ship === this.shipId) {
            if (ev.st === 2) this.hud.ribbon('MADE FAST ALONGSIDE');
            else if (ev.st === 1 && ev.tugs) this.hud.ribbon('TUGS TAKING HER IN HAND');
            else if (ev.st === 1 && ev.lines) this.hud.ribbon('STOPPED ABREAST OF HER BERTH: LINES ASHORE');
            else if (ev.st === 1) this.hud.ribbon('STANDING IN TO HARBOUR');
            else if (ev.st === 3) this.hud.ribbon('LINES LET GO');
            else this.hud.ribbon('CAST OFF');
          }
          break;
        case 'dockStores': if (ev.ship === this.shipId) this.hud.ribbon('STORES STRUCK DOWN'); break;
        // A burst in her upperworks has reached her radar or her spotting
        // tops: see hurtGear in sim.js.
        case 'gear':
          if (ev.ship === this.shipId) {
            const what = { radar: 'RADAR', sonar: 'SONAR' }[ev.k] || 'SPOTTING TOPS';
            this.hud.ribbon(ev.h >= 3 ? `${what} WRECKED` : `${what} KNOCKED OUT`);
          }
          break;
        // A heavy squadron of ours off its airfield, or back down on it; or
        // carrier aeroplanes with no deck to come home to, put down there.
        case 'fieldUp': if (ev.tm === this.team) this.hud.ribbon('BOMBERS TAKING OFF'); break;
        case 'fieldDown':
          if (ev.tm === this.team) this.hud.ribbon(ev.planes ? 'AIRCRAFT DIVERTED TO AIRFIELD' : 'BOMBERS LANDED: REARMING');
          break;
        case 'repair':
          if (ev.ship === this.shipId) {
            // The first call-away shores; the second gets the pumps going.
            this.hud.ribbon(ev.stage >= 2 ? 'FIRE MAIN UP · PUMPS RUNNING' : 'FIRE MAIN UP · SHORING');
          }
          break;
        case 'sink': {
          // Out of the fight. She does not blow up for it -- a ship blows up
          // when her magazine goes, and that is its own event -- she goes on
          // going down from where the battle has her, and the air coming out
          // of her heaves the sea up white over her.
          this.sinkInfo = this.sinkInfo || new Map();
          this.sinkInfo.set(ev.ship, ev);
          fx.splash(ev.x, ev.z, 300, { kind: 'dc' });
          audio.founder({ x: ev.x, y: -1, z: ev.z });
          const victim = this.names.get(ev.ship) || 'A ship';
          const killer = this.names.get(ev.by) || 'Someone';
          const vTeam = this.entities.get(ev.ship)?.team ?? 1;
          this.hud.kill(killer, ev.by === this.shipId ? this.team : 1 - this.team, victim, vTeam);
          if (ev.by === this.shipId) this.hud.ribbon('SHIP DESTROYED', 'cit');
          break;
        }
        case 'magFire': {
          // A small-gun magazine alight: a huge fire, not the end of her --
          // and the heavier the round that set it off, the bigger it goes up.
          {
            const k = ev.k || 1;
            const view = this.scene.shipViews.get(ev.ship);
            let wx = ev.x, wy = 8, wz = ev.z;
            if (view) {
              const cls = view.cls;
              const sec = SECTIONS.find((q) => q.k === ev.at);
              const half = cls.hull.length / 2;
              const lz = sec && sec.from !== null
                ? ((Math.max(-1, sec.from) + Math.min(1, sec.to)) / 2) * half : 0;
              view.group.updateMatrixWorld(true);
              const q = new THREE.Vector3(0, 6, lz);
              view.group.localToWorld(q);
              wx = q.x; wy = q.y; wz = q.z;
            }
            fx.explosion(wx, wy + 2, wz, 2.4 * k);
            this.scene.debris.burst(wx, wy + 3, wz, 4 + 4 * k, 0.7 + 0.3 * k);
            audio.explosion(Math.min(2.4, 1.2 + 0.5 * k), { x: wx, y: wy + 2, z: wz });
            this.shake = Math.max(this.shake, ev.ship === this.shipId ? 0.8 + 0.3 * k : 0.3);
          }
          if (ev.ship === this.shipId) this.hud.alert('Magazine fire! Send damage control to it');
          else if (this.watching && this.watching.kind === 'ship' && this.watching.id === ev.ship) {
            this.hud.alert('Magazine fire aboard her');
          }
          break;
        }
        case 'detonate': {
          // Her magazine has gone. The one event in the game that is heard
          // wherever you happen to be standing: a ship blowing up is not a
          // local noise, and the column over her is visible from the other
          // end of the map.
          const view = this.scene.shipViews.get(ev.ship);
          // Stopped dead, as the battle has her (see stepMovement): our own
          // prediction must not sail on.
          if (ev.ship === this.shipId && this.localShip) {
            const ls = this.localShip;
            ls.blown = true; ls.speed = 0; ls.yawRate = 0; ls.driftX = 0; ls.driftZ = 0;
            this.fix = null;
          }
          const cls = getClass(ev.cls);
          const half = cls.hull.length / 2;
          const sec = SECTIONS.find((q) => q.k === ev.at);
          const z0 = (sec && sec.from !== null ? Math.max(-1, sec.from) : -0.2) * half;
          const z1 = (sec && sec.to !== null ? Math.min(1, sec.to) : 0.2) * half;
          // The magazine itself is under the turrets it fed, so that is where
          // she goes from rather than the middle of the compartment.
          const fed = cls.turrets.filter((t) => sectionAt(
            Math.max(-1, Math.min(1, (t.z || 0) / half))) === ev.at);
          const zc = fed.length
            ? fed.reduce((a, t) => a + t.z, 0) / fed.length : (z0 + z1) / 2;
          // How much went up. Older servers do not say: a battleship's worth
          // on a battleship, a destroyer's on a destroyer.
          const tons = ev.t ?? cls.hull.length * cls.hull.beam * 0.12;
          const power = blastPower(tons);
          // Where on her it was, in the world.
          let wx = ev.x, wz = ev.z;
          if (view) {
            // A ship of any size is taken apart by it: her two ends left
            // afloat, the length between thrown into the air. A launch that
            // is already in pieces is opened up where it went instead.
            const apart = cls.hull.length > 60 && view.blowApart(zc, tons);
            const mid = apart ? zc : view.blowOut(z0, z1).mid;
            view.group.updateMatrixWorld(true);
            const p = new THREE.Vector3(0, 6, mid);
            view.group.localToWorld(p);
            wx = p.x; wz = p.z;
          }
          // From big to enormous, by what was in her.
          const size = 0.6 + power * 1.6;
          this.scene.holdLinks?.(4);
          fx.magazine(wx, 8, wz, size);
          this.scene.debris.burst(wx, 14, wz, 6 + 22 * power, 1 + power * 0.4, 0);
          fx.splash(wx, wz, 500 + 700 * power);
          this.shake = Math.max(this.shake, ev.ship === this.shipId ? 1.6 : 0.9);
          // Heard everywhere: the loudest thing in the action carries the
          // whole of it, though it still comes in late and dull from far off.
          audio.magazine({ x: wx, y: 8, z: wz });
          const who = this.names.get(ev.ship) || 'A ship';
          this.hud.alert(ev.ship === this.shipId
            ? 'Magazine detonation' : `${who}: magazine`);
          break;
        }
        case 'cook': {
          // A fire nobody went to has found something. Not a magazine -- the
          // ship is still there afterwards -- but it takes the deck out where
          // it happened and throws the fire about.
          const view = this.scene.shipViews.get(ev.ship);
          const cls = getClass(ev.cls);
          let wx = ev.x, wy = 10, wz = ev.z;
          if (view) {
            const sec = SECTIONS.find((q) => q.k === ev.at);
            const half = cls.hull.length / 2;
            const lz = sec && sec.from !== null
              ? ((Math.max(-1, sec.from) + Math.min(1, sec.to)) / 2) * half : 0;
            view.group.updateMatrixWorld(true);
            const q = new THREE.Vector3(0, 8, lz);
            view.group.localToWorld(q);
            wx = q.x; wy = q.y; wz = q.z;
          }
          fx.explosion(wx, wy + 2, wz, 2.2);
          this.scene.debris.burst(wx, wy + 3, wz, 4.5, 0.8);
          audio.explosion(1.7, { x: wx, y: wy + 2, z: wz });
          this.shake = Math.max(this.shake, ev.ship === this.shipId ? 0.9 : 0.35);
          if (ev.ship === this.shipId) this.hud.alert('Fire reached the ready-use');
          break;
        }
        case 'fall': {
          // A mounting with the deck under it shot away: down into the hole, and
          // still there, wrecked.
          const view = this.scene.shipViews.get(ev.ship);
          if (view && view.dropMount(ev.k, ev.i)) {
            this.scene.debris.burst(ev.x, ev.y, ev.z, ev.k === 'main' ? 2 : 1, 0.4, 0.2);
            fx.bursts?.smoke(ev.x, ev.y, ev.z, ev.k === 'main' ? 7 : 3, { n: 2, life: 6, tone: 0.2, over: 0.6 });
            audio.hit('pen', ev.k === 'main' ? 406 : 127, { x: ev.x, y: ev.y, z: ev.z });
          }
          if (ev.ship === this.shipId) {
            this.hud.alert(ev.k === 'main' ? 'Turret has gone through the deck'
              : ev.k === 'sec' ? 'Secondary mount through the deck' : 'AA mount through the deck');
          }
          break;
        }
        case 'toss': {
          // A mounting thrown off her: by the magazine under it going up, or
          // torn out of her by Monster One and flung.
          const view = this.scene.shipViews.get(ev.ship);
          // In Monster One's jaws: carried in them, gnawed, and thrown away
          // with a toss of her head (see Tossed.addMouth).
          // In her claws: ripped out and crushed in her fist (Tossed.addHand).
          const mrig = (ev.how === 'bite' || ev.how === 'claw') && ev.by ? this.scene.shipViews.get(ev.by)?.group.userData.monster : null;
          if (mrig && ev.how === 'bite') mrig.mouthFull = 2.6;
          if (view && (view.tossMount(ev.k, ev.i, ev.how, ev.dx || 0, ev.dz || 0, ev.sd || 0, ev.pw ?? 0.6, mrig)
            || view.tossWelded(ev.x, ev.y, ev.z, ev.how, ev.dx || 0, ev.dz || 0))) {
            if (ev.how === 'mag') {
              // The magazine under it: a jet of burning cordite up the empty
              // barbette with the gunhouse riding on top of it.
              const size = (ev.k === 'main' ? 2.4 : ev.k === 'sec' ? 1.3 : 0.7) * (0.75 + 0.5 * (ev.pw ?? 0.6));
              fx.gunMagazine(ev.x, ev.y, ev.z, size);
              audio.explosion(Math.min(1.6, size * 0.6), { x: ev.x, y: ev.y + 2, z: ev.z });
            } else {
              this.scene.debris.burst(ev.x, ev.y + 2, ev.z, ev.k === 'main' ? 4 : 2, 0.5);
              audio.crash({ x: ev.x, y: ev.y + 2, z: ev.z }, ev.k === 'main' ? 14 : 8);
            }
          }
          if (ev.ship === this.shipId) {
            const name = ev.k === 'main' ? 'Turret' : ev.k === 'sec' ? 'Secondary mount' : 'AA mount';
            this.hud.alert(ev.how === 'mag' ? `${name} blown overboard by its magazine`
              : `${name} torn off by Monster One`);
            this.shake = Math.max(this.shake || 0, ev.how === 'mag' ? 0.8 : 0.6);
          }
          break;
        }
        case 'bombMount': {
          // A bomb on a mounting. Through its roof it is finished; on top of
          // it, it is shaken and damaged.
          // An enclosed gunhouse takes the burst itself. (An open gun's goes on
          // into the deck it stands on, and is seen there: see bombPen.)
          if (ev.roof >= BOMB_SHIELD && !ev.dr) {
            const view = this.scene.shipViews.get(ev.ship);
            const at = view && Number.isFinite(ev.lx)
              ? view.group.localToWorld(new THREE.Vector3(ev.lx, ev.y, ev.lz)) : { x: ev.x, z: ev.z };
            const y = ev.y + (ev.k === 'main' ? 3.5 : 2);
            fx.explosion(at.x, y, at.z, ev.pen ? 1.9 : 1.5);
            this.scene.debris.burst(at.x, y, at.z, 3.5, 0.6);
            audio.explosion(1.4, { x: at.x, y, z: at.z });
          }
          // Through its plate, or with none, the gun is blown up -- badly
          // damaged, which the wire's gun states draw.
          const name = ev.k === 'main' ? 'Turret' : ev.k === 'sec' ? 'Secondary mount' : 'AA mount';
          if (ev.ship === this.shipId) {
            this.hud.alert(!ev.pen ? `Bomb on ${name.toLowerCase()}, armour held, gun damaged`
              : ev.roof > 0 ? `Bomb through ${name.toLowerCase()} armour, gun blown up`
                : `Bomb on unprotected ${name.toLowerCase()}, gun blown up`);
          }
          break;
        }
        case 'blast': {
          // Her ready-use ammunition going off round a mounting: a burst on
          // her deck, a hole where it was, and the fire it starts.
          const size = 1.2 + (ev.cal || 40) / 1000 * 3.5;
          // (Its magazine, which has just taken the gun off her, is drawn already.)
          if (!ev.mag) {
            fx.explosion(ev.x, ev.y + 1.5, ev.z, size);
            this.scene.debris.burst(ev.x, ev.y + 2, ev.z, 2 + size * 1.6, 0.6 + size * 0.15);
          }
          audio.explosion(size, { x: ev.x, y: ev.y + 1.5, z: ev.z });
          const view = this.scene.shipViews.get(ev.ship);
          if (view && view.plating && !view.rupture) {
            const p = this.struckAt(ev, ev.ship, view);
            // Gone off on her deck: the plate blown up and out round it.
            view.holeAt(p.x, p.y, p.z, ev.rad || 1.5, null, null, 'out', 1);
            view.scorchAt(p.x, p.y, p.z, (ev.rad || 1.5) * 2.5, 0.8);
          } else if (!view) {
            const l = this.struckAt(ev, ev.ship, null);
            if (l) this.scene.logDamage(ev.ship, ['hole', [l.x, ev.y, l.z, ev.rad || 1.5, null, null, 'out', 1]]);
          }
          this.shake = Math.max(this.shake, ev.ship === this.shipId ? 0.8 : 0.3);
          if (ev.ship === this.shipId && !ev.mag) this.hud.alert('Ready-use ammunition exploded');
          break;
        }
        case 'bombFlood': {
          // A bomb's burst got down to her bottom: blown out, or her plating
          // sprung. Either way she is making water.
          if (ev.ship !== this.shipId) break;
          const say = () => {
            if (this.disposed) return;
            this.hud.alert(ev.how === 2 ? 'Bomb blew out her bottom, flooding'
              : 'Bomb sprung her bottom plating, taking on water');
          };
          if (ev.t > 0) setTimeout(say, ev.t * 1000 + 600); else say();
          break;
        }
        case 'bombPen': {
          // A bomb on her deck, and how far into her it got (see bombHit):
          // the hole it left in her deck, the burst under it coming back up
          // through the hole, and smoke out of her as deep as it went. Held
          // until the bomb the scene is flying has come down.
          const show = () => {
            if (this.disposed) return;
            const view = this.scene.shipViews.get(ev.ship);
            const power = 0.9 + 0.5 * Math.min(1, ev.lv / Math.max(1, ev.of));
            // The burst goes with the hole: on her where she is now.
            if (view && Number.isFinite(ev.lx)) {
              view.group.updateMatrixWorld(true);
              const w = view.group.localToWorld(new THREE.Vector3(ev.lx, ev.y, ev.lz));
              ev.x = w.x; ev.z = w.z;
            }
            if (view && view.plating && !view.rupture && ev.lv > 0) {
              const p = this.struckAt(ev, ev.ship, view);
              // Burst under her deck: the deck torn up and peeled back over
              // the hole, the harder the further in it got.
              view.holeAt(p.x, p.y, p.z, ev.rad || 1.5, null, null, 'out', power);
              view.scorchAt(p.x, p.y, p.z, (ev.rad || 1.5) * 2.2, 0.85);
            } else if (view && view.plating && !view.rupture) {
              // Burst on a plate that held: no hole, but the plate dished
              // and scraped where it went off -- it did its damage there.
              const p = this.struckAt(ev, ev.ship, view);
              view.dishAt(p.x, p.y, p.z, ev.rad || 1.5);
            } else if (!view) {
              const l = this.struckAt(ev, ev.ship, null);
              if (l) {
                this.scene.logDamage(ev.ship, ev.lv > 0
                  ? ['hole', [l.x, ev.y, l.z, ev.rad || 1.5, null, null, 'out', power]]
                  : ['dish', [l.x, ev.y, l.z, ev.rad || 1.5]]);
              }
            }
            if (ev.lv > 0) {
              // The burst inside her, thrown back up out of the hole.
              const size = 0.8 + (ev.rad || 1.5) * 0.5 * Math.min(1.5, ev.lv / Math.max(1, ev.of));
              fx.explosion(ev.x, ev.y + 0.5, ev.z, size);
              this.scene.debris.burst(ev.x, ev.y + 1, ev.z, 2 + size * 1.4, 0.5 + size * 0.12);
              fx.smokeOver(ev.x, ev.y + 1.5, ev.z, 0.7 + 0.2 * ev.lv, { dark: 0.45, count: 4 + ev.lv * 2, life: 8 });
            } else if (!ev.dr) {
              // (A dive bomber's is drawn bursting there as it lands: see Bombs.)
              // On top of the plate that stopped it, all of it in the open.
              const size = 1.0 + (ev.cal || 360) / 600;
              fx.explosion(ev.x, ev.y + 0.8, ev.z, size);
              this.scene.debris.burst(ev.x, ev.y + 1, ev.z, 2 + size, 0.5);
            }
            if (ev.ship === this.shipId) {
              this.shake = Math.max(this.shake || 0, 0.4 + 0.15 * ev.lv);
              // On a gun, the gun's own alert has said it (see bombMount).
              if (ev.on === 'gun') return;
              if (ev.on === 'works' && ev.lv <= 1) {
                this.hud.alert(ev.lv === 0 ? 'Bomb burst on the superstructure'
                  : 'Bomb through the superstructure, burst in her upperworks');
                return;
              }
              const plate = { w: 'weather deck', d: 'armoured deck', s: 'splinter deck', i: 'lower deck', u: 'superstructure' };
              const last = (ev.m || [])[(ev.m || []).length - 1];
              this.hud.alert(ev.lv === 0 ? 'Bomb burst on the deck, it did not get through'
                : ev.lv >= ev.of ? 'Bomb burst inside her, every deck pierced'
                  : `Bomb through the ${plate[(ev.m || [])[0]?.k] || 'deck'}, the ${plate[last?.k] || 'deck'} held`);
            }
          };
          if (ev.t > 0) setTimeout(show, ev.t * 1000);
          else show();
          break;
        }
        case 'airDrop': {
          // The fish going into the sea, where the simulation put it in: a
          // splash, a small one, because a torpedo enters nose first.
          const enter = (x, z) => {
            fx.splash(x, z, 150, { kind: 'drop' });
            audio.splash(90, { x, y: 1, z });
          };
          // Each machine of hers that is being drawn lets her own fish go off
          // her own crutch, at her speed and lying the way it hung, and it
          // falls the couple of hundred metres to the sea in front of her.
          // The first goes in where the simulation's fish starts running;
          // the rest where they fall, a wingspan or two off it.
          let shown = 0;
          for (let k = 0; k < (ev.fish || 0); k++) {
            const rel = this.releaseOf(ev.i);
            if (!rel) break;
            rel.land = enter;
            const from = (this.planesNow || []).find((q) => q.i === ev.i);
            const y = from ? this.planeHeight(from) : rel.p.y;
            this.scene.bombs.drop(rel.p.x, y, rel.p.z, k === 0 ? ev.x : null, k === 0 ? ev.z : null,
              false, fx, 108, rel);
            shown++;
          }
          if (shown) break;
          // Nobody is drawing her: the row of splashes across the squadron's
          // line, as the fish go in.
          for (let i = 0; i < 3; i++) {
            fx.splash(ev.x + (i - 1) * 26 + (Math.random() - 0.5) * 14,
              ev.z + (Math.random() - 0.5) * 26, 150, { kind: 'drop' });
          }
          audio.splash(90, { x: ev.x, y: 1, z: ev.z });
          break;
        }
        case 'launch': {
          // Run the whole evolution on the ship that launched: down the lift,
          // up again, aft to the spot and off over the bow. It is her own
          // animation -- the carrier knows how, and this only tells her when.
          const v = this.scene.shipViews.get(ev.ship);
          if (!v) break;
          // A carrier has one aeroplane she draws in full, and a captain can
          // order a second squadron up while the first is still out. Her model
          // was in the world by then -- taken out of the ship's group so she
          // could fly -- and running the deck evolution on her put her at ship
          // coordinates in world space, which is to say nowhere near the ship.
          // That is the take-off where nothing appears. She is brought home
          // first; the squadron she was leading carries on without her, drawn
          // by the formation the same as the rest of it.
          //
          // It should almost never come to that now: she joins her flight a
          // few seconds after she is off the bow and is aboard again long
          // before the next one is ranged. See flyLaunched.
          this.recallDeckPlane(v);
          // The deck lays her starting smoke with the battle's own effects.
          if (v.group.userData.deck) v.group.userData.deck.fx = fx;
          // Which of her three types is going, and how long the deck has to get
          // her off: the first of a strike comes up from the hangar with the
          // whole evolution to go through, and the ones after her are quicker.
          // A catapult ship's word also says which girder her scout goes off
          // (`sd`, the side the plot will put her on) and the tick the order
          // was given on, which her shot is played from (see catapult.js).
          // `tk` is the tick the order was given on, which every deck worked on the
          // battle's clock plays it from; and `nx` the one that is to follow her,
          // which a carrier fetches up while this one goes (see carrier.js).
          v.group.userData.launch?.(this.deckClock(v), ev.r, ev.d, ev.k, ev.n, ev.ld, ev.sd,
            Number.isFinite(ev.tk) && v.group.userData.simClock ? ev.tk * DT : undefined, ev.nx);
          break;
        }
        case 'alighted':
          // Down on the water: a little spray off her floats as she settles.
          fx.splash(ev.x, ev.z, 60, { kind: 'bow' });
          if (ev.team === this.team && !(this.flight && this.flight.id === ev.i)) this.hud.ribbon('SEAPLANE DOWN ON THE WATER');
          break;
        case 'seaTakeoff':
          fx.splash(ev.x, ev.z, 50, { kind: 'bow' });
          break;
        case 'hoisting':
          if (ev.ship === this.shipId) { this.hud.alert('Seaplane alongside, crane hooked on'); this.hud.ribbon('SEAPLANE ALONGSIDE, CRANE HOOKED ON'); }
          else if (this.flight && this.flight.id === ev.i) {
            // The crane has her: the pilot is back on his bridge, and she is
            // drawn going up the ship's side off the plot.
            this.hud.alert('Hooked on, she is being hoisted in');
            this.hud.ribbon('HOOKED ON, HOISTING IN');
            this.leaveFlight();
          }
          break;
        case 'hoisted': {
          // Swung in and on her cradle: the crane ship's catapult has her again.
          const v = this.scene.shipViews.get(ev.ship);
          if (v && v.group.userData.recover) {
            this.recallDeckPlane(v);
            v.group.userData.recover(this.deckClock(v), ev.r, ev.k);
          }
          if (this.flight && this.flight.id === ev.i) this.leaveFlight(true);
          if (ev.ship === this.shipId) {
            this.hud.alert(ev.own ? 'Seaplane hoisted in, refuelling and rearming' : 'Seaplane hoisted in, she is ours now, refuelling and rearming');
            this.hud.ribbon(ev.own ? 'SEAPLANE ABOARD, REARMING' : 'SEAPLANE TAKEN ABOARD AS OURS, REARMING');
          }
          break;
        }
        case 'planeSunk':
          // Run down or swamped where she lay: no fire, no explosion -- she
          // goes over and under in a burst of spray.
          fx.splash(ev.x, ev.z, 140, { kind: 'bow' });
          if (ev.team === this.team) {
            this.hud.alert(ev.why === 'rammed' ? 'Seaplane run down on the water' : 'Seaplane wrecked on the water');
            this.hud.ribbon(ev.why === 'rammed' ? 'SEAPLANE RUN DOWN' : 'SEAPLANE WRECKED ON THE WATER', 'cit');
          }
          break;
        case 'trap': {
          // One of hers down on the deck. The flight the simulation flew up
          // the wake and onto the round-down is gone from the plot this
          // instant, and the deck's own model of her picks up where it put
          // its wheels: the wire, up the deck to the after lift, wings
          // folding, and the lift down into the hangar.
          const v = this.scene.shipViews.get(ev.ship);
          if (!v || !v.group.userData.recover) break;
          this.recallDeckPlane(v);
          v.group.userData.recover(this.deckClock(v), ev.r, ev.k);
          break;
        }
        case 'waveOff': {
          // Waved off: the deck was not fit to land on, or she was not fit to
          // land on it, and she goes round.
          if (ev.ship === this.shipId) {
            this.hud.alert(WAVE_OFF[ev.why] || 'Aircraft waved off, going round');
          }
          break;
        }
        case 'airborne': {
          // Which flight the aeroplane that has just gone down the deck
          // became. The simulation says so, because it is the only thing that
          // knows: the client used to work it out by taking whichever of the
          // carrier's flights was youngest, and the answer changed under it
          // every time another aeroplane went.
          const v = this.scene.shipViews.get(ev.ship);
          const deck = v && v.group.userData.deck;
          if (!deck) break;
          deck.flightId = ev.i;
          // Her wheels have left the planking. She joins the queue for a model
          // to be handed to her; flyLaunched does the handing, on whichever
          // frame the evolution's own clock says she is off. The two clocks
          // are within a frame of each other but either can be first, and the
          // order for the next aeroplane arrives in the same breath as this
          // one -- so the queue, rather than a single slot that the next order
          // overwrites before anybody has looked at it.
          if (deck.pending) deck.pending.push(ev.i);
          break;
        }
        case 'bomb': {
          // One bomb away, and where she is going. The arc is flown by the
          // scene; whether she hits was settled the moment the pilot let go.
          const from = (this.planesNow || []).find((q) => q.i === ev.i);
          const y = from ? this.planeHeight(from) : 220;
          // Off the rack it was hanging on, in the machine it was hanging in.
          const rel = this.releaseOf(ev.i);
          // On a hit it is brought down onto the point of her the battle has
          // it land on, wherever she has got to by then; and in the battle's
          // own time, so what it does to her is seen as it lands.
          const spot = ev.hit && Number.isFinite(ev.by) ? { lx: ev.bx, ly: ev.by, lz: ev.bz } : null;
          const way = { T: ev.T, round: this.bombOfPlane(ev.i), on: spot ? () => this.pointOn(ev.victim, spot) : null };
          this.scene.bombs.drop(ev.x, y, ev.z, ev.tx, ev.tz, !!ev.hit, fx, 108, rel, way);
          // A Stuka's wing bombs go with it, and come down either side of it
          // -- bursting on her if the big one does, alongside if it does not.
          // The simulation's one bomb is the whole of the damage.
          for (const x of (rel && rel.extra) || []) {
            const ox = x.p.x - rel.p.x, oz = x.p.z - rel.p.z;
            this.scene.bombs.drop(ev.x, y, ev.z, ev.tx + ox, ev.tz + oz, !!ev.hit, fx, 108,
              { ...x, quiet: true });
          }
          break;
        }
        case 'airGuns': {
          // Her guns: tracer reaching out from her to whatever she is on. The
          // aeroplane the player is flying draws her own, off the stick,
          // without waiting for the wire to tell her she fired.
          if (this.flight && this.flight.id === ev.i) break;
          // Where the rounds are actually going. A burst from a flight
          // somebody is flying carries its own height and its own end point,
          // because the rounds are real and they go where they were pointed;
          // one from a flight on the autopilot still comes as a flat line
          // between two ships and is drawn the old way.
          const from = (this.planesNow || []).find((q) => q.i === ev.i);
          const y = Number.isFinite(ev.y) ? ev.y : (from ? this.planeHeight(from) : 200);
          const ty = Number.isFinite(ev.ty) ? ev.ty : (ev.air ? y - 8 : 22);
          // Out of the barrels of the machines as they are drawn, every gun
          // of every one of them -- not a spray from somewhere round the
          // middle of the formation where the simulation has her leader.
          // A jet's cannon (`hv`): thirty or fifty millimetres, out of her nose.
          // A gunship's 30 mm, out of the port she has it in.
          if (ev.gs) {
            const mz = this.gunshipMuzzle(ev.i, 2, ev);
            this.scene.flak.salvo((k, out) => out.copy(this.gunshipMuzzle(ev.i, 2, ev)), { x: ev.tx, y: ty, z: ev.tz },
              airGun('ac130'), { cal: ev.c || 30, each: 2, gap: 0.05, effects: fx });
            const d = { x: ev.tx - mz.x, y: ty - mz.y, z: ev.tz - mz.z };
            // Not in the eye of whoever is looking down her sight.
            if (!(this.gsSight && this.gsSight.id === ev.i)) fx.muzzle(mz.x, mz.y, mz.z, Math.atan2(d.x, d.z), 40, d);
            audio.gun(30, mz, 1);
            break;
          }
          if (ev.hv) {
            this.jetGunsDrawn(ev, y, ty, fx);
            break;
          }
          if (!this.airGunsDrawn(ev.i, ev.tx, ty, ev.tz, fx)) {
            this.scene.flak.fire(ev.x, y - 1, ev.z, ev.tx, ty, ev.tz, airGun(from && typeOf(from.k, from.r)), 12.7, 3, fx, false);
          }
          // The flicker at her muzzles, off her own model: a strike coming in
          // has guns going on the wings of the machines flying it.
          // Drawn on her, at each gun, for as long as the burst lasts -- see
          // airFx -- rather than left in the air where she was when it began.
          if (from) this.airBursts.set(ev.i, this.time + 0.35);
          break;
        }
        case 'gsFire': {
          // One of a gunship's 105s: the blast out of her side along the
          // way it was laid, and the crack of it.
          const mz = this.gunshipMuzzle(ev.i, ev.k || 0, ev);
          this.shellFlight.fired(ev.sh, [mz], (ev.tk ?? 0) * DT);
          const c = Math.cos(ev.up || 0);
          const aim = { x: Math.sin(ev.b || 0) * c, y: Math.sin(ev.up || 0), z: Math.cos(ev.b || 0) * c };
          if (!(this.gsSight && this.gsSight.id === ev.i)) fx.muzzle(mz.x, mz.y, mz.z, ev.b || 0, ev.c || 105, aim);
          else this.shake = Math.max(this.shake || 0, 0.08);
          audio.gun(ev.c || 105, mz, 1);
          if (this.flight && this.flight.id === ev.i) this.shake = Math.max(this.shake || 0, 0.12);
          break;
        }
        case 'doorGun': {
          // A Caiman's door guns, firing on their own out of her cabin door:
          // tracer from the door to whatever they are on.
          const d = this.planeDrawn.get(ev.i);
          const side = d && d.n && this.time - d.at < 1 && doorSide(d.mats[0], ev);
          const from = side ? (k, out) => out.set(side * 1.75, 0.1, 1.2).applyMatrix4(d.mats[k % d.n]) : (k, out) => out.set(ev.x, ev.y, ev.z);
          this.scene.flak.salvo(from, { x: ev.tx, y: ev.ty, z: ev.tz }, handGun(12.7, true),
            { cal: 12.7, barrels: side ? d.n : 1, each: 2, gap: 0.055, vel: side ? d.v : null, effects: fx });
          break;
        }
        case 'rearGun': {
          // Her gunner, on something of ours or theirs astern of her. The gun
          // swings onto it in `rearGun`, frame by frame; here is the tracer.
          this.rearAim.set(ev.i, { t: ev.t, x: ev.x, y: ev.y, z: ev.z, at: this.time });
          // Our own gunner's tracer is drawn as he fires it (see turretGuns).
          if (this.turret && this.turret.id === ev.i && !this.turret.heavy) break;
          const d = this.planeDrawn.get(ev.i);
          const g = d && rearGunOf(d.kind);
          if (!d || !g || !d.n || this.time - d.at > 1) break;
          const tgt = (this.planesNow || []).find((q) => q.i === ev.t);
          const tx = tgt ? tgt.x : ev.x, tz = tgt ? tgt.z : ev.z;
          const ty = tgt ? this.planeHeight(tgt) : ev.y;
          // From each machine whose gunner has a line on her, not out of the
          // middle of the formation.
          for (let i = 0; i < d.n; i++) {
            const mz = this.rearMuzzle(d, g, i, RG_V);
            if (!mz) continue;
            this.scene.flak.salvo((k, out) => this.rearMuzzle(d, g, i, out), { x: tx, y: ty, z: tz }, handGun(7.7),
              { cal: 7.7, each: 2, gap: 0.055, vel: d.v, effects: fx });
          }
          break;
        }
        case 'heavyGun': {
          // One of a heavy's gun positions, on an aeroplane in its arc: the
          // tracer goes out of that turret on her leading machine.
          const bm = (this.bombersNow || []).find((q) => q.i === ev.i);
          const at = this.heavyPose(ev.i);
          if (!bm || !at) break;
          const spec = ((HEAVY[bm.b] || HEAVY.lancaster).turrets || [])[ev.k];
          const mz = mountWorld(at, spec);
          const tgt = (this.planesNow || []).find((q) => q.i === ev.t);
          const mine = this.flight && !this.flight.heavy && this.flight.id === ev.t
            ? this.flight.pilot : null;
          const tx = mine ? mine.x : tgt ? tgt.x : ev.x;
          const ty = mine ? mine.y : tgt ? this.planeHeight(tgt) : ev.y;
          const tz = mine ? mine.z : tgt ? tgt.z : ev.z;
          const cal = /12\.7|0\.5|\.50/.test((BOMBERS[bm.b] || {}).calibre || '') ? 12.7 : 7.7;
          const hv = { x: Math.sin(bm.h) * (bm.s || 0), y: 0, z: Math.cos(bm.h) * (bm.s || 0) };
          this.scene.flak.salvo((k, out) => out.copy(mountWorld(this.heavyPose(ev.i) || at, spec)), { x: tx, y: ty, z: tz },
            handGun(cal), { cal, barrels: 2, each: 1, gap: 0.05, vel: hv, effects: fx });
          break;
        }
        case 'turretOut': {
          // Aboard her, the gunner in it is the one it happened to.
          if (this.cabin && this.cabin.id === ev.i) this.cabinHit(ev.k);
          // One of a heavy's turrets shot out. Her own pilot hears it off the
          // snapshot (see stepFlight); a captain watching her is told here.
          if (ev.tm === this.team && !(this.flight && this.flight.id === ev.i)
            && this.watching && this.watching.id === ev.i) {
            const bm = (this.bombersNow || []).find((q) => q.i === ev.i);
            const name = bm ? postsOut(bm.b, 1 << ev.k)[0] : '';
            if (name) this.hud.alert(`${TURRET_NAME[name] || name} turret knocked out`);
          }
          break;
        }
        case 'deckLoss': {
          // An aeroplane lost off her own deck: over the low side of a ship
          // listed too far for her tyres to hold her, or off the bow without
          // flying speed. She never flew, so there is nothing to hand over --
          // the deck model is struck below at once, or the climb-out would be
          // drawn for an aeroplane that is in the sea -- and what goes over the
          // edge is a wreck falling from the deck.
          const v = this.scene.shipViews.get(ev.ship);
          if (v) this.recallDeckPlane(v);
          const deckY = v ? (v.group.userData.flightDeckY ?? 17) + v.group.position.y : 17;
          const role = ev.r || 'torpedo';
          const P = v && v.cls && v.cls.planes ? v.cls.planes : {};
          const kind = typeOf((P.types && P.types[role]) || P.type || null, role);
          const off = ev.how === 'side';
          this.oneDown({
            x: ev.x, y: deckY + 1, z: ev.z, heading: ev.h || 0,
            vx: Math.sin(ev.h || 0) * (off ? 5 : 26), vy: off ? -1 : 1,
            vz: Math.cos(ev.h || 0) * (off ? 5 : 26),
            role, kind, why: 'nodeck', span: (AERO[kind] || AERO.avenger).span,
          });
          if (ev.ship === this.shipId) {
            this.hud.alert(off ? 'Aircraft lost over the side, she is listing too far'
              : 'Aircraft lost off the bow, not enough deck');
          }
          break;
        }
        case 'deckCrash': {
          // An aeroplane at eighty knots on a flight deck with a hole in it.
          // She goes into it, and there is a fire on the deck where she went.
          fx.impact(ev.x, 20, ev.z, { heading: ev.h, speed: 45, scale: 0.9, dive: 0 });
          audio.explosion(1.2, { x: ev.x, y: 20, z: ev.z });
          if (ev.ship === this.shipId) this.hud.alert('Crash on deck, flight deck out');
          break;
        }
        case 'ram': {
          // An aeroplane into a ship. A bigger event than a bomb, because it
          // is an aeroplane and everything in her tanks arriving at once.
          // It has a direction: see Effects.impact.
          const big = ev.armed ? 2.4 : 1.5;
          fx.impact(ev.x, ev.y, ev.z, { heading: ev.h, speed: ev.v, armed: !!ev.armed });
          audio.explosion(big, { x: ev.x, y: ev.y, z: ev.z });
          if (ev.ship === this.shipId) {
            this.hud.alert(ev.armed ? 'Aircraft into the ship, she was carrying'
              : 'Aircraft into the ship');
          } else if (ev.team === this.team) {
            this.hud.ribbon(`RAM  ${ev.dmg}`, 'cit');
          }
          // And if it was the aeroplane under the player, that is the end of
          // the ride: she has arrived, and there is nothing left of her to fly.
          if (this.flight && this.flight.id === ev.i) this.leaveFlight(true);
          break;
        }
        case 'ground': {
          // Her keel on the bottom: steel dragged over rock or sand, and the
          // whole ship shuddering to it.
          const at = { x: ev.x, y: 0, z: ev.z };
          audio.crash?.(at, Math.max(2, ev.v || 0));
          audio.tear?.(at, Math.min(2, 0.5 + (ev.v || 0) / 8));
          // Seen at the moment it happens: the sea thrown up round her
          // forefoot -- or the sand, where she struck above the waterline --
          // and, aboard her, the whole ship jarring.
          if (ev.px != null) {
            const hard = Math.min(1, (ev.v || 0) / 12);
            const g = groundHeight(this.scene.world, ev.px, ev.pz);
            if (g > -0.5) fx.dust(ev.px, Math.max(0.5, g + 1), ev.pz, 0.8 + hard * 1.4);
            fx.splash(ev.px, ev.pz, 80 + hard * 260);
          }
          if (ev.i === this.shipId) this.shake = Math.max(this.shake, 0.5 + Math.min(1, (ev.v || 0) / 12));
          if (ev.i === this.shipId) {
            this.hud.alert(ev.at >= 0
              ? 'AGROUND forward, go astern to come off'
              : 'AGROUND aft, go ahead to come off');
          }
          break;
        }
        case 'refloat':
          if (ev.i === this.shipId) this.hud.alert('Afloat again');
          break;
        case 'stranded':
          if (ev.i === this.shipId) {
            this.hud.alert('STRANDED, screws out of the water, she will not come off');
          } else if (ev.team === this.team) {
            this.hud.ribbon('SHIP STRANDED', 'cit');
          }
          break;
        case 'goingIn':
          // One of ours has decided to go into a ship: shot to pieces with
          // nowhere to go, a float plane with no deck to come home to, or a
          // fighter with nothing left in the air to fight.
          if (ev.team === this.team && !(this.flight && this.flight.id === ev.i)) {
            this.hud.ribbon('KAMIKAZE RUN', 'cit');
          } else if (ev.ship === this.shipId) {
            this.hud.alert('Enemy aircraft diving on us');
          }
          break;
        case 'planeCrash':
          this.crashSeen.add(ev.i);
          fx.impact(ev.x, ev.y + 1, ev.z, { heading: ev.h, speed: ev.v, armed: !!ev.armed, scale: 0.9 });
          audio.explosion(1.3, { x: ev.x, y: ev.y + 3, z: ev.z });
          break;
        case 'airHit':
          if (!ev.ar && this.cabin && this.cabin.id === ev.i) this.cabinRound(ev);
          // Where a burst from an aeroplane's guns actually arrived. Small, and
          // there are a lot of them, so it is sparks and nothing else -- or,
          // into the sea, a little white spout where each one went in.
          if (ev.sea) fx.spout(ev.x, ev.z, ev.c || 12.7);
          // Rung off her armour: a bright spray of sparks and nothing more.
          else if (ev.ar) fx.hit(ev.x, ev.y, ev.z, 'air', 4);
          else fx.hit(ev.x, ev.y, ev.z, ev.air ? 'air' : 'splash', ev.air ? 8 : 13);
          if (ev.land) this.scene.worksView?.chip(ev.x, ev.y, ev.z);
          break;
        case 'flakOut':
          if (ev.ship === this.shipId) {
            this.hud.alert(ev.dead ? 'Close-range mounting wrecked'
              : 'Close-range mounting out, crew down');
          }
          break;
        case 'planeDown': {
          // One machine out of a formation that flies on. She goes down from
          // the station she was flying in, at the speed the simulation has her
          // falling at -- it is flying the same wreck down, and what she hits
          // on the way is what it says she hit.
          const from = (this.planesNow || []).find((q) => q.i === ev.i);
          const role = (from && from.r) || 'torpedo';
          const wreckKind = typeOf(from && from.k, role);
          this.noteDown(ev.i, ev.slot, ev.tk);
          const own = this.flight && !this.flight.heavy && this.flight.id === ev.i;
          if (own && ev.last) {
            // The one under the player: he is riding her down already (see
            // stepFlight), and a second one falling beside him is the
            // aeroplane twice. What the simulation does with her wreck is
            // what ends his ride.
            this.flight.fallerId = ev.f || 0;
          } else if (ev.burst || ev.f) {
            this.oneDown({
              x: ev.x, y: ev.y ?? 220, z: ev.z,
              vx: ev.vx, vy: ev.vy, vz: ev.vz, f: ev.f || 0, burst: !!ev.burst,
              heading: ev.h || 0, why: ev.why,
              role, kind: wreckKind,
              // What was done to her, so she goes down with it in her. The
              // flight's last report is the nearest thing there is to this one
              // machine's, and it is what the gunner who hit her was looking at.
              holes: unpackHoles(from && from.hl),
              span: (AERO[wreckKind] || AERO.avenger).span,
              ct: ev.ct, hw: ev.hw, ck: ev.ck, cw: ev.cw, fp: ev.fp,
              had: this.cutSeen.get(`${ev.i}/${ev.slot}`) || 0,
            });
          }
          if (ev.team === this.team && ev.why !== 'crippled') this.hud.alert(downSay(ev, 'Aircraft'));
          break;
        }
        case 'planeFire':
          if (ev.team === this.team) this.hud.alert('Aircraft on fire');
          break;
        case 'planeCrippled':
          if (ev.team === this.team) this.hud.alert('Aircraft hit, turning back');
          break;
        case 'planesLost':
          // Nothing falls here. Every machine of her still in the air was
          // reported going down on her own just before this (see killFlight),
          // and making up wrecks for her again out of the last snapshot's
          // count was the squadron coming down twice.
          if (Number.isFinite(ev.tk)) this.goneAt.set(ev.i, ev.tk * DT);
          if (ev.why === 'crashed' && (ev.y ?? 0) < 60 && !this.crashSeen.has(ev.i)) {
            // Flown into the sea in a fight: there is nothing to fall.
            fx.splash(ev.x, ev.z, 200);
            fx.explosion(ev.x, 3, ev.z, 0.7);
          }
          if (ev.team === this.team) this.hud.alert('Squadron lost');
          break;
        case 'bomberDown': {
          // One heavy out of a formation: from her own station in the vic,
          // falling the way the simulation is flying her down.
          this.noteDown(ev.i, ev.slot, ev.tk);
          const from = (this.bombersNow || []).find((q) => q.i === ev.i);
          const kind = (from && from.b) || 'lancaster';
          const own = this.flight && this.flight.heavy && this.flight.id === ev.i;
          if (ev.f || ev.burst) {
            this.heavyDown({
              x: ev.x, y: ev.y, z: ev.z, vx: ev.vx, vy: ev.vy, vz: ev.vz, f: ev.f || 0,
              heading: ev.h ?? (from ? from.h : 0), why: ev.why, kind,
              holes: unpackHoles(from && from.hl),
              span: (HEAVY_AERO[kind] || HEAVY_AERO.lancaster).span,
              ct: ev.ct, hw: ev.hw, ck: ev.ck, cw: ev.cw, fp: ev.fp, burst: !!ev.burst,
              had: this.cutSeen.get(`${ev.i}/${ev.slot}`) || 0, speed: (from && from.s) || 80,
            });
          }
          if (own && ev.last) this.flight.fallerId = ev.f || 0;
          if (ev.tm === this.team && ev.why !== 'crippled') this.hud.alert(downSay(ev, 'Bomber'));
          break;
        }
        case 'bomberOut':
          if (Number.isFinite(ev.tk)) this.goneAt.set(ev.i, ev.tk * DT);
          if (ev.tm === this.team) this.hud.alert('Bomber squadron lost');
          break;
        case 'midAir': {
          // Two aeroplanes into each other. A flash, what is left of both of
          // them going outward, and each one falling on her own (they come as
          // planeDown and bomberDown of their own).
          const big = ev.heavy ? 1.8 : 1.1;
          fx.explosion(ev.x, ev.y, ev.z, big);
          fx.debris(ev.x, ev.y, ev.z, ev.heavy ? 26 : 16);
          audio.explosion(big, { x: ev.x, y: ev.y, z: ev.z });
          if (this.flight && (this.flight.id === ev.a || this.flight.id === ev.b)) {
            this.hud.alert('Mid-air collision');
          }
          break;
        }
        case 'wreckHit': {
          // A falling wreck has come down on something: a ship's deck, or
          // another aeroplane on the way down.
          this.endWreck(ev.f);
          const big = (ev.heavy ? 2.2 : 1.2) + (ev.armed ? 0.8 : 0);
          if (ev.ship) {
            fx.impact(ev.x, ev.y, ev.z, {
              heading: ev.h, speed: ev.v ?? 70, armed: !!ev.armed, scale: ev.heavy ? 1.6 : 1,
            });
          } else {
            fx.explosion(ev.x, ev.y, ev.z, big);
            fx.debris(ev.x, ev.y, ev.z, ev.heavy ? 34 : 18);
          }
          audio.explosion(big, { x: ev.x, y: ev.y, z: ev.z });
          if (ev.ship === this.shipId) {
            this.hud.alert(ev.heavy ? 'A burning bomber has come down on us'
              : 'A burning aircraft has come down on us');
          } else if (ev.ship && ev.team === this.team && ev.dmg) {
            this.hud.ribbon(`WRECK  ${ev.dmg}`, 'cit');
          }
          if (this.flight && this.flight.orphan && ev.f && this.flight.fallerId === ev.f) {
            this.leaveFlight(true);
          }
          break;
        }
        case 'wreckIn': {
          // Into the sea, or into a hillside.
          if (this.endWreck(ev.f)) {
            if (ev.land) {
              fx.explosion(ev.x, ev.y + 3, ev.z, ev.heavy ? 1.6 : 0.9);
              fx.debris(ev.x, ev.y + 3, ev.z, 14);
            } else {
              fx.splash(ev.x, ev.z, ev.heavy ? 420 : 260);
              fx.explosion(ev.x, 3, ev.z, ev.heavy ? 1.1 : 0.6);
            }
          }
          if (this.flight && this.flight.orphan && ev.f && this.flight.fallerId === ev.f) {
            this.leaveFlight(true);
          }
          break;
        }
        default: break;
      }
    }
  }

  distanceFade(x, z) {
    const c = this.scene.camera.position;
    return clamp(dist(c.x, c.z, x, z) / 9000, 0, 1);
  }

  /**
   * The action is over.
   *
   * It used to take the player home three seconds later whether or not he had
   * finished looking: a fleet action ends with a burning ship going down and
   * that is worth watching, and a curtain that drops on its own is the one
   * thing that cannot be waited out. So nothing happens now except that the
   * key appears in the corner, and the battle goes on being drawn -- the sea,
   * the wrecks, the smoke -- until it is pressed.
   */
  onResult(msg) {
    this.result = msg;
    this.hud.alert(msg.winner === this.team ? 'Victory' : msg.winner < 0 ? 'Draw' : 'Defeat');
    this.hud.showPortKey(true);
  }

  // -------------------------------------------------------------- input ----

  bindInput() {
    this.input.enabled = true;
    // Taken off again when the battle ends (see dispose). The input outlives
    // every battle, and a handler left on it kept the whole of a finished
    // battle in memory -- and answered every key pressed in the next one,
    // sending its orders into a fight it was no longer part of.
    this.off.push(this.input.on('key', (code) => this.onKey(code)));
    this.off.push(this.input.on('scope', (on) => { this.scoped = on; }));
    // A click with the pointer captured: the trigger of the soldier in hand.
    this.off.push(this.input.on('press', () => {
      if (this.troop) this.troopFire();
      else if (this.commandBat && this.commandBat.tank) this.fireBattery();
    }));
    this.off.push(this.input.on('wheel', (dir) => {
      // At a gunship's sight it is the sight's glass, a step a notch.
      if (this.gsSight) {
        if (Math.abs(dir) >= 0.5) this.gunSightZoom(dir);
        return;
      }
      // At the guns of a battery it is the sight's glass.
      if (this.commandBat) {
        this.batFov = clamp((this.batFov || BAT_FOV) * Math.pow(1.12, dir), 4, 60);
        return;
      }
      // While the camera is off watching somebody else the wheel works that
      // camera, not this one: standing further off her when you are outside,
      // and putting a glass to your eye when you are aboard.
      if (this.watching) {
        if (this.watchPov) this.watchFov = clamp(this.watchFov * Math.pow(1.12, dir), 7, 68);
        // Right in, close enough to read the plating, and right out to see
        // the whole action. The old floor of half her length stood a carrier
        // off at a hundred and thirty metres however hard you pulled.
        else this.watchDist = clamp(this.watchDist * Math.pow(1.18, dir), 0.06, 26);
        return;
      }
      // `dir` is notches of wheel, and a pinch sends fractions of one, so the
      // same line serves a mouse and two fingers. In as close as her plating
      // and out far enough to see the whole action.
      this.camDistance = clamp(this.camDistance * Math.pow(1.15, dir),
        this.director ? 20 : this.cls.hull.length * 0.05,
        this.director ? 9000 : this.cls.hull.length * 6);
    }));
  }

  onKey(code) {
    const ls = this.localShip;
    // In the cockpit the flying keys fly her (see stepFlight) and do nothing
    // to the ship she came off.
    if (this.flight && ['KeyW', 'KeyS', 'KeyA', 'KeyD', 'Space', 'KeyQ', 'KeyE', 'KeyC'].includes(code)) return;
    // At a gunship's sight: its own keys, before anything else has them.
    if (this.gsSight) {
      if (code === 'Escape' || code === 'KeyB') { this.closeGunSight(); return; }
      if (code === 'KeyT' || code === 'Tab') { this.gunSightStation(); return; }
      if (code === 'KeyZ') { this.gunSightZoom(0); return; }
      if (/^Digit[1-9]$/.test(code)) {
        const k = Number(code.slice(5)) - 1;
        if (k < this.gsSight.stations.length) this.gunSightStation(k);
        return;
      }
      if (code === 'Space' || code === 'Enter' || code === 'KeyG') return;
    }
    // Her dive brakes, out and in.
    if (this.flight && !this.flight.heavy && code === 'KeyX') { this.toggleBrakes(); return; }
    // The hover hold, on a helicopter or a VTOL aeroplane.
    if (this.flight && !this.flight.heavy && code === 'KeyH' && hovers(this.flight.pilot.a)) {
      this.toggleHover();
      return;
    }
    // Her missiles: step the seeker on, and fire at what it has locked.
    // A B-52's seeker too: her cruise missiles go at what it has locked.
    const seeks = this.flight && (!this.flight.heavy || this.flight.load?.alcm || this.flight.hog) && !this.turret;
    if (seeks && code === 'KeyR') { this.cycleLock(); return; }
    if (seeks && code === 'KeyF') { this.fireLockedMissile(); return; }
    // Flares and chaff, on a modern aeroplane.
    if (this.flight && !this.flight.heavy && !this.turret && code === 'KeyV') { this.dropChaff(); return; }
    // Her release selector: T steps it on to the next weapon aboard, 1 to 9
    // picks one by its place on the selector, Y switches between letting go
    // one at a time and the whole load, and G lets go of what it is on.
    if (this.flight && (!this.flight.heavy || this.flight.hog) && !this.turret) {
      if (code === 'KeyT') { this.pickStore(); return; }
      if (code === 'KeyY') { this.toggleSalvo(); return; }
      if (code === 'KeyG') { this.letGo(); return; }
      if (/^Digit[1-9]$/.test(code)) {
        const s = this.flight.stores[Number(code.slice(5)) - 1];
        if (s) this.pickStore(s.id);
        return;
      }
    }
    // A heavy's bombs off the keyboard as well as the DROP key, and out of the
    // bomb bay without leaving the battle.
    if (this.flight && this.flight.heavy && code === 'KeyG') { this.letGo(); return; }
    // Out of her cockpit and back down her, on foot; and back again.
    if (code === 'KeyI' && (this.cabin || (this.flight && this.flight.heavy) || this.watching?.kind === 'bomber')) {
      if (this.cabin) this.leaveCabin(); else this.enterCabin();
      return;
    }
    if (this.cabin && code === 'Escape') { this.leaveCabin(); return; }
    if (this.bombSight && code === 'Escape') { this.closeBombSight(); audio.click(); return; }
    // Out of a turret before out of anything else.
    if (this.turret && code === 'Escape') { this.manTurret({ turret: this.turret.name }); return; }
    // A heavy's turrets by number, in the order her model has them -- nose
    // to tail -- so a gunner can go straight to the one the fighter is
    // coming in on rather than stepping through the others to get there.
    if (/^Digit[1-9]$/.test(code)) {
      const air = this.airInHand();
      if (air && air.heavy) {
        const names = this.heavyTurrets(air);
        const name = names[Number(code.slice(5)) - 1];
        if (name) this.manTurret({ turret: name });
        return;
      }
    }
    // Standing at a gun, Space is the trigger as well as the FIRE key.
    if (this.gun && code === 'Space') { this.pullTrigger(); return; }
    // And Escape hands it back to its crew, not the whole battle.
    if (this.gun && code === 'Escape') { this.manGun(null); audio.click(); return; }
    // A soldier in hand has his own keys. See troops.js.
    if (this.troop && this.troopKey(code)) return;
    // And at a battery ashore, the same; Escape hands its guns back.
    if (this.commandBat) {
      if (code === 'Space') { this.fireBattery(); return; }
      if (code === 'Escape') { this.leaveBattery(); return; }
      // The gunner's sight, in and out; and F for the gun as well.
      if (this.commandBat.tank && code === 'KeyV' && this.tankFeel) { this.tankFeel.sight = !this.tankFeel.sight; audio.click(); return; }
      if (this.commandBat.tank && code === 'KeyF') { this.fireBattery(); return; }
      // Driving a tank, the driving keys drive it and not her.
      if (this.commandBat.tank && ['KeyQ', 'KeyE', 'KeyW', 'KeyS', 'KeyA', 'KeyD', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(code)) return;
    }
    // Walking about her, the walking keys walk him and Space jumps.
    // Aboard a heavy on foot, the walking keys walk him and nothing else.
    if (this.cabin && ['KeyW', 'KeyS', 'KeyA', 'KeyD', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space'].includes(code)) return;
    if (this.man) {
      if (code === 'Space') { this.jumpAsked = true; return; }
      if (this.periscope && this.periscope.key(code)) return;
      if (code === 'Escape') { this.leaveMan(); return; }
      if (['KeyW', 'KeyS', 'KeyA', 'KeyD'].includes(code)) return;
    }
    // Monster One's own keys, when she is the one being conned.
    if (this.conningMonster() && this.monsterKey(code)) return;
    // Riding a Kaiten, the driving keys are its pilot's (see stepKaiten).
    if (this.ridingKaiten() && ['KeyW', 'KeyS', 'KeyA', 'KeyD', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(code)) return;
    switch (code) {
      case 'KeyW': this.setNotch(this.connedNotch() + 1); audio.click(); break;
      case 'KeyS': this.setNotch(this.connedNotch() - 1); audio.click(); break;
      // Her guns and her torpedoes are fought by her own officers. What is
      // left to her captain is where she goes, when her aircraft go, and
      // getting her fires out.
      case 'KeyQ': this.setCourse(null); break;
      // Her missiles, where she carries them: a Tomahawk, a Harpoon, the
      // next ship to lay them on, and riding the next one in the air.
      // A key fires whichever of her kinds answers to it (MISSILE_KEYS): V
      // is a Harpoon on one ship and a Moskit on another.
      case 'KeyZ': this.fireMissileKey('Z'); break;
      case 'KeyV': this.fireMissileKey('V'); break;
      // And off a VLS or a launcher arm: an ASROC, and her surface-to-air
      // missiles by hand; L lets her own fire control fire them on its own,
      // or holds it.
      case 'KeyU': this.fireMissileKey('U'); break;
      case 'KeyI': this.fireMissileKey('I'); break;
      case 'KeyO': this.fireMissileKey('O'); break;
      case 'KeyY': this.fireMissileKey('Y'); break;
      case 'KeyL': this.toggleAegis(); break;
      case 'KeyN': this.nextMissileTarget(); break;
      case 'KeyJ': this.rideMissile(); break;
      case 'Digit4': this.net.send({ t: 'strike', ship: this.conned() }); break;
      case 'KeyP': this.togglePilotView(); break;
      // The gunner's seat of whatever aeroplane is in hand.
      case 'KeyB': this.toggleGunner(); break;
      case 'KeyR': this.net.send({ t: 'repair', ship: this.conned() }); break;
      case 'KeyT': this.net.send({ t: 'smoke', ship: this.conned() }); break;
      // Into the nearest harbour with room for her, or out of it.
      case 'KeyK': if (!this.director) this.toggleDock(); break;
      // The racks. One key, because there is one order: let go.
      case 'KeyG': this.dropCharges(null); break;
      // The next Kaiten off her deck, ridden in.
      case 'KeyX': this.launchKaiten(); break;
      case 'KeyC': {
        if (this.watching) {
          this.watchPov = !this.watchPov;
          this.hud.setWatchBanner(this.watching, this.watchPov);
          audio.click();
          break;
        }
        const i = CAMERAS.indexOf(this.camMode);
        this.camMode = CAMERAS[(i + 1) % CAMERAS.length];
        break;
      }
      // The plot is a control as well as a picture, and a pointer locked to the
      // sea has no cursor to put on it. Opening the plot gives the mouse back;
      // the next click on the water takes it again.
      case 'KeyM': this.toggleMap(); break;
      case 'Tab': this.showScores = !this.showScores; this.hud.showScoreboard(this.roster, this.shipId, this.showScores); break;
      // Out of somebody else's view first, out of the battle second.
      case 'Escape':
        // A director has no bridge to come home to: Escape lets the camera
        // go where it is, and the bar's End is the way out.
        if (this.director) { if (this.watching) this.lookAt(null); }
        else if (this.watching || this.roam) this.cameraHome(); else this.leave();
        break;
      // Back to your own bridge from wherever the camera has been walked to.
      // A director's H is the clean screen (see director.js).
      case 'KeyH': if (!this.director) this.cameraHome(); break;
      default: break;
    }
  }

  /**
   * Put the camera on a contact from the plot, or bring it home.
   *
   * Tapping what is already being watched is how you get back, which means the
   * same tap both goes and returns and there is nothing else to learn.
   */
  /**
   * Put the chart table up, or take it down.
   *
   * The plot is a control as well as a picture, and a pointer locked to the sea
   * has no cursor to put on it; raising the table gives the mouse back and the
   * next click on the water takes it again.
   */
  toggleMap(want = !this.mapBig) {
    this.mapBig = want;
    this.hud.toggleMap(this.mapBig);
    // The battery's own readout and keys would lie over the table; the pins
    // on the table say what they would.
    const bat = document.getElementById('bat-sight');
    if (bat) bat.hidden = !this.commandBat || this.mapBig;
    const sol = document.getElementById('sol-sight');
    if (sol) sol.hidden = !this.troop || this.mapBig;
    if (this.mapBig) this.input.releaseLock();
    audio.click();
  }

  /**
   * A tap on the plot.
   *
   * The plot is the command table: your own side is conned from it, and
   * everything else on it is something to look at. So a friendly hull is taken
   * under orders, open water is where the ship under orders is sent, and an
   * enemy or a gun ashore puts the camera on it as it always did.
   */
  workPlot(hit, at) {
    // Forming a fleet or a squadron: a tap picks one of your own, or puts her
    // back, and does nothing else. See toggleGrouping.
    if (this.grouping) { this.pickForGroup(hit); return; }
    // Ordering an attack: your own are picked, and an enemy is the target.
    if (this.attacking) { this.pickForAttack(hit); return; }
    // At the guns of a battery ashore the plot lays them. See workBattery.
    if (this.commandBat) { this.workBattery(hit, at); return; }
    // Open water with one of your own flights under the camera sends her --
    // and the squadron she is in -- there.
    // A heavy squadron the same: she flies there and lays nothing on the way.
    if (!hit && at && this.watching && (this.watching.kind === 'plane' || this.watching.kind === 'bomber')) {
      const snap = this.snapshots[this.snapshots.length - 1];
      const heavy = this.watching.kind === 'bomber';
      const pl = snap && ((heavy ? snap.bombers : snap.planes) || []).find((q) => q.i === this.watching.id);
      // The enemy's too, once formed into a squadron off the plot, the way
      // the enemy's fleets can be steered.
      if (pl && (pl.tm === this.team || pl.wg) && this.flight?.id !== pl.i) {
        this.net.send({
          t: 'vector', i: pl.i, x: Math.round(at.x), z: Math.round(at.z),
          k: heavy ? 'bomber' : undefined, tm: pl.tm,
        });
        this.hud.alert(pl.wg ? 'Squadron sent' : 'Flight sent');
        audio.click();
        return;
      }
    }
    // Any ship picked off the plot is the ship you are watching and the ship
    // you are conning, whichever side she is on. The two used to be different
    // things -- tapping your own division selected her for orders and tapping
    // the enemy moved the camera -- and the result was that half the marks on
    // the chart did one thing and half did the other.
    if (hit && hit.kind === 'ship') {
      this.lookAt(hit);
      this.selected = this.watching && this.watching.kind === 'ship'
        ? this.watching.id : this.shipId;
      this.hud.setSelected(this.selected);
      return;
    }
    if (!hit && at) {
      // Open water is where the ship under orders goes: the one being
      // watched, or whoever the flag is in.
      this.setCourse(at, this.conned());
      return;
    }
    this.lookAt(hit);
  }

  /**
   * Group mode: the plot picks your own ships or flights instead of watching
   * them, and the bar under it forms what was picked into a fleet or a
   * squadron, or splits it out of the one it is in.
   */
  toggleGrouping(want = !this.grouping) {
    if (want && this.attacking) this.toggleAttack(false);
    this.grouping = want;
    this.groupPick = { kind: null, ids: [], bids: [] };
    this.hud.setGrouping(want ? this.groupPick : null);
    audio.click();
  }

  /**
   * A tap on the plot in group mode. A fleet is ships; a squadron is any
   * aircraft at all -- carrier fighters, dive and torpedo bombers, and the
   * heavy squadrons -- in any mixture.
   */
  pickForGroup(hit) {
    const P = this.groupPick;
    if (!hit || !['ship', 'plane', 'bomber'].includes(hit.kind)) {
      this.hud.alert('Pick ships, flights or bombers');
      return;
    }
    // Both kinds of aircraft go in a squadron.
    const kind = hit.kind === 'bomber' ? 'plane' : hit.kind;
    if (P.kind && P.kind !== kind) {
      this.hud.alert(P.kind === 'ship' ? 'A fleet is ships only' : 'A squadron is aircraft only');
      return;
    }
    // Either side's, the enemy's as well as our own -- but one side to a
    // group: a fleet of ours and theirs together is no fleet at all.
    if (P.kind && P.team != null && P.team !== hit.team) {
      this.hud.alert('A fleet or squadron is all one side');
      return;
    }
    const list = hit.kind === 'bomber' ? P.bids : P.ids;
    const at = list.indexOf(hit.id);
    if (at >= 0) list.splice(at, 1);
    else if (P.ids.length + P.bids.length < 8) list.push(hit.id);
    P.kind = P.ids.length + P.bids.length ? kind : null;
    P.team = P.kind ? hit.team : null;
    this.hud.setGrouping(P);
    audio.click();
  }

  /**
   * Attack mode: the plot picks ships, flights, heavy squadrons and batteries
   * -- whatever the camera is on to begin with -- and the next thing of the
   * other side tapped is what all of them go for, with everything they have.
   * Either side's: the enemy's can be picked and set on our own as readily as
   * ours on theirs (our own side's only, in multiplayer), but one side at a
   * time. Anything can go for anything: a ship or a flak battery put on an
   * aeroplane puts its anti-aircraft guns on her first. A ship in a fleet and
   * a flight in a squadron take the rest of it with them.
   */
  toggleAttack(want = !this.attacking) {
    if (want && this.grouping) this.toggleGrouping(false);
    this.attacking = want;
    const units = [];
    let team = null;
    const w = this.watching;
    const first = want && w && ATTACKERS.includes(w.kind) ? this.attackUnit(w.kind, w.id)
      : want && !w ? this.attackUnit('ship', this.conned()) : null;
    if (first) {
      units.push({ k: first.k, i: first.i });
      team = first.tm;
    }
    this.attackPick = want ? { units, team, anySide: !this.mp } : null;
    // Conning Monster One: the Attack key marks ships for her breath.
    if (want && units.length === 1 && units[0].k === 'ship' && this.isMonsterId(units[0].i)) this.attackPick.breath = true;
    this.hud.setAttacking(this.attackPick);
    audio.click();
  }

  /**
   * The escort key on the watch banner: up while one of our own heavy
   * squadrons is under the camera and either has fighters called or has a
   * carrier on our side that could send them.
   */
  paintEscort() {
    const el = document.getElementById('watch-escort');
    if (!el) return;
    const w = this.watching;
    const snap = this.snapshots[this.snapshots.length - 1];
    const bm = w && w.kind === 'bomber' && snap
      ? (snap.bombers || []).find((q) => q.i === w.id) : null;
    const mine = !!bm && bm.tm === this.team;
    // What was asked for, until the wire agrees it is so.
    if (mine && this.escortAsked && this.escortAsked.i === bm.i && this.escortAsked.on === !!bm.ec) {
      this.escortAsked = null;
    }
    const on = mine && (this.escortAsked && this.escortAsked.i === bm.i ? this.escortAsked.on : !!bm.ec);
    el.hidden = !mine || (!on && !bm.ca);
    if (el.hidden) return;
    const label = on ? `Stop escort${bm.ec && bm.en ? ` (${bm.en})` : ''}` : 'Call escort';
    if (el.textContent !== label) el.textContent = label;
    el.classList.toggle('on', on);
  }

  /** Call fighters to the heavy squadron under the camera, or stand them down. */
  toggleEscort() {
    const w = this.watching;
    const snap = this.snapshots[this.snapshots.length - 1];
    const bm = w && w.kind === 'bomber' && snap
      ? (snap.bombers || []).find((q) => q.i === w.id) : null;
    if (!bm || bm.tm !== this.team) return;
    const on = !(this.escortAsked && this.escortAsked.i === bm.i ? this.escortAsked.on : !!bm.ec);
    this.escortAsked = { i: bm.i, on };
    this.net.send({ t: 'escort', i: bm.i, on: on ? 1 : 0 });
    this.paintEscort();
    audio.click();
  }

  /** Whether a unit off the snapshot is one of ours and still in it. */
  ownUnit(kind, id) {
    const u = this.liveUnit(kind, id);
    return !!u && u.tm === this.team;
  }

  /** A unit off the snapshot that is still in it, or null: `{ k, i, tm }`. */
  liveUnit(kind, id) {
    const snap = this.snapshots[this.snapshots.length - 1];
    if (!snap) return null;
    const list = kind === 'ship' ? snap.ships : kind === 'plane' ? snap.planes
      : kind === 'bomber' ? snap.bombers : kind === 'battery' ? snap.batteries : null;
    const u = (list || []).find((q) => q.i === id);
    if (!u || (kind === 'ship' && !u.a) || (kind === 'battery' && !u.al)) return null;
    return { k: kind, i: id, tm: u.tm };
  }

  /** A unit the plot may order into an attack: either side's, or only ours in multiplayer. */
  attackUnit(kind, id) {
    const u = this.liveUnit(kind, id);
    return u && (!this.mp || u.tm === this.team) ? u : null;
  }

  /**
   * A tap on the plot in attack mode. With nothing picked, a unit of either
   * side is picked; with units picked, another of their side is added or
   * taken off, and anything of the other side -- or the town, or a wall --
   * is what they are sent at.
   */
  pickForAttack(hit) {
    const P = this.attackPick;
    if (!hit) { this.hud.alert(this.mp ? 'Tap your own to pick them, then an enemy' : 'Tap units of one side to pick them, then a target of the other'); return; }
    const unit = ATTACKERS.includes(hit.kind);
    if (!P.units.length) P.team = null;
    const pick = unit && (P.team == null || hit.team === P.team) && this.attackUnit(hit.kind, hit.id);
    if (pick) {
      const at = P.units.findIndex((u) => u.k === hit.kind && u.i === hit.id);
      if (at >= 0) P.units.splice(at, 1);
      else if (P.units.length < 16) P.units.push({ k: hit.kind, i: hit.id });
      P.team = P.units.length ? pick.tm : null;
      P.breath = P.units.length === 1 && P.units[0].k === 'ship' && this.isMonsterId(P.units[0].i);
      this.hud.setAttacking(P);
      audio.click();
      return;
    }
    if (!P.units.length) { this.hud.alert(this.mp ? 'Pick your own ships, aircraft or batteries first' : 'Pick ships, aircraft or batteries first'); return; }
    const foe = (unit && hit.team !== P.team) || hit.kind === 'town' || hit.kind === 'wall';
    if (!foe) return;
    this.sendAttack(hit);
  }

  /** Send what is picked at `hit`, or -- with none -- have them cease. */
  sendAttack(hit) {
    const P = this.attackPick;
    if (!P || !P.units.length) { this.hud.alert('Nothing picked'); return; }
    this.net.send({
      t: 'attack', u: P.units.map((u) => ({ k: u.k, i: u.i })),
      target: hit ? hit.id : 0, tk: hit ? hit.kind : undefined,
    });
    // Monster One alone: the ship is marked for her breath, and the plot
    // stays picking so more can be marked after it, one after another.
    if (P.breath && hit) {
      P.marked = (P.marked || 0) + 1;
      this.hud.alert(`${hit.name || 'Enemy'} marked for her atomic breath`);
      this.hud.setAttacking(P);
      audio.click();
      return;
    }
    if (hit) this.hud.alert(`Attack on ${hit.name || (hit.team === this.team ? 'our own' : 'the enemy')}`);
    this.toggleAttack(false);
  }

  /** Form what is picked into a group, or split it out of the ones it is in. */
  sendGroup(split) {
    const P = this.groupPick;
    if (!P || !P.kind || !(P.ids.length + P.bids.length)) { this.hud.alert('Nothing picked'); return; }
    this.net.send({
      t: 'group', k: P.kind, ids: [...P.ids], bids: [...P.bids], split: split ? 1 : 0,
      tm: P.team ?? this.team,
    });
    this.toggleGrouping(false);
  }

  /**
   * Lay a course off for a ship: hers to steer, and the plot draws the leg.
   *
   * Her own hull is steered here as well so the prediction agrees with the
   * server; the rest of the division are somebody else's hulls and the order
   * goes up the wire alone.
   */
  setCourse(at, id = this.conned()) {
    if (!at) {
      if (id === this.shipId) {
        this.wayX = null; this.wayZ = null;
        this.net.send({ t: 'goto', x: null, z: null });
      } else this.net.send({ t: 'goto', ship: id, x: null, z: null });
      return;
    }
    if (id === this.shipId) { this.wayX = at.x; this.wayZ = at.z; }
    this.net.send({ t: 'goto', ship: id, x: Math.round(at.x), z: Math.round(at.z) });
    audio.click();
  }

  lookAt(hit, quiet = false) {
    // A director who picks something himself has taken the camera off the
    // script. The script's own cuts come through here quietly.
    if (!quiet) this.director?.tookCamera();
    // Picking a mark off the chart takes the camera off the salvo it was
    // riding: the two are the same camera, and the mark you just tapped is
    // what you asked for.
    if (this.shellCam) {
      this.shellCam = false;
      this.shellFrom = 0;
      this.shellIsBomb = false;
      this.shellHold = null;
      this.shellWas = null;
      this.hud.setShellCam(true, false);
    }
    const same = hit && this.watching
      && this.watching.kind === hit.kind && this.watching.id === hit.id;
    // Your own ship, picked off the chart. While you are standing on her that
    // is a request to come home -- the camera that follows her is the one you
    // already have. Once she has foundered she is a wreck like any other and
    // the orbit goes on her: it was refused outright before, which meant the
    // only hull in the action a captain could not watch was his own.
    const self = hit && hit.kind === 'ship' && hit.id === this.shipId;
    if (!hit || same || (self && !this.sunk)) {
      this.watching = null;
    } else {
      this.watching = hit;
      // Start looking the way she is going, if we know which way that is: a
      // captain stepping onto somebody's bridge is facing over her bow, not
      // over her quarter. Failing that, keep the bearing the camera is on.
      const facing = this.headingOf(hit);
      this.watchYaw = facing === null ? this.yaw : facing;
      this.watchPitch = 0.06;
      this.watchEl = 0.30;
      // An aeroplane close, the way her own pilot's chase camera has her: a
      // ship's three lengths off is a speck when the length is twelve metres.
      const near = hit.kind === 'plane' ? 1.4 : hit.kind === 'torp' ? 0.9 : 3.2;
      this.watchDist = near;
      this.watchDistNow = near;
      this.watchFov = 52;
      this.watchFovNow = 52;
      // A squadron of heavies is watched from outside it, not from inside one
      // of them. The point-of-view camera stands where a lookout on the thing
      // would have his head, and a formation has no bridge to stand on: the
      // eye came out four metres inside the leader's fuselage, so a captain
      // who picked the heavies off the plot was shown the inside of a
      // mid-upper turret. The wheel still puts him in her if he wants it.
      if (hit.kind === 'bomber') {
        this.watchPov = false;
        this.watchEl = 0.18;
      }
      // A soldier from just behind and above him, close: through his own
      // eyes is a swap away.
      if (hit.kind === 'soldier') {
        this.watchPov = false;
        this.watchEl = 0.2;
        this.watchDist = 1.4;
        this.watchDistNow = 1.4;
      }
      // A torpedo is watched from beside her, level, under the water.
      if (hit.kind === 'torp') this.watchEl = 0.04;
      // The town and the walls from up and off, over the whole of them: there
      // is nobody's head to stand in.
      if (hit.kind === 'town' || hit.kind === 'wall') {
        this.watchPov = false;
        this.watchEl = 0.42;
        this.watchDist = 2.6;
        this.watchDistNow = 2.6;
      }
    }
    // And the server is told, because it decides what this client is shown:
    // a ship nobody aboard has sighted is not in the snapshot at all, and
    // watching her put the camera over an empty patch of sea. Named, she
    // comes through in full.
    const eyes = this.watching && this.watching.kind === 'ship' ? this.watching.id : 0;
    if (eyes !== this.watchSent) {
      this.watchSent = eyes;
      this.net.send({ t: 'watch', ship: eyes });
    }
    // Picking a mark off the chart recentres on it: whatever the camera had
    // been walked to, it is on this now.
    // Picking anything off the plot is how you come out of the free camera.
    if (hit) this.freeCamera(false);
    if (hit) this.roam = null;
    this.hud.setWatching(this.watching);
    this.hud.setWatchBanner(this.watching, this.watchPov);
    this.paintEscort();
    // Picked one of your own flights off the plot: offer to take her. This is
    // the only way into the cockpit, and it is one tap from the chart.
    this.hud.setFlyOffer(this.canTake());
    // The camera taken off the battery in hand hands its guns back.
    if (this.commandBat && !(this.watching && this.watching.kind === 'battery'
      && this.watching.id === this.commandBat.id)) this.leaveBattery(true);
    // And off the soldier in hand, the same.
    if (this.troop && !(this.watching && this.watching.kind === 'soldier'
      && this.watching.id === this.troop.id)) this.leaveSoldier(true);
    // The table has done its job the moment a contact is picked off it: what
    // the captain wanted was the view, and the view is behind the table.
    if (this.mapBig && this.watching) this.toggleMap(false);
    if (!quiet) audio.click();
  }

  /** Where a town or a run of wall picked off the plot is, for the camera. */
  worksPoint(hit) {
    const world = this.scene.world;
    if (hit.kind === 'town') {
      const t = worksTarget(world, hit.id);
      const plan = t && cityPlans(world)[t.i];
      if (!plan) return null;
      const c = plan.city;
      return { x: c.x, y: plan.level, z: c.z, span: Math.max(c.W, c.D) * 0.35, eye: 30, still: true };
    }
    const t = worksTarget(world, hit.id);
    const m = t && wallMiddle(world, t.i);
    return m ? { x: m.x, y: m.y, z: m.z, span: Math.max(80, m.span * 0.3), eye: m.y + 4, still: true } : null;
  }

  /** Which way the thing being watched is pointed, or null if we cannot tell. */
  headingOf(hit) {
    if (hit && (hit.kind === 'town' || hit.kind === 'wall')) {
      // Looking in from the sea: a town faces the water, and a wall's sea is
      // on its left as it runs.
      const world = this.scene.world;
      const t = worksTarget(world, hit.id);
      if (!t) return null;
      if (hit.kind === 'town') {
        const c = world.works?.cities?.[t.i];
        return c ? wrapAngle(c.rot + Math.PI) : null;
      }
      const run = world.works?.walls?.[t.i];
      const p = run && run.pts[Math.floor(run.pts.length / 2)];
      return p ? Math.atan2(-p[2], -p[3]) : null;
    }
    const snap = this.snapshots[this.snapshots.length - 1];
    if (!snap || !hit) return null;
    if (hit.kind === 'soldier') { const p = this.troopRow(hit.id); return p ? p.yaw : null; }
    if (hit.kind === 'barracks') { const k = (snap.bk || []).find((q) => q[0] === hit.id); return k ? k[4] + Math.PI : null; }
    const from = hit.kind === 'battery' ? snap.batteries
      : hit.kind === 'plane' ? snap.planes
        : hit.kind === 'bomber' ? snap.bombers
          : hit.kind === 'torp' ? snap.torps
            : [...snap.ships, ...(snap.contacts || [])];
    const e = (from || []).find((x) => x.i === hit.id);
    if (!e) return null;
    // A battery is laid on a bearing and then trained off it.
    return hit.kind === 'battery' ? wrapAngle(e.h + e.a) : e.h;
  }
  /**
   * How far above the sea the ground under (x, z) stands, eased, for the
   * camera to centre on: nought afloat and on a beach, the height of the land
   * ashore. Eased so a hull stepping up a slope or the camera crossing a
   * cliff edge carries the view up smoothly, not in a jump. `which` keeps the
   * own camera's and the watching camera's apart.
   */
  liftAt(which, x, z) {
    const g = Math.max(0, groundHeight(this.scene.world, x, z));
    const L = this.camLifts || (this.camLifts = {});
    const now = performance.now();
    const was = L[which];
    if (!was || now - was.at > 1000) {
      L[which] = { v: g, at: now };
      return g;
    }
    const dt = Math.min(0.1, (now - was.at) / 1000);
    was.v += (g - was.v) * (1 - Math.exp(-dt * 3));
    was.at = now;
    return was.v;
  }


  /** Where whatever the camera is watching is now, or null if it has gone. */
  watchPoint() {
    if (!this.watching) return null;
    const snap = this.snapshots[this.snapshots.length - 1];
    if (!snap) return null;
    // `eye` is where somebody standing watch on the thing would have his head:
    // above the gun pit on a battery, in the cockpit of an aircraft, up on the
    // bridge of a ship. It is what the point-of-view camera sits at.
    if (this.watching.kind === 'soldier' || this.watching.kind === 'barracks') return this.troopWatchPoint(this.watching);
    if (this.watching.kind === 'battery') {
      const b = (snap.batteries || []).find((x) => x.i === this.watching.id);
      // A tank moves: the camera follows it where it is drawn, between
      // snapshots, rather than jumping after it five times a second.
      if (b && BATTERIES[b.b]?.tank) {
        const v = this.scene.batteryViews.get(b.i);
        const p = v ? v.group.position : b;
        return { x: p.x, y: p.y, z: p.z, span: 22, eye: 3.2, tank: true };
      }
      return b ? { x: b.x, y: b.y, z: b.z, span: 60, eye: 12 } : null;
    }
    // A town or a run of sea wall, picked off the plot: it does not move, so
    // the camera stands off the middle of it and the wheel brings it in.
    if (this.watching.kind === 'town' || this.watching.kind === 'wall') {
      return this.worksPoint(this.watching);
    }
    if (this.watching.kind === 'shell') {
      // The round itself, wherever she has got to. Small and close, so the
      // orbit sits right on her and the sea goes past underneath.
      const sh = (this.shellsNow || []).find((x) => x.i === this.watching.id);
      // Close enough to see a sixteen-inch round for what it is, and the
      // wheel stands it off from there.
      if (sh) return { x: sh.x, y: sh.y, z: sh.z, span: 12, eye: 1.4, close: true };
      // She has gone in. Hold on the spot for a moment, which is where the
      // splash is: a camera that snaps away at the instant of the fall of shot
      // shows you everything except the thing you were watching for.
      const hold = this.shellHold;
      if (hold && hold.t > 0) {
        return { x: hold.x, y: Math.max(hold.y, 4), z: hold.z, span: 50, eye: 3, close: true };
      }
      // Nothing in the air. Wait over whatever let it go until it lets go
      // again -- which for a stick is the squadron and not a ship: a bomb has
      // no gun and no ship behind it, so looking for one found nothing and
      // the camera came back with no answer at all.
      if (this.shellIsBomb) {
        const bm = (this.bombersNow || []).find((x) => x.i === this.watching.ship);
        return bm ? { x: bm.x, y: bm.y, z: bm.z, span: 80, eye: 4 } : null;
      }
      const from = snap.ships.find((x) => x.i === this.watching.ship);
      if (!from) return null;
      const fc = getClass(from.c);
      return {
        x: from.x, y: this.scene.ocean.heightAt(from.x, from.z) * 0.5, z: from.z,
        span: fc.hull.length, eye: 14 + fc.hull.superstructure * 12,
      };
    }
    if (this.watching.kind === 'missile') {
      // Riding one of her missiles in: close behind it, the sea going past
      // underneath and the ship it is going for coming up ahead.
      const m = (this.missilesNow || []).find((x) => x.i === this.watching.id);
      if (m && !m.a) {
        this.missileHold = { x: m.x, y: m.y, z: m.z, t: 2.5 };
        return { x: m.x, y: m.y, z: m.z, span: 9, eye: 0.8, close: true, chase: true, h: m.h };
      }
      if (m && m.a) {
        // Still in its box: over the ship, waiting for it.
        const from = snap.ships.find((x) => x.i === m.o);
        if (from) return { x: m.x, y: m.y, z: m.z, span: 40, eye: 3, h: from.h };
      }
      const hold = this.missileHold;
      if (hold && hold.t > 0) return { x: hold.x, y: Math.max(4, hold.y), z: hold.z, span: 70, eye: 3, close: true };
      return null;
    }
    if (this.watching.kind === 'kaiten') {
      // Riding a Kaiten: close behind it and a little over it, swinging
      // round behind it as its pilot turns it, under the sea with it once it
      // is down -- and over her deck with it while it is pushed off.
      const k = (this.torpsNow || []).find((x) => x.i === this.watching.id);
      if (k) {
        const y = this.scene.kaitens ? this.scene.kaitens.heightOf(k.i) : (k.y ?? -3);
        this.kaitenLast = { x: k.x, z: k.z, t: 3 };
        return { x: k.x, y: y + 0.6, z: k.z, span: 22, eye: 1.2, close: true, chase: true, h: k.h, under: y < -0.5 };
      }
      const last = this.kaitenLast;
      if (last && last.t > 0) return { x: last.x, y: 4, z: last.z, span: 60, eye: 3, close: true };
      return null;
    }
    if (this.watching.kind === 'torp') {
      // The fish, running at her depth: the camera goes down to her and
      // rides close alongside, under the sea with her -- from above there is
      // nothing of a running torpedo to see.
      const tp = (this.torpsNow || []).find((x) => x.i === this.watching.id);
      if (tp) {
        this.torpLast = { x: tp.x, z: tp.z, t: 3 };
        const y = tp.a ? 0.5 : this.scene.torpedoes.depthOf(tp.i);
        return { x: tp.x, y, z: tp.z, span: 10, eye: tp.a ? 1.2 : 0.45, close: true, under: !tp.a };
      }
      // She has run her course or found her ship: hold on the spot a few
      // seconds, which is where the column goes up.
      const last = this.torpLast;
      if (last && last.t > 0) return { x: last.x, y: 4, z: last.z, span: 60, eye: 3, close: true };
      return null;
    }
    if (this.watching.kind === 'bomber') {
      // A formation, watched from outside it. Her leader is the mark, but what
      // is being watched is the whole vic: two hundred metres across and as
      // much again from the leader to the last machine. So the span is the
      // formation's and not one aeroplane's, and it is not flagged `close` --
      // that is the tight orbit a shell and a single flight want, and on a
      // thirty-metre bomber it put the camera inside her fuselage, where all
      // there is to see is the inside of a mid-upper turret.
      const bm = (this.bombersNow || []).find((x) => x.i === this.watching.id);
      if (!bm) return null;
      // Looked out from, it is from over her back, clear of her wing and her engines.
      return { x: bm.x, y: bm.y, z: bm.z, span: 80, eye: OVER_HER[bm.b] ?? 7, out: 0 };
    }
    if (this.watching.kind === 'plane') {
      // Riding one of your own. She is the carrier's own model for the whole
      // of it -- waiting in the hangar, riding the lift, down the deck, out to
      // the target and back down the glide -- so the camera asks the model
      // where it is and never anything else. Two sources for one aeroplane is
      // what made this jump: the model was interpolated and the camera was
      // reading raw snapshots, so they disagreed ten times a second.
      // Somebody else's squadron, watched off the plot: there is no model for
      // that one, so it is flown off the interpolated plot position.
      const pl = (this.planesNow || []).find((x) => x.i === this.watching.id);
      if (pl) {
        // Her own span, so the orbit is laid off the aeroplane she is: a Zero
        // is not an Avenger, and a camera set for the larger stood well back
        // from the smaller.
        const span = (AERO[typeOf(pl.k, pl.r || 'torpedo')] || AERO.avenger).span || 12;
        return { x: pl.x, y: this.planeHeight(pl), z: pl.z, span, eye: 2.2, close: true };
      }
      return null;
    }
    // Your own hull. She is drawn off the local prediction and not off the
    // snapshot -- see update -- so the camera has to read the same thing, or
    // it stands a boat's length astern of the ship it is watching and shakes
    // every time a snapshot lands.
    if (this.watching.id === this.shipId) {
      const ls = this.localShip;
      return {
        x: ls.x, y: this.scene.ocean.heightAt(ls.x, ls.z) * 0.5 + this.liftAt('watch', ls.x, ls.z), z: ls.z,
        span: this.cls.hull.length,
        eye: 14 + this.cls.hull.superstructure * 12,
        h: ls.heading,
      };
    }
    // Sighted or only reported: the camera goes to either, because the plot
    // shows either and a mark you can tap has to be a mark you can watch.
    const s = snap.ships.find((x) => x.i === this.watching.id)
      || (snap.contacts || []).find((x) => x.i === this.watching.id);
    if (!s) return null;
    const cls = getClass(s.c);
    return {
      x: s.x, y: this.scene.ocean.heightAt(s.x, s.z) * 0.5 + this.liftAt('watch', s.x, s.z), z: s.z,
      span: cls.hull.length,
      eye: 14 + cls.hull.superstructure * 12,
      // Which way she is heading, so anything standing off her knows which
      // way round she is.
      h: s.h,
    };
  }

  /**
   * Whose rounds the shell camera follows.
   *
   * The ship you are watching, if you are watching a ship; your own bridge
   * otherwise. It is settled when the key is pressed and held after that, so
   * the camera going off to ride a shell does not then decide it is following
   * the shell's own shells.
   */
  shellSource() {
    if (this.watching && this.watching.kind === 'ship') return this.watching.id;
    return this.shipId;
  }

  /**
   * The squadron whose stick the bomb camera would follow.
   *
   * The one being flown, or the one being watched. A bomb is a shell with
   * `bomb` written on it and flies down the same pipeline, so the camera that
   * rides a sixteen-inch round rides a four-thousand-pounder without knowing
   * the difference -- all it needs is to be told which formation let it go.
   */
  bombSource() {
    const f = this.flight;
    // A jet has nothing to drop: her guns are all she carries. An A-10 has
    // her bombs, and a gunship her guns.
    if (f && f.heavy && !f.hog) return f.jet || f.gunship ? 0 : f.id;
    // A dive bomber, or any aeroplane flown with bombs on her: her own
    // bombs, followed down. Once she has had some the key stays, so the last
    // of them can be watched all the way in.
    if (f) {
      if ((f.stores || []).some((q) => q.kind === 'bombs' && q.n > 0)) f.hadBombs = true;
      return f.hadBombs ? f.id : 0;
    }
    if (this.watching && this.watching.kind === 'bomber') {
      const snap = this.snapshots[this.snapshots.length - 1];
      const bm = snap && (snap.bombers || []).find((q) => q.i === this.watching.id);
      return bm && BOMBERS[bm.b]?.cannon ? 0 : this.watching.id;
    }
    return 0;
  }

  /** Ride the salvo or the stick, or come back off it. */
  toggleShellCam() {
    if (this.shellCam) {
      this.shellCam = false;
      this.shellFrom = 0;
      this.shellIsBomb = false;
      this.shellHold = null;
      // Back to whatever the camera was looking at before.
      this.watching = this.shellWas;
      this.shellWas = null;
      this.hud.setWatching(this.watching);
      this.hud.setWatchBanner(this.watching, this.watchPov);
      this.hud.setShellCam(true, false);
      audio.click();
      return;
    }
    // A stick first, when there is one to ride. Somebody watching a squadron
    // of heavies, or flying one, wants to see where the bombs went, and that
    // is the only question the camera can usefully answer up there.
    const bomb = this.bombSource();
    const from = bomb || this.shellSource();
    if (!from) return;
    this.shellCam = true;
    this.shellIsBomb = !!bomb;
    this.shellFrom = from;
    this.shellWas = this.watching && this.watching.kind !== 'shell' ? this.watching : null;
    this.shellRiding = 0;
    this.shellHold = null;
    // Standing off the round rather than sitting in her: the whole point is
    // to watch her fly, and the drag walks the orbit round her as it does
    // round anything else the camera is sent to.
    this.watchPov = false;
    audio.click();
  }

  /**
   * Ride the rounds this ship is firing.
   *
   * She latches on to one shell and stays with it: down the whole arc, through
   * the fall of shot, and then on to the next round out of the same ship. When
   * there is nothing in the air she waits over the ship herself, so the camera
   * never jumps home between salvoes and never has to be pressed again.
   */
  stepShellCam(dt) {
    if (!this.shellCam) return;
    const snap = this.snapshots[this.snapshots.length - 1];
    // Whose rounds these are: a ship's salvo, or a squadron's stick. A bomb
    // has no gun and no ship behind it, so it is matched on the formation that
    // let it go rather than on an owner that is not there.
    const heavy = this.shellIsBomb
      ? snap && (snap.bombers || []).find((q) => q.i === this.shellFrom) : null;
    // Or an aeroplane off a deck, bombing by hand: her bombs carry her id.
    const plane = this.shellIsBomb && !heavy
      ? snap && (snap.planes || []).find((q) => q.i === this.shellFrom) : null;
    const ship = this.shellIsBomb
      ? null : snap && snap.ships.find((q) => q.i === this.shellFrom && q.a);
    // A flown aeroplane's bombs are still worth watching down after she has
    // gone: the camera stays until the last of them is in.
    const flownBombs = this.shellIsBomb && !heavy && !plane
      && (this.shellsNow || []).some((q) => q.bm === this.shellFrom);
    if (!heavy && !ship && !plane && !flownBombs) { this.toggleShellCam(); return; }
    const mine = (this.shellsNow || []).filter((q) => (this.shellIsBomb
      ? q.bm === this.shellFrom : q.o === this.shellFrom));
    let riding = mine.find((q) => q.i === this.shellRiding);
    if (!riding) {
      // The one she has just fired: the highest id out of this ship is the
      // newest round in the air.
      riding = mine.reduce((best, q) => (!best || q.i > best.i ? q : best), null);
      this.shellRiding = riding ? riding.i : 0;
    }
    if (riding) {
      // Where she was, so that when she goes in the camera holds on the splash
      // rather than snapping away from it.
      this.shellHold = { x: riding.x, y: riding.y, z: riding.z, t: 1.5 };
    } else if (this.shellHold) {
      this.shellHold.t -= dt;
      if (this.shellHold.t <= 0) this.shellHold = null;
    }
    const was = this.watching;
    this.watching = {
      kind: 'shell', id: this.shellRiding, ship: this.shellFrom,
      // Named for the thing that fired it, not for her captain: what you are
      // riding is the Iowa's salvo or the Lancasters' stick, and `n` on a
      // snapshot is the man on the bridge.
      name: heavy
        ? `${(BOMBERS[heavy.b] || BOMBERS.lancaster).name} stick`
        : ship ? getClass(ship.c).name
          : `${(AERO[plane ? typeOf(plane.k, plane.r || 'torpedo') : this.flight?.kind] || {}).name || 'Her'} bombs`,
    };
    this.watchPov = false;
    if (!was || was.kind !== 'shell') {
      this.hud.setWatching(this.watching);
      this.hud.setWatchBanner(this.watching, false);
    }
  }

  /**
   * The aeroplane whose armament the arsenal panel is showing.
   *
   * The one being flown, or the one being watched off the plot -- so a captain
   * who has sent a squadron out and is watching it go in can look through the
   * same list the pilot has, and sit in a turret without taking the aeroplane.
   */
  airInHand() {
    const snap = this.snapshots[this.snapshots.length - 1];
    if (!snap) return null;
    if (this.flight) {
      return this.flight.heavy
        ? { kind: this.flight.kind, id: this.flight.id, heavy: true }
        : { kind: this.flight.kind, id: this.flight.id, heavy: false };
    }
    const w = this.watching;
    if (!w) return null;
    if (w.kind === 'bomber') {
      const bm = (snap.bombers || []).find((q) => q.i === w.id);
      return bm ? { kind: bm.b || 'lancaster', id: bm.i, heavy: true } : null;
    }
    if (w.kind === 'plane') {
      const pl = (snap.planes || []).find((q) => q.i === w.id);
      return pl ? { kind: typeOf(pl.k, pl.r || 'torpedo'), id: pl.i, heavy: false } : null;
    }
    return null;
  }

  /**
   * Go and sit in one of her turrets, or come out of it.
   *
   * The same idea as manning a gun on a ship: the camera goes to the mounting
   * itself and the drag turns the gunner's head, with the turret following him
   * round inside whatever cone it actually has. A mid-upper swings the whole
   * way round and cannot look below her own spine; a ball turret sees
   * everything under her and nothing above; a tail turret has a narrow cone
   * dead astern -- which is why a Fortress was attacked from ahead.
   */
  manTurret(row) {
    const air = this.airInHand();
    if (!air || !row || !row.turret) return;
    if (this.turret && this.turret.name === row.turret) {
      this.turret = null;
      this.hud.setAirGun(null);
      audio.click();
      return;
    }
    // A heavy's turrets are her model's own; a carrier bomber has the one
    // gun, in the back seat.
    const spec = air.heavy
      ? (HEAVY[air.kind] || HEAVY.lancaster).turrets.find((t) => t.name === row.turret)
      : rearSeatOf(air.kind);
    if (!spec) return;
    if (air.heavy && this.flight && this.flight.id === air.id
      && (this.flight.gunsOut || []).includes(row.turret)) {
      this.hud.alert(`The ${TURRET_NAME[row.turret] || row.turret} turret has been shot out`);
      return;
    }
    this.closeBombSight();
    this.turret = {
      id: air.id,
      heavy: air.heavy,
      name: row.turret,
      spec,
      // Where the gunner is looking, in the aeroplane's own frame. He starts
      // looking down his mounting's own centreline, which for a tail turret is
      // astern and for everything else is ahead.
      yaw: AFT_POSTS.has(spec.name) ? Math.PI : 0,
      pitch: AFT_POSTS.has(spec.name) ? -0.12 : 0,
      kind: air.kind,
    };
    this.hud.setAirGun(row.turret);
    if (air.heavy) {
      const n = this.heavyTurrets(air).length;
      this.hud.alert(`${TURRET_NAME[row.turret] || row.turret} turret`
        + (this.input?.touch ? '' : n > 1 ? `, B or 1–${n} to change, Esc to leave` : ', Esc to leave'));
    }
    audio.click();
  }

  /**
   * Where a turret gunner's head is, and which way he may point it.
   *
   * The mounting's place on the aeroplane is the model's own -- the same three
   * numbers that put the cupola on her -- carried into the world by whatever
   * she is doing at the time. The cone is the model's too, so the view a
   * gunner has is exactly the arc his guns have and he cannot look through his
   * own tail.
   */
  turretEye() {
    const t = this.turret;
    if (!t) return null;
    let at = null;
    if (t.heavy) {
      at = this.heavyPose(t.id);
    } else {
      // At the bank and the attitude she is being drawn at, so the gunner
      // rolls with the aeroplane he is in.
      const pl = (this.planesNow || []).find((q) => q.i === t.id);
      if (pl) {
        at = { x: pl.x, y: this.planeHeight(pl), z: pl.z, heading: pl.h,
          bank: this.planeTurn.get(pl.i) || 0, pitch: this.planePitch.get(pl.i) || 0 };
      }
      const mine = this.flight && !this.flight.heavy && this.flight.id === t.id
        ? this.flight.pilot : null;
      if (mine) {
        at = { x: mine.x, y: mine.y, z: mine.z, heading: mine.heading,
          bank: mine.bank, pitch: mine.pitch };
      }
    }
    if (!at) return null;
    return mountWorld(at, t.spec);
  }

  /** Where a heavy squadron's leading machine is and how she is sitting. */
  /**
   * Where gun `k` of a gunship's battery is in the world, off her as she is
   * drawn -- banked into her orbit -- rather than where the simulation had
   * her a tick ago: the blast comes out of the port her gun is in. Falls back
   * on the event's own point when she has not been drawn.
   */
  gunshipMuzzle(id, k, ev) {
    const bm = (this.bombersNow || []).find((q) => q.i === id);
    const gun = BOMBERS[bm?.b || 'ac130']?.gunship?.guns?.[k];
    const mine = this.flight && this.flight.heavy && this.flight.id === id ? this.flight.pilot : null;
    if (!gun || (!bm && !mine)) return { x: ev.x, y: ev.y, z: ev.z };
    const at = mine
      ? { x: mine.x, y: mine.y, z: mine.z, h: mine.heading, bank: mine.bank, pitch: mine.attitude || 0 }
      : { x: bm.x, y: bm.y, z: bm.z, h: bm.h, bank: bm.bank || 0, pitch: 0.05 };
    const e = this.gsEuler || (this.gsEuler = new THREE.Euler(0, 0, 0, 'YXZ'));
    const v = this.gsVec || (this.gsVec = new THREE.Vector3());
    v.set(gun.out ?? 2.7, gun.y ?? -1, gun.z).applyEuler(e.set(-at.pitch, at.h, -at.bank));
    return { x: at.x + v.x, y: at.y + v.y, z: at.z + v.z };
  }

  /** The gunship in hand, flown or watched, if it is one: else null. */
  gunshipInHand() {
    const air = this.airInHand();
    return air && air.heavy && BOMBERS[air.kind]?.gunship ? air : null;
  }

  /**
   * Into her gun sight: the view from the port her guns look out of, laid
   * by the drag and fired on the key. Station `st` is the 105s or the 30 mm
   * (see gunshipStations). It is a sight, not a seat: the picture is held
   * level and steady on the point it is laid on while she wheels round it
   * -- as her real sensors held theirs -- and her own airframe is not drawn
   * across it. Flown by the player she holds her orbit round that point on
   * her own while he is at the guns.
   */
  openGunSight(st = 0) {
    const air = this.gunshipInHand();
    if (!air) return;
    const stations = gunshipStations(air.kind);
    if (!stations.length) return;
    this.closeBombSight();
    if (this.turret) { this.turret = null; this.hud.setAirGun(null); }
    const at = this.gunshipPose(air.id);
    const beam = at ? wrapAngle(at.h + Math.PI / 2) : 0;
    this.gsSight = {
      id: air.id, kind: air.kind, stations, st: clamp(st, 0, stations.length - 1),
      // Where the sight is looking, in the world: off her port beam and well
      // down, which is where her orbit puts her target.
      yaw: beam, pitch: 0.75,
      lock: null, aim: null, air: false, ship: 0, out: false, centre: null,
      zoom: 1, fovNow: GS_ZOOM[1],
      held: false, sentAt: 0, firedAt: 0, hold: 0,
    };
    this.gsUi(true);
    this.hud.alert(this.input?.touch ? 'Drag to aim, press FIRE to shoot' : 'Drag to aim, Space to shoot, T for the gun, wheel to zoom, Esc to leave');
    audio.click();
  }

  /** Out of her gun sight, back to where the camera was. */
  closeGunSight() {
    if (!this.gsSight) return;
    this.gsSight = null;
    this.gsUi(false);
    audio.click();
  }

  /** Onto the next of her guns, or onto station `st`. */
  gunSightStation(st = null) {
    const S = this.gsSight;
    if (!S) return;
    S.st = st === null ? (S.st + 1) % S.stations.length : clamp(st, 0, S.stations.length - 1);
    S.firedAt = 0;
    this.hud.alert(`${S.stations[S.st].name}`);
    this.gsUi(true);
    audio.click();
  }

  /** Her sight's glass, one step in (or out with `dir` > 0), round from the narrowest back to the widest. */
  gunSightZoom(dir = -1) {
    const S = this.gsSight;
    if (!S) return;
    if (dir === 0) S.zoom = (S.zoom + 1) % GS_ZOOM.length;
    else S.zoom = clamp(S.zoom + (dir > 0 ? -1 : 1), 0, GS_ZOOM.length - 1);
  }

  /** Where the gunship is drawn, and how she sits: off the pilot's own model when it is his. */
  gunshipPose(id) {
    const mine = this.flight && this.flight.heavy && this.flight.id === id ? this.flight.pilot : null;
    if (mine) return { x: mine.x, y: mine.y, z: mine.z, h: mine.heading };
    const bm = (this.bombersNow || []).find((q) => q.i === id);
    return bm ? { x: bm.x, y: bm.y, z: bm.z, h: bm.h } : null;
  }

  /** The sight's buttons and readouts on the glass, shown or not. */
  gsUi(on) {
    const el = document.getElementById('gs-sight');
    if (el) el.hidden = !on;
    const pit = document.getElementById('cockpit');
    if (pit && pit.classList.contains('gs-on') !== on) pit.classList.toggle('gs-on', on);
    const S = this.gsSight;
    const row = document.getElementById('gs-guns');
    if (row && S) {
      const want = S.stations.map((q, i) => `${i}:${q.name}:${i === S.st ? 1 : 0}`).join('|');
      if (row.dataset.k !== want) {
        row.dataset.k = want;
        row.innerHTML = '';
        S.stations.forEach((q, i) => {
          const b = document.createElement('button');
          b.type = 'button';
          b.className = `gs-gun${i === S.st ? ' on' : ''}`;
          b.textContent = `${i + 1} · ${q.name}`;
          b.addEventListener('click', () => this.gunSightStation(i));
          row.appendChild(b);
        });
      }
    }
    if (!on) {
      const fire = document.getElementById('gs-fire');
      if (fire) fire.classList.remove('on');
    }
  }

  /**
   * Where the sight's line meets something, from `eye` along `dir`: the
   * land, the sea, or a ship on it -- a ship by name, so her shells are led
   * for the way she is going. Nothing under it, and it is a point in the sky
   * at the range of whatever aeroplane is on the line, or at two and a half
   * kilometres.
   */
  gunSightPoint(eye, dir) {
    const w = this.scene?.world || this.world;
    const far = 9000;
    let sea = far;
    if (dir.y < -1e-4) sea = Math.min(far, Math.max(1, eye.y / -dir.y));
    const land = w && sea > 30 ? solidHit(w, eye.x + dir.x * 30, eye.y + dir.y * 30, eye.z + dir.z * 30,
      eye.x + dir.x * sea, eye.y + dir.y * sea, eye.z + dir.z * sea, 6) : null;
    const t = land ? 30 + land.f * (sea - 30) : sea;
    if (t < far) {
      const p = { x: eye.x + dir.x * t, y: Math.max(0, eye.y + dir.y * t), z: eye.z + dir.z * t, air: false, ship: 0, name: null };
      // A ship whose hull the point is on.
      for (const sh of this.visibleShips()) {
        if (!sh || sh.a === false || sh.tm === this.team) continue;
        const cls = sh.c && SHIP_CLASSES[sh.c] ? getClass(sh.c) : null;
        const L = cls ? cls.hull.length : 120, B = cls ? cls.hull.beam : 14;
        const dx = p.x - sh.x, dz = p.z - sh.z;
        const h = sh.h || 0;
        const along = dx * Math.sin(h) + dz * Math.cos(h);
        const across = dx * Math.cos(h) - dz * Math.sin(h);
        if (Math.abs(along) < L / 2 + 6 && Math.abs(across) < B / 2 + 8) {
          p.ship = sh.i;
          p.name = sh.n || null;
          p.y = Math.max(p.y, 3);
          break;
        }
      }
      return p;
    }
    // In the sky: the aeroplane nearest the line, if one is on it.
    let best = null, bestOff = 0.035;
    const consider = (x, y, z) => {
      const dx = x - eye.x, dy = y - eye.y, dz = z - eye.z;
      const d = Math.hypot(dx, dy, dz);
      if (d < 100 || d > 4500) return;
      const c = (dx * dir.x + dy * dir.y + dz * dir.z) / d;
      const off = Math.acos(clamp(c, -1, 1));
      if (off < bestOff) { bestOff = off; best = d; }
    };
    for (const pl of this.planesNow || []) if (pl.tm !== this.team) consider(pl.x, this.planeHeight(pl), pl.z);
    for (const bm of this.bombersNow || []) if (bm.tm !== this.team) consider(bm.x, bm.y, bm.z);
    const R = best || 2500;
    return { x: eye.x + dir.x * R, y: eye.y + dir.y * R, z: eye.z + dir.z * R, air: true, ship: 0, name: best ? 'aircraft' : null };
  }

  /**
   * The camera in her gun sight. The eye is at the muzzle of the gun the
   * sight is on, where she is drawn; the view is held level (no roll of
   * hers in it) and on the point it was laid on, so the target stays under
   * the cross while she turns round it, and the drag moves the cross off it.
   * It stays inside the arc her guns have: so far either side of her port
   * beam, and from well below her to a little over the horizon.
   */
  gunSightCamera(cam, dt) {
    const S = this.gsSight;
    const at = this.gunshipPose(S.id);
    const stn = S.stations[S.st];
    const eye = at ? this.gunshipMuzzle(S.id, stn.guns[0], at) : null;
    if (!at || !eye) { this.closeGunSight(); return false; }
    // The glass: drawn towards the step it is on, and the drag slower the
    // narrower it is, so a ship can be held at six degrees as easily as at
    // forty-eight.
    S.fovNow = lerp(S.fovNow || GS_ZOOM[S.zoom], GS_ZOOM[S.zoom], 1 - Math.pow(0.0008, Math.min(0.1, dt)));
    const k = S.fovNow / 52;
    // Flown by him, the drag comes through the flying screen (see steerAim)
    // and the mouse's own count of it is the same drag again; watched, it is
    // the mouse's.
    const mouse = this.input.takeMouse();
    const flown = this.flight && this.flight.id === S.id;
    const m = flown ? (this.gsDrag || { x: 0, y: 0 }) : mouse;
    this.gsDrag = { x: 0, y: 0 };
    const keys = this.input;
    const kx = (keys.down('ArrowRight') ? 1 : 0) - (keys.down('ArrowLeft') ? 1 : 0);
    const ky = (keys.down('ArrowDown') ? 1 : 0) - (keys.down('ArrowUp') ? 1 : 0);
    const moved = !!(m.x || m.y || kx || ky);
    // Held on its point: the angles from where the eye is now.
    if (S.lock && !moved) {
      const dx = S.lock.x - eye.x, dy = S.lock.y - eye.y, dz = S.lock.z - eye.z;
      S.yaw = Math.atan2(dx, dz);
      S.pitch = Math.atan2(-dy, Math.hypot(dx, dz));
    }
    // As a gun is laid: the drag right swings the sight right, down lays it down.
    S.yaw = wrapAngle(S.yaw - m.x * k - kx * 0.6 * k * dt);
    S.pitch = S.pitch + m.y * k + ky * 0.6 * k * dt;
    // Her arc, off her port beam where she is drawn.
    const beam = wrapAngle(at.h + Math.PI / 2);
    const A = GUNSHIP_ARC;
    const off = wrapAngle(S.yaw - beam);
    const offC = clamp(off, -A.arc, A.arc);
    const pitchC = clamp(S.pitch, -A.up, A.down);
    S.out = offC !== off || pitchC !== S.pitch;
    S.yaw = wrapAngle(beam + offC);
    S.pitch = pitchC;
    const cp = Math.cos(S.pitch);
    const dir = { x: Math.sin(S.yaw) * cp, y: -Math.sin(S.pitch), z: Math.cos(S.yaw) * cp };
    // Re-found whenever it was moved, slid along the stops, or is in the
    // sky; a ship under it is followed until the cross comes off her.
    let p;
    if (moved || S.out || !S.lock || S.lock.air) p = this.gunSightPoint(eye, dir);
    else if (S.lock.ship) {
      const sh = this.visibleShips().find((q) => q.i === S.lock.ship && q.a !== false);
      if (sh) {
        // Held on her at the place on her it was put, as she moves.
        const h = sh.h || 0, o = S.lock.on || { a: 0, c: 0 };
        p = { ...S.lock, x: sh.x + Math.sin(h) * o.a + Math.cos(h) * o.c, z: sh.z + Math.cos(h) * o.a - Math.sin(h) * o.c };
      } else p = this.gunSightPoint(eye, dir);
    } else p = S.lock;
    if (p.ship && (!S.lock || S.lock.ship !== p.ship || moved)) {
      const sh = this.visibleShips().find((q) => q.i === p.ship);
      if (sh) {
        const h = sh.h || 0, dx = p.x - sh.x, dz = p.z - sh.z;
        p.on = { a: dx * Math.sin(h) + dz * Math.cos(h), c: dx * Math.cos(h) - dz * Math.sin(h) };
      }
    }
    S.lock = p;
    S.aim = p;
    // The point she orbits: the one on the surface the sight is laid on,
    // moved only when the sight is moved well off it.
    if (!p.air && (!S.centre || Math.hypot(p.x - S.centre.x, p.z - S.centre.z) > 60)) S.centre = { x: p.x, z: p.z };
    cam.fov = S.fovNow;
    cam.near = 2;
    cam.updateProjectionMatrix();
    cam.up.set(0, 1, 0);
    cam.position.set(eye.x, Math.max(eye.y, 3), eye.z);
    // At the point itself when it is held on one, so the cross sits on it.
    const lx = p.air ? eye.x + dir.x * 1000 : p.x;
    const ly = p.air ? eye.y + dir.y * 1000 : p.y;
    const lz = p.air ? eye.z + dir.z * 1000 : p.z;
    cam.lookAt(lx, ly, lz);
    this.input.orbiting = true;
    // The readouts.
    const bm = (this.bombersNow || []).find((q) => q.i === S.id);
    const cds = bm && Array.isArray(bm.gc) ? stn.guns.map((g) => bm.gc[g] ?? 0) : null;
    const ready = cds ? Math.min(...cds) : 0;
    S.ready = ready;
    const slant = Math.hypot(p.x - eye.x, p.y - eye.y, p.z - eye.z);
    const el = document.getElementById('gs-sight');
    if (el) el.classList.toggle('masked', S.out);
    const tag = document.getElementById('gs-aim');
    if (tag) {
      const txt = `${p.name ? `${p.name} · ` : ''}${Math.round(slant).toLocaleString('en-US')} m`
        + `${stn.bore >= 75 ? ` · ${(slant / stn.v).toFixed(1)} s` : ''}${S.out ? ' · on the stops' : ''}`;
      if (tag.textContent !== txt) tag.textContent = txt;
    }
    const name = document.getElementById('gs-name');
    if (name) {
      const txt = `${BOMBERS[S.kind]?.name || 'Gunship'} · ${stn.name} · ×${Math.round(GS_ZOOM[0] / GS_ZOOM[S.zoom])}`;
      if (name.textContent !== txt) name.textContent = txt;
    }
    const read = document.getElementById('gs-read');
    if (read) {
      const txt = stn.bore >= 75
        ? (ready > 0.05 ? `Loading ${ready.toFixed(1)} s` : 'Loaded')
        : (S.held ? 'Firing' : 'Ready');
      if (read.textContent !== txt) read.textContent = txt;
    }
    this.gsUi(true);
    return true;
  }

  /**
   * Her guns from the sight: laid on the point under the cross a few times
   * a second, so her crew leave them alone, and fired while the key is
   * down -- a 105 each time one of the pair is loaded, the 30 mm in a
   * stream. The simulation lays each round for its own drop onto the point.
   */
  stepGunSight(dt) {
    const S = this.gsSight;
    // The key into it on the flying screen, while she is being flown.
    const take = document.getElementById('gs-take');
    if (take) {
      const want = !S && !!this.flight && !!this.flight.gunship;
      if (take.hidden === want) take.hidden = !want;
    }
    if (!S) return;
    if (!this.gunshipInHand() || this.gunshipInHand().id !== S.id) { this.closeGunSight(); return; }
    const p = S.aim;
    const stn = S.stations[S.st];
    const held = this.input.down('Space') || this.input.down('Enter') || !!this.gsFireHeld;
    S.held = held;
    const fire = document.getElementById('gs-fire');
    if (fire) {
      fire.classList.toggle('on', held);
      fire.classList.toggle('spent', stn.bore >= 75 && (S.ready || 0) > 0.05);
    }
    if (!p) return;
    const now = performance.now();
    const msg = {
      t: 'gsg', i: S.id, k: stn.guns,
      x: Math.round(p.x * 10) / 10, y: Math.round(p.y * 10) / 10, z: Math.round(p.z * 10) / 10,
      a: p.air ? 1 : 0, s: p.ship || 0,
    };
    if (held && stn.bore >= 75) {
      // One shell a press of a loaded gun, and the next as soon as the
      // other of the pair is loaded while it is held.
      if ((S.ready || 0) <= 0.05 && now - S.firedAt > 450) {
        S.firedAt = now;
        S.sentAt = now;
        this.net.send({ ...msg, f: 1 });
        if (this.flight && this.flight.id === S.id) this.shake = Math.max(this.shake || 0, 0.1);
      }
      return;
    }
    if (held) {
      S.hold += dt;
      if (now - S.sentAt > 110) {
        S.sentAt = now;
        this.net.send({ ...msg, dt: Math.round(Math.min(0.3, S.hold) * 100) / 100 });
        S.hold = 0;
      }
      return;
    }
    S.hold = 0;
    if (now - S.sentAt > 400) {
      S.sentAt = now;
      this.net.send(msg);
    }
  }

  heavyPose(id) {
    let at = null;
    const bm = (this.bombersNow || []).find((q) => q.i === id);
    if (bm) at = { x: bm.x, y: bm.y, z: bm.z, heading: bm.h, bank: bm.bank || 0, pitch: 0.05 };
    const mine = this.flight && this.flight.heavy && this.flight.id === id
      ? this.flight.pilot : null;
    if (mine) {
      at = { x: mine.x, y: mine.y, z: mine.z, heading: mine.heading,
        bank: mine.bank, pitch: mine.pitch };
    }
    return at;
  }

  /**
   * Put a tank where it is: in the well of the landing craft carrying it,
   * moving with her as the sea moves her; or on the ground, between the last
   * two snapshots, its hull on its own heading and its turret trained off
   * that. `t` is how far between them, as everything else here.
   */
  placeTank(view, g, prev, t, ang, ahead = 0) {
    const grp = view.group;
    const craft = g.ab ? this.scene.shipViews.get(g.ab) : null;
    const cls = craft && SHIP_CLASSES[craft.group?.userData?.classId || ''];
    const slot = cls?.cargo?.vehicles?.slots?.[g.sl || 0];
    if (craft && slot) {
      const v = cls.cargo.vehicles;
      craft.group.updateMatrixWorld(true);
      // Driving out: along her well, then down her ramp to the sand.
      const out = prev && prev.ab === g.ab ? lerp(g.ox || 0, prev.ox || 0, t) : (g.ox || 0);
      const lz = slot[1] + out;
      const hinge = cls.ramp?.hinge ?? cls.hull.length * 0.5;
      const p = new THREE.Vector3(slot[0], v.deck, Math.min(lz, hinge));
      craft.group.localToWorld(p);
      craft.group.getWorldQuaternion(grp.quaternion);
      if (lz > hinge) {
        // Down the ramp, from her deck at the hinge to the ground at the
        // foot of it, nose down; then on along the sand, level.
        const w = this.scene.world;
        const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(grp.quaternion);
        fwd.y = 0;
        fwd.normalize();
        const run = lz - hinge;
        const top = p.y;
        p.x += fwd.x * run;
        p.z += fwd.z * run;
        const footX = p.x - fwd.x * Math.max(0, run - RAMP_RUN);
        const footZ = p.z - fwd.z * Math.max(0, run - RAMP_RUN);
        const foot = w ? drawnGround(w, footX, footZ) : top;
        if (run < RAMP_RUN) {
          p.y = top + (foot - top) * (run / RAMP_RUN);
          grp.rotation.set(Math.atan2(top - foot, RAMP_RUN) * Math.min(1, run * 0.6), g.h, 0, 'YXZ');
        } else {
          p.y = w ? drawnGround(w, p.x, p.z) : foot;
          grp.rotation.set(0, g.h, 0, 'YXZ');
        }
      }
      grp.position.copy(p);
      view.ride = null;
    } else {
      let x = prev && !prev.ab ? lerp(g.x, prev.x, t) : g.x;
      let z = prev && !prev.ab ? lerp(g.z, prev.z, t) : g.z;
      let y = prev && !prev.ab ? lerp(g.y, prev.y, t) : g.y;
      let h = prev && !prev.ab ? g.h + angleDelta(g.h, prev.h) * t : g.h;
      // Past the newest snapshot: on along its heading at its speed, rather
      // than stopped dead until the next one comes in.
      if (!prev && ahead > 0 && g.al && Math.abs(g.sp || 0) > 0.05) {
        x += Math.sin(h) * (g.sp || 0) * ahead;
        z += Math.cos(h) * (g.sp || 0) * ahead;
      }
      // The tank in hand is where its driver has driven it on this screen,
      // not where it was a fifth of a second ago (see predict.js); its turret
      // keeps the bearing the battle has it on, off that hull.
      const mine = this.heldTank(g);
      if (mine) {
        const turretAt = h + ang;
        const d = this.commandBat.held.drawn;
        x = d.x; z = d.z; y = d.y; h = d.h;
        ang = wrapAngle(turretAt - h);
      }
      // Sat on the ground as it is drawn, so it is not half buried in a
      // slope the simulation reads a little lower than the mesh -- and laid
      // over to it: nose up a bank, down into a dip, and canted on a hillside
      // it is driving across, read off the ground under each end of its
      // tracks rather than the one point in the middle.
      const w = this.scene.world;
      const T = BATTERIES[g.b]?.tank;
      let gy = y;
      let pitch = 0;
      let roll = 0;
      if (w) {
        const L = (T?.length || 6) * 0.45;
        const W = (T?.width || 2.6) * 0.45;
        const sh = Math.sin(h);
        const ch = Math.cos(h);
        // The ground as drawn: on a hillside the true field can stand metres
        // clear of the coarse mesh, and a tank sat on that floats.
        const at = (px, pz) => drawnGround(w, px, pz);
        const front = at(x + sh * L, z + ch * L);
        const back = at(x - sh * L, z - ch * L);
        // Screen right is a falling heading in this world.
        const right = at(x - ch * W, z + sh * W);
        const left = at(x + ch * W, z - sh * W);
        pitch = Math.atan2(front - back, 2 * L);
        roll = Math.atan2(left - right, 2 * W);
        // What the simulation has it riding on above the ground itself --
        // a kerb, a heap of rubble in a town -- it rides on here too.
        const exact = Math.max(groundHeight(w, x, z), Math.min(0, drawnGround(w, x, z)));
        const rise = clamp(y - exact, 0, 3);
        gy = Math.max(drawnGround(w, x, z), (front + back + left + right) / 4) + rise;
      }
      // Eased into the new attitude over a tenth of a second or so, the way a
      // hull on its suspension settles, rather than snapping to every change
      // in the ground under it.
      const now = performance.now();
      const s = view.ride || (view.ride = { p: pitch, r: roll, y: gy, at: now });
      const k = 1 - Math.exp(-Math.min(0.1, (now - s.at) / 1000) / 0.11);
      s.at = now;
      s.p += (pitch - s.p) * k;
      s.r += (roll - s.r) * k;
      // Up a step it rides up at once (never into the ground); down one it settles.
      s.y = gy > s.y ? gy : s.y + (gy - s.y) * Math.min(1, k * 1.6);
      grp.position.set(x, s.y, z);
      grp.quaternion.identity();
      grp.rotation.set(-s.p, h, s.r, 'YXZ');
      // Our own gun going off rocks the hull back on its springs, about the
      // line across the bore (see tankFired); and every tank moving on dry
      // land throws up dust off its tracks.
      if (mine && this.tankFeel && this.tankFeel.rockNow) {
        grp.rotateOnAxis(new THREE.Vector3(Math.cos(ang), 0, -Math.sin(ang)), -this.tankFeel.rockNow * 0.6);
      }
      if (T) this.tankDust(view, g, T);
    }
    if (g.al) for (const m of view.spin) m.rotation.y = ang;
    this.workTank(view, g);
    // Burning and still fighting: smoke and flame off the engine deck. A
    // wreck burns where it stands (see the battery views in the snapshot loop).
    if (!g.ab && g.al && g.fi) {
      const p = grp.position;
      const back = BATTERIES[g.b]?.tank?.length * 0.3 || 1.8;
      this.scene.flames.at(`tank:${g.i}`, p.x - Math.sin(g.h) * back, p.y + 1.7, p.z - Math.cos(g.h) * back, g.fi === 2 ? 0.6 : 0.25, 4);
    }
  }

  /**
   * What of a tank moves on her own hull: her tracks go round by how far she
   * has gone over the ground, each by its own side's share of a turn; her gun
   * lies at the height it is laid or was last fired at, and runs back.
   */
  workTank(view, g) {
    const now = performance.now(), dt = clamp((now - (view.workedAt ?? now)) / 1000, 0, 0.1);
    view.workedAt = now;
    const { position: p, rotation } = view.group;
    if (view.roll) {
      const h = rotation.y, was = view.stood;
      view.gone ||= [0, 0];
      // Not when she is carried: a landing craft's way is not hers.
      if (was && !g.ab && !was.ab) {
        const on = (p.x - was.x) * Math.sin(h) + (p.z - was.z) * Math.cos(h);
        const swing = angleDelta(was.h, h) * view.roll.gauge;
        // A jump (first seen, put somewhere else) is not a drive.
        if (Math.abs(on) < 6 && g.al) { view.gone[0] += on - swing; view.gone[1] += on + swing; }
      } else if (was && g.ab && was.ab) {
        const out = (g.ox || 0) - was.ox;
        if (out > 0 && out < 6) { view.gone[0] += out; view.gone[1] += out; }
      }
      view.stood = { x: p.x, z: p.z, h, ab: g.ab, ox: g.ox || 0 };
      const cam = this.scene.camera.position;
      // Past half a kilometre nobody sees a link move.
      if (Math.hypot(cam.x - p.x, cam.y - p.y, cam.z - p.z) < 500) view.roll(view.gone[0], view.gone[1]);
    }
    if (!g.al) return;
    // In hand, her gun lies on whatever the crosshair is on.
    const mark = this.commandBat?.tank && this.commandBat.id === g.i ? this.batAim : null;
    const mine = mark && Number.isFinite(mark.x) ? Math.atan2((this.scene.world ? Math.max(0, drawnGround(this.scene.world, mark.x, mark.z)) : 0) - p.y - 0.5, Math.max(20, Math.hypot(mark.x - p.x, mark.z - p.z))) : null;
    if (view.fired >= 0) view.fired += dt;
    let home = true;
    for (const gun of view.guns) {
      if (gun.cradle) {
        // Off her own hull: nose up a bank, her gun is laid down to hold its mark.
        const lean = rotation.x * Math.cos(view.spin[0].rotation.y) - rotation.z * Math.sin(view.spin[0].rotation.y);
        const want = mine != null ? clamp(mine + lean, -0.14, 0.35) : view.fired >= 0 && view.laid != null ? clamp(view.laid + lean, -0.14, 0.35) : -gun.cradle.rotation.x;
        gun.cradle.rotation.x += (-want - gun.cradle.rotation.x) * Math.min(1, dt * 5);
      }
      if (view.fired < 0) continue;
      const out = 0.05 + gun.stroke * 0.08, back = 0.35 + gun.stroke * 0.9;
      gun.node.position.z = -gun.stroke * recoilAt(view.fired, out, back);
      if (view.fired < out + back) home = false;
    }
    if (home) view.fired = -1;
  }

  /**
   * The hull of the tank in hand, driven on by this frame off its sticks and
   * brought into line with the newest snapshot of it; or null if no tank on
   * the ground is in hand, or this is not it.
   */
  heldTank(g) {
    const c = this.commandBat;
    const w = this.scene.world;
    if (!c || !c.tank || c.id !== g.i || !w || !g.al) return null;
    const snap = this.snapshots[this.snapshots.length - 1];
    const s = snap && (snap.batteries || []).find((q) => q.i === g.i);
    if (!s || s.ab) { c.held = null; return null; }
    const T = BATTERIES[g.b]?.tank;
    if (!T) return null;
    if (!c.held) {
      const body = { x: s.x, z: s.z, y: s.y, h: s.h, heading: s.h, speed: s.sp || 0, yaw: 0, roll: 0, th: c.drive.th, st: c.drive.st, ok: true, k: 1 };
      const state = { world: w, events: [], predict: true };
      c.held = new Held(body, (bd, dt) => {
        bd.heading = bd.h;
        driveHull(state, bd, T, bd.ok ? bd.th : 0, bd.ok ? bd.st : 0, bd.k, dt);
        bd.h = bd.heading;
        state.events.length = 0;
      }, { snap: 8, dead: 0.05 });
      c.heldWall = performance.now() / 1000;
    }
    const held = c.held;
    held.correct(s, snap.st, (bd, q) => {
      // What its crew can still give it, off what they say is broken; and a
      // tank the battle has stopped, stopped here too.
      const m = q.td ? q.td[0] : 0;
      const crew = q.td ? q.td[1] : 1;
      bd.ok = !(m & 15) && crew !== 0;
      bd.k = (m & 64 ? 0.55 : 1);
      if (Math.abs(q.sp || 0) < 0.05 && Math.abs(bd.speed) > 1.5 && Math.hypot(q.x - bd.x, q.z - bd.z) > 1.5) bd.speed = q.sp || 0;
    });
    const now = performance.now() / 1000;
    const dt = clamp(now - (c.heldWall || now), 0, 0.25);
    c.heldWall = now;
    held.body.th = c.drive.th;
    held.body.st = c.drive.st;
    held.advance(dt * (this.clockRate ?? 1), this.serverNow(now));
    return held.body;
  }

  /** Is the thing being watched a flight or a squadron of ours we could fly? */
  canTake() {
    const w = this.watching;
    if (!w || w.id == null || this.flight) return false;
    const snap = this.snapshots[this.snapshots.length - 1];
    // A soldier of our own side, alive, whom nobody else has.
    if (w.kind === 'soldier') return this.canTakeSoldier(w);
    // A battery of our own, still in action, whose guns nobody else has.
    if (w.kind === 'battery') {
      if (this.director || (this.commandBat && this.commandBat.id === w.id)) return false;
      const g = snap && (snap.batteries || []).find((q) => q.i === w.id);
      if (!g || g.tm !== this.team || !g.al) return false;
      return !g.pc || g.pc === this.shipId;
    }
    // A heavy squadron is taken the same way and on the same terms: her own
    // side, and nobody else already at the controls.
    if (w.kind === 'bomber') {
      const bm = snap && (snap.bombers || []).find((q) => q.i === w.id);
      if (!bm || bm.tm !== this.team) return false;
      return !bm.pi || bm.pi === this.shipId;
    }
    if (w.kind !== 'plane') return false;
    const pl = snap && (snap.planes || []).find((q) => q.i === w.id);
    // Anything on her own side. A squadron in the air belongs to the fleet
    // rather than to the deck it came off: a destroyer captain with no
    // aircraft of his own can take one of the carrier's, which is most of the
    // point of having a carrier in company. What he cannot do is take one
    // somebody else is already flying.
    if (!pl || pl.tm !== this.team) return false;
    return !pl.pi || pl.pi === this.shipId;
  }

  /**
   * Take an aeroplane.
   *
   * The flight stays the simulation's -- it is still shot at, it still counts
   * against her squadron, and it still has to get home -- but from here on it
   * is flown from the cockpit rather than by the autopilot, and where it is
   * goes back over the wire the same way the ship's own aim does.
   */
  takeFlight() {
    if (!this.canTake()) return;
    if (this.watching.kind === 'bomber') { this.takeHeavy(); return; }
    if (this.watching.kind === 'battery') { this.takeBattery(); return; }
    if (this.watching.kind === 'soldier') { this.takeSoldier(); return; }
    const snap = this.snapshots[this.snapshots.length - 1];
    const pl = (snap.planes || []).find((q) => q.i === this.watching.id);
    if (!pl) return;
    const role = pl.r || 'torpedo';
    const kind = typeOf(pl.k, role);
    const aero = AERO[kind] || AERO.avenger;
    this.flight = {
      id: pl.i,
      role,
      // Which machine she is, so the tracer leaves the guns this type has and
      // leaves them at the right calibre.
      kind,
      calibre: GUN_CALIBRE[kind] ?? 12.7,
      // And what is on her rack, which is what the drop key is for. A fighter
      // has nothing on hers: her guns are her weapon.
      load: flightLoad(pl, role),
      pilot: new Pilot(aero, {
        x: pl.x, y: this.planeHeight(pl), z: pl.z, heading: pl.h,
        // A seaplane taken over where she lies on the water starts there,
        // with the way she has on her.
        speed: pl.af ? (pl.s || 0) : aero.vMax * 0.72,
        kind, afloat: !!pl.af,
      }),
      // Which ship she came off, for the pilot's own corner: a captain may be
      // flying one of another ship's aircraft now.
      from: pl.o,
      // How she has been knocked about, off the wire: six parts, then how hard
      // she is burning, how fast she is leaking and what fuel she has left.
      dm: pl.dm || null,
      // What she can still do, worked out from that -- see `flyWear`.
      wear: { speed: 1, turn: 1, pull: 0 },
      // What she is carrying, and how long since the last word to the server.
      armed: !!flightLoad(pl, role) && !pl.d,
      // How long since the drop was asked for and not yet answered.
      asked: 0,
      sent: 0,
      guns: 0,
      tracer: 0,
      // Where she is being flown to: the view's own direction, which the
      // thumb moves and the instructor follows. Starts dead ahead of her.
      aimYaw: pl.h,
      aimPitch: 0,
      // The same thing as a direction and a way up: the view is free to go
      // over the top of a loop and come down the other side upside down,
      // which a yaw and a pitch cannot do -- they run out at the vertical.
      aimF: { x: Math.sin(pl.h), y: 0, z: Math.cos(pl.h) },
      aimU: { x: 0, y: 1, z: 0 },
      // The missiles on her rails, off the wire, and what her seeker has
      // (see lockon.js). `rackHeld` keeps a missile just fired off the count
      // until the wire has caught up with it.
      rack: pl.rk ? { ...pl.rk } : null,
      rackHeld: 0,
      // The salvos of flares and chaff left in her dispenser, on a modern
      // aeroplane, and the same hold on the count after one goes.
      chaff: Number.isFinite(pl.cf) ? pl.cf : null,
      chaffHeld: 0,
      lock: null,
      // What is left in her guns.
      // What is left in her guns: the belt in them now (see RELOAD_S).
      ammo: BELT_PER_GUN * (GUN_COUNT[kind] ?? 2),
      belt: BELT_PER_GUN * (GUN_COUNT[kind] ?? 2),
      reload: 0,
      rpm: GUN_RPM,
      guns_n: GUN_COUNT[kind] ?? 2,
      // Her release selector: every store her load out put on her, which of
      // them the release goes to, and whether it lets go one at a time or
      // the whole of it at once (see stores.js).
      stores: readStores(pl, { helo: hovers(aero), fallback: fallbackStore(role) }),
      sel: null,
      salvo: 'all',
      // Which of her missiles the seeker is held to, when one is selected;
      // null lets it pick the one that suits the target.
      only: null,
    };
    this.flight.sel = firstStore(this.flight.stores);
    this.flight.only = stationOf(this.flight.stores, this.flight.sel)?.msl || null;

    this.watching = null;
    this.hud.setWatching(null);
    this.hud.setWatchBanner(null);
    this.hud.setFlyOffer(false);
    this.hud.setCockpit(true, this.flight.id);
    // The cursor back: a captain who had been laying her guns with the pointer
    // captured took the aeroplane with it still captured, and the cockpit is
    // flown by dragging a cursor he could no longer see -- she sat on the
    // centre of the screen whatever the mouse did.
    this.input.releaseLock();
    this.hud.setFlyMissiles(hasRack(this.flight.rack), rackLabel(this.flight.rack));
    if (hasRack(this.flight.rack)) this.hud.alert(this.input?.touch ? 'Missiles armed, nose on a target' : 'Missiles armed, nose on a target, R to lock, F to fire');
    this.hud.setChaff(this.flight.chaff);
    // Her dive brakes, on a type that has them -- and out already, if the
    // autopilot was half way down a dive with them when she was taken.
    if (pl.db > 0) {
      this.flight.pilot.brakes = pl.db;
      this.flight.pilot.brakeCmd = pl.db > 0.5;
    }
    this.hud.setBrakes(!!aero.brake, this.flight.pilot.brakeCmd);
    // Flown by hand: the instructor hauls her past the buffet when the mark
    // is dragged well up over her nose (see instruct in shared/pilot.js).
    this.flight.pilot.manual = true;
    this.hud.setHover(!this.flight.heavy && hovers(aero), false);
    // No set pieces: every manoeuvre is flown by hand, by looking where she
    // is to go -- a loop, a break, and past the stall too: the view dragged
    // hard up over her nose slow is a cobra (held, a kulbit), and straight up
    // with the power off until she stops is a Kvochur bell. Only a modern
    // fighter jet comes back from those; anything else departs and spins.
    this.hud.setMoves(false);
    // Who she is, in the bottom left corner, and her own damage board across
    // the bottom of the screen.
    const ship = (snap.ships || []).find((q) => q.i === pl.o);
    // A float plane has no deck to come back to: the pilot is told so.
    const cls = ship && SHIP_CLASSES[ship.c];
    const oneWay = !!(cls && cls.planes && (cls.planes.catapult || cls.planes.launcher === 'derrick'));
    this.flight.oneWay = oneWay;
    // The load out her captain chose for her, named over her selector.
    this.flight.loadName = loadoutName(cls, kind, pl.ld);
    this.paintStores();
    if (this.flight.stores.length > 1) this.hud.alert('Weapons: T or tap the selector to switch · G or DROP to release · Y single or ripple');
    this.hud.setFlightIdent(PLANE_NAME[kind] || 'Aircraft',
      (ship ? `off ${ship.n || 'the fleet'}` : 'off the fleet') + (oneWay ? ' · one way' : ''));
    if (oneWay) this.hud.alert('Catapult launch: no way back aboard, go in when she is done');
    if (!this.planeBoard) {
      const cv = document.getElementById('fly-damage-board');
      if (cv) this.planeBoard = new PlaneBoard(cv);
    }
    if (this.planeBoard) this.planeBoard.build(kind);
    this.hud.paintFlightDamage(null, PART_ORDER.map((k) => PART_NAME[k]));
    if (this.mapBig) this.toggleMap(false);
    audio.click();
  }

  /**
   * Take a battery's guns.
   *
   * The camera stays where it is, on the battery, and the plot becomes its
   * fire control: a gun or a launcher is laid on the enemy ship tapped on it
   * and fires when FIRE is pressed; the mortar is laid on a pin put in the
   * plot wherever it is tapped, fires at the pin every time it is loaded, and
   * the pin comes out again on a double tap. The battery is still the
   * simulation's -- still shot at, still loaded and trained at its own rate.
   */
  takeBattery() {
    const snap = this.snapshots[this.snapshots.length - 1];
    const g = snap && (snap.batteries || []).find((q) => q.i === this.watching.id);
    if (!g) return;
    const b = BATTERIES[g.b] || {};
    this.commandBat = {
      id: g.i, b: g.b, mortar: !!b.mortar, name: b.name || 'Battery', since: performance.now(), lastPinTap: 0,
      // What the sight last laid it on, and when, so the aim goes to the
      // battle service as it changes and no oftener. See layFromSight.
      sent: null, sentAt: 0, held: false,
      range: batteryGun(g.b).range, span: b.span || 20,
      // A tank is driven as well as laid: off the stick in the lower left,
      // or the keys. What was last sent, and when.
      tank: !!b.tank, crew: b.crew || 5, drive: { th: 0, st: 0 }, driveAt: 0,
    };
    // The sight starts on the bearing the guns are on, a little below the
    // horizon, and the view is what lays them from here on.
    this.batYaw = wrapAngle(g.h + g.a);
    this.batPitch = 0.02;
    this.batFov = BAT_FOV;
    this.batFovNow = BAT_FOV;
    this.hud.commandBat = g.i;
    this.net.send({ t: 'tbat', i: g.i });
    this.hud.setFlyOffer(false);
    const el = document.getElementById('bat-sight');
    if (el) el.hidden = !!this.mapBig;
    const name = document.getElementById('bat-name');
    if (name) name.textContent = b.name || 'Battery';
    // Every battery has a trigger now: a gun laid on nothing fires down the
    // bearing it is on. The mortar still fires itself at its pin.
    const fire = document.getElementById('bat-fire');
    if (fire) fire.hidden = false;
    this.hud.setTankStick(!!b.tank);
    const leave = document.getElementById('bat-leave');
    if (leave) leave.textContent = b.tank ? 'Leave tank' : 'Leave battery';
    if (b.tank) {
      this.tankTaken(b);
      this.hud.alert(this.input.touch
        ? (g.ab ? 'Stick to drive · it goes ashore over the ramp when she beaches · drag to aim · FIRE'
          : 'Stick to drive · drag to aim the turret · FIRE')
        : 'Click to take the mouse · mouse to lay the turret · left click fire · right click or V gunner\'s sight · WASD drive · wheel zoom');
      audio.click();
      return;
    }
    this.hud.alert(b.mortar ? 'Drag the view to aim · the guns go where the crosshair is · wheel or right button to zoom · FIRE'
      : 'Drag the view to aim · the guns go where the crosshair is · wheel or right button to zoom · FIRE');
    audio.click();
  }

  /**
   * Hand a battery's guns back to its crew. `quiet` leaves the camera where it
   * is; `tell` says whether the battle service has to be told.
   */
  leaveBattery(quiet = false, tell = true) {
    const c = this.commandBat;
    if (!c) return;
    this.commandBat = null;
    this.hud.commandBat = null;
    this.batAim = null;
    if (c.tank) {
      this.hud.setTankStick(false);
      this.tankLeft();
      if (tell) this.net.send({ t: 'tdrive', i: c.id, th: 0, st: 0 });
    }
    if (tell) this.net.send({ t: 'lbat', i: c.id });
    const el = document.getElementById('bat-sight');
    if (el) el.hidden = true;
    if (!quiet) {
      this.hud.setFlyOffer(this.canTake());
      audio.click();
    }
  }

  /**
   * A tap on the plot at the guns of a battery.
   *
   * A gun or a launcher is laid on an enemy ship, an enemy battery, the town
   * or a sea wall tapped on the plot, or -- tapped anywhere else -- on that
   * point, a pin in the chart like the mortar's. The mortar is only ever laid
   * on a pin, so a town or a wall tapped for it puts the pin there.
   */
  workBattery(hit, at) {
    const c = this.commandBat;
    // A double tap on the pin takes it out; a single one leaves it where
    // it is, rather than moving it a few metres off a slip of the finger.
    if (hit && hit.kind === 'pin') {
      const now = performance.now();
      if (now - c.lastPinTap < 450) {
        this.net.send({ t: 'bpin', i: c.id, x: null, z: null });
        // And the sight lays nothing again until the view is moved.
        c.held = true;
        c.sent = null;
        this.hud.alert('Pin removed');
        c.lastPinTap = 0;
        audio.click();
      } else c.lastPinTap = now;
      return;
    }
    c.lastPinTap = 0;
    const works = hit && (hit.kind === 'town' || hit.kind === 'wall')
      ? worksTarget(this.scene.world, hit.id) : null;
    const foe = hit && (hit.kind === 'ship' || hit.kind === 'battery')
      && hit.team !== undefined && hit.team !== this.team;
    // Laid off the plot, the sight swings onto it and holds there until the
    // view is moved again.
    const snap = this.snapshots[this.snapshots.length - 1];
    const g = snap && (snap.batteries || []).find((q) => q.i === c.id);
    const mark = foe ? [...this.visibleShips(), ...(snap.contacts || []), ...(snap.batteries || [])]
      .find((q) => q.i === hit.id) : null;
    const point = works || mark || at;
    if (g && point && Number.isFinite(point.x) && Number.isFinite(point.z)) {
      this.batYaw = Math.atan2(point.x - g.x, point.z - g.z);
    }
    c.held = true;
    c.sent = null;
    if (c.mortar) {
      const p = works || at;
      if (!p) return;
      this.net.send({ t: 'bpin', i: c.id, x: Math.round(p.x), z: Math.round(p.z) });
      if (works) this.hud.alert(`Pinned on ${works.name}`);
      audio.click();
      return;
    }
    if (foe || works) {
      this.net.send({ t: 'btgt', i: c.id, target: hit.id });
      this.hud.alert(`Laid on ${(works && works.name) || hit.name || 'the enemy'}`);
      audio.click();
      return;
    }
    if (at) {
      this.net.send({ t: 'bpin', i: c.id, x: Math.round(at.x), z: Math.round(at.z) });
      this.hud.alert('Laid on that point · FIRE when ready');
      audio.click();
    }
  }

  /**
   * Where the battery's sight is: the eye a little behind and above the guns,
   * so the works themselves are not in the way of the view.
   */
  batEye(watch) {
    const c = this.commandBat;
    // Over the back of a tank's turret, looking down the gun.
    if (c.tank) {
      return {
        x: watch.x - Math.sin(this.batYaw) * 9,
        y: watch.y + 4.6,
        z: watch.z - Math.cos(this.batYaw) * 9,
      };
    }
    const back = (c.span || 20) * 0.45;
    return {
      x: watch.x - Math.sin(this.batYaw) * back,
      y: watch.y + Math.max(14, (c.span || 20) * 0.4),
      z: watch.z - Math.cos(this.batYaw) * back,
    };
  }

  /**
   * What the battery's crosshair is on, in the world.
   *
   * The same search a layer at a ship's gun makes (see gunAimPoint): a hull
   * under the crosshair first, out to the battery's reach, because a ship is
   * what is being laid on and the sea round her is a band of the sight a
   * fraction of a degree wide. Then an enemy battery, then the hill or the
   * house the line meets, then the sea -- and the battery's own reach along
   * the bearing when the line never comes down inside it.
   */
  batAimPoint(eye) {
    const c = this.commandBat;
    const snap = this.snapshots[this.snapshots.length - 1];
    const cp = Math.cos(this.batPitch);
    const dir = { x: Math.sin(this.batYaw) * cp, y: -Math.sin(this.batPitch), z: Math.cos(this.batYaw) * cp };
    const reach = Math.max(600, c.range || 12000);
    // Out past the reach, so a target a little beyond it is still seen as
    // being beyond it rather than as empty sea.
    const look = reach * 1.25;
    const w = this.scene?.world || this.world;
    let sea = look;
    if (dir.y < -1e-4) sea = Math.min(look, Math.max(1, eye.y / -dir.y));
    // From clear of the works, or the line goes straight into the hill the
    // battery is dug into.
    const s0 = Math.min(sea * 0.5, c.tank ? 14 : (c.span || 20) * 1.5 + 20);
    const land = w ? solidHit(w, eye.x + dir.x * s0, eye.y + dir.y * s0, eye.z + dir.z * s0,
      eye.x + dir.x * sea, eye.y + dir.y * sea, eye.z + dir.z * sea, 6) : null;
    const landT = land ? s0 + land.f * (sea - s0) : Infinity;
    const landFlat = landT * cp;
    const off = (x, z) => Math.abs(angleDelta(Math.atan2(x - eye.x, z - eye.z), this.batYaw));
    let best = null;
    let bestD = Infinity;
    for (const sh of [...this.visibleShips(), ...((snap && snap.contacts) || [])]) {
      if (!sh || sh.tm === this.team || sh.a === false) continue;
      const d = Math.hypot(sh.x - eye.x, sh.z - eye.z);
      if (d < 200 || d > look || d > landFlat + 60) continue;
      const len = sh.c && SHIP_CLASSES[sh.c] ? getClass(sh.c).hull.length : 150;
      // A hull's own half-length seen from here, and a little allowance.
      if (off(sh.x, sh.z) > Math.atan2(len * 0.4, d) + 0.004) continue;
      // And the crosshair not up in the sky over her.
      if (dir.y > 0.02) continue;
      if (d < bestD) { bestD = d; best = { kind: 'ship', id: sh.i, x: sh.x, z: sh.z, name: sh.n }; }
    }
    for (const g of (snap && snap.batteries) || []) {
      if (g.tm === this.team || !g.al) continue;
      const d = Math.hypot(g.x - eye.x, g.z - eye.z);
      // A tank fights other tanks at a few hundred metres, and closer.
      const tankT = BATTERIES[g.b]?.tank;
      if (d < (c.tank ? 12 : 200) || d > look || d > bestD || d > landFlat + 120) continue;
      const span = tankT ? tankT.length * 0.6 : (BATTERIES[g.b]?.span || 20) + 20;
      if (off(g.x, g.z) > Math.atan2(span, d) + 0.003) continue;
      bestD = d;
      best = { kind: 'battery', id: g.i, x: g.x, z: g.z, name: BATTERIES[g.b]?.name };
    }
    let p;
    if (best) p = { ...best, range: bestD };
    else if (land) p = { x: land.x, z: land.z, range: landT * cp, name: land.b ? 'the town' : null };
    else {
      const t = dir.y < -1e-4 ? Math.min(look, eye.y / -dir.y) : look;
      p = { x: eye.x + dir.x * t, z: eye.z + dir.z * t, range: t * cp };
    }
    // Where the round can actually go: inside the battery's reach and outside
    // the least range it will lay at, on the same bearing.
    const from = (snap && (snap.batteries || []).find((q) => q.i === c.id)) || eye;
    const d = Math.hypot(p.x - from.x, p.z - from.z);
    p.out = d > reach;
    const keep = clamp(d, c.tank ? 25 : 320, reach * 0.995);
    if (Math.abs(keep - d) > 1) {
      const k = keep / Math.max(1, d);
      p.x = from.x + (p.x - from.x) * k;
      p.z = from.z + (p.z - from.z) * k;
      if (p.kind) { p.kind = null; p.id = 0; }
    }
    p.dist = keep;
    return p;
  }

  /**
   * Lay the battery in hand on whatever its crosshair is on: a ship by name,
   * so the guns lead her as she moves, and anything else as a point. Sent
   * when it changes and at most a few times a second.
   */
  layFromSight(p) {
    const c = this.commandBat;
    if (!c || !p) return;
    const now = performance.now();
    if (now - c.sentAt < 150) return;
    const ship = p.kind === 'ship' && !c.mortar;
    const was = c.sent;
    if (ship) {
      if (was && was.id === p.id) return;
    } else if (was && !was.id) {
      const moved = Math.hypot(p.x - was.x, p.z - was.z);
      if (moved < Math.max(8, p.dist * 0.003)) return;
    }
    c.sentAt = now;
    c.sent = ship ? { id: p.id } : { id: 0, x: p.x, z: p.z };
    if (ship) this.net.send({ t: 'btgt', i: c.id, target: p.id });
    else this.net.send({ t: 'bpin', i: c.id, x: Math.round(p.x), z: Math.round(p.z) });
  }

  /** The camera at the guns of a battery: a sight, turned by the drag. */
  batteryCamera(cam, watch, m, dt) {
    const c = this.commandBat;
    // A tank has a camera of its own: riding the hull, or through the
    // gunner's sight. See immersion.js.
    if (c.tank && this.tankFeel) { this.tankCamera(cam, watch, m, dt); return; }
    const fov = this.scoped ? Math.min(8, this.batFov || BAT_FOV) : (this.batFov || BAT_FOV);
    this.batFovNow = lerp(this.batFovNow || fov, fov, 1 - Math.pow(0.0009, dt));
    // Slower the narrower the glass, so a ship at twenty thousand yards can be
    // held on as easily as one at two.
    const k = this.batFovNow / 52;
    // A mouse working the drive stick is not turning the view.
    if (c.tank && this.hud.stickMouse) { m.x = 0; m.y = 0; }
    if (c.tank) this.driveFromStick(c);
    if (m.x || m.y) c.held = false;
    this.batYaw = wrapAngle(this.batYaw + m.x * k);
    // Down-positive: from a little above the horizon to the foot of the hill.
    this.batPitch = clamp(this.batPitch + m.y * k, -0.3, 0.6);
    const eye = this.batEye(watch);
    cam.up.set(0, 1, 0);
    cam.position.set(eye.x, eye.y, eye.z);
    const cp = Math.cos(this.batPitch);
    cam.lookAt(
      eye.x + Math.sin(this.batYaw) * cp * 1000,
      eye.y - Math.sin(this.batPitch) * 1000,
      eye.z + Math.cos(this.batYaw) * cp * 1000,
    );
    cam.fov = this.batFovNow;
    const p = this.batAimPoint(eye);
    this.batAim = p;
    // A target laid on off the plot holds until the view is moved again.
    if (!c.held) this.layFromSight(p);
    const el = document.getElementById('bat-sight');
    if (el) el.classList.toggle('masked', !!p.out);
    const tag = document.getElementById('bat-aim');
    if (tag) {
      const yd = Math.round(p.dist / 0.9144 / 50) * 50;
      const txt = `${p.name ? `${p.name} · ` : ''}${yd.toLocaleString('en-US')} yd${p.out ? ' · out of range' : ''}`;
      if (tag.textContent !== txt) tag.textContent = txt;
    }
  }

  /**
   * The tank in hand driven off the stick in the lower left -- pushed up for
   * ahead, down for astern, over for a turn -- or off W, S, A and D. Sent when
   * it changes, and every so often while it is held, so a lost word does not
   * leave the tank running on.
   */
  driveFromStick(c) {
    const st = this.hud.stick || { x: 0, y: 0 };
    const k = this.input;
    const key = (...codes) => (codes.some((x) => k.down(x)) ? 1 : 0);
    const th = clamp(st.y + key('KeyW', 'ArrowUp') - key('KeyS', 'ArrowDown'), -1, 1);
    const turn = clamp(st.x + key('KeyD', 'ArrowRight') - key('KeyA', 'ArrowLeft'), -1, 1);
    const q = (v) => Math.round(v * 20) / 20;
    const now = performance.now();
    const changed = q(th) !== c.drive.th || q(turn) !== c.drive.st;
    if (!changed && now - c.driveAt < (th || turn ? 700 : 4000)) return;
    c.drive = { th: q(th), st: q(turn) };
    c.driveAt = now;
    this.net.send({ t: 'tdrive', i: c.id, th: c.drive.th, st: c.drive.st });
  }

  /** The trigger of the battery in hand. */
  fireBattery() {
    const c = this.commandBat;
    if (!c) return;
    this.net.send({ t: 'bfire', i: c.id });
    if (!c.tank) audio.click();
  }

  /** What the battery in hand is doing, off the snapshot, and whether it is still ours. */
  stepBatteryCommand(snap) {
    const c = this.commandBat;
    const g = (snap.batteries || []).find((q) => q.i === c.id);
    // Silenced, gone, or somebody else's now -- after a moment's grace for
    // the battle service to hear that it is ours.
    const late = performance.now() - c.since > 1500;
    if (!g || !g.al || (late && g.pc !== this.shipId)) {
      if (g && !g.al) this.hud.alert(`${c.name} silenced`);
      this.leaveBattery(true, !!g && g.al);
      return;
    }
    const parts = [];
    const brg = Math.round(((((g.h + g.a) * 180) / Math.PI) % 360 + 360) % 360);
    // Whether the guns have come round onto the crosshair yet.
    const on = this.batAim && Math.abs(angleDelta(g.h + g.a,
      Math.atan2(this.batAim.x - g.x, this.batAim.z - g.z))) < 0.02;
    parts.push(`Bearing ${String(brg).padStart(3, '0')}°${on ? ' · on' : ' · training'}`);
    if (c.tank) {
      parts.unshift(g.ab ? 'In the landing craft · drives off when her ramp is down'
        : `${Math.round(Math.abs(g.sp || 0) * 3.6)} km/h${(g.sp || 0) < -0.1 ? ' astern' : ''}`);
      parts.push(...tankState(g.td, g.fi, c.crew || 5));
    }
    else parts.push(...gunReport(g.b, g.gd));
    if (g.cd > 0) parts.push(`Loading ${Math.ceil(g.cd)} s`);
    else parts.push('Loaded');
    const yd = (x, z) => Math.round(Math.hypot(x - g.x, z - g.z) / 0.9144 / 50) * 50;
    if (c.mortar) {
      if (g.pn) parts.push(`Pin at ${yd(g.pn[0], g.pn[1])} yd`);
      else parts.push('No pin · FIRE goes down the bearing');
      if (g.st) parts.push(`Bomb down in ${Math.ceil(g.st[2])} s`);
    } else if (g.tg) {
      const works = worksTarget(this.scene.world, g.tg);
      const t = works ? null : [...this.visibleShips(), ...(snap.contacts || [])].find((q) => q.i === g.tg)
        || (snap.batteries || []).find((q) => q.i === g.tg);
      parts.push(`Laid on ${(works && works.name) || (t && (t.n || BATTERIES[t.b]?.name)) || 'contact'}`);
    } else if (g.pn) {
      parts.push(`Laid on a point at ${yd(g.pn[0], g.pn[1])} yd`);
    } else parts.push('Nothing laid · FIRE goes down the bearing');
    const read = document.getElementById('bat-read');
    const txt = parts.join(' · ');
    if (read && read.textContent !== txt) read.textContent = txt;
    const fire = document.getElementById('bat-fire');
    if (fire) fire.classList.toggle('spent', g.cd > 0);
  }

  /**
   * Take a heavy squadron.
   *
   * The same bargain the carrier flights get, and deliberately the same
   * cockpit: the swipe is the stick, the throttle is the throttle, the damage
   * board across the bottom is hers, and the button that says BOMBS is where
   * the button that says BOMBS has always been. What is different is what is
   * under it -- thirty tonnes on a hundred and twenty square metres of wing,
   * which rolls in its own time and will not be hauled about.
   *
   * She is still the simulation's: still shot at by the flak, still hunted by
   * fighters, still burning where she was hit. All that changes is who is
   * steering.
   */
  takeHeavy() {
    const snap = this.snapshots[this.snapshots.length - 1];
    const bm = (snap.bombers || []).find((q) => q.i === this.watching.id);
    if (!bm) return;
    const kind = bm.b || 'lancaster';
    const aero = HEAVY_AERO[kind] || HEAVY_AERO.lancaster;
    // What is inside her starts on its way now, so it is there when he goes to walk her.
    loadInside(kind).catch(() => {});
    const spec = BOMBERS[kind] || BOMBERS.lancaster;
    // He takes the leading machine of those still flying: if her leader has
    // gone down he is put in the next of them, where she is, and not in the
    // empty air of the leader's station (the simulation hands her that
    // station on his first word: see leadFromLiving).
    const st = bm.fp ? 0 : leadStation(this.drawnMask(bm.i, bm.sl, bm.n, Infinity) || 1);
    const off = st ? vicAt(st, bm.h) : { x: 0, y: 0, z: 0 };
    this.flight = {
      id: bm.i,
      heavy: true,
      // A jet is a fighter that happens to fly in a Kette: her pilot gets a
      // fighter's handling, gun ring and trigger, and no bomber's buttons.
      jet: !!spec.cannon,
      // An A-10 hangs bombs, rockets and Mavericks as well: a release
      // selector, as a hand-flown carrier aeroplane has (see releaseStore).
      hog: !!spec.stores,
      // A gunship's guns are her crew's: her pilot flies the orbit.
      gunship: !!spec.gunship,
      role: 'heavy',
      kind,
      // Her own defensive guns, so the tracer off a turret is her calibre --
      // or a jet's cannon, which she fires herself down her nose.
      calibre: spec.cannon ? spec.cannon.bore
        : /12\.7|0\.5|\.50/.test(spec.calibre || '') ? 12.7 : 7.7,
      // A B-52's release is one cruise missile at a time, at whatever is
      // ahead of her -- on the sea, on the land or in the air.
      load: spec.alcm ? {
        key: 'ALCM', name: 'cruise missiles', away: 'Cruise missile away', near: 26000, alcm: true,
      } : spec.gunship ? {
        key: 'GUNS', name: 'rounds', away: '', near: 3000, gunship: true,
      } : spec.cannon ? {
        // A jet's guns: each press of the release is a burst down her nose,
        // and a burst is one of her firing passes.
        key: 'CANNON', name: 'rounds', away: 'Guns firing', near: 1500, cannon: true,
      } : {
        key: 'BOMBS', name: 'bombs', away: 'Sticks away',
        // A level bomber drops from wherever her sight says, and that is a
        // very long way from the target: the whole of level bombing is that
        // the bombs are let go miles short and thrown the rest of the way.
        near: 26000,
      },
      pilot: new Pilot(aero, {
        x: bm.x + off.x, y: bm.y + off.y, z: bm.z + off.z, heading: bm.h, speed: aero.vMax * 0.70,
      }),
      from: 0,
      dm: bm.dm || null,
      wear: { speed: 1, turn: 1, pull: 0 },
      armed: (bm.ld || 0) > 0,
      loads: bm.ld || 0,
      asked: 0,
      sent: 0,
      guns: 0,
      tracer: 0,
      // How many of her are left, so the formation is drawn with its gaps.
      count: Math.max(1, bm.n || 1),
      aimYaw: bm.h,
      aimPitch: 0,
      aimF: { x: Math.sin(bm.h), y: 0, z: Math.cos(bm.h) },
      aimU: { x: 0, y: 1, z: 0 },
      // A heavy's guns are her turrets, and they are fed from boxes the
      // gunners keep full: nothing to count down. A jet's are her nose
      // cannon, a belt each, changed when it is shot out.
      ...(spec.cannon ? (() => {
        const J = jetBelt(spec.cannon);
        return { ammo: J.per * J.n, belt: J.per * J.n, reload: 0, rpm: J.rpm, guns_n: J.n };
      })() : { ammo: Infinity, guns_n: 0 }),
    };
    this.watching = null;
    this.hud.setWatching(null);
    this.hud.setWatchBanner(null);
    this.hud.setFlyOffer(false);
    this.hud.setCockpit(true, this.flight.id);
    // The cursor back: a captain who had been laying her guns with the pointer
    // captured took the aeroplane with it still captured, and the cockpit is
    // flown by dragging a cursor he could no longer see -- she sat on the
    // centre of the screen whatever the mouse did.
    this.input.releaseLock();
    this.hud.setWalkAboard(!spec.cannon && !spec.gunship);
    // A jet's guns are on the triggers, as a fighter's are: no release key.
    // A gunship has none either: her crew fight her battery.
    this.hud.setArmament(spec.cannon || spec.gunship ? null : 'BOMBS');
    this.hud.setStores(null);
    if (spec.stores) {
      const f = this.flight;
      f.stores = readStores(hogWire(bm.st, spec));
      f.sel = firstStore(f.stores);
      f.salvo = 'single';
      f.only = null;
      this.paintStores();
    }
    if (spec.gunship) this.hud.alert('Her crew fight the guns, GUN SIGHT to lay them yourself');
    // Nothing that size is rolled or looped.
    this.hud.setMoves(false);
    this.hud.setFlightIdent(spec.name || 'Heavy bomber',
      `${this.flight.count} of ${spec.crew ? 'the squadron' : 'her'}`);
    if (!this.planeBoard) {
      const cv = document.getElementById('fly-damage-board');
      if (cv) this.planeBoard = new PlaneBoard(cv);
    }
    if (this.planeBoard) this.planeBoard.build(kind);
    this.hud.paintFlightDamage(null, PART_ORDER.map((k) => PART_NAME[k]));
    if (this.mapBig) this.toggleMap(false);
    audio.click();
  }

  /**
   * Let go of what she is carrying.
   *
   * A torpedo bomber drops torpedoes and a dive bomber drops bombs, and which
   * of those happens is settled by what the flight is carrying rather than by
   * one key that means "do something". A fighter never gets here: she has no
   * rack and no key, and her guns are her weapon.
   *
   * The reasons a drop can come to nothing are said out loud. Pressing a key
   * and having the game do nothing at all, with no word about why, is the
   * thing this is here to stop.
   */
  letGo() {
    const f = this.flight;
    if (!f) return;
    // An aeroplane flown by hand lets go of what her selector is on; so does
    // an A-10. A gunship's guns are her crew's.
    if (!f.heavy || f.hog) { this.releaseStore(); return; }
    // A gunship's guns are fought from her sight.
    if (f.gunship) { this.openGunSight(); return; }
    if (!f.load) { this.hud.alert('No bombs or torpedoes aboard'); return; }
    if (!f.armed) { this.hud.alert(`Her ${f.load.name} are gone`); return; }
    // A heavy lets the whole stick go on the run, wherever she is: the sight
    // has already been run and the bombs are thrown two miles forward of the
    // aeroplane. There is no "press home" to be told about, and no range test
    // to pass -- what there is instead is the aimer's error, which is the
    // whole of why she misses.
    //
    // The first press does not drop anything: it puts the view in the bomb
    // bay, looking down past her belly at the sea, with the aimer's crosshair
    // on the point the stick would fall on if it went now. The second press
    // lets it go.
    if (f.heavy && f.load.alcm) {
      // No bomb sight: a seeker. The pilot puts her nose on something -- a
      // ship, a gun ashore, an aeroplane -- holds it until it says LOCK, and
      // the missile goes at that one thing (see alcmLocked in sim.js).
      if (f.asked > 0) return;
      const L = f.lock;
      if (!L || !L.at) { this.hud.alert('No target, put her nose on one'); return; }
      if (!L.locked) { this.hud.alert('Not locked yet, hold her on it'); return; }
      if (!L.kind) { this.hud.alert('Out of reach, fly closer'); return; }
      f.asked = 1.5;
      this.net.send({ t: 'dropb', i: f.id, tk: L.tk, tg: L.id });
      audio.click();
      return;
    }
    if (f.heavy && f.load.cannon) {
      // No sight to open: her guns go where her nose is.
      if (f.asked > 0) return;
      f.asked = 1.6;
      this.net.send({ t: 'dropb', i: f.id });
      audio.click();
      return;
    }
    if (f.heavy) {
      if (!this.bombSight) { this.openBombSight(); return; }
      if (this.bombSight.away) return;
      if (f.asked > 0) return;
      f.asked = 1.2;
      this.net.send({ t: 'dropb', i: f.id });
      audio.click();
      return;
    }
  }

  /**
   * Let go of what her release selector is on: her bombs, her rockets, her
   * torpedo -- the whole of it, or one bomb or a pair of rockets on single --
   * or, with a missile selected, that missile at what the seeker has locked.
   *
   * No range test: she lets go wherever the pilot says, at a ship, a town,
   * a sea wall or nothing at all. Near a ship the fish are aimed off her
   * and the bombs settled on her; anywhere else they fall where they fall.
   * Asked for, not done. The key goes dead while the answer is in flight so
   * a fast thumb cannot drop twice, and what is said afterwards is what
   * actually happened (see syncStores): "torpedo away" when the simulation
   * says the fish is in the water, and the reason when it says it is not.
   */
  releaseStore() {
    const f = this.flight;
    if (!f || (f.heavy && !f.hog)) return;
    const s = stationOf(f.stores, f.sel);
    if (!s) {
      this.hud.alert(f.stores.length ? 'No weapon selected' : 'Nothing on her rack, her guns are her weapon');
      return;
    }
    if (s.kind === 'missile') { if (f.hog) this.hogMissile(); else this.fireLockedMissile(); return; }
    if (s.n <= 0) {
      this.hud.alert(`No ${s.label.toLowerCase()} left`);
      return;
    }
    if (f.asked > 0) return;
    f.asked = 1.2;
    const n = releaseCount(s, f.salvo);
    // Nought is the whole of it, which is what an older server understands.
    if (f.hog) this.net.send({ t: 'dropb', i: f.id, w: s.kind, n: n < s.n ? n : 0 });
    else this.net.send({ t: 'drop', i: f.id, w: s.kind, n: n < s.n ? n : 0 });
    audio.click();
  }

  /**
   * An A-10's Maverick, at what her seeker has locked: off the next rail
   * the simulation empties, the same as the selector's DROP would send.
   */
  hogMissile() {
    const f = this.flight;
    if (!f || !f.hog) return;
    if (!hasRack(f.rack)) { this.hud.alert('No Mavericks left'); return; }
    const L = f.lock;
    if (!L || !L.at) { this.hud.alert('No target, put her nose on one'); return; }
    if (!L.locked) { this.hud.alert('Not locked yet, hold her on it'); return; }
    if (!L.kind) { this.hud.alert('Out of reach, fly closer'); return; }
    if (f.asked > 0) return;
    f.asked = 0.8;
    this.net.send({ t: 'dropb', i: f.id, w: 'agm65', n: 1, tk: L.tk, tg: L.id });
    this.hud.alert('AGM-65 away');
    audio.click();
  }

  /** Put her selector on the station `id`, or on the next one with something on it. */
  pickStore(id = null) {
    const f = this.flight;
    if (!f || (f.heavy && !f.hog) || !f.stores.length) {
      if (f && !f.heavy) this.hud.alert('Nothing on her rack, her guns are her weapon');
      return;
    }
    const to = id ? stationOf(f.stores, id) : stationOf(f.stores, nextStore(f.stores, f.sel));
    if (!to) return;
    if (to.n <= 0) { this.hud.alert(`No ${to.label.toLowerCase()} left`); return; }
    const was = f.sel;
    f.sel = to.id;
    f.only = to.msl || null;
    // A different missile wants its own lock: the seeker starts again.
    if (was !== f.sel && f.lock) f.lock = null;
    this.hud.alert(`${to.label} selected · ${to.n} aboard`);
    this.paintStores();
    audio.click();
  }

  /** Single or ripple: one bomb (a pair of rockets) a press, or the whole of it. */
  toggleSalvo() {
    const f = this.flight;
    if (!f || (f.heavy && !f.hog)) return;
    f.salvo = f.salvo === 'single' ? 'all' : 'single';
    this.hud.alert(f.salvo === 'single' ? 'Release: SINGLE, one bomb, or a pair of rockets, a press' : 'Release: RIPPLE, the whole load at once');
    this.paintStores();
    audio.click();
  }

  /**
   * Her stores off the wire, a frame: what is left of each, said out loud as
   * it goes, and the selector moved on by itself when what it was on is spent.
   */
  syncStores(pl) {
    const f = this.flight;
    if (!f || (f.heavy && !f.hog) || !pl) return;
    const before = new Map(f.stores.map((s) => [s.id, s.n]));
    const fresh = f.hog ? readStores(hogWire(pl.st, BOMBERS[f.kind]))
      : readStores({ bm: pl.bm, tq: pl.tq, rp: pl.rp, rk: f.rack, d: pl.d },
        { helo: hovers(f.pilot.a), fallback: fallbackStore(f.role) });
    mergeStores(f.stores, fresh);
    let changed = false;
    for (const s of f.stores) {
      const was = before.get(s.id);
      if (was === undefined || was !== s.n) changed = true;
      // What the simulation has let go. Missiles are said as they are fired.
      if (s.kind !== 'missile' && was > 0 && s.n < was) {
        f.asked = 0;
        this.hud.alert(s.n > 0 ? `${STORE_KIND[s.kind].one} · ${s.n} left` : STORE_KIND[s.kind].away);
      }
    }
    f.armed = f.stores.some((s) => s.kind !== 'missile' && s.n > 0);
    const cur = stationOf(f.stores, f.sel);
    if ((!cur || cur.n <= 0) && f.stores.some((s) => s.n > 0)) {
      const next = stationOf(f.stores, nextStore(f.stores, f.sel)) || stationOf(f.stores, firstStore(f.stores));
      if (next && next.id !== f.sel && next.n > 0) {
        f.sel = next.id;
        f.only = next.msl || null;
        f.lock = null;
        this.hud.alert(`${next.label} selected`);
        changed = true;
      }
    }
    if (changed) this.paintStores();
  }

  /** The release selector on the glass, and the release key named for what it is on. */
  paintStores() {
    const f = this.flight;
    if (!f || (f.heavy && !f.hog)) return;
    const s = stationOf(f.stores, f.sel);
    this.hud.setStores(f.stores, f.sel, f.salvo, f.loadName || '');
    if (!s) this.hud.setArmament(null);
    else {
      const K = STORE_KIND[s.kind];
      this.hud.setArmament(`${K.release} ${s.kind === 'missile' ? s.label : K.label}`, s.n <= 0);
    }
  }

  /**
   * Go down to the bomb bay, or come back up out of it.
   *
   * The camera goes under her and looks down and ahead at the sea she is
   * crossing, and the crosshair is put on the point a stick let go now would
   * land on -- forward of her by as far as the bombs travel while they fall.
   * She is still flown from down here: drag and she comes round, and the
   * crosshair walks across the sea with her.
   */
  openBombSight() {
    const f = this.flight;
    if (!f || !f.heavy) return;
    this.turret = null;
    this.hud.setAirGun(null);
    this.bombSight = { id: f.id, away: false, t: 0 };
    this.hud.setArmament('RELEASE');
    audio.click();
  }

  closeBombSight() {
    if (!this.bombSight) return;
    this.bombSight = null;
    this.hud.placeBombSight(null);
    if (this.flight && this.flight.heavy && !this.flight.jet) this.hud.setArmament('BOMBS');
  }

  /**
   * Where a stick let go now would land, and how high she is above it.
   *
   * The same throw the simulation gives the bombs: her cruising speed off her
   * datasheet, carried forward for as long as they take to fall to the sea.
   */
  bombImpact(f) {
    const p = f.pilot;
    const spec = BOMBERS[f.kind] || BOMBERS.lancaster;
    const fwd = bombThrow(Math.max(0, p.y), spec.cruise * 0.44704);
    return { x: p.x + Math.sin(p.heading) * fwd, y: 0, z: p.z + Math.cos(p.heading) * fwd };
  }

  /** Hand her back to the autopilot and go back to the bridge. */
  /**
   * What an aeroplane flown by hand is tested against ashore, substep by
   * substep: the ground as it is drawn and every building standing on it.
   * The sea is the pilot's own business (see Pilot.substep).
   */
  solidLine() {
    const w = this.scene?.world || this.world;
    if (!w || (!(w.islands || []).length && !(w.land || []).length)) return null;
    return (ax, ay, az, bx, by, bz) => solidHit(w, ax, ay, az, bx, by, bz, 2);
  }

  /**
   * Down out of her cockpit and into the body of her, on foot.
   *
   * The heavy being flown -- or the one being watched -- is handed to her own
   * crew, as leaving the cockpit always does, and the man goes aft of the
   * flight deck: she flies on in her formation with him aboard, drawn whole
   * round him (kitHeavy.js), her crew at their stations and her
   * gunners in their turrets. Stick or WASD walks him, the drag looks, I or
   * Escape takes him off her again.
   */
  enterCabin() {
    const id = this.flight?.heavy ? this.flight.id : this.watching?.kind === 'bomber' ? this.watching.id : null;
    if (id === null || id === undefined) return;
    const bm = (this.bombersNow || []).find((q) => q.i === id);
    if (!bm) return;
    const kind = bm.b || 'lancaster';
    // What is inside her is fetched when it is wanted; he goes aboard once it is in, if he is still with her.
    if (!insideReady(kind)) {
      loadInside(kind).then(() => {
        const still = this.flight?.heavy ? this.flight.id : this.watching?.kind === 'bomber' ? this.watching.id : null;
        if (still === id && !this.cabin && insideReady(kind)) this.enterCabin();
      }, () => {});
      return;
    }
    const g = heavyBomber(kind);
    const walk = g.userData.aboard?.(true);
    if (!walk) { this.hud.alert('There is no room to walk aboard her'); return; }
    if (this.flight) this.leaveFlight();
    if (this.man) this.leaveMan(true);
    this.watching = null;
    this.hud.setWatching(null);
    this.hud.setWatchBanner(null);
    this.freeCamera(false);
    if (this.hud.panel) this.hud.togglePanel(this.hud.panel);
    const sc = this.scene.heavies.scene;
    g.rotation.order = 'YXZ';
    sc.add(g);
    const lamp = new THREE.PointLight(0xffdcae, 7, 9, 1.4);
    g.add(lamp);
    const crew = [];
    g.traverse((o) => { if (o.userData.airman) crew.push(o); });
    this.cabin = {
      id, kind, g, walk, lamp, crew, gore: new Gore(g, walk), seen: true, missed: 0,
      w: { x: walk.start[0], z: walk.start[2], y: walk.start[1] + 1.6, yaw: 0, pitch: -0.05, bob: 0 },
    };
    this.hud.setHumanSight({ where: `Aboard the ${BOMBERS[kind]?.name || 'bomber'}` });
    this.hud.alert(this.input?.touch ? 'Left side walks, right side looks' : 'WASD to walk, drag to look, I to leave');
    audio.click();
  }

  /** Off her again: back to watching her from outside. */
  leaveCabin(why = null) {
    const c = this.cabin;
    if (!c) return;
    this.cabin = null;
    c.gore.dispose();
    c.g.parent?.remove(c.g);
    this.hud.setHumanSight(null);
    this.input.orbiting = false;
    const cam = this.scene.camera;
    cam.near = 2;
    cam.updateProjectionMatrix();
    if (why) this.hud.alert(why);
    else if ((this.bombersNow || []).some((q) => q.i === c.id)) {
      const bm = this.bombersNow.find((q) => q.i === c.id);
      this.watching = { kind: 'bomber', id: c.id, name: `${bm.n} ${BOMBERS[bm.b]?.name || 'bombers'}` };
      this.hud.setWatching(this.watching);
      this.hud.setWatchBanner(this.watching, this.watchPov);
    }
    audio.click();
  }

  /**
   * The bay of the machine he is aboard, as her formation's is drawn: her
   * doors opening under him on the run, and her bombs going off their
   * crutches one by one.
   */
  cabinBay(trim, st) {
    const g = this.cabin && this.cabin.g;
    if (!g) return;
    const open = trim ? trim.bay || 0 : 0;
    for (const d of g.userData.parts || []) if (d.node && d.open) d.node.rotation.z = d.open * open;
    const rack = g.userData.rack || [];
    if (g.userData.rackKind === 'stick') {
      const left = trim && trim.rack ? (trim.rack[st] ?? 0) / 100 : 1;
      const hung = rack.length - Math.ceil(rack.length * (1 - left) - 1e-6);
      rack.forEach((cr, k) => { cr.visible = k < hung; });
    } else if (!g.userData.rackKind && rack.length && trim) {
      // A B-29's one weapon, in the leading machine, which is the one he is in.
      rack[0].visible = !!trim.bomb;
    }
  }

  /** Where the machine he is aboard is this frame, and her airscrews turning. */
  placeCabin(x, y, z, h, bank, pitch, dt) {
    const g = this.cabin.g;
    g.position.set(x, y, z);
    g.rotation.set(-pitch, h, -bank, 'YXZ');
    for (const hub of g.userData.props || []) hub.rotation.z += dt * 22;
  }

  /** One frame aboard: his head off the drag, his feet off the stick and the keys, her crew at work. */
  stepCabin(dt) {
    const c = this.cabin;
    const look = this.input.takeMouse();
    c.w.yaw = wrapAngle(c.w.yaw - look.x);
    c.w.pitch = clamp(c.w.pitch - look.y, -1.3, 1.3);
    const k = this.input;
    const key = (...q) => (q.some((x) => k.down(x)) ? 1 : 0);
    const st = this.hud.stick || { x: 0, y: 0 };
    walkStep(c.w, c.walk, {
      fwd: clamp(key('KeyW', 'ArrowUp') - key('KeyS', 'ArrowDown') + st.y, -1, 1),
      side: clamp(key('KeyD', 'ArrowRight') - key('KeyA', 'ArrowLeft') + st.x, -1, 1),
      run: !!key('ShiftLeft', 'ShiftRight') || Math.hypot(st.x, st.y) > 0.96,
    }, dt);
    for (const m of c.crew) m.userData.update(dt);
    c.gore.update(dt);
  }

  /**
   * A turret of hers shot out with him aboard: the gunner in it is hit --
   * killed, as often as not, and now and then blown apart.
   */
  cabinHit(k) {
    const c = this.cabin;
    const t = (c.g.userData.turrets || [])[k];
    if (!t) return;
    let man = null;
    t.ring.traverse((o) => { if (o.userData.airman) man = o; });
    if (!man || !man.userData.alive) return;
    man.updateMatrixWorld(true);
    const at = new THREE.Vector3().setFromMatrixPosition(man.matrixWorld);
    // Somewhere about him, and from any side.
    const r = Math.random(), a = Math.random() * 6.283;
    man.userData.hit(at.add(new THREE.Vector3(Math.sin(a) * 0.4, 0.05 + Math.random() * 0.75, Math.cos(a) * 0.4)), r < 0.25 ? 0.7 : r < 0.8 ? 1.8 : 4, c.gore);
  }

  /**
   * A round into the machine he is aboard, by one of her crew below decks: it wounds him, on
   * the side it came in. Her pilots' and her gunners' fates are the battle's to say.
   */
  cabinRound(ev) {
    const c = this.cabin, at = new THREE.Vector3(ev.x, ev.y, ev.z), p = new THREE.Vector3();
    let man = null, best = 1.3;
    for (const m of c.crew) {
      if (m.userData.pose === 'pilot' || (c.g.userData.turrets || []).some((t) => { let in_ = false; t.ring.traverse((o) => { in_ ||= o === m; }); return in_; })) continue;
      const d = m.getWorldPosition(p).distanceTo(at);
      if (d < best) { best = d; man = m; }
    }
    if (!man || Math.random() > 0.5) return;
    man.userData.hit(at, 0.35 + Math.random() * 0.3, c.gore);
  }

  leaveFlight(lost = false, crashed = false) {
    if (!this.flight) return;
    // `land` gives her back to the autopilot and drops the claim on her, so
    // somebody else can take her afterwards. A heavy has no deck to land on
    // and is handed back to her own navigator instead, which is the same
    // thing said differently. One flown into the sea is not given back: the
    // simulation has her at the waterline and puts her in on its next tick.
    if (!(crashed && !this.flight.heavy)) {
      this.net.send({ t: this.flight.heavy ? 'landb' : 'land', i: this.flight.id });
    }
    const heavy = this.flight.heavy;
    this.closeBombSight();
    this.hud.placeBombSight(null);
    this.hud.placeLock(null);
    this.hud.setFlyMissiles(false);
    this.hud.setChaff(null);
    this.flight = null;
    this.turret = null;
    this.hud.setAirGun(null);
    this.closeGunSight();
    this.hud.setCockpit(false);
    this.hud.setWalkAboard(false);
    if (lost) this.hud.alert(heavy ? 'The squadron is gone' : 'Aircraft down');
  }

  /**
   * Her dive brakes, out or in: on the DIVE BRAKES key and on X. Out, she
   * settles at a speed she can aim at and pull out from; a type without them
   * has no key, and the key does nothing.
   */
  toggleBrakes() {
    const f = this.flight;
    if (!f || f.heavy || f.orphan || !f.pilot.a.brake) return;
    f.pilot.brakeCmd = !f.pilot.brakeCmd;
    this.hud.setBrakes(true, f.pilot.brakeCmd);
    audio.click();
  }

  /**
   * The hover hold: she stops where she is and hangs there. Off again on this
   * same key, or by moving the throttle (see stepFlight).
   */
  toggleHover() {
    const f = this.flight;
    if (!f || f.heavy || f.orphan || !hovers(f.pilot.a)) return;
    const on = f.pilot.setHover(!f.pilot.hover);
    f.hoverThr = this.hud.fly ? this.hud.fly.throttle : null;
    this.hud.setHover(true, on);
    if (on) this.hud.alert('Hover hold, move the throttle to fly on');
    audio.click();
  }

  /**
   * Fly her for one frame.
   *
   * The stick and the throttle come off the cockpit; the aeroplane comes off
   * the flight model in aero.js, which is a wing and an engine rather than a
   * cursor. Where she ends up is sent to the simulation a few times a second
   * -- often enough that the flight the plot shows is the one under the
   * player, sparing enough that it is not a message a frame.
   */
  stepFlight(dt, sdt = dt) {
    const f = this.flight;
    if (!f) return;
    // A captured mouse flies her, as a drag does (see the stick below); a
    // turret's own camera takes it instead.
    const mouse = this.turret || this.gsSight ? null : this.input.takeMouse?.();
    const mouseAim = this.input.locked ? mouse : null;
    const snap = this.snapshots[this.snapshots.length - 1];
    const pl = f.heavy
      ? snap && (snap.bombers || []).find((q) => q.i === f.id)
      : snap && (snap.planes || []).find((q) => q.i === f.id);
    // She is gone off the wire: shot down, rammed, out of fuel, or her
    // squadron was released under her.
    //
    // This is not where the pilot gets out. Being killed in the simulation and
    // arriving in the sea are two different moments, and the second one is the
    // one a pilot lives through -- so the cockpit stays where it is and the
    // aeroplane under him becomes a falling one. He rides her down and leaves
    // when she hits the water or blows up, which is the only way out of an
    // aeroplane there has ever been.
    if (!pl) {
      if (!f.orphan) {
        f.orphan = true;
        f.orphanAt = 0;
        this.hud.alert('Going down');
        // What broke when she was hit, off where the rounds were going in --
        // a wing at the root, or her tail -- thrown off her where she is.
        if (!f.heavy) {
          const had = f.cut || 0;
          f.cut = breakCut('shot', f.holes, f.id || 1, had);
          const groups = piecesOf(f.cut, had);
          if (groups.length) {
            const fp = f.pilot;
            const m = new THREE.Matrix4().compose(
              new THREE.Vector3(fp.x, fp.y, fp.z), attitudeOf(fp), new THREE.Vector3(1, 1, 1));
            const n = pathOf(fp);
            this.pieces.spawn(this.scene.flights, f.kind, groups, m,
              { x: n.x * fp.v, y: n.y * fp.v, z: n.z * fp.v }, { seed: f.id || 1 });
            this.hud.alert((f.cut & CUT.tail) ? 'Tail shot away' : 'Wing shot away');
          }
        }
      }
      f.orphanAt += dt;
      // Nothing is driving her any more. Power off, and enough nose-down bias
      // that she comes down rather than gliding to the horizon: this is a
      // machine that has been shot out of the sky, not one being ditched.
      f.pilot.throttle = 0;
      if (f.pilot.pitch > -0.22) f.pilot.pitch -= dt * 0.25;
      // A wing gone is a spin toward the side it went from, and nothing the
      // stick can do about it; a tail gone is a machine with nothing to hold
      // her nose up.
      const fc = f.cut || 0;
      if (fc & (CUT.wingInL | CUT.wingInR)) {
        f.pilot.stickRoll = (fc & CUT.wingInL) ? -1 : 1;
        f.pilot.stickPitch = 0.4;
      } else if (fc & CUT.tail) {
        f.pilot.stickPitch = -0.3;
        f.pilot.stickRoll = 0.25;
      } else {
        f.pilot.stickRoll = 0;
        f.pilot.stickPitch = 0;
      }
      f.pilot.stickYaw = 0;
      f.propTurn = ((f.propTurn || 0) + dt * 4) % (Math.PI * 2);
      // The one backstop. If she has been falling for three minutes and has
      // still not arrived, something is wrong with her and the pilot is not
      // spending the rest of the battle in her.
      if (f.orphanAt > 180) { this.leaveFlight(true); return; }
      const sea = this.scene.ocean.heightAt(f.pilot.x, f.pilot.z);
      f.pilot.gale = galeOf(this.world, this.renderST ?? this.time);
      f.pilot.step(dt, sea, this.solidLine?.());
      if (!f.pilot.alive) {
        // The sea, or the hill or the roof she came down on. She goes in
        // where she went in.
        const fx = this.scene.effects;
        if (f.pilot.struck) fx.explosion(f.pilot.x, f.pilot.y + 2, f.pilot.z, 1.2);
        else fx.splash(f.pilot.x, f.pilot.z, 90);
        fx.debris(f.pilot.x, Math.max(2, f.pilot.y), f.pilot.z, 10);
        this.leaveFlight(true);
      }
      return;
    }
    f.orphan = false;
    // How she has been knocked about, part by part, for her own damage board.
    if (pl.dm) f.dm = pl.dm;
    // And where she has been shot through, so an aeroplane the player rides
    // down goes down with the holes that put her there in her.
    f.holes = unpackHoles(pl.hl);
    // And the end of a wing shot off by them, which she flies on without.
    if (!f.heavy) {
      const was = f.cut || 0;
      f.cut = was | ((f.dm && f.dm[9]) || 0);
      const groups = piecesOf(f.cut, was);
      if (groups.length) {
        const fp = f.pilot;
        const m = new THREE.Matrix4().compose(
          new THREE.Vector3(fp.x, fp.y, fp.z), attitudeOf(fp), new THREE.Vector3(1, 1, 1));
        const n = pathOf(fp);
        this.pieces.spawn(this.scene.flights, f.kind, groups, m,
          { x: n.x * fp.v, y: n.y * fp.v, z: n.z * fp.v }, { seed: f.id || 1 });
        const lost = f.cut & ~was;
        this.hud.alert(lost & (CUT.tailL | CUT.tailR) ? 'Tailplane shot away, she turns badly' : 'Wing shot away');
      }
    }
    // And how many of her are left in the air beside you.
    if (f.heavy) {
      f.count = Math.max(1, pl.n || 1);
      // Her gun positions that have been shot out. The one he is sitting in
      // going is said out loud and puts him back in the pilot's seat.
      const tg = pl.tg || 0;
      if (tg !== (f.tg || 0)) {
        f.tg = tg;
        f.gunsOut = postsOut(f.kind, tg);
        this.hud.setAirGunsOut(f.gunsOut);
        if (this.turret && f.gunsOut.includes(this.turret.name)) {
          this.hud.alert(`The ${TURRET_NAME[this.turret.name] || this.turret.name} turret is knocked out`);
          this.turret = null;
          this.hud.setAirGun(null);
        }
      }
      const left = pl.ld || 0;
      if (left !== f.loads) {
        // A load has gone. The pilot is told once, and the key comes back
        // alive only if there is another run in her.
        if (left < f.loads && f.load?.cannon) {
          this.hud.alert(left > 0 ? `Guns firing, ${left} ${left === 1 ? 'burst' : 'bursts'} left` : 'Guns firing, last of her rounds');
        } else if (left < f.loads) this.hud.alert(left > 0 ? 'Sticks away, one load left' : 'Sticks away');
        // The aimer stays at the bay long enough to see where they went, and
        // then the view comes back up to the cockpit by itself.
        if (left < f.loads && this.bombSight && !f.load?.cannon) {
          this.bombSight.away = true;
          this.bombSight.t = Math.sqrt((2 * Math.max(50, f.pilot.y)) / 9.81) + 3;
        }
        f.loads = left;
      }
      f.armed = left > 0;
      // An A-10's pylons, off the same wire.
      if (f.hog) this.syncStores(pl);
    }
    // What is left on her rack, off the simulation. The moment it says she is
    // empty and she was not before, her ordnance is away and the pilot is told
    // so -- which is the one word in the cockpit that has to be true.
    // A heavy's `d` is her bay doors standing open on the run, which is the
    // start of the drop and not the end of it: what tells her pilot the stick
    // has gone is her load count coming down, above.
    f.asked = Math.max(0, f.asked - dt);
    if (this.bombSight && this.bombSight.away) {
      this.bombSight.t -= dt;
      if (this.bombSight.t <= 0) this.closeBombSight();
    }

    const stick = this.hud.fly || { throttle: 1, aimX: 0, aimY: 0 };
    // The mouse with the pointer captured -- a captain who was laying her guns
    // when he took her -- is the view she flies after, the same as a drag
    // across the glass, put back into the screen pixels steerAim turns into an
    // angle (the sensitivity in Options stays in it). It is taken every frame
    // either way, so nothing piles up to swing the ship's camera round when
    // the pilot comes home; a drag with the cursor free comes in through the
    // cockpit's own pointer events, and is not counted twice.
    if (mouseAim && (mouseAim.x || mouseAim.y)) {
      stick.aimX += mouseAim.x / 0.0016;
      stick.aimY += mouseAim.y / 0.0016;
    }
    const p = f.pilot;
    const keys = this.input;
    // Every manoeuvre is the pilot's own. There are no set pieces: the view
    // goes wherever it is dragged -- up and over the top, round behind her,
    // down past the vertical -- and she is flown after it, so a loop is the
    // view dragged up and over, an Immelmann is the same rolled out at the
    // top, a split-S is the view dragged down behind her, and a break is the
    // view swung hard round.
    // Except while a spin has her: then the view rides with her, so when it
    // is over she flies on from wherever it left her rather than hauling
    // round onto a mark left behind when it started. A drag across the glass
    // meanwhile is not saved up to throw at her after.
    if (p.depart > 0) {
      this.aimAtNose(f, p, dt);
      stick.aimX = 0;
      stick.aimY = 0;
    } else this.steerAim(f, stick, dt);
    this.freeLook?.(f, stick, dt);
    // The instructor works the stick, the ailerons and the rudder to put her
    // nose on the marker.
    instruct(p, this.flyAim(f, p));
    // A machine pulled past what she can fly departs, and spins until she is
    // the pilot's again.
    if (p.depart > 0 && !f.spun) {
      f.spun = true;
      this.hud.alert('She has departed, spinning');
    } else if (!(p.depart > 0)) f.spun = false;
    // And the ailerons under the pilot's own hand: Q and E roll her for as
    // long as they are held, which is an aileron roll, a barrel roll with the
    // view pulled up as well, or simply flying her on her back.
    const handRoll = p.depart > 0 ? 0 : (keys.down('KeyE') ? 1 : 0) - (keys.down('KeyQ') ? 1 : 0);
    // On her rotor Q and E are the pedals: her nose round on the spot.
    if (handRoll && p.rotorBorne?.()) {
      p.stickYaw = handRoll;
    } else if (handRoll) {
      p.stickRoll = handRoll;
      p.stickYaw = 0;
      p.stickPitch = Math.max(p.stickPitch, 0.08 * Math.cos(p.bank));
    }
    // What a shot-about aeroplane can still be made to do. An engine at half
    // will not hold full power, a wing panel shot through will not be hauled
    // round, and a machine with one wing worse than the other flies one wing
    // low whatever the stick is doing. The simulation has been keeping this
    // per part since the flak became real; the pilot now feels it.
    const wear = this.flyWear(f);
    p.stickPitch *= wear.turn;
    p.stickRoll = p.stickRoll * wear.turn + wear.pull;
    p.stickYaw *= wear.turn;
    // The keys, for a desk: W and S open and close her up, as they do a ship.
    if (keys.down('KeyW') || keys.down('ShiftLeft')) this.hud.setThrottle(stick.throttle + dt * 0.6);
    if (keys.down('KeyS') || keys.down('ControlLeft')) this.hud.setThrottle(stick.throttle - dt * 0.6);
    // The hover hold lets go the moment the throttle is moved, by thumb or key.
    if (p.hover && stick.throttle !== f.hoverThr) {
      p.setHover(false);
      this.hud.setHover(true, false);
    }
    p.throttle = stick.throttle * wear.speed;
    const sea = this.scene.ocean.heightAt(p.x, p.z);
    p.gale = galeOf(this.world, this.renderST ?? this.time);
    // Flown in steps no longer than a frame at life speed, so a battle run fast
    // flies her further each frame without flying her any less carefully.
    {
      const n = Math.max(1, Math.ceil(sdt / Math.max(1e-4, dt) - 1e-6));
      const solid = this.solidLine?.();
      for (let i = 0; i < n && p.alive; i++) p.step(sdt / n, sea, solid);
    }
    if (!p.alive) {
      // She has gone into the sea, or into a ship at her waterline, or into
      // a hillside or a house. The simulation is told where -- at the
      // waterline, or at the very point of the hill or the roof she met --
      // so it can put her into whatever is there, and she is not handed back
      // to the autopilot, which would fly her out of it again.
      const into = p.struck;
      if (f.heavy) {
        this.net.send({
          t: 'flyb', i: f.id,
          x: Math.round(p.x), z: Math.round(p.z), h: Math.round(p.heading * 1000) / 1000,
          y: into ? Math.round(p.y * 10) / 10 : 20,
        });
      } else {
        this.net.send({
          t: 'fly', i: f.id,
          x: Math.round(p.x * 10) / 10, z: Math.round(p.z * 10) / 10, h: Math.round(p.heading * 1000) / 1000,
          y: into ? Math.round((p.y - 0.5) * 10) / 10 : -1,
          p: Math.round((p.pitch || 0) * 1000) / 1000, v: Math.round(p.v),
          // Broken up on the water: the simulation does not get to decide
          // she alighted after all.
          cr: 1,
        });
      }
      // A seaplane that could have put down here, and was put down wrong.
      if (p.fault) {
        this.hud.alert(SEA_FAULT[p.fault] || 'Crashed on alighting');
        this.hud.ribbon((SEA_FAULT[p.fault] || 'Crashed on alighting').toUpperCase(), 'cit');
      }
      this.leaveFlight(true, true);
      return;
    }

    // The guns: held down, reported in bursts rather than per frame. The
    // tracer is drawn here rather than off the wire coming back, because a
    // pilot pressing the trigger has to see it leave the wing now.
    // Either trigger, or the space bar or the left mouse key at a desk.
    // A belt being changed: the guns are dead until it is in.
    if (f.reload > 0) {
      f.reload -= dt;
      if (f.reload <= 0) { f.reload = 0; f.ammo = f.belt; this.hud.alert('Guns reloaded'); }
    }
    const firing = (stick.firing || keys.down('Space'))
      && (!!this.turret || (f.ammo > 0 && !(f.reload > 0)));
    f.firingNow = firing && !this.turret && (!f.heavy || !!f.jet);
    f.gunnerNow = firing && !!this.turret;
    if (firing) {
      if (!this.turret && Number.isFinite(f.ammo)) {
        f.ammo = Math.max(0, f.ammo - ((f.rpm || GUN_RPM) / 60) * f.guns_n * sdt);
        // Shot out: a fresh belt, which takes a moment to put in.
        if (f.ammo <= 0 && Number.isFinite(f.belt)) {
          f.reload = RELOAD_S;
          this.hud.alert('Reloading');
        }
      }
      f.guns += sdt;
      f.tracer -= sdt;
      if (f.tracer <= 0) {
        f.tracer = 0.1;
        // Out of the turret he is sitting in, when he is sitting in one, and
        // out of her wings when he is not. A heavy has no forward guns worth
        // the name: her whole armament is the turrets, and a trigger pressed
        // from the pilot's seat of one does nothing, which is correct.
        if (this.turret) this.turretGuns(this.turretCal(f));
        // A jet's are her own to draw too: the burst off the wire is not
        // drawn for the aeroplane being flown (see 'airGuns').
        else if (!f.heavy || f.jet) this.wingGuns(f, p);
      }
      if (f.guns > 0.15) {
        if (f.heavy) {
          // A jet's guns are in her nose, and the trigger is hers: they go
          // while it is held (the tracers come back off the wire).
          if (!this.turret && f.jet) {
            this.net.send({ t: 'gunj', i: f.id });
          } else if (this.turret) {
            const t = this.turret;
            this.net.send({
              t: 'gunb', i: f.id, n: t.name,
              y: Math.round(t.yaw * 1000) / 1000,
              p: Math.round(t.pitch * 1000) / 1000,
              a: Math.round(((t.spec.arc ?? 180) * Math.PI) / 180 * 1000) / 1000,
              dt: Math.round(f.guns * 100) / 100,
            });
          }
        } else if (this.turret) {
          // The back seat's gun, not the pilot's.
          this.sendRearGun(this.turret, f.guns);
        } else {
          this.net.send({ t: 'gun', i: f.id, dt: Math.round(f.guns * 100) / 100 });
        }
        f.guns = 0;
      }
    } else { f.guns = 0; f.tracer = 0; }

    // The sight goes red when there is something under it, which is the whole
    // use of a fixed ring: it says when the aeroplane is pointed at the thing
    // rather than near it.
    this.hud.setSightHot(this.sightOn(f, p, snap));
    this.hud.setAmmo(f.ammo, this.turret ? 0 : f.reload);
    // Her missiles: what is on her rails, off the wire, and her seeker.
    if (!f.heavy) {
      if (f.rackHeld > 0) f.rackHeld -= dt;
      else if (pl) f.rack = pl.rk ? { ...pl.rk } : null;
      stepLock(this, f, p, dt);
      this.hud.setFlyMissiles(hasRack(f.rack) || !!f.rackSeen, rackLabel(f.rack));
      if (hasRack(f.rack)) f.rackSeen = true;
      if (f.chaffHeld > 0) f.chaffHeld -= dt;
      else if (pl) f.chaff = Number.isFinite(pl.cf) ? pl.cf : null;
      this.hud.setChaff(f.chaff);
      // Her release selector, off the same wire.
      this.syncStores(pl);
    } else if (f.hog && !this.turret) {
      // An A-10's seeker: her Mavericks are her rack.
      f.rack = { agm65: Math.max(0, (pl && Array.isArray(pl.st) ? pl.st[0] : 0)) };
      f.only = 'agm65';
      stepLock(this, f, p, dt);
      this.hud.setFlyMissiles(true, rackLabel(f.rack));
    } else if (f.load?.alcm && !this.turret) {
      // A B-52's seeker: her cruise missiles are her rack.
      f.rack = { agm86: Math.max(0, (pl && pl.ld) || 0) };
      f.flat = true;
      stepLock(this, f, p, dt);
      this.hud.setFlyMissiles(true, rackLabel(f.rack));
    }

    // Down on the water, or off it again: the pilot is told what he can do.
    if (!f.heavy && p.afloat !== !!f.wasAfloat) {
      if (p.afloat) {
        this.hud.alert('Down on the water, taxi alongside a ship with a crane and stop there for 5 seconds to be hoisted in, or open up and pull back to take off');
        this.hud.ribbon('ON THE WATER, STOP ALONGSIDE A CRANE SHIP');
        this.hud.ribbon('OPEN UP AND PULL BACK TO TAKE OFF', 'miss');
      } else if (f.wasAfloat !== undefined) {
        this.hud.alert('Off the water');
        this.hud.ribbon('AIRBORNE');
      }
      f.wasAfloat = p.afloat;
    }
    // Stopped alongside under a crane: how long until it is swung out to her.
    const cw = !f.heavy && p.afloat && pl && Number.isFinite(pl.cw) ? pl.cw : null;
    if (cw !== f.craneWait) {
      if (cw !== null && cw > 0) this.hud.ribbon(`ALONGSIDE, HOLD HER THERE, CRANE IN ${cw}s`);
      f.craneWait = cw;
    }
    f.sent -= dt;
    if (f.sent <= 0) {
      f.sent = 0.1;
      // The moment of the battle this screen is drawing everybody else at:
      // the simulation tests his rounds against them where he sees them.
      const vt = Number.isFinite(this.renderST) ? Math.round(this.renderST * 1000) / 1000 : undefined;
      this.net.send(f.heavy ? {
        t: 'flyb', i: f.id, vt,
        x: Math.round(p.x), z: Math.round(p.z), h: Math.round(p.heading * 1000) / 1000,
        y: Math.round(p.y * 10) / 10,
        // How hard she is turning, so that everybody else's screen banks the
        // formation the way the pilot has her. `tn` and not `t`, because `t`
        // is the name of the message.
        tn: Math.round(Math.sin(p.bank) * 1000) / 1000,
        // Where her nose is: a jet's guns go down it.
        pt: f.load?.cannon ? Math.round((p.attitude || 0) * 1000) / 1000 : undefined,
      } : {
        t: 'fly', i: f.id, vt,
        x: Math.round(p.x), z: Math.round(p.z), h: Math.round(p.heading * 1000) / 1000,
        // How high she is and which way her nose is pointed in the vertical.
        // Both are the pilot's, not the autopilot's, and the simulation needs
        // them: her height decides whether she has flown into anything, and
        // her pitch is half of where her guns are pointing.
        y: Math.round(p.y * 10) / 10, p: Math.round((p.pitch || 0) * 1000) / 1000,
        // And where her guns are actually laid in the vertical, which is her
        // nose rather than her flight path -- the server sends the rounds down
        // it -- and how fast she is going, which they go out at on top of
        // their own muzzle velocity.
        gp: Math.round((p.attitude || 0) * 1000) / 1000,
        v: Math.round(p.v),
        // And her bank, all the way round, so a roll is seen to be a roll.
        bk: Math.round((p.bank || 0) * 1000) / 1000,
        // And her nose thrown off her path past the stall (a cobra, a bell).
        ps: Math.abs(p.ps || 0) > 0.01 ? Math.round(p.ps * 1000) / 1000 : undefined,
        // And how far her dive brakes are out, which the simulation steadies
        // her aim by and everybody else's screen draws on her wings.
        br: p.brakes > 0 ? Math.round(p.brakes * 100) / 100 : undefined,
        // Sitting on the water, by her own cockpit's account (see flyPlane).
        fl: p.afloat ? 1 : undefined,
      });
    }
    this.hud.paintCockpit({ v: p.v, y: p.y, g: p.g, stall: p.stall, grey: this.turret ? 0 : p.grey,
      armed: f.heavy ? f.armed : (stationOf(f.stores, f.sel)?.n || 0) > 0 });
    // Her condition, on the board along the bottom and on the line under it.
    if (this.planeBoard) this.planeBoard.update(f.dm, dt);
    this.hud.paintFlightDamage(f.dm, PART_ORDER.map((k) => PART_NAME[k]));
  }

  /**
   * Move the marker: the thumb's travel since last frame, turned into an angle.
   *
   * Left is left and up is up. A drag the height of the screen swings the
   * view about one and a half times its own field of view, which is quick
   * enough to get round onto something behind her in one sweep and fine
   * enough to lay the ring on a fighter at four hundred metres -- and since
   * it goes as the field of view, it gets finer still with the glass up.
   *
   * At a desk the arrow keys walk it about as well.
   */
  steerAim(f, stick, dt) {
    // Sitting in one of her turrets the drag is the gunner's head, and the
    // aeroplane holds whatever she was last pointed at.
    if (this.turret) { stick.aimX = 0; stick.aimY = 0; return; }
    // At a gunship's sight the drag lays her guns, and she flies her orbit
    // round the point they are laid on: in on a tangent, then round it with
    // it off her port wing, as her own crew would fly her.
    if (this.gsSight && this.gsSight.id === f.id) {
      // The drag across the flying screen is the sight's, in the same
      // measure the mouse is (see Input), for gunSightCamera to take.
      const sens = getSettings().sensitivity;
      const g = this.gsDrag || (this.gsDrag = { x: 0, y: 0 });
      g.x += stick.aimX * 0.0016 * sens;
      g.y += stick.aimY * 0.0016 * sens;
      stick.aimX = 0;
      stick.aimY = 0;
      const c = this.gsSight.centre;
      if (!c) return;
      const p = f.pilot;
      const R = BOMBERS[f.kind]?.gunship?.orbit || 1300;
      const d = Math.hypot(c.x - p.x, c.z - p.z);
      const to = Math.atan2(c.x - p.x, c.z - p.z);
      const want = d > R * 1.35 ? to - Math.asin(Math.min(1, R / d))
        : to - Math.PI / 2 + clamp(((d - R) / R) * 1.8, -0.9, 0.9);
      Object.assign(f.aimF, { x: Math.sin(want), y: 0, z: Math.cos(want) });
      Object.assign(f.aimU, { x: 0, y: 1, z: 0 });
      return;
    }
    const cam = this.scene.camera;
    const fov = ((cam && cam.fov) || 62) * Math.PI / 180;
    const k = (fov * 1.5) / Math.max(320, window.innerHeight || 720);
    const keys = this.input;
    const kx = (keys.down('ArrowRight') || keys.down('KeyD') ? 1 : 0)
      - (keys.down('ArrowLeft') || keys.down('KeyA') ? 1 : 0);
    const ky = (keys.down('ArrowUp') ? 1 : 0) - (keys.down('ArrowDown') ? 1 : 0);
    // Screen right is falling heading in this world, so a drag to the right
    // turns the view that way; up raises it -- about the view's own axes, so
    // a drag up keeps going up through the vertical and over the top.
    const yaw = -stick.aimX * k - kx * 1.2 * dt;
    // Held, the keys swing it round fast enough to loop her.
    const pitch = -stick.aimY * k + ky * 1.8 * dt;
    stick.aimX = 0;
    stick.aimY = 0;
    const F = f.aimF;
    const U = f.aimU;
    // A heavy is not looped: her marker stops short of the vertical.
    const lim = f.heavy && !f.jet ? Math.sin(0.6) : 2;
    if (pitch) {
      const c = Math.cos(pitch), sn = Math.sin(pitch);
      const nf = { x: F.x * c + U.x * sn, y: F.y * c + U.y * sn, z: F.z * c + U.z * sn };
      if (Math.abs(nf.y) <= lim || Math.abs(nf.y) < Math.abs(F.y)) {
        const nu = { x: U.x * c - F.x * sn, y: U.y * c - F.y * sn, z: U.z * c - F.z * sn };
        Object.assign(F, nf);
        Object.assign(U, nu);
      }
    }
    if (yaw) {
      // Round the world's vertical while the view is the right way up, which
      // is what a drag sideways means; round its own when it is not.
      // Blended rather than switched, so there is no step in the way the
      // view swings as it comes over the top and back down.
      const kw = Math.max(0, Math.min(1, (U.y - 0.1) / 0.5));
      const ax = { x: U.x * (1 - kw), y: U.y * (1 - kw) + kw, z: U.z * (1 - kw) };
      norm3(ax);
      rotate(F, ax, yaw);
      rotate(U, ax, yaw);
    }
    this.levelAim(f, dt);
  }

  /**
   * Bring the view's horizon back level, gently.
   *
   * Over the top of a loop the view is upside down, and that is right while
   * she is going over: the sky is under her canopy. Once she is coming down
   * the other side it rolls itself back the right way up, which is what a
   * pilot's head does -- and nothing happens near the vertical, where "level"
   * has no meaning and trying to find it is what made the old view spin.
   */
  levelAim(f, dt) {
    const F = f.aimF;
    const U = f.aimU;
    norm3(F);
    // The level up for this direction: the world's vertical, square to it.
    const lv = { x: -F.x * F.y, y: 1 - F.y * F.y, z: -F.z * F.y };
    if (Math.hypot(lv.x, lv.y, lv.z) > 0.2) {
      norm3(lv);
      const rate = (1 - Math.abs(F.y)) * 2.4 * dt;
      // Turned about her line of sight, so the direction stays put.
      const sx = F.y * U.z - F.z * U.y, sy = F.z * U.x - F.x * U.z, sz = F.x * U.y - F.y * U.x;
      const ang = Math.atan2(sx * lv.x + sy * lv.y + sz * lv.z, U.x * lv.x + U.y * lv.y + U.z * lv.z);
      rotate(U, F, Math.max(-rate, Math.min(rate, ang)));
    }
    // And square, against creeping arithmetic.
    const d = U.x * F.x + U.y * F.y + U.z * F.z;
    U.x -= F.x * d; U.y -= F.y * d; U.z -= F.z * d;
    norm3(U);
    f.aimYaw = Math.atan2(F.x, F.z);
    f.aimPitch = Math.asin(clamp(F.y, -1, 1));
  }

  /**
   * The free camera: turned round her by a second finger, the right mouse key
   * or with C held, without touching where she is being flown. Let go and it
   * swings back behind her.
   */
  freeLook(f, stick, dt) {
    const cam = this.scene.camera;
    const fov = ((cam && cam.fov) || 62) * Math.PI / 180;
    const k = (fov * 1.6) / Math.max(320, window.innerHeight || 720);
    if (this.hud.fly) this.hud.fly.lookKey = this.input.down('KeyC');
    f.lookYaw = wrapAngle((f.lookYaw || 0) - (stick.lookX || 0) * k);
    f.lookPitch = clamp((f.lookPitch || 0) + (stick.lookY || 0) * k, -1.45, 1.45);
    stick.lookX = 0;
    stick.lookY = 0;
    if (!stick.looking) {
      const e = Math.pow(0.04, dt);
      f.lookYaw *= e;
      f.lookPitch *= e;
    }
  }

  /**
   * In a set piece the view rides with her: the marker goes to her nose, and
   * the way up goes round with her as she goes over -- carried, not reset, so
   * a loop is seen from outside the loop and a roll is the world turning.
   */
  aimAtNose(f, p, dt) {
    const n = pathOf(p);
    const F = f.aimF;
    const U = f.aimU;
    const k = 1 - Math.pow(0.0004, Math.min(0.1, dt));
    F.x += (n.x - F.x) * k; F.y += (n.y - F.y) * k; F.z += (n.z - F.z) * k;
    norm3(F);
    // Through a loop she takes the view's up with her, since that is the way
    // she is pulling; in a roll it is left alone and she rolls in the frame.
    // Only once she is actually pulling round: rolling her level first, or
    // onto her back for a split-S, is a roll, and the horizon stays put.
    const pulling = p.man && p.man.stage >= 1
      && (p.man.kind === 'loop' || p.man.kind === 'immelmann' || p.man.kind === 'splitS');
    if (pulling) {
      const u = upOf(p);
      U.x += (u.x - U.x) * k; U.y += (u.y - U.y) * k; U.z += (u.z - U.z) * k;
      const d = U.x * F.x + U.y * F.y + U.z * F.z;
      U.x -= F.x * d; U.y -= F.y * d; U.z -= F.z * d;
      norm3(U);
      f.aimYaw = Math.atan2(F.x, F.z);
      f.aimPitch = Math.asin(clamp(F.y, -1, 1));
    } else {
      this.levelAim(f, dt);
    }
  }

  /**
   * Throw a set piece: a roll, a loop, a reversal. `dir` is which way it
   * rolls; with none given it goes the way the marker is off her nose, which
   * is the way a pilot would roll to look at it.
   */
  flyMove(kind, dir = 0) {
    const f = this.flight;
    if (!f || this.turret) return;
    const p = f.pilot;
    // A thirty-tonne bomber is not rolled or looped.
    if (f.heavy) { this.hud.alert('She is far too big to throw about'); return; }
    if (!dir) {
      const u = upOf(p);
      const n = pathOf(p);
      const rx = n.y * u.z - n.z * u.y, ry = n.z * u.x - n.x * u.z, rz = n.x * u.y - n.y * u.x;
      const F = f.aimF;
      dir = (F.x * rx + F.y * ry + F.z * rz) > 0 ? -1 : 1;
    }
    if (p.rotorBorne?.()) { this.hud.alert('Not on her rotor'); return; }
    if (p.depart > 0) return;
    if (startManeuver(p, kind, dir)) {
      this.hud.flashMove?.(kind);
      audio.click();
    }
  }

  /**
   * Where the instructor is to fly her: the marker, wherever it is.
   *
   * There is no pulling her out over the water. A pilot who puts the marker
   * on the sea or on a ship's side goes into it -- which is how an aeroplane
   * is put into a ship -- and one who wants to pull out has to pull out.
   */
  flyAim(f, p) {
    // The camera stands behind and above her, so the line from her to the
    // marker is not quite the camera's: she is pointed at the point on the
    // camera's line where her guns meet, so the ring settles on the marker
    // rather than a degree under it. And it is her nose that is laid there,
    // not her flight path -- the angle her wing is working at is taken off.
    const F = f.aimF;
    const U = f.aimU;
    const rig = this.chaseRig(p);
    const tx = F.x * GUN_CONVERGE + U.x * rig.up;
    const ty = F.y * GUN_CONVERGE + U.y * rig.up;
    const tz = F.z * GUN_CONVERGE + U.z * rig.up;
    const len = Math.hypot(tx, ty, tz) || 1;
    const aoa = clamp(p.attitude - p.pitch, -0.3, 0.3);
    const a = f.aimVec || (f.aimVec = { x: 0, y: 0, z: 1 });
    // Her bore is her heading at her nose's attitude, so the angle of attack
    // comes off in the vertical.
    a.x = tx / len;
    a.y = ty / len - aoa;
    a.z = tz / len;
    norm3(a);
    return a;
  }

  /** How far behind and above her the chase camera stands. */
  chaseRig(p) {
    const span = (p.a && p.a.span) || 11;
    const zoom = this.hud.fly && this.hud.fly.zoom;
    // Close: about her own span and a half behind her, near enough that her
    // panel lines, her markings and every hole in her read, and far enough
    // that the whole of her -- wingtip to wingtip -- is in the picture.
    return { back: (5 + span * 1.05) * (zoom ? 1.25 : 1), up: 1.6 + span * 0.2 };
  }

  /**
   * The sights on the glass, put where they are in the picture.
   *
   * The marker is the view's own direction. The ring is where her guns are
   * laid -- down her nose, out to where the wing guns meet. And the lead is
   * the point the ring has to be on to hit the enemy aeroplane nearest the
   * ring: where she will be when the rounds get there, at her speed and on
   * her heading.
   */
  paintSights() {
    const f = this.flight;
    if (!f || !this.hud.placeSights) return;
    const cam = this.scene.camera;
    const W = window.innerWidth;
    const H = window.innerHeight;
    const v = this.sightVec || (this.sightVec = new THREE.Vector3());
    const project = (x, y, z) => {
      v.set(x, y, z).project(cam);
      if (v.z > 1 || v.z < -1) return null;
      return { x: (v.x * 0.5 + 0.5) * W, y: (-v.y * 0.5 + 0.5) * H };
    };
    const p = f.pilot;
    if (this.bombSight && this.shellCam && this.watching && this.watching.kind === 'shell') {
      this.hud.placeBombSight(null);
    } else if (this.bombSight) {
      const hit = this.bombImpact(f);
      const at = project(hit.x, hit.y, hit.z);
      const bs = this.bombSight;
      this.hud.placeBombSight(at, bs.away, bs.away ? 'BOMBS AWAY'
        : f.armed ? 'BOMB BAY, DROP AGAIN TO RELEASE' : 'BOMB BAY');
      this.hud.placeSights(null, null, null, false);
      return;
    }
    // The pipper: where her bombs would land if she let them go now, on any
    // aeroplane with bombs still on her -- a dive bomber, a B-25, a Hornet
    // on a multi-role load. Put it on the ship and press drop.
    const st = !f.heavy && !this.turret ? stationOf(f.stores, f.sel) : null;
    if (st && st.n > 0 && (st.kind === 'bombs' || st.kind === 'rockets')) {
      const w = this.scene?.world || this.world;
      const ground = (x, z) => (w ? groundHeight(w, x, z) : 0);
      // Rockets go down her nose, bombs fall off her flight path.
      const rockets = st.kind === 'rockets';
      const hit = rockets ? rocketPipper(p, ground) : bombPipper(p, ground);
      const at = hit ? project(hit.x, hit.y, hit.z) : null;
      this.hud.placeBombSight(at, false, at
        ? `${rockets ? 'ROCKET' : 'BOMB'} PIPPER · ${hit.t.toFixed(1)} s · ${rockets ? 'FIRE' : 'DROP'} TO RELEASE` : '');
    } else this.hud.placeBombSight(null);
    const aim = this.turret ? null : project(
      cam.position.x + f.aimF.x * 2000,
      cam.position.y + f.aimF.y * 2000,
      cam.position.z + f.aimF.z * 2000,
    );
    // A heavy's pilot has no forward guns: the ring is for a turret gunner,
    // and he has his own sight. A jet's are all in her nose, so she has it.
    const bore = p.attitude;
    const bc = Math.cos(bore);
    const ring = (f.heavy && !f.jet) || this.turret ? null : project(
      p.x + Math.sin(p.heading) * bc * GUN_CONVERGE,
      p.y + Math.sin(bore) * GUN_CONVERGE,
      p.z + Math.cos(p.heading) * bc * GUN_CONVERGE,
    );
    let lead = null;
    let far = false;
    if (ring) {
      // The enemy aeroplane nearest the ring, ahead of her, within a long
      // way of her guns.
      const fx = Math.sin(p.heading) * bc;
      const fy = Math.sin(bore);
      const fz = Math.cos(p.heading) * bc;
      let best = null;
      let bestScore = Infinity;
      const consider = (x, y, z, h, sp, vy) => {
        const dx = x - p.x, dy = y - p.y, dz = z - p.z;
        const d = Math.hypot(dx, dy, dz);
        if (d < 30 || d > 2600) return;
        const ahead = (dx * fx + dy * fy + dz * fz) / d;
        if (ahead < 0.82) return;
        const score = (1 - ahead) * 4000 + d * 0.15;
        if (score < bestScore) { bestScore = score; best = { x, y, z, h, sp, vy, d }; }
      };
      for (const q of (this.planesNow || [])) {
        if (q.tm === this.team || q.i === f.id) continue;
        consider(q.x, this.planeHeight(q), q.z, q.h, q.s || 70, q.vy || 0);
      }
      const snap = this.snapshots[this.snapshots.length - 1];
      for (const q of ((snap && snap.bombers) || [])) {
        if (q.tm === this.team) continue;
        consider(q.x, q.y, q.z, q.h, q.s || 80, 0);
      }
      if (best) {
        // Time of flight, solved twice: the rounds go out at muzzle velocity
        // plus her own speed.
        const vb = GUN_V + p.v;
        let t = best.d / vb;
        let lx = best.x, ly = best.y, lz = best.z;
        for (let i = 0; i < 3; i++) {
          lx = best.x + Math.sin(best.h) * best.sp * t;
          // The rounds fly flat (see stepBullets), so there is no drop to add.
          ly = best.y + best.vy * t;
          lz = best.z + Math.cos(best.h) * best.sp * t;
          t = Math.hypot(lx - p.x, ly - p.y, lz - p.z) / vb;
        }
        const at = project(lx, ly, lz);
        if (at) {
          lead = { x: at.x, y: at.y, near: best.d < GUN_REACH };
          // The ring is on her but she is out of reach.
          far = best.d > GUN_REACH && Math.hypot(at.x - ring.x, at.y - ring.y) < 70;
        }
      }
    }
    this.hud.placeSights(aim, ring, lead, far);
    // The seeker's box, round whatever it has.
    const L = !this.turret && f.lock && f.lock.at ? f.lock : null;
    const box = L ? project(L.at.x, L.at.y, L.at.z) : null;
    this.hud.placeLock(box, !!(L && L.locked), lockLabel(L));
  }

  /** The lock key: the seeker stepped on to the next thing in its cone. */
  cycleLock() {
    const f = this.flight;
    if (!f || (f.heavy && !f.load?.alcm && !f.hog)) return;
    if (!hasRack(f.rack)) { this.hud.alert('No missiles aboard'); return; }
    if (!nextLock(this, f, f.pilot)) this.hud.alert('Nothing in the seeker, put her nose on a target');
    audio.click();
  }

  /**
   * The chaff key: a salvo of flares and chaff out behind her, which may pull
   * a missile coming for her off onto one of the flares. Only on a modern
   * aeroplane; the simulation says no if the dispenser is empty or still
   * cycling.
   */
  dropChaff() {
    const f = this.flight;
    if (!f || f.heavy) return;
    if (!Number.isFinite(f.chaff)) { this.hud.alert('No chaff dispenser on this aeroplane'); return; }
    if (f.chaff <= 0) { this.hud.alert('No chaff left'); return; }
    this.net.send({ t: 'chaff', i: f.id });
    f.chaff = Math.max(0, f.chaff - 1);
    f.chaffHeld = 1.2;
    this.hud.setChaff(f.chaff);
    this.hud.alert('Chaff! Flares away');
    audio.click();
  }

  /** The tone in the pilot's ears as the seeker locks. */
  lockTone() { audio.click(); }

  /**
   * The missile key: the one that suits what the seeker has locked, at it.
   * Said out loud when nothing goes, and why.
   */
  fireLockedMissile() {
    const f = this.flight;
    if (f && f.heavy && f.load?.alcm) { this.letGo(); return; }
    if (f && f.hog) { this.hogMissile(); return; }
    if (!f || f.heavy) return;
    if (!hasRack(f.rack)) { this.hud.alert('No missiles left'); return; }
    const L = f.lock;
    if (!L || !L.at) { this.hud.alert('No target, put her nose on one'); return; }
    if (!L.locked) { this.hud.alert('Not locked yet, hold her on it'); return; }
    if (!L.kind) { this.hud.alert('Out of reach, fly closer'); return; }
    this.net.send({ t: 'amsl', i: f.id, k: L.kind, tk: L.tk, tg: L.id });
    f.rack = { ...f.rack, [L.kind]: Math.max(0, (f.rack[L.kind] || 0) - 1) };
    f.rackHeld = 1.2;
    this.hud.alert(`${AIR_MISSILES[L.kind]?.short || 'Missile'} away`);
    audio.click();
  }

  /**
   * What a damaged aeroplane will still do, from the report off the wire.
   *
   * The same three numbers the simulation applies to a flight on the autopilot
   * (see airframeState) put where a pilot can feel them: what she will still
   * make, what she can still be hauled round at, and how hard she pulls off
   * straight with her structure shot about. A machine with her tail gone is
   * the one a pilot notices first, because she will not be aimed.
   */
  flyWear(f) {
    const w = f.wear;
    const dm = f.dm;
    if (!dm) { w.speed = 1; w.turn = 1; w.pull = 0; return w; }
    const eng = dm[0] ?? 1;
    const wing = dm[2] ?? 1;
    const tail = dm[3] ?? 1;
    const fire = dm[6] || 0;
    // And what has been shot off her outright (CUT bits): half a tailplane
    // gone and she comes round like a barge; the end of a wing gone and she
    // is slower, turns worse and pulls hard toward the stump.
    const off = dm[9] || 0;
    const tails = ((off & CUT.tailL) ? 1 : 0) + ((off & CUT.tailR) ? 1 : 0);
    const panels = ((off & CUT.wingOutL) ? 1 : 0) + ((off & CUT.wingOutR) ? 1 : 0);
    w.speed = (0.35 + 0.65 * eng) * Math.pow(0.9, panels);
    w.turn = Math.max(0.12, (0.25 + 0.45 * wing + 0.30 * tail) * Math.pow(0.55, tails) * Math.pow(0.7, panels));
    // A burning aeroplane is a going concern until she is not: the fire eats
    // her, and what the pilot feels of it is her wanting to roll off.
    w.pull = (1 - wing) * 0.22 + fire * 0.10 + panels * 0.25 + tails * 0.08;
    return w;
  }

  /**
   * The world matrix of one machine's rear gun as it is laid now, turned so
   * its bore is +z -- which is the way a muzzle flash is drawn -- or null.
   */
  rearMatrix(d, g, slot, out = RG_M) {
    const m = d.mats[slot];
    if (!m) return null;
    const t = this.planeTrim.get(d.id);
    RG_E.set(t && t.gunPitch !== undefined ? t.gunPitch : 0.25, t && t.gunYaw ? t.gunYaw : 0, 0, 'YXZ');
    RG_Q.copy(g.rot).multiply(RG_Q2.setFromEuler(RG_E)).multiply(RG_FLIP);
    out.compose(RG_V.fromArray(g.at), RG_Q, RG_ONE).premultiply(m);
    return out;
  }

  /** Where one machine's rear gun's muzzle is in the world. */
  rearMuzzle(d, g, slot, out) {
    const m = this.rearMatrix(d, g, slot);
    if (!m) return null;
    return out.set(-g.muzzle[0], g.muzzle[1], -g.muzzle[2]).applyMatrix4(m);
  }

  /**
   * Her gunner, swinging his gun onto whatever he is shooting at and back to
   * stowed when there is nothing, and the flash at its muzzle while he fires.
   * Laid off the aeroplane as she was last drawn, so the gun points where the
   * target is on the screen.
   */
  rearGun(pl, kind, vel, dt) {
    const g = rearGunOf(kind);
    if (!g) return;
    const t = this.planeTrim.get(pl.i);
    const d = this.planeDrawn.get(pl.i);
    if (!t || !d) return;
    d.id = pl.i;
    const aim = this.rearAim.get(pl.i);
    // Somebody of ours sitting in it: the gun is where he is looking, and it
    // flashes while his trigger is down.
    const held = this.turret && !this.turret.heavy && this.turret.id === pl.i ? this.turret : null;
    const live = held ? (this.flight && this.flight.id === pl.i ? !!this.flight.gunnerNow
      : !!(this.gunnerFire && this.gunnerFire.on)) : aim && this.time - aim.at < 0.5;
    let yaw = 0, pitch = 0.25;
    const seat = held && d.mats[0] ? this.turretEye() : null;
    if ((seat || live) && d.mats[0]) {
      if (seat) {
        // A point a long way down the line he is looking along.
        const look = seat.heading + held.yaw;
        const cp = Math.cos(held.pitch);
        RG_V.set(seat.x + Math.sin(look) * cp * 500, seat.y - Math.sin(held.pitch) * 500,
          seat.z + Math.cos(look) * cp * 500);
      } else {
        const q = (this.planesNow || []).find((p) => p.i === aim.t);
        RG_V.set(q ? q.x : aim.x, q ? this.planeHeight(q) : aim.y, q ? q.z : aim.z);
      }
      // Into her frame, about the gun's pivot, and then into the frame the
      // gun is built in.
      RG_M2.copy(d.mats[0]).invert();
      RG_V.applyMatrix4(RG_M2).sub(RG_V2.fromArray(g.at));
      RG_V.applyQuaternion(RG_Q.copy(g.rot).invert()).normalize();
      // The gun is laid aft along -z: yaw about her vertical, then up.
      yaw = Math.atan2(-RG_V.x, -RG_V.z);
      pitch = Math.asin(Math.max(-1, Math.min(1, RG_V.y)));
      yaw = Math.max(-2.3, Math.min(2.3, yaw));
      pitch = Math.max(-0.35, Math.min(1.25, pitch));
    }
    // A man swinging a gun on a ring: quick, but not instant.
    const k = held ? 1 : 1 - Math.exp(-dt * (live ? 7 : 2));
    t.gunYaw = (t.gunYaw || 0) + angleDelta(t.gunYaw || 0, yaw) * k;
    t.gunPitch = (t.gunPitch ?? 0.25) + (pitch - (t.gunPitch ?? 0.25)) * k;
    if (!live) return;
    const eye = this.scene.camera.position;
    for (let i = 0; i < d.n; i++) {
      const m = this.rearMatrix(d, g, i);
      if (!m) continue;
      const far = Math.hypot(m.elements[12] - eye.x, m.elements[13] - eye.y, m.elements[14] - eye.z);
      if (far > 1500) continue;
      // At the muzzle, where its tracer starts (see rearMuzzle).
      this.scene.gunFlashes.fire(`${pl.i}/rear/${i}`, m, [[-g.muzzle[0], g.muzzle[1], -g.muzzle[2]]], vel, 7.7,
        this.scene.effects, dt, i === 0 && far < 400);
    }
  }

  /**
   * How far a heavy's bay doors are open and whether the weapon is still in
   * her bay, for the batch that draws her (see Heavies.add). Eased: a B-29's
   * snap-action doors were open in well under a second and took longer to
   * close. Only a formation drawn opening its bay has anything to say.
   */
  heavyTrim(bm, dt) {
    // An A-10's bombs and Mavericks, off each of her as they go: what the
    // wire says is left on every machine.
    if (bm.b === 'a10') return Array.isArray(bm.st) ? { st: { mav: bm.st[0], bomb: bm.st[1] } } : null;
    // The rest with a bay: her doors, on every machine, and her bombs.
    if (!BOMBERS[bm.b]?.bayAt) return null;
    const map = this.bayOf || (this.bayOf = new Map());
    let t = map.get(bm.i);
    if (!t) { t = { bay: bm.d ? 1 : 0, at: this.time }; map.set(bm.i, t); }
    // The player flying her opens them on the key, not on the answer.
    const mine = this.flight && this.flight.heavy && this.flight.id === bm.i && this.flight.asked > 0;
    const want = bm.d || mine ? 1 : 0;
    t.bay = want > t.bay ? Math.min(1, t.bay + dt / 0.6) : Math.max(0, t.bay - dt / 1.6);
    t.at = this.time;
    if (map.size > 32) for (const [k, q] of map) if (this.time - q.at > 5) map.delete(k);
    const e = t.bay * t.bay * (3 - 2 * t.bay);
    return { bay: e, bomb: (bm.ld || 0) > 0, rack: Array.isArray(bm.bk) ? bm.bk : (bm.ld || 0) > 0 ? null : [] };
  }

  /**
   * The flash of an atomic burst over the whole screen: a white-out that
   * comes on at once and goes in a couple of seconds, wherever the camera is
   * pointing, because the sky itself is lit.
   */
  whiteOut(strength = 1, land = false) {
    if (typeof document === 'undefined') return;
    let d = this.flashDiv;
    if (!d) {
      // Plain white, and only opacity is ever changed on it, so it is a
      // layer the compositor fades for nothing. (There used to be a warm
      // afterglow under it, blended over the picture with mix-blend-mode for
      // the best part of ten seconds: a yellow-orange disc over the middle of
      // the screen, and a full-screen blend every frame while it was there.)
      d = document.createElement('div');
      d.style.cssText = 'position:fixed;inset:0;pointer-events:none;z-index:50;'
        + 'background:#fbfdff;opacity:0;will-change:opacity;';
      document.body.appendChild(d);
      this.flashDiv = d;
    }
    const s = Math.max(0, Math.min(1, strength));
    d.style.transition = 'none';
    d.style.opacity = String((land ? 0.95 : 0.9) * s);
    // The next frame, so the browser has drawn it lit before it fades.
    requestAnimationFrame(() => requestAnimationFrame(() => {
      d.style.transition = 'opacity 1.8s cubic-bezier(0.2, 0.7, 0.3, 1)';
      d.style.opacity = '0';
    }));
  }

  /** Which bomb an aeroplane of the battle drops, by her id. */
  bombOfPlane(id, snap = null) {
    const bm = snap && (snap.bombers || []).find((q) => q.i === id);
    return bombOf(bm ? bm.k : this.planeDrawn.get(id)?.kind);
  }

  /** The same of a formation with guns fixed in it or rockets under it, the moment it is drawn. */
  noteHeavy(bm, vx, vy, vz) {
    if (!BOMBERS[bm.b]?.cannon) return;
    const hv = this.scene.heavies;
    let d = this.heavyDrawn.get(bm.i);
    if (!d) this.heavyDrawn.set(bm.i, d = { kind: bm.b, mats: [], v: new THREE.Vector3(), n: 0, at: 0 });
    d.v.set(vx, vy, vz);
    d.at = this.time;
    d.n = 0;
    for (let i = 0; i < 8; i++) {
      if (!((hv.stSeen >> i) & 1)) continue;
      (d.mats[d.n] ||= new THREE.Matrix4()).copy(hv.stM[i]);
      d.n++;
    }
  }

  /**
   * An aeroplane's rocket, new in the air: off the rails or out of the pods under
   * her wings as she is drawn, a side in turn, rather than off the point the
   * battle has her at. All of one ripple go off one set of them.
   */
  offRails(sh, st) {
    const F = this.shellFlight;
    const k = F.tracks.get(sh.i);
    if (!k || k.drawn || F.births.has(sh.i)) return;
    const h = this.heavyDrawn.get(sh.bm);
    const d = h || this.planeDrawn.get(sh.bm);
    if (!d || !d.n || this.time - d.at > 1) return;
    const lot = [];
    for (const [i, q] of F.tracks) if (!q.drawn && q.bm === sh.bm && Math.abs(q.born - k.born) < 0.02) lot.push(i);
    if (!lot.length) return;
    const pts = [];
    for (let i = 0; i < (h ? d.n : 1); i++) {
      for (let j = 0; j < (h ? 1 : 4); j++) for (const side of [-1, 1]) {
        pts.push(new THREE.Vector3(side * (h ? 6.2 : 1.6 + j * 0.42), h ? -1.3 : -0.3, h ? 0.9 : 0.6).applyMatrix4(d.mats[i]));
      }
    }
    F.fired(lot, pts, st);
  }

  /** Keep where each machine of a flight was just drawn; see `releaseOf`. */
  noteDrawn(id, kind, vx, vy, vz) {
    const f = this.scene.flights;
    let d = this.planeDrawn.get(id);
    if (!d) {
      d = { kind, mats: [], v: new THREE.Vector3(), next: 0 };
      this.planeDrawn.set(id, d);
    }
    d.kind = kind;
    d.v.set(vx, vy, vz);
    d.n = f.slotN;
    for (let i = 0; i < f.slotN; i++) {
      if (!d.mats[i]) d.mats[i] = new THREE.Matrix4();
      d.mats[i].copy(f.slotM[i]);
    }
    d.at = this.time;
  }

  /**
   * Where the next bomb out of a flight leaves from: the rack in the next of
   * her machines, as she was last drawn, with that machine's speed and the
   * bomb lying the way it lay in her. Null when she is not being drawn, and
   * the bomb goes from where the simulation says.
   */
  releaseOf(id) {
    const d = this.planeDrawn.get(id);
    if (!d || !d.n || this.time - d.at > 1) return null;
    // What falls is what she went out with: a B4Y's torpedo or her bombs.
    const tr = this.planeTrim.get(id);
    const load = (tr && tr.load) || null;
    const st = storeOf(d.kind, load);
    const shapeKey = st && load && storeOf(d.kind, load) !== storeOf(d.kind) ? `${d.kind}:${load}` : d.kind;
    const m = d.mats[d.next % d.n];
    d.next++;
    const p = st ? new THREE.Vector3().fromArray(st.at) : new THREE.Vector3(0, 0.2, 0.4);
    p.applyMatrix4(m);
    const q = new THREE.Quaternion().setFromRotationMatrix(m);
    if (st) {
      q.multiply(st.q);
      // Her own weapon, which is what falls.
      if (st.geo) {
        this.scene.bombs.shape(shapeKey, st.geo.clone().translate(-st.mid.x, -st.mid.y, -st.mid.z),
          st.mats.length > 1 ? st.mats : st.mats[0]);
      }
    }
    // And whatever else she lets go of with it -- a Ju 87C's SC 250s off her
    // wings -- off its own rack, lying its own way, in its own shape.
    const extra = (st && st.extra || []).map((x) => {
      const key = `${d.kind}:${x.name}`;
      this.scene.bombs.shape(key, x.geo.clone().translate(-x.mid.x, -x.mid.y, -x.mid.z),
        x.mats.length > 1 ? x.mats : x.mats[0]);
      return {
        p: new THREE.Vector3().fromArray(x.at).applyMatrix4(m), v: d.v.clone(),
        q: new THREE.Quaternion().setFromRotationMatrix(m).multiply(x.q),
        len: x.len, r: x.r, shape: key,
      };
    });
    // The trim: the bomb is the falling one now, and the one on the rack is
    // not drawn again.
    const t = this.planeTrim.get(id);
    if (t) t.handed = true;
    return {
      p, v: d.v.clone(), q,
      len: st ? st.len : 1.75, r: st ? st.r : 0.2,
      shape: st && st.geo ? shapeKey : null,
      extra,
    };
  }

  /**
   * How far a flight's bay is open and how far her weapon has fallen.
   *
   * The squadrons in the air are drawn as instanced batches -- one geometry
   * per type, stamped out once per aeroplane -- so nothing on a welded model
   * can move. The doors, the Dauntless's displacing trapeze and the weapon on
   * the rack are drawn as batches of their own (see `Flights.trimParts`), and
   * this is the state they are drawn at.
   *
   * The bay opens when the drop is asked for and shuts a couple of seconds
   * after the weapon has gone, which is what a bay does. For the aeroplane the
   * player is flying it opens on the key rather than on the answer coming
   * back, because a pilot who presses the drop and sees nothing happen for a
   * fifth of a second thinks the key is broken.
   */
  bayTrim(pl, dt, speed = 0) {
    let t = this.planeTrim.get(pl.i);
    if (!t) {
      t = { bay: 0, fall: null, gone: false, hold: 0, prop: Math.random() * 6.28, rate: 34 };
      // Her legs. A flight first seen low and slow has only just left the
      // deck or the water, and her wheels are still down: they come up as she
      // climbs away, which is what a pilot does the moment he has a positive
      // rate of climb. Anything first seen at height has had them up for
      // the whole sortie.
      t.gear = (pl.y ?? 220) < 70 ? 0 : 1;
      this.planeTrim.set(pl.i, t);
    }
    // And down again coming home, for the deck.
    if (pl.gd) t.gear = Math.max(0, t.gear - dt / 2.8);
    else if (t.gear < 1 && (pl.y ?? 220) > 14) t.gear = Math.min(1, t.gear + dt / 2.8);
    // The airscrew, wound on at a rate her engine decides: her throttle when
    // somebody has his hand on it, and otherwise her airspeed. Not her real
    // revolutions -- two thousand a minute at sixty frames a second is a
    // strobe and nothing else -- but a rate that reads as turning, picks up
    // and dies away smoothly as the power goes on and off, and smears into
    // the disc at full power. An engine that is dead windmills.
    const flyer = this.flight && this.flight.id === pl.i ? this.flight : null;
    const spin = flyer
      ? (flyer.orphan ? 4 : 22 + 34 * Math.min(1.1, flyer.pilot.throttle))
      : 18 + Math.min(1, speed / 150) * 30;
    t.rate += (spin - t.rate) * (1 - Math.exp(-dt * 2.5));
    t.prop = (t.prop + dt * t.rate) % (Math.PI * 2);
    t.idle = t.rate < 12;
    // Her dive brakes, as far as they are out: the pilot's own, under his
    // hands, and otherwise off the wire. Eased, because the wire says it ten
    // times a second and the jacks run them out smoothly.
    const brakeWant = flyer && !flyer.heavy ? (flyer.pilot.brakes || 0) : (pl.db || 0);
    t.brake = (t.brake ?? brakeWant) + (brakeWant - (t.brake ?? brakeWant)) * (1 - Math.exp(-dt * 8));
    // What is under her wings: her load, for a type that has more than one.
    t.load = kitLoadFor(typeOf(pl.k, pl.r || 'torpedo'), pl.r || 'torpedo', pl.ld || null);
    // And which of it has gone (see airStores.js), and her weapons bay open.
    t.fired = pl.rg || null;
    t.standoff = pl.sk || null;
    if (pl.bo) t.hold = Math.max(t.hold, 0.2);
    if (pl.d && !t.gone) { t.gone = true; t.fall = 0; t.hold = 2.4; }
    const mine = this.flight && this.flight.id === pl.i ? this.flight : null;
    if (mine && mine.asked > 0) t.hold = Math.max(t.hold, 1.0);
    // She opens up on the way down, not at the bottom of it. A dive bomber's
    // doors are open from the moment she is over on her back and committed
    // -- the bomb has to be clear to go the instant she lets go of it -- and a
    // torpedo bomber's are open for the last of her run on the water. They
    // used to open at the instant of release, with the weapon already falling
    // out of a bay that was still shut.
    if (!t.gone && !pl.d) {
      const role = pl.r || 'torpedo';
      if (role === 'dive' && (pl.vy || 0) < -14) t.hold = Math.max(t.hold, 0.5);
      if (role === 'torpedo' && (pl.y ?? 220) < 90 && (pl.vy || 0) < 4) t.hold = Math.max(t.hold, 0.5);
    }
    t.hold = Math.max(0, t.hold - dt);
    // A bomb bay takes about a second and a half either way.
    const want = t.hold > 0 ? 1 : 0;
    const step = dt / (pl.k === 'f35' ? 0.6 : 1.4);
    t.bay = want > t.bay ? Math.min(want, t.bay + step) : Math.max(want, t.bay - step);
    // And the weapon, once it is let go: away under gravity, and out of the
    // picture entirely by the time the simulation's own bomb has taken over.
    if (t.fall !== null && t.fall <= 4) t.fall += dt * (2.6 + t.fall * 7.5);
    return t;
  }

  /**
   * Is anything under the sight?
   *
   * Down her bore, out to the range her rounds reach. The guns put their
   * rounds inside half a metre at two kilometres, so the question is whether
   * the target is as wide as the angle it is off her nose, not whether it is
   * in a broad cone: an aeroplane is a few tens of metres of air to hit, a
   * ship a hundred. Aeroplanes first, because that is what a fighter is
   * looking for.
   */
  sightOn(f, p, snap) {
    if (!snap) return false;
    const bore = p.attitude || 0;
    const bc = Math.cos(bore);
    const fx = Math.sin(p.heading) * bc;
    const fy = Math.sin(bore);
    const fz = Math.cos(p.heading) * bc;
    const under = (x, y, z, size) => {
      const dx = x - p.x;
      const dy = y - p.y;
      const dz = z - p.z;
      const d = Math.hypot(dx, dy, dz);
      if (d > GUN_REACH || d < 1) return false;
      const along = dx * fx + dy * fy + dz * fz;
      if (along <= 0) return false;
      // How far off the bore line she lies, in metres, at her range.
      const off = Math.sqrt(Math.max(0, d * d - along * along));
      return off < size;
    };
    for (const q of (snap.planes || [])) {
      if (q.tm === this.team || q.i === f.id) continue;
      if (under(q.x, this.planeHeight(q), q.z, 26)) return true;
    }
    // A heavy squadron is big enough to be under it too.
    for (const q of (snap.bombers || [])) {
      if (q.tm === this.team || q.i === f.id) continue;
      if (under(q.x, q.y, q.z, 40)) return true;
    }
    for (const q of snap.ships) {
      if (!q.a || q.tm === this.team) continue;
      if (under(q.x, 8, q.z, 60)) return true;
    }
    return false;
  }

  /**
   * What one flight leaves in the air this frame, off the machines the
   * formation has just been drawn as: vapour off every tip and a contrail off
   * every engine high enough for one, and -- while her guns are going -- the
   * flash at every muzzle and the smoke streaming off it.
   *
   * `g` is how hard she is pulling, `v` her speed, `y` her height, `vel` her
   * velocity, and `firing` how many of her machines are shooting.
   */
  airFx(id, kind, g, v, y, vel, firing, dt, cut = 0) {
    const fl = this.scene.flights;
    const tp = fl.tips(kind);
    if (!tp) return;
    const eye = this.scene.camera.position;
    const guns = gunsOf(kind);
    // A Zero's two cowling guns are rifle calibre and her wing guns cannon.
    const cal = kind === 'zero' ? guns.map((m) => (Math.abs(m[0]) < 0.6 ? 7.7 : 20))
      : (GUN_CALIBRE[kind] ?? 12.7);
    for (let i = 0; i < fl.slotN; i++) {
      const m = fl.slotM[i];
      const d = Math.hypot(m.elements[12] - eye.x, m.elements[13] - eye.y, m.elements[14] - eye.z);
      // The trail comes off her wingtip, and a wing that has gone has taken
      // its tip with it: only the slot that lost it, the others are whole.
      // The engine's is laid as long as she has her airscrew.
      const c = i === 0 ? cut : 0;
      if (d < 6000) {
        this.scene.smokeAir?.through(`${id}/${i}`, m.elements[12], m.elements[13], m.elements[14], 0.32 * (AERO[kind]?.span || 12), 0.16 * v);
        this.scene.contrails.lay(`${id}/${i}`, m, tp.tips, tp.nose, g, v, y,
          [!(c & (CUT.wingOutL | CUT.wingInL)), !(c & (CUT.wingOutR | CUT.wingInR))], !(c & CUT.prop));
      }
      if (i < firing && d < 1800) {
        this.scene.gunFlashes.fire(`${id}/${i}`, m, guns, vel, cal, this.scene.effects, dt, i === 0 && d < 600);
      }
      // Whatever of her is down in the sea: her wingtips in a low turn, her
      // nose, her belly, her tail.
      if (d < 4000) {
        this.seaSkim(m, c & (CUT.wingOutL | CUT.wingInL) ? null : tp.tips[0], vel, dt);
        this.seaSkim(m, c & (CUT.wingOutR | CUT.wingInR) ? null : tp.tips[1], vel, dt);
        this.seaSkim(m, tp.nose, vel, dt);
        for (const q of SKIM_PTS) this.seaSkim(m, q, vel, dt);
      }
    }
  }

  /**
   * One point of an aeroplane, in her own frame (`q`), against the sea.
   *
   * Under the water -- or close enough over it that the air off her wing
   * tears the top off it -- it throws spray and leaves the sea torn up and
   * rippling behind it, so a wingtip dragged through a low turn draws a line
   * of white across the water. Only asked when she is low enough for it.
   */
  seaSkim(m, q, vel, dt) {
    if (!q || m.elements[13] > 40) return;
    const p = SKIM_P.fromArray(q).applyMatrix4(m);
    if (this.scene.world && groundHeight(this.scene.world, p.x, p.z) > 0) return;
    const depth = this.scene.ocean.heightAt(p.x, p.z) - p.y + 0.5;
    if (depth > 0) this.scene.effects.skim(p.x, p.z, vel.x, vel.z, depth, dt);
  }

  /**
   * A burst, out of the guns she actually has.
   *
   * A fighter's guns are in her wings -- four of them in a Wildcat, two either
   * side of the fuselage -- and until now every aeroplane in the game fired one
   * stream out of the middle of her nose, which is a weapon no naval aeroplane
   * of the war carried. The muzzles come off her own model (see `gunsOf`), so
   * a Wildcat's fire leaves four points spread six metres across her wings, a
   * Dauntless's leaves the two troughs in her cowling, and an Arado's leaves
   * her two twenty-millimetre and the MG 17 over her engine.
   *
   * They are harmonised: every barrel is laid to cross the sight line at the
   * range the armourers set them to, which is why fire from a fighter's wings
   * converges instead of running out in parallel lines.
   */
  wingGuns(f, p) {
    // Down the bore, which lies along her nose -- not along her flight path.
    // At low speed those are ten degrees apart, and a fighter hanging on her
    // propeller shoots where she is pointed. Her nose is taken off the same
    // attitude she is drawn at (see attitudeOf), so the tracer leaves the
    // barrels on the screen and not a few metres off them.
    const R = GUN_REACH;
    // Where the guns are laid to meet. A long way out, and every tracer is
    // run on to the same point on the bore line at the end of its reach, so
    // the burst goes out as one tight bundle down the line of the ring rather
    // than crossing a couple of hundred metres out and fanning apart after.
    const CONVERGE = GUN_REACH;
    const q = this.gunQuat || (this.gunQuat = new THREE.Quaternion());
    const v = this.gunVec || (this.gunVec = new THREE.Vector3());
    const fwd = this.gunFwd || (this.gunFwd = new THREE.Vector3());
    if (typeof p.body === 'function') q.copy(attitudeOf(p));
    else {
      const e = this.gunEuler || (this.gunEuler = new THREE.Euler(0, 0, 0, 'YXZ'));
      q.setFromEuler(e.set(-p.attitude, p.heading, -(p.bank || 0)));
    }
    fwd.set(0, 0, 1).applyQuaternion(q);
    // The point every barrel is pointed at, and the point they are all fired
    // through at the far end.
    const nose = { x: p.x + fwd.x * CONVERGE, y: p.y + fwd.y * CONVERGE, z: p.z + fwd.z * CONVERGE };
    const n = pathOf(p);
    const vel = { x: n.x * p.v, y: n.y * p.v, z: n.z * p.v };
    // Through the harmonisation point and on: the line from the muzzle to
    // where the guns cross, run out to where the tracer dies.
    const k = R / CONVERGE;
    const gun = airGun(f.kind);
    for (const m of gunsOf(f.kind)) {
      v.set(m[0], m[1], m[2]).applyQuaternion(q);
      const mx = p.x + v.x;
      const my = p.y + v.y;
      const mz = p.z + v.z;
      const ex = mx + (nose.x - mx) * k;
      const ey = my + (nose.y - my) * k;
      const ez = mz + (nose.z - mz) * k;
      this.scene.flak.salvo(this.boreOf(p, m), { x: ex, y: ey, z: ez }, { m: gun.m, v: GUN_V },
        { cal: f.calibre, each: 2, gap: 0.045, vel, reach: R, effects: this.scene.effects });
      // The flash at the muzzle and the smoke off it are drawn on her every
      // frame the trigger is held -- see airFx -- not left in the air here.
    }
  }

  /** Where one of the guns of the aeroplane in hand is, whenever it is asked. */
  boreOf(p, m) {
    const q = new THREE.Quaternion();
    return (k, out) => {
      if (typeof p.body === 'function') q.copy(attitudeOf(p));
      else q.setFromEuler(this.gunEuler.set(-p.attitude, p.heading, -(p.bank || 0)));
      out.set(m[0], m[1], m[2]).applyQuaternion(q);
      out.x += p.x; out.y += p.y; out.z += p.z;
      return out;
    };
  }

  /**
   * A jet's burst off the wire, out of the guns in the nose of every one of her
   * formation as she is drawn, each down the line the leader's went.
   */
  jetGunsDrawn(ev, y, ty, fx) {
    const d = this.heavyDrawn.get(ev.i);
    const way = { x: ev.tx - ev.x, y: ty - y, z: ev.tz - ev.z };
    const kind = d ? d.kind : (this.bombersNow || []).find((q) => q.i === ev.i)?.b;
    const gun = { m: airGun(kind).m, v: GUN_V };
    if (!d || !d.n || this.time - d.at > 1) {
      this.scene.flak.fire(ev.x, y - 1, ev.z, ev.tx, ty, ev.tz, gun, ev.c || 30, 3, fx, false);
      return;
    }
    const guns = gunsOf(kind);
    for (let i = 0; i < d.n; i++) for (const g of guns) {
      const m = d.mats[i], at = AA_AT.set(g[0], g[1], g[2]).applyMatrix4(m);
      this.scene.flak.salvo((k, out) => out.set(g[0], g[1], g[2]).applyMatrix4(m), { x: at.x + way.x, y: at.y + way.y, z: at.z + way.z },
        gun, { cal: ev.c || 30, each: guns.length > 1 ? 1 : 3, gap: 0.033, vel: d.v, reach: 1600, effects: fx });
    }
  }

  /** Something the picture is drawing, found again each time it is asked for: `k` a plane, a bomber or a missile. */
  markFinder(k, id, at) {
    return () => {
      const list = k === 'm' ? this.missilesNow : k === 'b' ? this.bombersNow : k === 'p' ? this.planesNow : null;
      const q = list && list.find((x) => x.i === id);
      if (!q) return k === null ? { x: at.x, y: at.y, z: at.z } : null;
      if (k === 'm') return { x: q.x, y: q.y, z: q.z, vx: q.vx || 0, vy: q.vy || 0, vz: q.vz || 0 };
      const m = markOf(q);
      return { x: m.x, y: k === 'p' ? this.planeHeight(q) : m.y, z: m.z, vx: m.vx, vy: m.vy, vz: m.vz };
    };
  }

  /**
   * A burst off the wire from a flight nobody here is flying, out of the
   * barrels of every machine of hers as she was last drawn, at `tx, ty, tz`.
   *
   * Each gun's rounds go at the target when it is somewhere in front of her
   * and straight down her bore when it is not: guns fixed in the wings do not
   * swing round to meet something off to one side. Returns false when she has
   * not been drawn lately, and the caller falls back on the old line.
   */
  airGunsDrawn(id, tx, ty, tz, fx) {
    const d = this.planeDrawn.get(id);
    if (!d || !d.n || this.time - d.at > 1) return false;
    const kind = d.kind;
    const guns = gunsOf(kind);
    const gun = { m: airGun(kind).m, v: GUN_V };
    const cal = kind === 'zero' ? guns.map((m) => (Math.abs(m[0]) < 0.6 ? 7.7 : 20))
      : (GUN_CALIBRE[kind] ?? 12.7);
    const P = this.agP || (this.agP = new THREE.Vector3());
    const B = this.agB || (this.agB = new THREE.Vector3());
    // A big formation would put a great many rounds in the air at once:
    // fewer per gun the more of them there are.
    const per = d.n * guns.length > 12 ? 1 : 2;
    for (let i = 0; i < d.n; i++) {
      const m = d.mats[i];
      if (!m) continue;
      B.set(m.elements[8], m.elements[9], m.elements[10]).normalize();
      guns.forEach((g, j) => {
        P.set(g[0], g[1], g[2]).applyMatrix4(m);
        let ex = tx - P.x, ey = ty - P.y, ez = tz - P.z;
        const span = Math.hypot(ex, ey, ez) || 1;
        const reach = Math.min(span, 900);
        // Within a cone ahead of her, it goes where it was aimed.
        if ((ex * B.x + ey * B.y + ez * B.z) / span > 0.9) {
          ex = P.x + (ex / span) * reach; ey = P.y + (ey / span) * reach; ez = P.z + (ez / span) * reach;
        } else {
          ex = P.x + B.x * reach; ey = P.y + B.y * reach; ez = P.z + B.z * reach;
        }
        this.scene.flak.salvo((k, out) => out.set(g[0], g[1], g[2]).applyMatrix4(m), { x: ex, y: ey, z: ez }, gun,
          { cal: Array.isArray(cal) ? cal[j] : cal, each: per, gap: 0.045, vel: d.v, reach: 1500, effects: fx });
      });
    }
    return true;
  }

  /**
   * The tracer out of the turret somebody is sitting in.
   *
   * Down the line the gunner is actually looking, from the mounting he is
   * actually in, so a burst from the tail turret leaves the tail and a burst
   * from the mid-upper leaves her spine. The wing guns are harmonised on a
   * point a couple of hundred yards out and converge there; a turret is not --
   * it is a pair of guns on a ring, pointed where the man points them.
   */
  turretGuns(cal) {
    const eye = this.turretEye();
    if (!eye) return;
    const t = this.turret;
    const look = wrapAngle(eye.heading + t.yaw);
    const cp = Math.cos(t.pitch);
    let R = 620;
    const dx = Math.sin(look) * cp;
    const dy = -Math.sin(t.pitch);
    const dz = Math.cos(look) * cp;
    // Laid down into the sea, the tracer stops where it goes in. A heavy's
    // turret is fought by the simulation without rounds of its own, so the
    // spout it throws is put there from here; the back seat's rounds are
    // real ones, and the sea they go into says so itself (see airHit).
    const sea = dy < 0 ? (eye.y - 0.5) / -dy : Infinity;
    if (sea < R) {
      R = sea;
      if (t.heavy) this.spoutLater(eye.x + dx * R, eye.z + dz * R, cal, R / GUN_V);
    }
    const ex = eye.x + dx * R;
    const ey = eye.y + dy * R;
    const ez = eye.z + dz * R;
    // Out of the guns he is behind, not scattered round the turret.
    const fp = this.flight && this.flight.pilot;
    const fv = fp && typeof fp.v === 'number' ? (() => {
      const n = pathOf(fp);
      return { x: n.x * fp.v, y: n.y * fp.v, z: n.z * fp.v };
    })() : null;
    this.scene.flak.salvo((k, out) => out.copy(k ? this.turretEye() || eye : eye), { x: ex, y: ey, z: ez },
      { m: handGun(cal).m, v: GUN_V }, { cal, each: 3, gap: 0.045, vel: fv, reach: R, effects: this.scene.effects });
    this.scene.effects.wingGun(eye.x, eye.y, eye.z, dx, dy, dz, cal);
  }

  /** The bore of the gun in the turret being manned. */
  turretCal(f) {
    const t = this.turret;
    if (t && !t.heavy && t.spec.cal) return t.spec.cal * 1000;
    return (f && f.calibre) || 12.7;
  }

  /** A round's spout, when the round gets there. See turretGuns. */
  spoutLater(x, z, cal, after) {
    if (!this.spouts) this.spouts = [];
    if (this.spouts.length < 64) this.spouts.push({ x, z, cal, at: this.time + after });
  }

  /** Tell the simulation the back seat's gun is going, and where it is laid. */
  sendRearGun(t, dt) {
    this.net.send({
      t: 'gunr', i: t.id,
      y: Math.round(t.yaw * 1000) / 1000,
      p: Math.round(t.pitch * 1000) / 1000,
      dt: Math.round(dt * 100) / 100,
    });
  }

  /**
   * A turret manned off the plot, on an aeroplane somebody else is flying --
   * her own navigator, or nobody at all. The gunner's trigger is his own: the
   * space bar, or the FIRE key on the glass. What goes up the wire is the
   * same as from a turret in an aeroplane the player is flying.
   */
  stepGunner(dt) {
    const t = this.turret;
    const flown = this.flight && this.flight.id === t?.id;
    this.hud.setGunner?.(this.gunnerOffer(), !!t || !!this.gsSight, !!t && !flown, this.nextGunner(), t ? t.name : null);
    if (!t || flown) { this.gunnerFire = null; return; }
    const g = this.gunnerFire || (this.gunnerFire = { guns: 0, tracer: 0 });
    const firing = this.input.down('Space') || !!this.hud.gunHeld;
    g.on = firing;
    if (!firing) { g.guns = 0; g.tracer = 0; return; }
    g.guns += dt;
    g.tracer -= dt;
    if (g.tracer <= 0) {
      g.tracer = 0.1;
      this.turretGuns(this.turretCal(null));
    }
    if (g.guns > 0.15) {
      if (t.heavy) {
        this.net.send({
          t: 'gunb', i: t.id, n: t.name,
          y: Math.round(t.yaw * 1000) / 1000,
          p: Math.round(t.pitch * 1000) / 1000,
          a: Math.round(((t.spec.arc ?? 180) * Math.PI) / 180 * 1000) / 1000,
          dt: Math.round(g.guns * 100) / 100,
        });
      } else {
        this.sendRearGun(t, g.guns);
      }
      g.guns = 0;
    }
  }

  /**
   * A heavy's turrets, by name, in the order her model has them, less the
   * ones that have been shot out.
   */
  heavyTurrets(air) {
    const spec = HEAVY[air.kind] || HEAVY.lancaster;
    const out = this.flight && this.flight.id === air.id ? (this.flight.gunsOut || []) : [];
    return (spec.turrets || []).map((q) => q.name).filter((n) => !out.includes(n));
  }

  /**
   * Whether the aeroplane in hand has a gunner's seat to go to: a carrier
   * bomber's back seat, or a heavy's tail turret if it is still there. The
   * GUNNER key and B both go to it.
   */
  gunnerOffer() {
    const air = this.airInHand();
    if (!air) return null;
    if (!air.heavy) return rearSeatOf(air.kind) ? 'rear' : null;
    if (BOMBERS[air.kind]?.gunship) return 'gunsight';
    const live = this.heavyTurrets(air);
    return live.includes('tail') ? 'tail' : live[live.length - 1] || null;
  }

  /**
   * Where the GUNNER key and B go next. On a heavy they step round all of
   * her turrets, starting at the tail, and the press after the last one is
   * back to the pilot's seat; a carrier bomber has the one gun. Null is out.
   */
  nextGunner() {
    const offer = this.gunnerOffer();
    if (!this.turret) return offer;
    const air = this.airInHand();
    if (!air || !air.heavy || !offer) return null;
    const live = this.heavyTurrets(air);
    const from = live.indexOf(offer);
    const ring = live.slice(from).concat(live.slice(0, from));
    const at = ring.indexOf(this.turret.name);
    return at >= 0 && at + 1 < ring.length ? ring[at + 1] : null;
  }

  /** Into the gunner's seat, on to the next turret, or back out. */
  toggleGunner() {
    // A gunship has no turrets: her guns are fought from her sight.
    if (this.gsSight) { this.closeGunSight(); return; }
    if (this.gunshipInHand()) { this.openGunSight(); return; }
    const next = this.nextGunner();
    if (this.turret && !next) { this.manTurret({ turret: this.turret.name }); return; }
    if (!next) return;
    this.manTurret({ turret: next });
  }

  /**
   * Ride with the aeroplane.
   *
   * Puts the camera on the ready aircraft where she stands -- on the after lift,
   * in the hangar if the lift is down -- and keeps it on her through the whole
   * launch and out to the target. Press it again to come back to your ship.
   */
  togglePilotView() {
    if (this.watching && this.watching.kind === 'plane') {
      this.watching = null;
      this.hud.setWatching(null);
      this.hud.setWatchBanner(null);
      this.hud.setFlyOffer(false);
      return;
    }
    // Ride an aeroplane that is actually flying.
    //
    // It used to put the camera on the carrier's own deck model whatever that
    // model happened to be doing -- and between sorties she is struck below in
    // the hangar with her wings folded, so what a captain got for "pilot view"
    // was a close-up of a parked aeroplane apparently levitating in the dark.
    const snap = this.snapshots[this.snapshots.length - 1];
    // Any of the fleet's, not only her own: see canTake.
    const ours = ((snap && snap.planes) || [])
      .filter((p) => p.tm === this.team && (!p.pi || p.pi === this.shipId));
    if (!ours.length) {
      this.hud.alert('No aircraft in the air');
      return;
    }
    // Her own first if she has any up, and the youngest of those: the one
    // that has just gone. Otherwise whatever the fleet has nearest to her,
    // which is the flight a captain would be given.
    const mine = ours.filter((p) => p.o === this.shipId);
    const here = (snap && snap.ships.find((q) => q.i === this.shipId)) || { x: 0, z: 0 };
    const pick = mine.length
      ? mine.reduce((a, q) => (a === null || q.a < a.a ? q : a), null)
      : ours.reduce((a, q) => (a === null
        || Math.hypot(q.x - here.x, q.z - here.z)
         < Math.hypot(a.x - here.x, a.z - here.z) ? q : a), null);
    this.freeCamera(false);
    this.watching = {
      kind: 'plane', carrier: null, id: pick.i,
      // What she is, not what she has been sent to do. A cruiser's Arado has
      // the role of a dive bomber because that is the nearest job on the
      // datasheet, and calling her one on the screen is wrong twice over.
      name: `${FLIGHT_NAME[typeOf(pick.k, pick.r)] || 'her aircraft'}: drag to look round them`,
    };
    this.watchPov = false;
    this.watchYaw = 2.5;              // over her port quarter, looking forward
    this.watchEl = 0.24;              // a little above her, not edge-on
    // Multiples of her length. Ten metres put the camera inside the wing: an
    // aeroplane needs standing off far enough that she reads as an aeroplane.
    this.watchDist = 1.4;
    this.watchDistNow = 1.4;
    this.hud.setWatching?.(this.watching);
    this.hud.setWatchBanner?.(this.watching, false);
    this.hud.setFlyOffer(this.canTake());
  }

  /**
   * Ring up a speed.
   *
   * The telegraph is the one thing about her own movement a captain still works
   * directly, so it is set here and sent, rather than being wound toward.
   */
  setNotch(n) {
    const want = clamp(Math.round(n), MIN_NOTCH, MAX_NOTCH);
    // Watching somebody else, the telegraph is hers: a captain who has picked
    // a ship off the plot and is standing on her bridge rings up her engine
    // room, not his own two miles away.
    const conned = this.conned();
    if (conned !== this.shipId) {
      this.net.send({ t: 'notch', ship: conned, notch: want });
      return;
    }
    // In a fleet, the rest of it rings up the same: see the server's `notch`.
    if (this.ownSnap && this.ownSnap.fg) this.net.send({ t: 'notch', ship: this.shipId, notch: want });
    if (this.localShip.notch === want) return;
    this.localShip.notch = want;
    this.net.send({ t: 'input', notch: want });
  }

  /**
   * Into harbour, or out of it: the ship being conned is sent to the nearest
   * quay with room for her, or cast off from the one she is lying at.
   */
  toggleDock() {
    const ship = this.conned();
    const w = this.world;
    if (!w?.works?.cities?.some((c) => c.kind === 'harbor')) { this.hud.ribbon('NO HARBOUR', 'miss'); return; }
    const dk = this.docked?.get(ship) || 0;
    this.net.send({ t: dk ? 'undock' : 'dock', ship });
    // Cast off, her own telegraph is rung up with her.
    if (dk && ship === this.shipId && this.localShip.notch <= 1) this.localShip.notch = 2;
  }

  /**
   * Walk the camera over the battlefield.
   *
   * The view is not nailed to a hull. A drag with two fingers -- or shift and
   * the mouse -- takes it off whatever it was on and moves it across the sea,
   * as far as you like, and it stays where it is put. Tapping any mark on the
   * chart brings it back and recentres it on that.
   */
  /**
   * The free camera: on, off, and the only way in.
   *
   * It used to start the moment anybody shift-dragged or put two fingers on
   * the glass, which meant the camera wandered off its ship by accident and
   * there was nothing on screen to say it had. It is a thing you ask for now,
   * it shows that it is on, and picking anything off the plot puts it back.
   */
  freeCamera(on = !this.freeCam) {
    const want = !!on;
    if (want === !!this.freeCam) return;
    this.freeCam = want;
    const key = document.getElementById('free-cam');
    if (key) key.setAttribute('aria-pressed', want ? 'true' : 'false');
    if (want) {
      // She starts wherever the camera is already looking, so turning her on
      // does not move the picture.
      const here = this.focusPoint();
      this.roam = { x: here.x, z: here.z };
      if (this.watching) this.lookAt(null);
      this.hud.setWatchBanner({ name: 'the battlefield' }, false);
      this.hud.alert('Free camera, pick anything on the plot to come back');
    } else {
      this.roam = null;
      if (!this.watching) this.hud.setWatchBanner(null);
    }
    audio.click();
  }

  panCamera(dx, dy, dt) {
    // The camera walks whenever it is asked to. It used to be a mode with a
    // key of its own: the view was pinned to a hull until somebody found the
    // free-camera key, which meant a captain who wanted to look at his own
    // ship's side could not, and one who wanted to look at anything at all
    // after the guns stopped could not either.
    //
    // A two-fingered drag -- or shift and the mouse -- is a request to move
    // the view, and that is the whole of it. Except at a gun, where both hands
    // are on the training gear.
    if (this.gun || this.flight) return;
    if (!dx && !dy) return;
    const here = this.focusPoint();
    // Walking the view off a ship is how you let go of her: the camera starts
    // from where it already was, so nothing jumps, and from then on it is
    // yours rather than hers.
    //
    // But it has to be a walk and not a twitch. Letting go on the first pixel
    // meant anything that produced a stray pan -- a pinch that wobbled, a
    // finger settling, a trackpad's inertia -- dropped whoever was being
    // watched and put the camera in free cam. So a little travel has to
    // accumulate first, and it is thrown away as soon as the hand stops.
    if (this.watching) {
      this.panSlip = (this.panSlip || 0) + Math.hypot(dx, dy);
      if (this.panSlip < PAN_TO_LET_GO) return;
      this.roam = { x: here.x, z: here.z };
      this.lookAt(null);
    }
    this.panSlip = 0;
    // A walk, not a twitch: the director has taken the camera off the script.
    this.director?.tookCamera();
    if (!this.roam) this.roam = { x: here.x, z: here.z };
    // In the camera's own frame, and scaled by how far off it is standing:
    // panning a mile out has to move a mile, and panning alongside a ship has
    // to move a few metres.
    const reach = Math.max(60, this.camDistance) * 0.0022;
    const sn = Math.sin(this.yaw);
    const cs = Math.cos(this.yaw);
    // Screen right is the camera's starboard beam; screen up is away from it.
    this.roam.x += (-dx * cs - dy * sn) * reach;
    this.roam.z += (dx * sn - dy * cs) * reach;
    const H = (this.scene.world && this.scene.world.half) || 20000;
    this.roam.x = clamp(this.roam.x, -H, H);
    this.roam.z = clamp(this.roam.z, -H, H);
  }

  /** Where the camera is looking: a mark, a point it was walked to, or you. */
  focusPoint() {
    const w = this.watchPoint();
    if (w) return w;
    if (this.roam) {
      return { x: this.roam.x, y: this.scene.ocean.heightAt(this.roam.x, this.roam.z) * 0.5,
        z: this.roam.z, span: 200, eye: 12, roaming: true };
    }
    const ls = this.localShip;
    return { x: ls.x, y: this.scene.ocean.heightAt(ls.x, ls.z) * 0.5, z: ls.z,
      span: this.cls.hull.length, eye: 14 + this.cls.hull.superstructure * 12 };
  }

  /** Bring the camera home to your own bridge. */
  cameraHome() {
    this.freeCamera(false);
    this.roam = null;
    if (this.watching) this.lookAt(null);
    else this.hud.setWatchBanner(null);
  }

  /**
   * Whose bridge the controls answer.
   *
   * The ship being watched, if it is somebody else's; the ship your flag has
   * shifted to, if your own has gone; your own otherwise. Watching your own
   * wreck is watching, not conning -- the two used to be the same field, so
   * looking at her took the con off the division still fighting.
   */
  conned() {
    // At a gun, or aboard on foot (her bridge, her periscope), it is the ship
    // he is standing on: her keys along the foot, her dive key among them.
    if (this.gun && this.gun.ship != null && !this.shipGone(this.gun.ship)) return this.gun.ship;
    if (this.man && this.man.aboard && this.man.ship != null && !this.shipGone(this.man.ship)) return this.man.ship;
    if (this.watching && this.watching.kind === 'ship'
      && this.watching.id !== this.shipId) return this.watching.id;
    if (this.sunk && this.flag != null) return this.flag;
    return this.shipId;
  }

  /** Where the telegraph of the ship under orders stands. */
  connedNotch() {
    if (this.conned() === this.shipId) return this.localShip.notch;
    const s = this.shownShip();
    return s && typeof s.notch === 'number' ? s.notch : 1;
  }

  /** The snapshot of whoever is being read out at the bottom of the screen. */
  shownShip() {
    const id = this.conned();
    if (id === this.shipId) return this.ownSnap;
    const snap = this.snapshots[this.snapshots.length - 1];
    return snap ? snap.ships.find((s) => s.i === id) || null : null;
  }

  leave() {
    this.net.send({ t: 'leave' });
    this.onExit(this.result);
  }

  // --------------------------------------------------------------- loop ----

  /**
   * What the plate in the lower left says about what the camera is riding --
   * an aeroplane, a round or a torpedo, ours or theirs -- or null when it is
   * on a ship, whose own plate already says so.
   */
  specInfo() {
    const w = this.watching;
    if (!w) return null;
    const snap = this.snapshots[this.snapshots.length - 1];
    if (!snap) return null;
    const whose = (id) => (id ? this.names.get(id) : null);
    if (w.kind === 'plane') {
      const pl = (snap.planes || []).find((q) => q.i === w.id);
      if (!pl) return this.specWas || null;
      const type = typeOf(pl.k, pl.r || 'torpedo');
      const from = whose(pl.o);
      this.specWas = {
        what: PLANE_NAME[type] || 'Aircraft',
        sub: `${ROLE_NAME[pl.r] || 'Aircraft'}${pl.n > 1 ? ` · ${pl.n} aircraft` : ''}${from ? ` · from ${from}` : ''}`,
        team: pl.tm,
      };
      return this.specWas;
    }
    if (w.kind === 'bomber') {
      const bm = (snap.bombers || []).find((q) => q.i === w.id);
      if (!bm) return this.specWas || null;
      this.specWas = {
        what: BOMBERS[bm.b]?.name || 'Heavy bombers',
        sub: `${heavyRole(BOMBERS[bm.b])}${bm.n > 1 ? ` · ${bm.n} aircraft` : ''} · flown from ashore`,
        team: bm.tm,
      };
      return this.specWas;
    }
    if (w.kind === 'shell') {
      // The round under the camera, or the last one it was on while the
      // camera holds on the splash.
      const sh = (this.shellsNow || []).find((q) => q.i === w.id);
      if (sh) this.shellCal = { c: sh.c, bomb: !!sh.bm, tm: sh.tm };
      const cal = this.shellCal;
      if (!cal || !cal.c) return null;
      const from = this.shellIsBomb ? null : whose(w.ship);
      return {
        what: cal.bomb ? `${Math.round(cal.c)} mm bomb` : `${Math.round(cal.c)} mm shell`,
        sub: from ? `Fired by ${from}` : (cal.bomb ? 'Dropped by the squadron' : ''),
        team: cal.tm,
      };
    }
    if (w.kind === 'torp') {
      const tp = (this.torpsNow || []).find((q) => q.i === w.id);
      if (tp) this.torpWho = { o: tp.o, tm: tp.tm };
      const who = this.torpWho;
      const from = who ? whose(who.o) : null;
      return { what: 'Torpedo', sub: from ? `Launched by ${from}` : 'Launched by an unknown ship', team: who?.tm };
    }
    return null;
  }

  /**
   * The blast damage still to be put on the ships a burst has struck, a few
   * milliseconds of it a frame (see ShipView.blastSteps): the whole fleet is
   * struck in the same second, and done at once that was a frame of seconds.
   */
  stepBlasts() {
    // A ship the shock takes apart, one a frame: each is a hull cut up.
    if (this.shatterQ && this.shatterQ.length) {
      const job = this.shatterQ.shift();
      try { job(); } catch (e) { console.error('Steel Currents: shatter', e); }
    }
    const q = this.blasts;
    if (!q || !q.length) return;
    // Every ship struck is worked on in the frame she is struck, a few steps
    // of each in turn -- not one after another, which left the last ship in
    // a fleet waiting seconds for her char behind the rest. Her own ship
    // (first in the line) gets the most.
    const until = performance.now() + 4;
    let lap = 0;
    while (q.length && performance.now() < until) {
      for (let i = 0; i < q.length && performance.now() < until; i++) {
        const steps = i === 0 && q[0].own ? 8 : 3;
        // The clock is read between every step, not every few: one step can
        // be a few milliseconds on a big ship, and eight of them unchecked
        // were the frame-long hitch after a burst.
        for (let k = 0; k < steps && (k === 0 || performance.now() < until); k++) {
          let r;
          try { r = q[i].next(); } catch (e) { r = { done: true }; console.error('Steel Currents: blast damage', e); }
          if (r.done) { q.splice(i, 1); i--; break; }
        }
      }
      if (++lap > 64) break;
    }
  }

  update(dt) {
    this.stepBlasts();
    // The shock of a burst reaching the eye: the picture is hit, hard, the
    // moment the front arrives -- not when the flash was seen.
    {
      const j = this.scene.nukes.takeJolt();
      if (j > 0) this.shake = Math.max(this.shake || 0, 0.8 + 2.4 * j);
    }
    const ls = this.localShip;
    const settings = getSettings();
    if (this.torpLast && this.torpLast.t > 0) this.torpLast.t -= dt;
    this.stepKaiten(dt);
    this.penCam?.update(dt);
    this.hud.setSpecPlate(this.specInfo());
    // A clock for whatever on a ship moves of its own accord: the carrier's
    // lifts and her launch cycle run off this. It is wall time, not a sum of
    // frame steps -- a launch takes twelve seconds because that is how long it
    // takes, and accumulating dt made it take twelve seconds of frames, which
    // on a slow machine is a minute and a half.
    // Wall time run at the battle's own rate: sped up, the deck is worked as
    // much faster as everything else is.
    {
      const wall = performance.now() / 1000;
      const step = this.wallAt === undefined ? 0 : clamp(wall - this.wallAt, 0, 1);
      this.wallAt = wall;
      this.time = this.time === undefined ? wall : this.time + step * (this.timeScale || 1);
    }
    // And a frame's worth of battle, for everything that moves with it -- the
    // aircraft, the wrecks, the smoke and the sea. The camera and the hand on
    // the controls stay at the speed of life.
    const sdt = dt * (this.timeScale || 1);

    // The helm answers the chart, not a wheel. Steered here as well as on the
    // server, and by the same shared code, so the hull the player is watching
    // is going where the authority is taking her instead of arguing with it
    // every tick.
    if (!this.sunk) {
      ls.wayX = this.wayX ?? null;
      ls.wayZ = this.wayZ ?? null;
      if (ls.dock && Number.isFinite(ls.dock.wheel)) ls.rudderCmd = ls.dock.wheel;
      else if (!steerToWaypoint(this.local, ls)) ls.rudderCmd = 0;
      if (ls.wayX === null) { this.wayX = null; this.wayZ = null; }
    }

    // Look. While the camera is off watching somebody else the drag walks that
    // orbit instead, and the guns hold the bearing they were left laid on —
    // swinging the whole main battery every time a captain glances at another
    // ship is not what glancing at another ship should do.
    // Standing at a gun, the drag lays the gun; it does not also swing the
    // ship's own fire control. This block used to run first every frame and
    // take the movement before the sight could ask for it, so a captain at a
    // gun could not move the camera at all.
    // Behind a searchlight the drag trains the lamp, and nothing else -- until
    // the camera is wanted for something else, which takes you off it.
    if (this.lamp && (this.watching || this.flight || this.gun || this.sunk)) this.leaveLamp(true);
    if (this.lamp) this.trainLamp(dt);
    // On his own two feet, the drag turns his head and the stick and the keys
    // walk him; anything that wants the camera for something else takes him
    // back to the bridge.
    if (this.man && (this.watching || this.flight || this.gun || this.lamp)) this.leaveMan(true);
    if (this.man) this.stepMan(dt);
    // Anything else that wants the camera takes him off her.
    if (this.cabin && (this.watching || this.flight || this.gun || this.lamp || this.man)) this.leaveCabin();
    if (this.cabin) this.stepCabin(dt);
    // Not while flying, either: the mouse is the pilot's then (see stepFlight),
    // and taking it here turned the ship's camera behind the cockpit while the
    // aeroplane held her nose on the middle of the screen.
    if (!this.watching && !this.flight && !this.gun && !this.lamp && !this.man && !this.cabin) {
      const m = this.input.takeMouse();
      const zoom = this.scoped ? 0.35 : 1;
      this.yaw = wrapAngle(this.yaw + m.x * zoom);
      // Far enough either way that the orbit can be walked from overhead to
      // under her keel. The old stop at 0.55 was about thirty degrees of
      // looking down, which is nowhere near the water.
      this.pitch = clamp(this.pitch + m.y * zoom, -0.87, 1.16);
      this.updateAimPoint();
    }

    // And the pan, which walks the whole view across the battlefield. It works
    // whether you are on your own bridge or watching somebody else -- walking
    // away from a contact is how you let go of it.
    const pan = this.input.takePan();
    if (this.man || this.cabin) { pan.x = 0; pan.y = 0; }
    // The moment the hand stops, whatever it had walked so far is forgotten.
    // Otherwise a twitch here and a twitch a minute later eventually add up to
    // a walk and let go of a ship nobody meant to let go of.
    if (!pan.x && !pan.y) this.panSlip = 0;
    this.panCamera(pan.x, pan.y, dt);
    // The arrow keys do the same for anyone who would rather not hold shift.
    const ARROW = 340 * dt;
    const kx = (this.input.down('ArrowRight') ? 1 : 0) - (this.input.down('ArrowLeft') ? 1 : 0);
    const ky = (this.input.down('ArrowDown') ? 1 : 0) - (this.input.down('ArrowUp') ? 1 : 0);
    // Conning Monster One, they turn her head instead: where her jaws go
    // into the ship ahead of her or in her hands -- left and right along
    // it, up to her upperworks and down to her waterline.
    const jaws = this.conningMonster() ? readMonsterWire(this.shownShip()?.mo) : null;
    if (jaws && (jaws.act === 'bite' || jaws.holdId)) {
      if (kx || ky) {
        const a = this.moAim || { x: 0, y: 0 };
        this.monsterAim(a.x + kx * 1.4 * dt, a.y - ky * 1.4 * dt);
      } else this.flushMonsterAim();
    } else if ((kx || ky) && !this.man) this.panCamera(-kx * ARROW, -ky * ARROW, dt);
    else if (jaws) this.flushMonsterAim();

    // Predict our own hull, then take up whatever is left of the difference
    // between her and the server's version of her. See correctOwn.
    const now = performance.now() / 1000;
    // Monster One going in under a ship, or up through her from below, is
    // steering herself and setting her own pace: her captain's helm and
    // telegraph are not hers just now (monsterHelmHeld). Predicted on the
    // server's helm and telegraph, not his, or she would be drawn swimming
    // off where he was steering while the battle has her under the keel.
    const held = monsterHelmHeld(ls) && this.ownSnap;
    const myNotch = ls.notch;
    if (held) {
      if (typeof this.ownSnap.notch === 'number') ls.notch = this.ownSnap.notch;
      if (Number.isFinite(this.ownSnap.rud)) ls.rudderCmd = this.ownSnap.rud;
    }
    predictShip(this.local, ls, this.stepOwnClock(now, dt));
    if (held) ls.notch = myNotch;
    this.takeUpFix(dt, now);

    if (now - this.lastInputSent > 1 / INPUT_HZ) {
      this.lastInputSent = now;
      // Only the telegraph goes up the wire now. Her helm follows the course
      // her captain laid off, and her guns are her own gunnery officer's.
      this.net.send({ t: 'input', notch: ls.notch });
    }

    // (Nor may the cockpit: it comes before every ship and shell is placed.)
    try { this.stepFlight(dt, sdt); } catch (e) { this.fault('the cockpit', e); }
    // (The camera, the helm and the guns go on, whatever would not be drawn.)
    try { this.syncEntities(sdt); } catch (e) { this.fault('the battle', e); }
    // After the entities, because the camera rides an interpolated round and
    // syncEntities is what interpolates them.
    this.stepShellCam(dt);
    this.stepMissiles(dt, this.snapshots[this.snapshots.length - 1]);
    // The key is there whenever there is a ship whose guns you could follow,
    // and lit while the camera is on a round. Offered only from the bridge --
    // there is nothing to ride from inside an aeroplane.
    // Whose armament the arsenal panel is listing. An aeroplane in hand -- hers
    // if one is being flown, hers if one is being watched -- and the ship's
    // when there is neither.
    const air = this.airInHand();
    this.hud.setAirArsenal?.(air ? airArsenal(air.kind) : null);
    // A turret on an aeroplane that has gone is a turret nobody is in.
    if (this.turret && (!air || air.id !== this.turret.id)) {
      this.turret = null;
      this.hud.setAirGun(null);
    }
    this.stepGunner(dt);
    this.stepGunSight(dt);
    // The spouts of a manned heavy's rounds, as they get to the sea.
    if (this.spouts && this.spouts.length) {
      this.spouts = this.spouts.filter((q) => {
        if (q.at > this.time) return true;
        this.scene.effects.spout(q.x, q.z, q.cal);
        return false;
      });
    }
    // The key is offered for a salvo from the bridge, and for a stick whenever
    // a squadron is being watched or flown -- a pilot in a Lancaster has as
    // much reason to watch his own bombs down as a gunnery officer has.
    this.hud.setShellCam(
      !!this.bombSource() || (!this.flight && !!this.shellSource()),
      this.shellCam,
    );
    this.recoilClock += dt;
    // A director's camera always has somewhere to be. Let go of whatever it
    // was on, it stays over the spot rather than going home to a bridge that
    // is not there.
    if (this.director) {
      const w = this.watching && this.watchPoint();
      if (w) this.dirFocus = { x: w.x, z: w.z };
      else if (!this.roam) this.roam = this.dirFocus ? { ...this.dirFocus } : { x: 0, z: 0 };
    }
    this.director?.beforeCamera();
    this.updateCamera(dt);
    this.closeFrame(dt);
    this.director?.afterCamera();
    this.scene.camera.updateMatrixWorld();
    // The sights on the glass are worked out of the camera this frame has
    // just been given, so they sit on what is drawn.
    if (this.flight) this.paintSights();
    audio.listen(this.scene.camera);
    // And the ground, if anything has taken a piece out of it since the last
    // frame. Held off for a moment after the last hit rather than done on the
    // hit, because a salvo of nine lands in under a second.
    this.scene.syncGround(dt);
    this.scene.update(sdt);


    const ownForHud = this.ownSnap
      ? { ...this.ownSnap, v: ls.speed, h: ls.heading, notch: ls.notch, rud: ls.rudderCmd, maxHp: this.cls.hp }
      : null;
    const snap = this.snapshots[this.snapshots.length - 1];
    // The plate at the bottom reads whichever bridge you are standing on. Your
    // own hull comes off the local prediction so the telegraph and the heading
    // answer the instant they are worked; anybody else's comes off the wire.
    const other = this.conned() === this.shipId ? null : this.shownShip();
    const shown = other
      ? { ...other, maxHp: getClass(other.c).hp }
      : ownForHud;
    if (shown) this.hud.setShown(shown.c);
    this.hud.update(shown, snap);
    this.hud.setTarget(readTarget(shown, snap, ls));
    // The gun being laid by hand, if there is one: where the layer is holding
    // goes up the wire ten times a second, which is often enough for the
    // training gear to follow him and rare enough not to be a stream.
    if (this.gun) {
      const at = this.gunAimPoint();
      if (at) {
        this.gunTell = (this.gunTell || 0) - dt;
        if (this.gunTell <= 0) {
          this.gunTell = 0.1;
          this.net.send({
            t: 'lay', ship: this.conned(),
            x: Math.round(at.x), z: Math.round(at.z), y: Math.round(at.y),
          });
        }
        this.hud.setGunReading(this.gun, at, shown);
      }
    }
    // The board only turns while it is being looked at.
    if (this.armsBoard && this.hud.panel === 'arms' && this.hud.armsShown) {
      // Live, because a gun's condition is a thing that changes while you are
      // looking at it: a turret goes out under a shell and the marker for that
      // turret and no other turns red where the captain is watching.
      this.buildBoard(this.armsBoard, shown);
      this.armsBoard.setMountCondition(this.mountCondition(this.armsRow));
      this.armsBoard.update(null, dt);
    }
    if (this.targetView && this.hud.panel !== 'targeting') this.targetView.rest();
    if (this.targetView && this.hud.panel === 'targeting') {
      // Whoever is being read out: your own ship, or the one you are watching.
      const id = this.conned();
      const c = id === this.shipId ? this.cls.id : shown?.c;
      if (c) {
        this.targetView.build(c);
        this.targetView.follow(this.scene.shipViews.get(id));
        this.targetView.setHits(id, this.hitBook.of(id));
        this.targetView.render();
      }
      // The enemy boxes over her, four times a second.
      this.foeDue = (this.foeDue || 0) - dt;
      if (snap && shown && c && this.foeDue <= 0) {
        this.foeDue = 0.25;
        const cls = getClass(c);
        const myTeam = shown.tm ?? this.team;
        const sx = id === this.shipId ? ls.x : shown.x, sz = id === this.shipId ? ls.z : shown.z;
        const foes = (snap.ships || [])
          .filter((q) => q.a && q.tm !== myTeam)
          .map((q) => ({ i: q.i, n: q.n || 'Contact', c: q.c, d: Math.hypot(q.x - sx, q.z - sz) }))
          // And the guns ashore: a mounting can be put on a battery by name
          // the same way it is put on a ship.
          .concat((snap.batteries || [])
            .filter((g) => g.al && g.tm !== myTeam)
            .map((g) => ({ i: g.i, n: BATTERIES[g.b]?.name || 'Battery', c: null,
              d: Math.hypot(g.x - sx, g.z - sz) })))
          // And the town and the sea walls, which anybody's guns may be put
          // on: each is laid on the point of it that is still standing.
          .concat(worksTargets(this.scene.world, snap.time || 0)
            .filter((w) => w.alive)
            .map((w) => ({ i: w.id, n: w.name, c: null, works: w.kind,
              left: w.left, d: Math.hypot(w.x - sx, w.z - sz) })))
          .sort((p, q) => p.d - q.d);
        const dp = new Map(dpMounts(cls).map((m) => [m.i, m.gun.range]));
        const reach = (t) => (t.kind === 'main' ? cls.gun?.range : t.kind === 'sec' ? cls.secondary?.range
          : t.kind === 'dp' ? dp.get(t.i) : cls.torpedoes?.range) || 0;
        this.hud.paintTargetFoes(foes, shown.as || {}, reach, shown.of || [], shown.ko || []);
      }
    }
    if (this.board && this.hud.panel === 'dmg') {
      this.buildBoard(this.board, shown);
      // Every hit she has taken, where it struck, out of her damage book.
      const id = this.conned();
      this.board.setHits(id, this.hitBook.of(id));
      this.board.setWater(shown?.wt, shown?.cw);
      this.board.setBulkheads(shown?.bh);
      // What is burning, and where the sea is running -- in through her
      // plating, or back out of it once the pumps are going.
      this.board.setFires(shown?.fr, shown?.fd, shown?.fh, shown?.pa);
      // And a line under it: what is burning, how deep, and the fire main.
      this.hud.boardStatus?.(shown);
      this.board.setFlow(shown?.fw, shown?.fs);
      this.board.update(shown?.sec, dt);
      this.paintDamage(id, shown);
    }
    // The plot is always drawn round your own hull, whoever the camera is on:
    // it is your chart table, and the mark in the middle of it is you.
    // Twenty times a second, which is as often as anything on it moves far
    // enough to see; painting it every frame cost more than the rest of the
    // HUD together.
    this.plotDue = (this.plotDue || 0) - dt;
    if (snap && this.plotDue <= 0) {
      this.plotDue = this.mapBig ? 1 / 30 : 1 / 20;
      this.hud.drawMinimap(ownForHud && { ...ownForHud, i: this.shipId, x: ls.x, z: ls.z }, this.visibleShips(), snap);
      if (this.commandBat) this.stepBatteryCommand(snap);
      if (this.troop) this.stepTroopCommand();
    }
    if (this.showScores) this.hud.showScoreboard(this.roster, this.shipId, true);
    this.eventLog?.update(dt, Number.isFinite(this.renderST) ? this.renderST : null);
  }

  /**
   * The words under the damage board: what has cost her what, her spaces that
   * are making water and her bulkheads that are going, and every hit on her,
   * the newest first. Only when any of it has changed.
   */
  paintDamage(id, shown) {
    if (!shown || !this.hud.boardReport) return;
    const cls = getClass(shown.c);
    const book = this.hitBook.of(id);
    const key = `${id}|${book.v}|${shown.cw || ''}|${shown.bh || ''}|${shown.hu ? Object.values(shown.hu) : ''}|${this.hitPicked || 0}|${this.roster?.length || 0}`;
    if (key === this.reportKey && !this.hud.reportStale) return;
    this.reportKey = key;
    const C = compartmentsOf(cls);
    const wet = [];
    C.cells.forEach((c, i) => {
      const v = shown.cw ? shown.cw[i] || 0 : 0;
      if (v >= 1) wet.push({ name: c.name, pct: Math.min(100, v) });
    });
    const heads = [];
    C.heads.forEach((h, i) => {
      const v = shown.bh ? shown.bh[i] || 0 : 0;
      if (v > 5) heads.push({ open: v >= 35, name: `${C.cells[h.a].name} / ${C.cells[h.b].name}` });
    });
    const clock = (t) => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}`;
    this.hud.boardReport({
      sources: damageBySource(shown.hu, book.rows, cls.hp),
      wet: wet.sort((a, b) => b.pct - a.pct), heads,
      picked: this.hitPicked || 0,
      hits: book.rows.slice().reverse().map((r) => {
        const by = r[ROW.by] && r[ROW.by] !== id ? this.whoIs(r[ROW.by])?.captain || this.batteryName(r[ROW.by]) : null;
        const lv = r[ROW.lv];
        return {
          id: r[ROW.id], at: clock(r[ROW.t]), what: whatOf(r), where: whereOf(r, C.cells, cls), by,
          // How deep a bomb got: through so many of her decks.
          deep: lv ? `through ${lv} deck${lv === 1 ? '' : 's'}` : null,
          pct: (r[ROW.dmg] / Math.max(1, cls.hp)) * 100, mark: r[ROW.x] !== null,
          tone: MARK_KIND[r[ROW.kind]] || 'pen',
        };
      }),
    });
  }

  /** One hit picked out, off the board or off the list under it (0 for none). */
  pickHit(id, turn) {
    this.hitPicked = id && id !== this.hitPicked ? id : 0;
    if (turn) this.board?.select(this.hitPicked, true);
    else this.board?.select(this.hitPicked);
    this.reportKey = null;
  }

  /** Where the guns are laid: the sea point under the crosshair. */
  updateAimPoint() {
    const cam = this.scene.camera;
    const dir = new THREE.Vector3(0, 0, -1).applyQuaternion(cam.quaternion);
    const maxRange = this.cls.gun.range;
    const origin = cam.position;
    if (dir.y < -0.001) {
      const t = -origin.y / dir.y;
      const p = origin.clone().addScaledVector(dir, t);
      const d = dist(this.localShip.x, this.localShip.z, p.x, p.z);
      if (d <= maxRange) { this.aimPoint.copy(p); return; }
    }
    // Above the horizon or beyond the guns: aim at maximum range on this bearing.
    const flat = new THREE.Vector3(dir.x, 0, dir.z).normalize();
    this.aimPoint.set(
      this.localShip.x + flat.x * maxRange,
      0,
      this.localShip.z + flat.z * maxRange,
    );
  }

  /** Whether this is a sea that breaks over ships. */
  get storm() {
    return (getWeather(this.world?.weather).swell || 1) > 1;
  }

  visibleShips() {
    const snap = this.snapshots[this.snapshots.length - 1];
    return snap ? snap.ships : [];
  }

  /** Interpolate every remote entity and drive its view model. */
  syncEntities(dt) {
    this.stepMonsterLumps(dt);
    // A ship the atomic shock took apart before she was ever drawn, now that
    // she is.
    if (this.pendingShatter && this.pendingShatter.size) {
      const now = performance.now();
      for (const [id, q] of this.pendingShatter) {
        if (now > q.until) { this.pendingShatter.delete(id); continue; }
        if (!this.scene.shipViews.get(id)) continue;
        this.pendingShatter.delete(id);
        try { this.onEvents([q.ev], true); } catch (e) { console.warn('Steel Currents: shatter', e); }
      }
    }
    if (!this.snapshots.length) return;
    // On the server's clock, not on the arrival times. See onSnapshot.
    const pair = this.snapshotPair(this.stepRenderClock());
    this.releaseLate();
    // The sea runs on the server's clock, so the wave that the simulation
    // says is over a turret is the wave that is drawn over it.
    if (Number.isFinite(this.renderST)) this.scene.ocean.clock = this.renderST;
    if (!pair) return;
    const { a, b, t, ahead } = pair;
    // How long this frame may spend finding where new fires stand (see
    // fireseats.js). Each is rays let down through her whole model, and an
    // atomic burst sets every compartment of every ship in reach alight in
    // the same instant: found all at once, that was a frame of a second or
    // more. Spread over the next few frames instead, a fire stands up a
    // frame or two later than it caught, which nobody can see.
    this.seatBudget = 3;

    // A ship conned off the chart holds the con until she sinks or drops off
    // the plot altogether. She used to have to be in `ships` -- which an
    // enemy the lookouts have lost is not -- and the con snapped back to your
    // own bridge a tick after you gave it away.
    if (this.selected !== this.shipId) {
      const still = a.ships.some((s) => s.i === this.selected && s.a)
        || (a.contacts || []).some((s) => s.i === this.selected);
      if (!still) {
        const gone = this.selected;
        this.selected = this.shipId;
        this.hud.setSelected(this.selected);
        if (this.flag === gone) this.flag = null;
        // Only the camera that was on her comes off her. It used to drop any
        // watch at all, which took a captain who was watching his own ship go
        // down off her the moment the ship his flag had shifted to sank too.
        // And not while she is still there to watch: a ship going down is
        // the thing worth watching, and the camera stays on her, where it
        // was, until there is nothing left of her to draw.
        if (this.watching && this.watching.kind === 'ship'
          && this.watching.id === gone && !this.scene.shipViews.get(gone)?.group.visible) this.lookAt(null);
      }
    }
    const seen = new Set();
    // What each ship sounds like this frame, for the audio to pick the nearest
    // of: how hard she is steaming, and whether she is going down.
    const heard = [];
    this.lying = [];
    for (const s of a.ships) try {
      seen.add(s.i);
      const prev = b ? b.ships.find((x) => x.i === s.i) : null;
      // A hull whose model has not come down yet -- a ship that joined the
      // battle after it began, of a class nobody had asked for, or one the
      // line was too weak or too dead to bring in -- is asked for again, and
      // drawn meanwhile as the hull generated off her class (see buildModel),
      // rather than left out of the picture until it lands -- and is built
      // again as herself once it has (see getShipView).
      if (this.under && this.under.has(s.i)) {
        if (!s.a && !s.go) { this.seep(this.under.get(s.i), s, dt); continue; }
        this.under.delete(s.i);     // (a replay run back to when she was afloat)
      }
      if (!shipReady(s.c)) loadShips([s.c], null, { quiet: true }).catch(() => {});
      const view = this.scene.getShipView(s.i, s.c, s.tm, s.i === this.shipId);
      const isSelf = s.i === this.shipId;
      const pose = poseBetween(s, prev, t, ahead);
      // Our own hull off our own prediction while she is a ship; once she has
      // stopped being one there is nothing to predict, and she is drawn where
      // the battle has her like any other wreck -- the prediction and the
      // correction pulling against each other over a dead hull is what had
      // her shuffling back and forth as she went down.
      const own = isSelf && s.a;
      const x = own ? this.localShip.x : pose.x;
      const z = own ? this.localShip.z : pose.z;
      const h = own ? this.localShip.heading : pose.h;

      // She takes the attitude the water under her puts on: the sea is sampled
      // at her bow, her stern and both beams, so a hull two hundred metres long
      // rides the swell rather than following every wave in it.
      const cls = getClass(s.c);
      // Monster One is not a hull riding the sea: she is driven off her own
      // wire and her own rig, and nothing below is anything to her.
      if (cls.monster) { this.driveMonster(view, s, a, x, z, h, isSelf ? this.localShip.speed : pose.v, isSelf, dt, heard); continue; }
      const att = this.scene.ocean.attitude(x, z, h, cls.hull.length, cls.hull.beam);
      const speed = isSelf ? this.localShip.speed : pose.v;
      view.group.position.set(x, 0, z);       // her height is the seakeeping's
      view.group.rotation.set(0, 0, 0);
      view.group.rotation.order = 'YXZ';
      view.group.rotation.y = h;
      // Neither her pitch nor her roll is the angle of the water: both are her
      // own, swung on her own periods against what the sea is doing to her.
      // How much she moves is a matter of how big she is. Her lean in a turn
      // is not the sea's: the sim works it out (see leanFor) and it is added
      // below.
      view.sea.ride = this.ride || (this.ride = rideOf(this.world));
      // A ship going down has the sea in her, and a hull full of water does
      // not lift and roll to every wave the way a buoyant one does: the
      // deeper she is settled, the less of the sea's motion she takes up, so
      // a sinking ship goes down steadily instead of bobbing and swaying.
      {
        const fb = freeboardOf(cls);
        const settle = clamp((view.sinkY || 0) / Math.max(1, fb), 0, 1);
        const calm = !s.a ? 0.15 : 1 - 0.75 * settle;
        const r = this.ride;
        view.sea.ride = { heave: r.heave * calm, tilt: r.tilt * calm };
        // And how she moves in it: waterlogged she wallows, and under way
        // she squats by the stern. See Seakeeping.
        view.sea.load = settle;
        view.sea.speed = s.a ? speed : 0;
      }
      const sea = view.sea.step(att, dt, 0);
      // How she is floating, on top of what the sea is doing to her: the water
      // inside her has put her deeper, laid her over to one side, and pulled
      // one end of her down. All three come off the wire and none of them is
      // an animation -- they are what her flooding works out to.
      // Between the two snapshots, like her position, and eased: the wire
      // says how she is floating fifteen times a second, and drawn straight
      // off it a ship listing and settling goes over and down in steps.
      view.setFloating(floatBetween(s.fo, prev && prev.fo, t), dt);
      // And how deep, if she is a boat. Her own bridge predicts it locally so
      // the order answers at once; everyone else takes it off the wire.
      if (cls.dive) {
        view.setDive(isSelf ? this.localShip.depth : (s.d || 0), s.to || 0);
        view.stepDive(dt);
      }
      // The B-25s still on her flight deck: one fewer for each that has gone.
      if (s.dl != null) view.group.userData.deckload?.(s.dl);
      // The Kaiten still on her cradles: each gone from her deck the moment
      // it is pushed off it.
      if (s.kg != null) view.group.userData.kaitens?.(s.kg);
      // A landing craft's ramp, down on the beach or wound up.
      if (cls.ramp) view.group.userData.ramp?.(Boolean(s.rp), dt);
      view.group.position.y = sea.heave - 1.0 - view.sinkY - (view.depth || 0) - (sea.squat || 0);
      view.group.rotation.x = sea.pitch + view.trimBy + (sea.runTrim || 0);
      // Laid over by what is inside her, and leaning outward in a turn: ours
      // off her own prediction so it answers the helm at once.
      const lean = isSelf ? (this.localShip.lean || 0) : view.leanBy;
      // And rolling to the wave off a near miss, which is the server's to know:
      // nothing aboard her predicts where the next shell is going to fall.
      // Eased toward, because it comes fifteen times a second and a roll stepped
      // at that rate shudders.
      view.rockNow = (view.rockNow || 0) + ((view.rockBy || 0) - (view.rockNow || 0)) * (1 - Math.exp(-dt / 0.09));
      view.group.rotation.z = sea.roll - view.heelBy - lean - view.rockNow;
      // Something gone off below: she shudders through her length, sharply
      // and then dying away, as a hull does when a space inside her lets go.
      if (view.shudder) {
        const S = view.shudder;
        S.t += dt;
        const k = Math.exp(-S.t * 5.5);
        view.group.position.y += S.a * k * Math.sin(S.t * 38);
        view.group.rotation.x += S.p * k * Math.sin(S.t * 31 + 1);
        view.group.rotation.z += S.r * k * Math.sin(S.t * 27 + 2);
        if (S.t > 1.2) view.shudder = null;
      }
      // Every ship's guns are laid by her own gunnery officer now, ours
      // included, so the bearings all come off the wire.
      const turrets = s.tu;
      // Between snapshots like the hull is, or a turret training round steps
      // across the sky fifteen times a second.
      const turretsNext = prev && prev.tu;
      // A turret whose compartment has been shot out of the ship is finished:
      // it sits there canted over on its roller path, and the bearing on the
      // wire is nobody's any more.
      if (turrets) {
        turrets.forEach((ang, i) => {
          const tur = view.turrets[i];
          const to = turretsNext ? turretsNext[i] : undefined;
          const at = to === undefined ? ang : ang + angleDelta(ang, to) * t;
          // Laid onto it rather than set to it: a turret on its bearing stays
          // on it until the bearing has really moved, and starts and stops
          // like a thousand tons on a roller path (see glide in mounts.js),
          // so the hundredths of a degree the solution wanders by do not
          // shiver the barrels across the screen.
          if (tur && tur.userData.laid !== false) {
            const st = tur.userData.lay || (tur.userData.lay = {});
            if (st.seen === undefined) { tur.rotation.y = at; st.seen = 1; }
            else tur.rotation.y += glide(st, 't', angleDelta(tur.rotation.y, at), 0.5 * dt, dt, 0.005);
          }
        });
      }
      // And everything else that trains: her secondary mountings and her
      // tubes off the snapshot, her light battery off the aircraft overhead.
      view.layMounts(s.se, s.sl, s.tt, this.planesNow, dt, s.te, s.rt, s.rl);
      // Her anti-aircraft rocket mountings, where the simulation has them.
      view.layRockets(s.at, s.ae, dt);
      // Her box launchers, up or down.
      if (s.ml) view.layLaunchers(s.ml, dt);
      // Her searchlights: ours off our own hand, so a lamp answers at once;
      // everybody else's off the wire.
      if (view.lamps) {
        const lit = !s.a ? null : isSelf ? (this.sunk ? null : this.ownLamps()) : unpackLamps(s.lp);
        view.lamps.set(lit, dt, this.scene.scene.fog);
      }
      if (s.a && (s.dk === 2 || s.dk === 3 || s.dk === 4)) this.lying.push({ id: s.i, view, state: s.dk, x: view.group.position.x, z: view.group.position.z });
      // And her screws, at the rate her speed sets.
      view.spinScrews(s.v, dt);
      // And her rudders, where her helm has them: ours off our own wheel.
      view.steer(own ? this.localShip.rudder : s.rud, dt);
      // Her way, so anything blown off her leaves with it rather than
      // stopping dead in the air where it was standing.
      view.speedNow = speed;

      // What is left of her, compartment by compartment. Nothing is torn out
      // of her here and there is no flash: a length of hull that has been shot
      // to pieces looks that way because every shell that did it took a piece
      // of her plating with it, one hit at a time -- see shellDamage. All this
      // does now is let go of what was standing on a compartment that no
      // longer has anything left holding it. See setCondition.
      view.setCondition(s.sk);
      // And whatever has gone down through a hole in her deck.
      if (s.dn) view.setFallen(s.dn);
      if (s.wk) view.setKnocked(s.wk);
      // Thrown off her altogether, and what state the guns still on her are in.
      if (s.tz) view.setTossed(s.tz);
      if (!view.rupture) view.setGunStates(s.gs);

      // Anything on her that works itself -- a carrier's lifts, so far.
      view.group.userData.step?.(this.deckClock(view));
      // And anything it has dropped into the sea: a fish off her tubes going
      // in alongside, in her own frame -- a splash where it goes in, and the
      // running torpedo picked up from that spot and that depth. One pushed
      // out of a tube under the water makes no splash at all.
      const dropped = view.group.userData.dropped;
      if (dropped && dropped.length) {
        view.group.updateMatrixWorld(true);
        for (const p of dropped.splice(0)) {
          const w = view.group.localToWorld(p.clone());
          if (!p.wet) this.scene.effects.splash(w.x, w.z, 120);
          this.scene.torpedoes.seed(w.x, p.wet ? w.y : 0, w.z);
        }
      }

      // A ship going down does not leave a wake. She has stopped making way
      // through the water and started settling into it, and a Kelvin pattern
      // streaming away from a hull that is standing on end is nonsense -- so
      // the moment she founders the track stops being laid and what she left
      // behind her goes out of the water.
      // And neither does a boat that is under it. A Kelvin pattern is made by
      // a hull pushing the surface aside, and a submarine at thirty metres is
      // not touching the surface at all -- the wake she left on the way down
      // washes out behind her and there is nothing to see.
      // Nor one that is sinking but still in the fight, or one gone under.
      const foundering = !s.a || s.sg || s.go || s.un || Number.isFinite(s.sn)
        || view.going || (view.depth || 0) > 1.2;
      // And a ship lying stopped makes no wake: what she laid while she was
      // under way washes out behind her in a few seconds, and nothing more
      // comes off her until she gathers way again.
      // Going astern is the same, as far as her wake goes: the track is laid
      // from her stem, and backing down over it laid a fresh band of white
      // out ahead of her while the old wake was still there.
      const stopped = Math.abs(speed) < WAKE_MIN_SPEED || speed < 0;
      if (foundering) view.wake.stop(dt);
      else if (stopped) view.wake.stop(dt);
      else view.wake.update(dt, x, z, h, speed);
      const load = clamp(Math.abs(speed) / cls.maxSpeed, 0, 1);
      // How hard she is burning, for the founder to read. A ship that goes
      // down with fires still in her does not simply go down.
      view.burning = s.fr ? Math.max(...s.fr) / 9 : 0;
      // A ship that has stopped floating is not simply switched off. She is
      // still there, going down the way her water and her wreckage make her
      // go, and she is drawn until she is well under.
      //
      // What she is going down as comes off the same wire the damage panel
      // reads: what is left of her structure compartment by compartment, and
      // how much sea is in each of them. A hull shot to pieces goes quickly
      // and a hull with one hole in her takes her time -- see founder.
      // A wreck the battle is still sinking is drawn as the battle has her --
      // her depth, her list and her trim off the wire, the same as when she
      // was fighting -- so she goes on going down the way she was. Only once
      // the sea has closed over her does the picture take her the last of
      // the way.
      // A piece of her cut off before we were watching her: she is drawn
      // without it. The tear follows her from wherever she has been posed.
      if (s.ct && !view.severed) view.cutHer(s.ct[0], s.ct[1], null);
      // Nor a ship already in two, seen again after her view was let go of. (The
      // word of a break we did see comes first, and is given time to.)
      view.brokeFor = s.bk != null && !view.rupture ? (view.brokeFor || 0) + dt : 0;
      if (view.brokeFor > 3) view.breakHer(s.bk, true);
      if (!s.a && !view.going && !s.go) {
        let left = 0;
        let wet = 0;
        for (let i = 0; i < SECTIONS.length; i++) {
          left += (s.sk && s.sk[i] != null ? s.sk[i] : 9) / 9;
          wet += (s.wt && s.wt[i] != null ? s.wt[i] : 0) / 100;
        }
        const gone = this.sinkInfo?.get(s.i);
        view.founder({
          // How far further she can go before her keel is on the bottom.
          floor: seabedRoom(this.scene.world, { x: s.x, z: s.z, heading: s.h || 0 }, view.cls),
          heel: view.heelBy,
          trim: view.trimBy,
          broke: s.bk,
          wrecked: 1 - left / SECTIONS.length,
          water: wet / SECTIONS.length,
          rate: gone?.rate ?? null,
          capsize: !!gone?.capsize,
        });
      }
      if (view.going) {
        view.group.visible = view.stepFounder(dt);
      } else {
        view.group.visible = !!s.a || !!s.go;
      }
      view.stepCut(dt, this.scene.shipViews);
      // What her magazine threw into the air, coming down into the sea.
      const fell = view.stepRupture(dt);
      if (view.tossed || view.rupture) this.scene.trailThrown(view, dt);
      if (fell) {
        for (const w of fell) {
          const big = w.hull ? 1 : 0.45;
          this.scene.effects.splash(w.x, w.z, (260 + w.size * 18 + w.fall * 6) * big,
            { kind: w.hull ? 'bomb' : 'shell' });
          audio.splash(w.hull ? 900 : 300, { x: w.x, y: 1, z: w.z }, !!w.hull);
        }
      }
      if (view.throes.length) this.deathThroes(view, s, x, z, h);
      if (view.going && this.lostUnder(view, s, isSelf)) {
        (this.under || (this.under = new Map())).set(s.i, { t: view.going.t, oil: view.going.oil, wrecked: view.going.wrecked, len: cls.hull.length });
        this.scene.letGoOf(s.i);
        continue;
      }
      if (view.group.visible) {
        heard.push({
          id: s.i, x, z, load, len: cls.hull.length, sub: !!cls.dive,
          depth: cls.dive ? (isSelf ? this.localShip.depth : (s.d || 0)) : 0,
          alive: !!s.a,
          // Going down: settling with the sea in her, or a wreck still on
          // her way to the bottom.
          sinking: !s.a || Number.isFinite(s.sn),
        });
      }
      // Her ring on the water: from above, and at any height for a boat that is
      // down, since the ring is then all there is of her to see. It stays on
      // the surface over her, however deep she is.
      const under = !!cls.dive && !!s.a && !isSelf && (view.depth || 0) > 1.2;
      view.marker.visible = !isSelf && (this.camMode === 'tactical' || under);
      if (cls.dive) view.marker.position.y = 1.5 + (under ? view.depth : 0);
      if (cls.dive && !cls.monster) view.showDeep(under, this.scene.camera);

      // Funnel smoke and burning damage. Out of her own funnels, wherever
      // they are on her (see hull.funnels), and carried with her as she
      // rolls and pitches.
      // Not a boat's: she runs on diesels, and dives.
      if (s.a && view.group.visible) {
        if (s.sm) this.makeSmoke(view, s, h, dt);
        if (!cls.dive) this.scene.funnelSmoke.steam(s.i, cls, view.group, speed, h, dt, this.scene.camera.position, !!s.sm);
      }
      // Fires burn where they are burning. A fire is a thing in a compartment
      // now, and the wire says which compartments are alight and how hard, so
      // a hit forward puts a fire forward instead of somewhere on the ship in
      // general -- and a compartment that is well alight looks it.
      // And once she is under, nothing is burning. A fire needs a deck to
      // stand on: a wreck still on the surface burns, and the instant the last
      // of her goes down the flames go with her rather than being left alight
      // on the open sea.
      if (view.barbettes && view.barbettes.length && view.group.visible) {
        // The empty barbettes of the guns their magazines have blown off her.
        view.group.updateMatrix();
        view.barbettes = view.barbettes.filter((q, k) => {
          q.t += dt;
          if (view.onHer(FIRE_AT.set(q.x, q.y, q.z))) {
            this.scene.flames.at(`${s.i}:mag${k}`, FIRE_AT.x, FIRE_AT.y, FIRE_AT.z, Math.min(1, 1.3 * (1 - q.t / q.life)) * (0.5 + 0.5 * q.s), 5 + 9 * q.s, { v: speed, h });
          }
          return q.t < q.life;
        });
      }
      if (s.fr && (s.a || view.group.visible)) {
        const cls = getClass(s.c);
        // Where on her each burning compartment's fire stands, found once on
        // her own model (see fireseats.js) and carried in her own frame, so
        // the fire is on the deck or the superstructure that is alight and
        // goes with her as she heels, settles and steams.
        // Come apart, each fire goes with the piece of her it is on, and is out
        // when that has gone under: they used to burn on where she had been,
        // in the air between her two ends.
        view.group.updateMatrix();
        const way = { v: speed, h };
        for (let i = 0; i < SECTIONS.length; i++) {
          const heat = (s.fr[i] || 0) / 9;
          if (heat < 0.06) continue;
          view.fireSeats = view.fireSeats || new Map();
          let seats = view.fireSeats.get(i);
          if (!seats) {
            if (!(this.seatBudget > 0)) continue;
            // A few milliseconds of it a frame, one fire of hers at a time.
            const t0 = performance.now();
            if (!view.seeking) view.seeking = { i, it: findSeats(view, cls, SECTIONS[i], freeboardOf(cls)) };
            if (view.seeking.i !== i && (s.fr[view.seeking.i] || 0) / 9 >= 0.06) continue;
            if (view.seeking.i !== i) view.seeking = { i, it: findSeats(view, cls, SECTIONS[i], freeboardOf(cls)) };
            let r;
            const look = () => { do r = view.seeking.it.next(); while (!r.done && performance.now() - t0 < this.seatBudget); };
            // In pieces, she is looked over as she was built.
            if (view.rupture) view.rupture.asBuilt(look); else look();
            this.seatBudget -= performance.now() - t0;
            if (!r.done) continue;
            seats = r.value;
            view.seeking = null;
            view.fireSeats.set(i, seats);
          }
          // Out of the holes she has over it first (looked for again when she has more).
          const torn = view.holes ? view.holes.list.length : 0;
          if (torn && seats.torn !== torn) { seats.torn = torn; seats.holes = holeSeats(view, cls, SECTIONS[i], freeboardOf(cls)); }
          const mouths = seats.holes || [];
          for (let j = 0; j < mouths.length; j++) {
            const st = mouths[j];
            if (!view.onHer(FIRE_AT.set(st.x, st.y, st.z))) continue;
            this.scene.flames.at(`${s.i}:${i}:h${j}`, FIRE_AT.x, FIRE_AT.y, FIRE_AT.z, Math.min(1, heat * 1.1), st.span, way);
          }
          // The whole of the compartment goes up, not one column over it:
          // the hottest seat first, the others catching as it spreads.
          for (let j = 0; j < seats.length; j++) {
            const st = seats[j];
            // (A fire with a hole to come out of has less need of the deck.)
            const catchAt = (j === 1 ? 0 : 0.12 + 0.1 * j) + (mouths.length ? 0.3 : 0);
            if (heat < catchAt) continue;
            if (!view.onHer(FIRE_AT.set(st.x, st.y, st.z))) continue;
            this.scene.flames.at(`${s.i}:${i}:${j}`, FIRE_AT.x, FIRE_AT.y, FIRE_AT.z,
              heat * (j === 1 ? 1 : 0.85), st.span, way);
          }
        }
      }

    } catch (e) { this.fault('a ship', e); }
    // A ship in Monster One's hands is where her hands are, and one she has
    // thrown is up in the air: after every ship has been put where the sea has
    // her, and after Monster One has been posed.
    this.holdInHands(a.ships, dt, b, t);
    audio.ships(heard);

    for (const [id] of this.scene.shipViews) {
      if (!seen.has(id)) this.scene.park(id);
    }
    // One that has gone out of the battle altogether while nobody saw her.
    if (this.scene.parked?.size && (this.parkLook = (this.parkLook ?? 5) - dt) < 0) {
      this.parkLook = 5;
      for (const id of [...this.scene.parked.keys()]) {
        if (!seen.has(id) && !(a.contacts || []).some((c) => c.i === id)) this.scene.letGoOf(id);
      }
    }

    // The guns ashore. They do not move, so there is nothing to interpolate
    // but the training -- which is the only thing about them that changes.
    const gunsSeen = new Set();
    for (const g of a.batteries || []) try {
      gunsSeen.add(g.i);
      const tank = !!BATTERIES[g.b]?.tank;
      // A tank has no earthwork to cut, and moves: see placeTank.
      const view = this.scene.getBatteryView(g.i, g.b, g.tm, tank ? null : { x: g.x, y: g.y, z: g.z });
      const prev = b ? (b.batteries || []).find((x) => x.i === g.i) : null;
      const ang = prev ? g.a + angleDelta(g.a, prev.a) * t : g.a;
      if (tank) {
        this.placeTank(view, g, prev, t, ang, ahead);
        // What she drives into goes over ahead of her.
        if (g.al && !g.ab && this.scene.flora) {
          const p = view.group.position, was = view.trod;
          if (!was || Math.hypot(p.x - was.x, p.z - was.z) > 1) {
            this.scene.flora.fell(p.x, p.z, 3.5, view.group.rotation.y);
            view.trod = { x: p.x, z: p.z };
          }
        }
        view.marker.visible = this.camMode === 'tactical';
        if (!g.al) this.scene.flames.at(`bat:${g.i}`, view.group.position.x, view.group.position.y + 1.5, view.group.position.z, 0.4, 3);
        continue;
      }
      view.group.position.set(g.x, g.y, g.z);
      // The emplacement stands still; the mounting inside it trains. A model
      // with two mountings -- Townsley has a gun at each end -- turns both.
      if (g.al) for (const m of view.spin) m.rotation.y = g.h + ang;
      // Its guns run back when it fires and are walked home again.
      if (view.fired >= 0) {
        view.fired += dt;
        let home = true;
        for (const gun of view.guns) {
          const out = 0.07 + gun.stroke * 0.1, back = 0.55 + gun.stroke * 1.05;
          gun.node.position.z = -gun.stroke * recoilAt(view.fired, out, back);
          if (view.fired < out + back) home = false;
        }
        if (home) view.fired = -1;
      }
      this.scene.stepGun(view, g.i, dt, g.gd, !!g.al);
      // A launcher's rails come up for a ripple and go down again to be
      // loaded; and the rockets on
      // the rails are the ones the simulation says are still there.
      const L = view.launcher;
      if (L && g.al) {
        const up = g.fs ? 1 : 0;
        const want = up ? L.fire : L.travel;
        // Hurried if the ripple has started before they are up: a client
        // that missed frames must not show rockets leaving lowered rails.
        const step = (g.fs === 2 ? 0.8 : 0.2) * dt;
        view.elev += Math.max(-step, Math.min(step, want - view.elev));
        view.shut += Math.max(-dt, Math.min(dt, up - view.shut));
        L.pose(view.elev, view.shut);
        const gone = L.order.length - Math.min(L.order.length, g.rl ?? L.order.length);
        for (let k = 0; k < L.order.length; k++) L.rockets[L.order[k]].node.visible = k >= gone;
      }
      view.marker.visible = this.camMode === 'tactical';
      // Silenced, and burning where it stands.
      if (!g.al) this.scene.flames.at(`bat:${g.i}`, g.x, g.y + 2, g.z, 0.6, view.span * 0.5);
    } catch (e) { this.fault('a battery', e); }
    for (const [id] of this.scene.batteryViews) {
      if (!gunsSeen.has(id)) this.scene.removeBatteryView(id);
    }

    // The soldiers, and the barracks they came out of.
    this.syncTroops(a, b, t, dt, ahead);

    // Shells, torpedoes and aircraft as instanced batches.
    const dummy = this.scene.dummy;
    let n = 0;
    // Kept as well as drawn: the shell camera rides one of these, and it has
    // to ride the same interpolated round the screen is showing rather than
    // the raw snapshot position five times a second behind it.
    const shells = [];
    const bombsNow = [];
    // A shell is drawn nose-first along the line it is actually flying, so the
    // line between the last snapshot's position and this one is what points
    // her. That is her velocity to within a tick, which is near enough: a
    // shell does not change direction quickly.
    const rockets = this.scene.rockets;
    rockets.begin(dt, this.scene.camera);
    let nr = 0;
    const impacts = this.shellImpacts;
    const nowST = this.renderST;
    // The heavy the player is flying is drawn where his own flight model has
    // her, a little ahead of where the snapshots do; her bombs leave her bay
    // as he sees her, and close the gap as they fall away from her.
    let flownShift = null;
    if (this.flight && this.flight.heavy) {
      const fa = (a.bombers || []).find((q) => q.i === this.flight.id);
      const fb = fa && b ? (b.bombers || []).find((q) => q.i === this.flight.id) : null;
      const pl = this.flight.pilot;
      if (fa && pl) {
        flownShift = {
          x: pl.x - (fb ? lerp(fa.x, fb.x, t) : fa.x),
          y: pl.y - (fb ? lerp(fa.y, fb.y, t) : fa.y),
          z: pl.z - (fb ? lerp(fa.z, fb.z, t) : fa.z),
          top: pl.y,
        };
        if (Math.hypot(flownShift.x, flownShift.z) > 250) flownShift = null;
      }
    }
    if (impacts && impacts.size && Number.isFinite(nowST)) {
      for (const [id, q] of impacts) if (q.st < nowST - 3) impacts.delete(id);
    }
    // Whose each round is: a navy's shells are painted as that navy painted them.
    const nations = new Map();
    for (const q of a.ships || []) nations.set(q.i, SHIP_CLASSES[q.c]?.nation);
    for (const q of a.batteries || []) nations.set(q.i, q.b === 'drum' || q.b === 'townsley' ? 'usa' : 'ger');
    const flight = this.shellFlight;
    const later = new Map();
    if (b) for (const q of b.shells) later.set(q.i, q);
    // And those the next word has and the last had not, which go off in between.
    const air = a.shells.slice();
    if (b && Number.isFinite(nowST)) {
      const had = new Set();
      for (const q of a.shells) had.add(q.i);
      for (const q of b.shells) if (!had.has(q.i) && q.v && b.st - q.v[7] > a.st - DT * 1.5) air.push(q);
    }
    const aloft = new Set();
    for (const sh of air) try {
      aloft.add(sh.i);
      const prev = later.get(sh.i) === sh ? null : later.get(sh.i);
      if (sh.rk && sh.bm && sh.v) this.offRails(sh, a.st);
      const on = Number.isFinite(nowST) ? flight.at(sh.i, nowST) : null;
      if (on && on.hold) continue;
      let x = prev ? lerp(sh.x, prev.x, t) : sh.x;
      let y = prev ? lerp(sh.y, prev.y, t) : sh.y;
      let z = prev ? lerp(sh.z, prev.z, t) : sh.z;
      let dx = prev ? prev.x - sh.x : Math.sin(sh.b || 0);
      let dy = prev ? prev.y - sh.y : sh.up === undefined ? 0.2 : Math.tan(clamp(sh.up, -1.55, 1.55));
      let dz = prev ? prev.z - sh.z : Math.cos(sh.b || 0);
      // Gone by the next snapshot: it struck something in between. It used to
      // be held where the last snapshot had it -- short of her, by as far as a
      // shell goes in a tenth of a second -- while the burst went off on her
      // plating. Flown on to the point it struck instead, and put out the
      // moment it gets there, which is the moment the burst is played.
      if (!prev && impacts && Number.isFinite(nowST)) {
        const q = impacts.get(sh.i);
        if (q) {
          if (nowST >= q.st) continue;
          const p = q.l && this.pointOn(q.on, q.l);
          if (p) { q.x = p.x; q.y = p.y; q.z = p.z; }
          const f = clamp((nowST - a.st) / Math.max(1e-3, q.st - a.st), 0, 1);
          if (on) {
            // Along her own line, and over to the very point as she gets there.
            const end = flight.point(flight.tracks.get(sh.i), q.st, SHELL_END);
            const k = f * f;
            on.x += (q.x - end.x) * k; on.y += (q.y - end.y) * k; on.z += (q.z - end.z) * k;
          } else {
            dx = q.x - sh.x; dy = q.y - sh.y; dz = q.z - sh.z;
            x = sh.x + dx * f; y = sh.y + dy * f; z = sh.z + dz * f;
          }
        }
      }
      if (on) {
        ({ x, y, z, dx, dy, dz } = on);
        // Gone into the sea, and the word of it not in yet.
        if (y < -1 && !prev) continue;
      }
      // A heavy's bomb is a bomb, drawn as one and at her own size beside
      // the formation that let her go -- not as a gun's round of the same
      // weight, glowing like tracer and five times as long.
      if (sh.nk) {
        // The atomic bomb, as the bomb it is: the shape that hung in her bay,
        // nosing over from level as it falls.
        bombsNow.push({ x, y, z, dx, dy, dz, round: 'fatman' });
      } else if (sh.bm && !sh.rk) {
        if (flownShift && sh.bm === this.flight.id) {
          const k = clamp(1 - (flownShift.top - y) / 150, 0, 1);
          x += flownShift.x * k; y += flownShift.y * k; z += flownShift.z * k;
        }
        bombsNow.push({ x, y, z, dx, dy, dz, round: this.bombOfPlane(sh.bm, a) });
      } else if (sh.rk || sh.hh) nr = rockets.set(nr, sh.i, x, y, z, dx, dy, dz, rocketKind(sh.rk, sh.hh),
        on ? on.age : sh.ra === undefined ? Infinity : sh.ra + Math.max(0, Number.isFinite(nowST) ? nowST - a.st : 0));
      else n = this.scene.shells.set(n, x, y, z, dx, dy, dz, sh.c, sh.k || 'ap', nations.get(sh.o));
      // A tunnel through whatever smoke she goes through (see smokeair.js).
      if (sh.c >= 120) this.scene.smokeAir?.through(sh.i, x, y, z, 0.6 + sh.c * 0.0055, 5);
      shells.push({ i: sh.i, x, y, z, c: sh.c, o: sh.o, tm: sh.tm, bm: sh.bm });
    } catch (e) { this.fault('a shell', e); }
    if (Number.isFinite(nowST)) flight.sweep(aloft, nowST);
    this.scene.bombs.carry(bombsNow);
    this.shellsNow = shells;
    // And heard: the shriek of the rounds going over, nearest first.
    audio.shells(shells, dt);
    this.scene.shells.hideFrom(n);
    this.scene.shells.flush();
    rockets.hideFrom(nr);
    rockets.flush();

    // The torpedoes, interpolated like everything else, and handed to the
    // module that draws the fish and lays her track. It wants world positions
    // and a course, and it works out the rest.
    this.torpsNow = a.torps.map((tp) => {
      const prev = b ? b.torps.find((x) => x.i === tp.i) : null;
      return {
        i: tp.i,
        x: prev ? lerp(tp.x, prev.x, t) : tp.x,
        z: prev ? lerp(tp.z, prev.z, t) : tp.z,
        h: prev ? tp.h + angleDelta(tp.h, prev.h) * t : tp.h,
        a: tp.a,
        o: tp.o,
        tm: tp.tm,
        k: tp.k,
        // A Kaiten's height against the sea and its pitch, and whether it is
        // still going over her side.
        ...(tp.k === 'kaiten' ? {
          y: prev && prev.y != null ? lerp(tp.y, prev.y, t) : tp.y,
          p: tp.p || 0, kp: tp.kp, hm: tp.hm,
          r: prev && prev.r != null && tp.r != null ? lerp(tp.r, prev.r, t) : tp.r || 0,
        } : {}),
      };
    });
    this.scene.torpsNow = this.torpsNow;

    // The missiles, interpolated along their course the same way, pitch and
    // all: a Tomahawk pulling up into its dive turns over in a second, and a
    // missile that stepped through it would read as one that jumped.
    this.missilesNow = (a.missiles || []).map((m) => {
      const prev = b ? (b.missiles || []).find((x) => x.i === m.i) : null;
      if (!prev || m.a) return m;
      const T = Math.max(1e-3, b.st - a.st);
      return {
        ...m, vx: (prev.x - m.x) / T, vy: (prev.y - m.y) / T, vz: (prev.z - m.z) / T,
        x: lerp(m.x, prev.x, t), y: lerp(m.y, prev.y, t), z: lerp(m.z, prev.z, t),
        h: m.h + angleDelta(m.h, prev.h) * t, p: lerp(m.p, prev.p, t), ag: lerp(m.ag || 0, prev.ag || 0, t),
      };
    });
    this.scene.missilesNow = this.missilesNow;

    // And the depth charges, sinking. Interpolated the same way, because a
    // charge that stepped down five times a second would read as a thing
    // falling in a lift rather than a thing falling through water.
    this.scene.chargesNow = (a.charges || []).map((c) => {
      const prev = b ? (b.charges || []).find((x) => x.i === c.i) : null;
      return {
        i: c.i,
        k: c.k,
        x: prev ? lerp(c.x, prev.x, t) : c.x,
        y: prev ? lerp(c.y, prev.y, t) : c.y,
        z: prev ? lerp(c.z, prev.z, t) : c.z,
      };
    });

    // And the UP's mines on their parachutes, coming down.
    {
      const was = b && b.am ? new Map(b.am.map((m) => [m[0], m])) : null;
      this.scene.airMinesNow = (a.am || []).map(([i, x, y, z, wire]) => {
        const p = was && was.get(i);
        return p ? { i, x: lerp(x, p[1], t), y: lerp(y, p[2], t), z: lerp(z, p[3], t), wire }
          : { i, x, y, z, wire };
      });
    }

    // Squadrons are interpolated between snapshots like everything else. They
    // used not to be, and the aeroplane the camera rides was the one thing on
    // screen stepping ten times a second instead of running: that is what made
    // riding her look broken.
    //
    // And along a curve through them, not a straight line from one to the
    // next: joined with straight lines, her velocity changed fifteen times a
    // second, on every snapshot -- invisible on a ship, and a twitch on an
    // aeroplane the camera is sitting a few metres behind. The curve passes
    // through every snapshot and leaves each one at the speed and in the
    // direction she arrived at it, worked out off the snapshots either side.
    const snaps = this.snapshots;
    const ia = snaps.indexOf(a);
    const before = ia > 0 ? planeMap(snaps[ia - 1]) : null;
    const after = ia >= 0 && snaps[ia + 2] ? planeMap(snaps[ia + 2]) : null;
    const nextOf = b ? planeMap(b) : null;
    const planes = (a.planes || []).map((pl) => {
      const nx = nextOf ? nextOf.get(pl.i) : null;
      if (!nx) {
        // Past the newest snapshot: on along her own heading at her own speed
        // for as long as the next one is late, rather than held in the air
        // and then jumped -- which was the aeroplane that stuttered.
        if (b || !(ahead > 0)) return pl;
        const gs = pl.s || 0;
        return {
          ...pl,
          x: pl.x + Math.sin(pl.h) * gs * ahead,
          z: pl.z + Math.cos(pl.h) * gs * ahead,
          y: (pl.y ?? 220) + (pl.vy || 0) * ahead,
        };
      }
      const T = Math.max(1e-3, b.st - a.st);
      const pv = before && before.get(pl.i);
      const nn = after && after.get(pl.i);
      const tb = pv ? snaps[ia - 1].st : 0;
      const ta = nn ? snaps[ia + 2].st : 0;
      const curve = (k, fallback) => {
        const p0 = pl[k] ?? fallback, p1 = nx[k] ?? fallback;
        // Too far between two snapshots to be flying: somebody has put her
        // somewhere. Straight there.
        if (Math.abs(p1 - p0) > 400) return lerp(p0, p1, t);
        const m0 = pv && b.st - tb > 1e-3 ? ((p1 - (pv[k] ?? fallback)) / (b.st - tb)) * T : p1 - p0;
        const m1 = nn && ta - a.st > 1e-3 ? (((nn[k] ?? fallback) - p0) / (ta - a.st)) * T : p1 - p0;
        const t2 = t * t, t3 = t2 * t;
        return (2 * t3 - 3 * t2 + 1) * p0 + (t3 - 2 * t2 + t) * m0
          + (-2 * t3 + 3 * t2) * p1 + (t3 - t2) * m1;
      };
      return {
        ...pl,
        x: curve('x', 0),
        z: curve('z', 0),
        h: pl.h + angleDelta(pl.h, nx.h) * t,
        a: lerp(pl.a, nx.a, t),
        b: lerp(pl.b || 0, nx.b || 0, t),
        // Her real attitude, when somebody is flying her. Through the
        // vertical her heading and bank both swing half way round in one go
        // (the top of a loop) while her pitch turns back on itself, and
        // blending across that is a pirouette that never happened. The same
        // attitude written the other way -- heading and bank turned back half
        // a turn, and the pitch carried on past the vertical -- blends
        // straight through it, which is what she actually did.
        ...(pl.bk !== undefined && nx.bk !== undefined ? (() => {
          // Her nose past the stall, blended like the rest -- except across
          // a tail slide's turn of her path end for end, or a kulbit's nose
          // coming round to where it started, where the next is taken whole.
          if (Math.abs((nx.ps || 0) - (pl.ps || 0)) > 2) {
            return { h: nx.h, bk: nx.bk, pt: nx.pt, ps: nx.ps, ptr: 0 };
          }
          const ps = lerp(pl.ps || 0, nx.ps || 0, t);
          if (Math.abs(angleDelta(pl.h, nx.h)) > 2.2) {
            const pt2 = (nx.pt || 0) >= 0 ? Math.PI - (nx.pt || 0) : -Math.PI - (nx.pt || 0);
            const h2 = nx.h + Math.PI;
            const bk2 = nx.bk + Math.PI;
            return {
              h: pl.h + angleDelta(pl.h, h2) * t,
              bk: pl.bk + angleDelta(pl.bk, bk2) * t,
              pt: lerp(pl.pt || 0, pt2, t),
              ptr: (pt2 - (pl.pt || 0)) / T,
              ps,
            };
          }
          // And how fast her path is turning up or down, which is how hard
          // she is pulling: the angle her nose sits above her path goes with it.
          return {
            bk: pl.bk + angleDelta(pl.bk, nx.bk) * t,
            pt: lerp(pl.pt, nx.pt, t),
            ptr: ((nx.pt || 0) - (pl.pt || 0)) / T,
            ps,
          };
        })() : {}),
        // Her height and how she is going through the air, blended like the
        // rest of her. They used not to be, so a squadron slid smoothly across
        // the sea and stepped down the sky five times a second.
        y: curve('y', 220),
        vy: lerp(pl.vy || 0, nx.vy || 0, t),
        s: lerp(pl.s || 0, nx.s || 0, t),
        db: lerp(pl.db || 0, nx.db || 0, t),
      };
    });
    // Who has just left a deck, first: the frame an aeroplane first comes on
    // the wire is the frame she has to be drawn where the deck left her, not
    // one frame later after she has been seen where the simulation has her.
    this.flyLaunched(planes, dt);
    // An aeroplane fresh off the deck starts where the deck model left her,
    // and comes onto the place the simulation has her over the next second
    // and a half. The two are meant to agree and very nearly do; when they do
    // not -- a snapshot late, a ship turning under her -- she eases across
    // the gap rather than jumping it. See flyLaunched.
    for (let i = 0; i < planes.length; i++) {
      const h = this.handover.get(planes[i].i);
      if (!h) continue;
      const k = (this.time - h.t0) / HANDOVER;
      if (k >= 1 || k < 0) { this.handover.delete(planes[i].i); continue; }
      const w = 1 - k * k * (3 - 2 * k);
      const pl = planes[i];
      planes[i] = {
        ...pl, x: pl.x + h.dx * w, y: (pl.y ?? 220) + h.dy * w, z: pl.z + h.dz * w,
      };
    }
    this.planesNow = planes;

    // Every flight in the air, as the aircraft she actually is and as many of
    // them as she actually has.
    this.scene.flights.begin(this.scene.camera, this.scene.renderer.domElement.height);
    this.scene.gunFlashes.begin();
    try { this.scene.moorings.update(this.lying, dt); } catch (e) { this.fault('the moorings', e); }
    this.scene.planeFires.begin(this.scene.camera.position);
    // The moment the snapshot these were drawn from was taken (`a` is taken
    // for each flight's wing below).
    const drawnAt = a.st;
    this.pruneDowns();
    for (const pl of planes) try {
      // How hard she is banked.
      //
      // It used to be worked out by differencing her heading between two
      // snapshots, which arrive five times a second: the answer jumped between
      // hard over and level from frame to frame and the formation flickered.
      // The simulation knows her turn rate now and sends it, and a banked turn
      // is a coordinated one -- tan(bank) = v.omega / g -- so the angle is the
      // angle she would really be at. Eased so a rate quantised on the wire
      // still rolls rather than steps.
      // Which machine she is, and what her wing is: a cruiser flies float
      // planes and a carrier flies three types, and both her bank and her
      // attitude depend on which.
      const kind = typeOf(pl.k, pl.r || 'torpedo');
      const a = AERO[kind] || AERO.avenger;
      const gs = Math.max(12, pl.s || a.vMax * 0.7);
      const flown = pl.bk !== undefined;
      const want = flown ? pl.bk : clamp(Math.atan2(gs * (pl.b || 0), 9.81), -1.15, 1.15);
      const held = this.planeTurn.get(pl.i);
      // The moment she goes over from being drawn off her turn to being drawn
      // off her real attitude -- a dive bomber starting her roll-in -- the
      // two need not agree, and she snapped from one to the other. Both her
      // bank and her pitch are eased across the first half second of it.
      if (flown && !this.planeFlownAt.has(pl.i)) this.planeFlownAt.set(pl.i, this.time);
      else if (!flown) this.planeFlownAt.delete(pl.i);
      const since = flown ? this.time - this.planeFlownAt.get(pl.i) : Infinity;
      const settling = flown && since < 0.6;
      // A pilot's own bank is drawn as it comes: eased, she would never get
      // round a roll before the next one started.
      let bank = held === undefined || (flown && !settling) ? want
        : held + angleDelta(held, want) * (1 - Math.pow(settling ? 0.002 : 0.02, dt));
      this.planeTurn.set(pl.i, bank);
      // Her attitude, which is not the direction she is travelling.
      //
      // The flight path is her rate of climb over her speed across the ground.
      // What you see of her is that plus the angle of attack her wing is
      // working at, which is several degrees at cruise and a good deal more
      // heavy and slow -- so a loaded torpedo bomber climbing out hangs on her
      // propeller and a dive bomber pushed over points straight down her own
      // path, as they should.
      //
      // Both of those used to be guesses: the rate of climb over a fixed
      // seventy-eight metres a second, and no angle of attack at all.
      // Somebody flying her sends the pitch of her flight path, which goes
      // past the vertical and over on her back as nothing worked out from a
      // rate of climb can; her nose sits above it by what her wing is doing.
      //
      // How hard her wing is working is not always one g. Seventy degrees
      // down a dive it is holding up a third of her weight and her nose is on
      // her path; hauling out at the bottom it is five, and her nose is well
      // above it. Taken as one g whatever she was doing, a dive bomber went
      // down her dive cocked nose-up off the line she was flying, which is
      // what made the dive look wrong. The g is off the turn of her path and
      // her bank: the lift, tilted by her bank, is what bends the path.
      let load = 1;
      if (flown) {
        const V = Math.hypot(gs, pl.vy || 0);
        const cb = Math.cos(bank);
        const bend = Math.cos(pl.pt || 0) + (V * (pl.ptr || 0)) / 9.81;
        const raw = Math.abs(cb) > 0.3 ? clamp(bend / cb, 0, 6) : 1 / Math.max(0.3, Math.abs(cb));
        // Her path's turn rate comes off the wire one snapshot at a time, a
        // step every fifth of a second, and the angle her nose sits above
        // her path went with each step: she nodded her way down the dive.
        const lw = this.planeLoad.get(pl.i);
        load = lw === undefined ? raw : lw + (raw - lw) * (1 - Math.pow(0.002, dt));
        this.planeLoad.set(pl.i, load);
      } else this.planeLoad.delete(pl.i);
      // A helicopter's nose is not on her path: she hangs level in the hover,
      // going straight up or down, and dips it a few degrees going ahead.
      // Flown by a player, she hangs level the same way whenever she is down
      // to the speeds her rotor rather than her wing is holding her up at.
      const pitchWant = hovers(a) && (!flown || gs < stallSpeed(a) * 1.6)
        ? (flown ? (pl.pt || 0) : -0.07 * clamp((gs - 12) / 50, 0, 1))
        : flown
          // And past the stall, her nose thrown up off it as far again.
          ? (pl.pt || 0) + (alphaFor(a, Math.hypot(gs, pl.vy || 0), load) + (pl.ps || 0)) * Math.cos(bank)
          : this.newlyUp(pl.i, flightAttitude(a, gs, pl.vy || 0, 1 / Math.max(0.35, Math.cos(bank))));
      // Eased like her bank, on the autopilot: her rate of climb comes off the
      // wire a tenth of a metre a second at a time, and her nose nodded with
      // every step of it.
      const pitchWas = this.planePitch.get(pl.i);
      let pitch = pitchWas === undefined || (flown && !settling) ? pitchWant
        : pitchWas + (pitchWant - pitchWas) * (1 - Math.pow(settling ? 0.002 : 0.01, dt));
      // On the water she is a boat: level across, and her nose wherever her
      // floats put it -- up over the hump, down on the step, lifted at the
      // last as she comes off (see waterTrim) -- eased, so the angle she
      // runs off the water at is the angle she climbs away at.
      const onWater = pl.af && !pl.hk;
      const flying = this.flight && this.flight.id === pl.i ? this.flight.pilot : null;
      if (onWater && !flying) {
        const trim = waterTrim(kind, gs, true);
        pitch = pitchWas === undefined ? trim : pitchWas + (trim - pitchWas) * (1 - Math.pow(0.02, dt));
        bank = clamp(-(pl.b || 0) * gs * 0.01, -0.06, 0.06);
        this.planeTurn.set(pl.i, bank);
      }
      this.planePitch.set(pl.i, pitch);
      if (onWater || (flying && flying.afloat)) {
        this.waterRun(pl, kind, flying ? flying.v : gs, flying ? flying.heading : pl.h, dt);
      }
      // The one aeroplane a carrier put in the air is drawn by the deck
      // handover instead -- she is the model that went down the deck -- so her
      // slot in the formation is left empty rather than filled twice.
      // Nothing of a flight is drawn anywhere but here, so no slot is ever
      // left empty in the formation.
      const skip = -1;
      // The one the player is flying is drawn where the flight model says she
      // is, at the attitude the stick has her in -- not at the position the
      // last snapshot happened to carry.
      const mine = this.flight && this.flight.id === pl.i ? this.flight.pilot : null;
      // Which of her are still flying at the moment this picture is of. None:
      // she is gone, and the snapshot has not caught up -- or she is the one
      // the player is riding down, which is drawn below on her own.
      const mask = this.drawnMask(pl.i, pl.sl, pl.n, drawnAt);
      if (!mask || (mine && this.flight.orphan)) continue;
      const trim = this.bayTrim(pl, dt, mine ? mine.v : gs);
      // What has been shot through her, off the wire. Both sides get this:
      // a gunner walking his tracer onto a torpedo bomber has to be able to
      // see what it is doing to her.
      const holes = unpackHoles(pl.hl);
      if (mine) {
        // At her whole attitude, as a quaternion, and less whatever she has
        // lost -- see stepFlight.
        this.scene.flights.add(pl.r || 'torpedo', mine.x, this.seaEase(pl.i, !!mine.afloat, mine.y, dt), mine.z,
          mine.heading, mine.bank, mine.attitude, Math.max(1, pl.n || 1), skip,
          kind, trim, holes, a.span, this.flight.cut || 0, 0, attitudeOf(mine), mask);
        const n = pathOf(mine);
        this.noteDrawn(pl.i, kind, n.x * mine.v, n.y * mine.v, n.z * mine.v);
        this.rearGun(pl, kind, { x: n.x * mine.v, y: n.y * mine.v, z: n.z * mine.v }, dt);
        this.airFx(pl.i, kind, mine.g, mine.v, mine.y,
          { x: n.x * mine.v, y: n.y * mine.v, z: n.z * mine.v },
          this.flight.firingNow ? 1 : 0, dt, this.flight.cut || 0);
      } else {
        // A wing panel shot away goes with the holes that took it: worked out
        // off the same list on every screen, so the machine a gunner has been
        // walking his fire along is seen to have lost the end of her wing.
        // And once gone, gone: the wing is not grown back because the holes
        // that took it have since dropped off the end of the list.
        // What the simulation has shot off each machine of her, by station.
        const cut = pl.cu || 0;
        this.scene.flights.add(pl.r || 'torpedo', pl.x, this.seaEase(pl.i, onWater, this.planeHeight(pl), dt), pl.z,
          pl.h, bank, pitch, Math.max(1, pl.n || 1), skip, kind, trim, holes, a.span,
          cut, 0, null, mask);
        if (pl.cu) {
          const fl = this.scene.flights;
          this.throwOff(pl.i, kind, pl.cu, (st) => {
            const k = fl.slotI.indexOf(st);
            return k >= 0 && k < fl.slotN ? fl.slotM[k] : null;
          }, { x: Math.sin(pl.h) * gs, y: pl.vy || 0, z: Math.cos(pl.h) * gs }, false);
        }
        this.noteDrawn(pl.i, kind, Math.sin(pl.h) * gs, pl.vy || 0, Math.cos(pl.h) * gs);
        this.rearGun(pl, kind, { x: Math.sin(pl.h) * gs, y: pl.vy || 0, z: Math.cos(pl.h) * gs }, dt);
        this.airFx(pl.i, kind, 1 / Math.max(0.25, Math.abs(Math.cos(bank))), gs,
          this.planeHeight(pl),
          { x: Math.sin(pl.h) * gs, y: pl.vy || 0, z: Math.cos(pl.h) * gs },
          (this.airBursts.get(pl.i) || 0) > this.time ? Math.max(1, pl.n || 1) : 0, dt, cut);
      }
      // Fuel out of every holed tank, from the hole, on the machine that has it.
      this.leakFx(pl.i, pl.lp,
        (station, h, out) => this.scene.flights.pointOn(kind, station, h, a.span, out));
      // The ones that have been hit and are still flying.
      //
      // A formation coming out of the flak with one of its number streaming
      // smoke is the whole of what a close-range battery looks like from the
      // ship that owns it, and there was nothing to draw before: a flight was
      // one hit-point bar, so every machine in it was in identical condition
      // by definition and none of them could be the one that had been hit.
      if (pl.sm > 0 || pl.fl) {
        this.smokeFlight(pl, dt, mask, kind, a.span, mine ? pathOf(mine) : null,
          mine ? mine.v : gs);
      }
    } catch (e) { this.fault('an aeroplane', e); }
    for (const w of this.wrecks) try {
      if (w.heavy) continue;
      this.scene.flights.one(w.role, w.x, w.y, w.z, w.heading, w.bank, w.pitch,
        0, w.kind, w.trim || null, w.holes, w.span || 12, w.cut || 0);
    } catch (e) { this.fault('a wreck', e); }
    // And the ones that have just gone off a deck and are not on the wire yet.
    try { this.drawClimbOuts(); } catch (e) { this.fault('a climb out', e); }
    // And the pieces that came off them.
    this.pieces.draw(this.scene.flights);
    // And the one the player is riding down after the simulation has finished
    // with her. She is off the wire, so nothing above draws her -- and a pilot
    // watching his own aeroplane vanish out from under him while he is still
    // in it is the one thing worse than being thrown out of the cockpit.
    const ride = this.flight && this.flight.orphan && !this.flight.heavy
      ? this.flight : null;
    if (ride) {
      const rp = ride.pilot;
      this.scene.flights.one(ride.role || 'torpedo', rp.x, rp.y, rp.z,
        rp.heading, rp.bank, rp.attitude, 0, ride.kind, { prop: ride.propTurn || 0 },
        ride.holes, (AERO[ride.kind] || AERO.avenger).span, ride.cut || 0, attitudeOf(rp));
    }
    this.scene.flights.end();
    this.scene.gunFlashes.end(dt);
    this.scene.smokeScreens.update(dt, this.scene.camera);
    this.scene.funnelSmoke.update(dt, this.scene.camera);

    // The heavy squadrons, four thousand feet over the lot of them. They are
    // not anybody's carrier aircraft and they are not drawn as any: their own
    // models, their own batch, their own spacing. Interpolated between
    // snapshots the same way the flights are, because a formation stepping
    // five times a second reads as a slide show.
    this.scene.heavies.begin(dt, this.scene.camera, this.scene.renderer.domElement.height);
    // Kept as well as drawn, for the same reason the shells are: a captain can
    // watch a squadron off the plot, and the camera has to ride the formation
    // the screen is showing rather than a snapshot position five times a
    // second behind it.
    const heavies = [];
    for (const bm of (a.bombers || [])) try {
      const nx = b ? (b.bombers || []).find((q) => q.i === bm.i) : null;
      const x = nx ? lerp(bm.x, nx.x, t) : bm.x;
      const y = nx ? lerp(bm.y, nx.y, t) : bm.y;
      const z = nx ? lerp(bm.z, nx.z, t) : bm.z;
      const h = nx ? bm.h + angleDelta(bm.h, nx.h) * t : bm.h;
      // A coordinated turn, the same way a flight is banked: tan(bank) is the
      // speed times the rate of turn over g. A heavy in formation does not
      // throw herself about, so she is held to a good deal less than a
      // fighter. Three degrees nose-up is the attitude a loaded bomber cruises
      // at, and she holds it the whole way in.
      const gs = Math.max(20, bm.s || 80);
      // A gunship is the exception: her orbit is flown with her wing well
      // down, which is what puts her guns on the target.
      const most = BOMBERS[bm.b]?.gunship ? 0.8 : 0.45;
      const bank = clamp(Math.atan2(gs * (bm.tn || 0), 9.81), -most, most);
      // The one the player is flying is drawn where his own flight model has
      // her, at the attitude the stick has her in -- not at the position the
      // last snapshot happened to carry. Two sources for one aeroplane is what
      // makes her jump: the model is interpolated and the camera reads raw
      // snapshots, and they disagree ten times a second.
      const mine = this.flight && this.flight.heavy && this.flight.id === bm.i
        ? this.flight.pilot : null;
      const holes = unpackHoles(bm.hl);
      const hspan = (HEAVY_AERO[bm.b] || HEAVY_AERO.lancaster).span;
      // The stations still flying in the moment this picture is of, the same
      // as a flight's: a heavy reported lost is not drawn on in her place.
      const mask = this.drawnMask(bm.i, bm.sl, bm.n, drawnAt);
      if (!mask) continue;
      const trim = this.heavyTrim(bm, dt);
      // At her gun sight her own airframe is not drawn: the sight looks out
      // past it, and a wing or a prop across the picture is not a sight.
      const sighted = this.gsSight && this.gsSight.id === bm.i;
      if (mine) {
        // His own is the leader's station, always: he is flying her. (For the
        // moment after he takes a squadron whose leader has gone down, the
        // snapshot has not yet heard she has taken it.)
        if (!sighted) {
          this.scene.heavies.add(
            bm.b || 'lancaster', mine.x, mine.y, mine.z,
            mine.heading, mine.bank, mine.attitude,
            Math.max(1, this.flight.count || bm.n || 1), holes, hspan, mask | 1, trim, null, bm.cu,
          );
          const hv = this.scene.heavies;
          const n = pathOf(mine);
          this.throwOff(bm.i, bm.b || 'lancaster', bm.cu, (st) => ((hv.stSeen >> st) & 1 ? hv.stM[st] : null),
            { x: n.x * mine.v, y: n.y * mine.v, z: n.z * mine.v }, true, true);
          this.noteHeavy(bm, n.x * mine.v, n.y * mine.v, n.z * mine.v);
        }
        heavies.push({
          ...bm, x: mine.x, y: mine.y, z: mine.z, h: mine.heading, bank: mine.bank,
        });
        this.heavyAir(bm, mine.x, mine.y, mine.z, mine.heading, mine.bank, mine.attitude, mine.v, mask);
        // Her wingtips and her ends, against the sea, the same as a flight's.
        if (mine.y < 40) {
          const m = SKIM_M.makeRotationFromEuler(SKIM_E.set(-mine.attitude, mine.heading, -mine.bank))
            .setPosition(mine.x, mine.y, mine.z);
          const n = pathOf(mine);
          const vel = { x: n.x * mine.v, y: n.y * mine.v, z: n.z * mine.v };
          const half = hspan / 2;
          for (const q of [[-half, 0, 0], [half, 0, 0], [0, -1, 10], [0, -1, -10], [0, -1.5, 0]]) {
            this.seaSkim(m, q, vel, dt);
          }
        }
        continue;
      }
      // Forming up over her airfield: each machine where she is on her own,
      // on the ground or round the circle, interpolated the same way.
      const poses = bm.fp ? this.formPoses(bm, nx, t, x, y, z) : null;
      // The machine a man is walking through is drawn whole -- inside,
      // crew and all -- and the rest of her formation as it always is.
      let drawn = mask;
      if (this.cabin && this.cabin.id === bm.i) {
        const st = leadStation(mask);
        drawn = mask & ~(1 << st);
        const own = poses && poses[st];
        if (own) this.placeCabin(own.x, own.y, own.z, own.h, own.bank || 0, 0.06, dt);
        else {
          const [ox, oy, oz] = VIC[st] || [0, 0, 0];
          const sn = Math.sin(h), cs = Math.cos(h);
          this.placeCabin(x + cs * ox + sn * oz, y + oy, z - sn * ox + cs * oz, h, bank, 0.05, dt);
        }
        this.cabinBay(trim, st);
        this.cabin.seen = true;
      }
      // A jet's nose goes down into her dive and up out of it; a heavy holds
      // her cruising attitude.
      const pitch = Number.isFinite(bm.pt)
        ? (nx && Number.isFinite(nx.pt) ? lerp(bm.pt, nx.pt, t) : bm.pt) : 0.05;
      if (drawn && !sighted) {
        this.scene.heavies.add(
          bm.b || 'lancaster', x, y, z, h, bank, pitch,
          Math.max(1, bm.n || 1), holes, hspan, drawn, trim, poses, bm.cu,
        );
        const hv = this.scene.heavies;
        this.throwOff(bm.i, bm.b || 'lancaster', bm.cu, (st) => ((hv.stSeen >> st) & 1 ? hv.stM[st] : null),
          { x: Math.sin(h) * gs, y: 0, z: Math.cos(h) * gs }, true);
        this.noteHeavy(bm, Math.sin(h) * Math.cos(pitch) * gs, Math.sin(pitch) * gs, Math.cos(h) * Math.cos(pitch) * gs);
      }
      // What the camera, the gunners' tracer and everything else that asks
      // where she is are given: her leading machine, the first of her still
      // flying -- not the station of a leader that has gone down, which is
      // empty sky.
      const lead = leadStation(mask);
      let lx = x, ly = y, lz = z, lh = h, lb = bank;
      if (poses && poses[lead]) {
        const o = poses[lead];
        lx = o.x; ly = o.y; lz = o.z; lh = o.h; lb = o.bank || 0;
      } else if (lead > 0) {
        const [ox, oy, oz] = VIC[lead] || [0, 0, 0];
        const sn = Math.sin(h), cs = Math.cos(h);
        lx = x + cs * ox + sn * oz; ly = y + oy; lz = z - sn * ox + cs * oz;
      }
      heavies.push({ ...bm, x: lx, y: ly, z: lz, h: lh, bank: lb, fx: x, fy: y, fz: z, lead });
      if (!poses) this.heavyAir(bm, x, y, z, h, bank, pitch, gs, mask);
    } catch (e) { this.fault('a heavy', e); }
    // And the ones on their way down, each on her own.
    for (const w of this.wrecks) try {
      if (!w.heavy) continue;
      this.scene.heavies.add(w.kind, w.x, w.y, w.z, w.heading, w.bank, w.pitch, 1,
        w.holes, w.span || 31, 0, null, null, [w.cut || 0]);
    } catch (e) { this.fault('a wreck', e); }
    // And what has come off them.
    this.heavyPieces.draw(this.scene.heavies);
    this.bombersNow = heavies;
    this.scene.heavies.end();
    // The machine he was aboard is not in the sky any more.
    if (this.cabin) {
      if (!this.cabin.seen && ++this.cabin.missed > 20) this.leaveCabin('She is gone');
      else if (this.cabin.seen) this.cabin.missed = 0;
      if (this.cabin) this.cabin.seen = false;
    }
    // Forget the flights that are no longer up, so the map does not grow.
    for (const id of [...this.planeTurn.keys()]) {
      if (!planes.some((q) => q.i === id)) {
        this.planeTrim.delete(id);
        this.planeTurn.delete(id);
        this.planePitch.delete(id);
        this.planeLoad.delete(id);
        this.planeFlownAt.delete(id);
        this.fresh.delete(id);
        this.seaLift.delete(id);
        this.planeCut.delete(id);
        this.planeSmoke.delete(id);
      }
    }
    for (const id of [...this.heavySmoke.keys()]) {
      if (!(a.bombers || []).some((q) => q.i === id)) this.heavySmoke.delete(id);
    }
    // And what was shot off the machines of formations no longer up.
    if (this.cutSeen.size > 64) {
      for (const key of [...this.cutSeen.keys()]) {
        const id = Number(key.split('/')[0]);
        if (!planes.some((q) => q.i === id) && !(a.bombers || []).some((q) => q.i === id)) this.cutSeen.delete(key);
      }
    }
    // The ones that are not flying any more: the wrecks on their way down.
    this.stepWrecks(dt);
    // And what they all left in the air, laid this frame -- after the heavies
    // and the wrecks are where they are drawn, so every trail, every leak and
    // every fire starts at the aeroplane and not a frame behind her.
    this.scene.planeFires.end(dt);
    this.scene.contrails.update(dt, this.scene.camera);
  }

  /**
   * Hold a loss back until the picture has got to it; see lateEvents.
   *
   * Not one that is the player's own aeroplane: his is drawn where his own
   * flight model has her, which is now and not a moment ago, and what happens
   * to her happens to him when it happens.
   */
  holdBack(ev) {
    if (!LATE_EVENTS.has(ev.e) || !Number.isFinite(ev.tk)) return false;
    if (this.renderST === null || !Number.isFinite(this.renderST)) return false;
    const f = this.flight;
    if (f && !GUNS_LATE.has(ev.e) && (ev.i === f.id || ev.a === f.id || ev.b === f.id || ev.air === f.id
      || (ev.f && ev.f === f.fallerId))) return false;
    if (ev.tk * DT <= this.renderST) return false;
    this.lateEvents.push({ ev, at: this.time });
    return true;
  }

  /** Play whatever the picture has now caught up with. */
  releaseLate() {
    if (!this.lateEvents.length) return;
    const now = this.renderST ?? Infinity;
    const due = [];
    const keep = [];
    for (const q of this.lateEvents) {
      // Or that has waited long enough: a picture stalled behind a lost
      // connection is not to keep a shot-down aeroplane flying for ever.
      if (q.ev.tk * DT <= now || this.time - q.at > 3) due.push(q.ev);
      else keep.push(q);
    }
    this.lateEvents = keep;
    if (due.length) this.onEvents(due, true);
  }

  /** A machine lost from a formation's station, at a moment on the server's clock. */
  noteDown(id, slot, tk) {
    if (!Number.isFinite(slot) || !Number.isFinite(tk)) return;
    let list = this.downs.get(id);
    if (!list) { list = []; this.downs.set(id, list); }
    list.push({ slot, st: tk * DT });
  }

  /**
   * Which stations of a formation to draw, off a snapshot taken at `st`: the
   * ones it says are flying, less any machine since reported lost -- so the
   * aeroplane that is falling is not also still drawn in her place. Zero is
   * nothing at all: the flight is gone.
   */
  drawnMask(id, sl, n, st) {
    if (this.goneAt.has(id)) return 0;
    let m = Number.isFinite(sl) ? sl : (1 << Math.max(1, n || 1)) - 1;
    const list = this.downs.get(id);
    if (list) for (const d of list) if (d.st > st) m &= ~(1 << d.slot);
    return m;
  }

  /** Forget the losses every snapshot held now already shows. */
  pruneDowns() {
    const oldest = this.snapshots.length ? this.snapshots[0].st : -Infinity;
    for (const [id, list] of this.downs) {
      const left = list.filter((d) => d.st > oldest);
      if (left.length) this.downs.set(id, left); else this.downs.delete(id);
    }
    for (const [id, st] of this.goneAt) if (st < oldest) this.goneAt.delete(id);
    if (this.crashSeen.size > 200) this.crashSeen.clear();
  }

  /** A wreck the simulation says has arrived somewhere: off the screen. */
  endWreck(f) {
    if (!f) return false;
    const i = this.wrecks.findIndex((w) => w.f === f);
    if (i < 0) return false;
    this.wrecks.splice(i, 1);
    return true;
  }

  /**
   * What a machine going down has broken off her: worked out off how she went
   * and where the rounds were going in (see breakup.js), and the pieces put in
   * the air beside her with her speed and a twist of their own.
   */
  breakWreck(w, why, seed, ct = null, hw = null, had = 0) {
    // What the simulation shot off her, and how she went; a machine that
    // simply came apart breaks off the holes in her, the same on every screen.
    w.cut = (ct || 0) | had;
    if (!hw || hw === 'fire') w.cut = breakCut(why, w.holes, seed, w.cut);
    const groups = piecesOf(w.cut, had);
    if (groups.length) {
      const m = planeMatrix(w.x, w.y, w.z, w.heading, w.bank, w.pitch);
      this.pieces.spawn(this.scene.flights, w.kind, groups, m,
        { x: w.vx, y: w.vy, z: w.vz }, { seed });
      // Where it broke, a flash and a gout of smoke.
      const fx = this.scene.effects;
      fx.wreckSmoke(w.x, w.y, w.z, 1);
      fx.wreckSmoke(w.x, w.y + 1, w.z, 1);
    }
    return w;
  }

  /**
   * What the sea leaves of a machine that has gone into it: she breaks up as
   * she strikes, and her wings, her tail and what is left of her fuselage lie
   * on the water till they fill (see breakup.js).
   */
  strewn(w, sea) {
    const had = w.cut || 0;
    const groups = [['wingInL', 'wingOutL', 'gearL'], ['wingInR', 'wingOutR', 'gearR'], ['tail', 'tailL', 'tailR'], ['body', 'aft']]
      .map((g) => g.filter((n) => !segGone(n, had))).filter((g) => g.length);
    // The way she went in, less what the water took off her at once.
    (w.heavy ? this.heavyPieces : this.pieces).spawn(w.heavy ? this.scene.heavies : this.scene.flights, w.kind, groups,
      planeMatrix(w.x, sea + 1.5, w.z, w.heading, w.bank, w.pitch), { x: w.vx * 0.15, y: 3, z: w.vz * 0.15 }, { seed: w.f || 1, fire: 0.5 });
  }

  /** A machine blown apart in the air: every piece of her, outwards. */
  blowApart(kind, x, y, z, heading, speed, pitch = 0, bank = 0) {
    const m = planeMatrix(x, y, z, heading, bank, pitch);
    const v = { x: Math.sin(heading) * speed, y: 0, z: Math.cos(heading) * speed };
    this.pieces.spawn(this.scene.flights, kind,
      [['body'], ['aft', 'tail', 'gearT'], ['tailL'], ['tailR'], ['wingInL', 'gearL'], ['wingInR', 'gearR'],
        ['wingOutL'], ['wingOutR'], ['prop']], m, v, { burst: true, fire: 0.5 });
  }

  /**
   * Smoke off the machines of a flight that have been hit.
   *
   * Off the slots they are actually flying in, so what streams is the second
   * aeroplane of the second section rather than a smudge at the leader's tail.
   */
  smokeFlight(pl, dt, mask = 0, kind = null, span = 12, path = null, speed = 0) {
    // Where each machine's trail last had a puff laid, so the next is laid
    // along the way she has flown since: see Effects.smokeRun.
    let runs = this.planeSmoke.get(pl.i);
    if (!runs) { runs = []; this.planeSmoke.set(pl.i, runs); }
    const y = this.planeHeight(pl);
    // Which way she is going through the air, which is the way her fire and
    // smoke stream back off her.
    const vel = FIRE_V;
    if (path) vel.set(path.x * speed, path.y * speed, path.z * speed);
    else vel.set(Math.sin(pl.h || 0) * speed, pl.vy || 0, Math.cos(pl.h || 0) * speed);
    // The ones alight, each burning where she was hit -- her holed tank, her
    // engine -- on the machine that is hit, with the flame on her and the
    // smoke starting where the flame ends.
    const alight = new Set();
    const fl = pl.fl || [];
    const eye = this.scene.camera.position;
    for (let k = 0; kind && k + 4 < fl.length; k += 5) {
      const st = fl[k];
      const h = FIRE_H;
      h.k = fl[k + 1] ? 'engine' : 'tanks';
      h.x = fl[k + 2] / 100; h.y = fl[k + 3] / 100; h.z = fl[k + 4] / 100;
      const p = this.scene.flights.pointOn(kind, st, h, span, FIRE_P);
      if (!p) continue;
      alight.add(st);
      const size = Math.max(0.7, Math.min(1.5, span / 12));
      const tip = this.scene.planeFires.burn(`${pl.i}/${st}/${k}`, p, vel, size, 1, eye, FIRE_T);
      const run = runs[100 + k] || (runs[100 + k] = {});
      this.scene.effects.smokeRun(run, tip.x, tip.y, tip.z, { fire: 1 });
    }
    // Off her engine and wing roots, a few metres behind the middle of her,
    // for the rest: a hurt machine with no fire on the wire.
    const bx = -Math.sin(pl.h || 0) * 3, bz = -Math.cos(pl.h || 0) * 3;
    // The stations actually flying, the furthest back first: the hurt ones
    // are the last in the formation, because a leader whose machine is shot
    // about hands the lead over.
    const slots = [];
    const m = mask || (1 << Math.max(1, pl.n || 1)) - 1;
    for (let i = 5; i >= 0; i--) if ((m >> i) & 1) slots.push(i);
    // The ones streaming fuel and not alight are drawn by leakFx, out of the
    // hole in the tank; the rest of the hurt ones smoke.
    const leaking = new Set();
    const lp = pl.lp || [];
    for (let k = 0; k + 3 < lp.length; k += 4) leaking.add(lp[k]);
    const smokers = slots.filter((q) => !leaking.has(q) && !alight.has(q));
    const n = Math.min(Math.max(0, (pl.sm || 0) - leaking.size - alight.size), smokers.length);
    // The ones on fire, rather than only trailing oil or glycol.
    const fb = Math.min(Math.max(0, (pl.fb || 0) - alight.size), n);
    for (let i = 0; i < n; i++) {
      const s = slotAt(smokers[i], pl.h || 0);
      const run = runs[smokers[i]] || (runs[smokers[i]] = {});
      const at = FIRE_P.set(pl.x + s.x + bx, y + s.y, pl.z + s.z + bz);
      if (i < fb) {
        const tip = this.scene.planeFires.burn(`${pl.i}/${smokers[i]}`, at, vel, 1, 1, eye, FIRE_T);
        this.scene.effects.smokeRun(run, tip.x, tip.y, tip.z, { fire: 1 });
      } else {
        this.scene.effects.smokeRun(run, at.x, at.y, at.z, { fire: 0 });
      }
    }
  }

  /**
   * A ship making smoke: her burners starved of air and fuel oil going up her
   * funnels unburnt, so what comes out of each of them is a thick black
   * column that falls back along her track into a wall. See smokescreen.js.
   */
  makeSmoke(view, s, h, dt) {
    const cls = getClass(s.c);
    const eye = this.scene.camera.position;
    if (Math.hypot(view.group.position.x - eye.x, view.group.position.z - eye.z) > 14000) return;
    view.group.updateMatrix();
    // A battleship's funnel is a good deal more funnel than a destroyer's.
    const scale = clamp(cls.hull.beam / 12, 0.9, 1.8);
    const vx = Math.sin(h) * (s.v || 0);
    const vz = Math.cos(h) * (s.v || 0);
    // Down the wind the simulation's bank goes down (see laySmoke), so what
    // is drawn is where a ship hiding in it is hidden.
    const w = windAt(this.world, this.renderST ?? this.time);
    const wx = w.x * SMOKE_DRIFT;
    const wz = w.z * SMOKE_DRIFT;
    view.screenT = (view.screenT || 0) - dt;
    // Never more than a few at once after a stall: a screen is laid steadily,
    // not in lumps.
    for (let n = 0; view.screenT <= 0 && n < 3; n++) {
      view.screenT += 0.11;
      for (const f of funnelsOf(cls)) {
        const p = FUNNEL_P.set(f[0], f[2] + 0.5, f[1]).applyMatrix4(view.group.matrix);
        this.scene.smokeScreens.puff(p.x, p.y, p.z, vx, vz, scale, wx, wz);
      }
    }
    if (view.screenT < -0.5) view.screenT = 0;
  }

  /**
   * Fuel streaming out of the holed tanks of a flight just drawn: out of the
   * hole itself, on the machine that has it. `lp` is four numbers a machine
   * off the wire -- her station, and where the hole is in her own frame in
   * hundredths -- and `point(station, h, out)` finds that place in the world.
   */
  leakFx(id, lp, point) {
    if (!lp) return;
    const h = LEAK_H;
    const p = LEAK_P;
    for (let k = 0; k + 3 < lp.length; k += 4) {
      h.x = lp[k + 1] / 100; h.y = lp[k + 2] / 100; h.z = lp[k + 3] / 100;
      if (!point(lp[k], h, p)) continue;
      this.scene.contrails.vent(`${id}/${lp[k]}`, p.x, p.y, p.z, 1);
    }
  }

  /**
   * A forming squadron's machines in the world, each from her own five
   * numbers off the wire (see formReport), interpolated toward the next
   * snapshot's when there is one.
   */
  formPoses(bm, nx, t, x, y, z) {
    const read = (fp) => {
      const m = new Map();
      for (let k = 0; k + 5 < fp.length; k += 6) m.set(fp[k], fp.slice(k + 1, k + 6));
      return m;
    };
    const a = read(bm.fp);
    const b = nx?.fp ? read(nx.fp) : null;
    const out = [];
    for (const [k, p] of a) {
      const q = b?.get(k) || p;
      const h = p[3] + angleDelta(p[3], q[3]) * t;
      out[k] = {
        x: x + lerp(p[0], q[0], t), y: y + lerp(p[1], q[1], t), z: z + lerp(p[2], q[2], t),
        h, bank: lerp(p[4], q[4], t),
      };
    }
    return out;
  }

  /**
   * What a heavy squadron leaves in the air: vapour off every wingtip and a
   * contrail off each of her four engines, and fuel off the ones holed.
   */
  heavyAir(bm, x, y, z, heading, bank, pitch, v, mask) {
    const eye = this.scene.camera.position;
    const half = (HEAVY_AERO[bm.b] || HEAVY_AERO.lancaster).span / 2;
    const tips = [[-half, 0, -1], [half, 0, -1]];
    const engines = [[-half * 0.42, -0.6, -2], [-half * 0.2, -0.6, -2],
      [half * 0.2, -0.6, -2], [half * 0.42, -0.6, -2]];
    const m = SKIM_M;
    const g = 1 / Math.max(0.25, Math.abs(Math.cos(bank || 0)));
    const at = HEAVY_AT;
    const n = Math.max(1, bm.n || 1);
    for (let i = 0; i < VIC.length; i++) {
      if (mask ? !((mask >> i) & 1) : i >= n) continue;
      vicAt(i, heading, at);
      if (Math.hypot(x + at.x - eye.x, y + at.y - eye.y, z + at.z - eye.z) > 6000) continue;
      m.makeRotationFromEuler(HEAVY_E.set(-(pitch || 0), heading, -(bank || 0), 'YXZ'))
        .setPosition(x + at.x, y + at.y, z + at.z);
      this.scene.smokeAir?.through(`${bm.i}/h${i}`, x + at.x, y + at.y, z + at.z, half * 0.5, 0.16 * (v || 80));
      this.scene.contrails.lay(`${bm.i}/h${i}`, m, tips, engines, g, v || 80, y + at.y);
    }
    // And fuel, out of the hole in each holed tank, on the machine that has it.
    if (bm.lp) {
      const kind = bm.b || 'lancaster';
      this.leakFx(`${bm.i}/h`, bm.lp, (station, h, out) => {
        if (mask ? !((mask >> station) & 1) : station >= n) return null;
        if (!this.scene.heavies.pointOn(kind, h, half * 2, out)) return null;
        vicAt(station, heading, at);
        m.makeRotationFromEuler(HEAVY_E.set(-(pitch || 0), heading, -(bank || 0), 'YXZ'))
          .setPosition(x + at.x, y + at.y, z + at.z);
        return out.applyMatrix4(m);
      });
    }
    // And fire, on the machines alight: out of the hole that set her going,
    // or her inboard engine, with the smoke off the end of the flame.
    if (bm.fl) {
      const kind = bm.b || 'lancaster';
      let runs = this.heavySmoke.get(bm.i);
      if (!runs) { runs = []; this.heavySmoke.set(bm.i, runs); }
      const sp = v || 80;
      const vel = FIRE_V.set(Math.sin(heading) * Math.cos(pitch || 0) * sp, Math.sin(pitch || 0) * sp,
        Math.cos(heading) * Math.cos(pitch || 0) * sp);
      const h = FIRE_H;
      for (let k = 0; k + 4 < bm.fl.length; k += 5) {
        const st = bm.fl[k];
        if (mask ? !((mask >> st) & 1) : st >= n) continue;
        h.k = bm.fl[k + 1] ? 'engine' : 'tanks';
        h.x = bm.fl[k + 2] / 100; h.y = bm.fl[k + 3] / 100; h.z = bm.fl[k + 4] / 100;
        // An engine fire is in one of her engines out on the wing, not in
        // her nose where a single-engined machine's would be.
        const p = FIRE_P;
        if (h.k === 'engine' || !this.scene.heavies.pointOn(kind, h, half * 2, p)) {
          p.set((h.x >= 0 ? 1 : -1) * half * 0.2, -0.6, 0);
        }
        vicAt(st, heading, at);
        m.makeRotationFromEuler(HEAVY_E.set(-(pitch || 0), heading, -(bank || 0), 'YXZ'))
          .setPosition(x + at.x, y + at.y, z + at.z);
        p.applyMatrix4(m);
        // Each fire on her its own flame and its own column of smoke: a
        // machine alight in her wing and her fuselage trails two.
        const tip = this.scene.planeFires.burn(`${bm.i}/h${st}/${k}`, p, vel, Math.min(2, half / 9), 1, eye, FIRE_T);
        const run = runs[100 + k] || (runs[100 + k] = {});
        this.scene.effects.smokeRun(run, tip.x, tip.y, tip.z, { fire: 1, heavy: true });
      }
    }
  }

  /**
   * One aeroplane out of a formation, on her way down.
   *
   * The flight goes on without her. Which of the four things happened to her
   * decides what it looks like: a machine shot to pieces breaks up, one that
   * is burning goes down trailing fire, one out of fuel glides down quietly,
   * and one crippled turns away with a dead engine and smoke coming off her.
   */
  oneDown(o) {
    const fx = this.scene.effects;
    if (o.burst) {
      // Blown apart in the air. There is nothing left to fall but pieces, and
      // the fire and the pieces go on down the line she was flying.
      const vel = {
        x: o.vx ?? Math.sin(o.heading) * 60, y: o.vy ?? 0, z: o.vz ?? Math.cos(o.heading) * 60,
      };
      fx.explosion(o.x, o.y, o.z, 0.8, vel);
      fx.debris(o.x, o.y, o.z, 12, 1, vel);
      audio.explosion(0.65, { x: o.x, y: o.y, z: o.z });
      this.blowApart(o.kind, o.x, o.y, o.z, o.heading, 60);
      return;
    }
    this.makeRoom();
    // A machine that has been crippled is still flying: she turns away and
    // goes down slowly on what is left of her engine. One that has burned or
    // been shot to pieces is not flying at all. How fast she is going is the
    // simulation's, which is flying the same wreck down.
    const limp = o.why === 'crippled' || o.why === 'dry' || o.why === 'fuel' || o.why === 'nodeck';
    const sp = limp ? 50 : 72;
    const w0 = {
      role: o.role, kind: o.kind, x: o.x, y: o.y, z: o.z, f: o.f || 0,
      vx: o.vx ?? Math.sin(o.heading) * sp, vz: o.vz ?? Math.cos(o.heading) * sp,
      vy: o.vy ?? (limp ? -4 : -10),
      heading: o.heading, pitch: -0.12,
      bank: (Math.random() < 0.5 ? -1 : 1) * (limp ? 0.2 + Math.random() * 0.4
        : 0.5 + Math.random()),
      spin: (Math.random() - 0.5) * (limp ? 0.5 : 2.6),
      tumble: limp ? 0.1 + Math.random() * 0.3 : 0.5 + Math.random() * 1.4,
      smoke: 0,
      // How much of a trail she leaves: a burning aeroplane is seen a long way
      // off, and one gliding down on an empty tank is very nearly not seen at
      // all.
      trail: o.fp ? 1 : o.why === 'fire' ? 1 : o.why === 'dry' || o.ck === 'pilot' ? 0.25 : 0.6,
      holes: o.holes || null,
      span: o.span || 12,
      fp: o.fp || null,
    };
    fallFromWire(w0, o.ck || null, o.cw);
    this.wrecks.push(this.breakWreck(w0, o.why || 'shot', Math.round(o.x * 3 + o.z * 7), o.ct, o.hw, o.had || 0));
  }

  /**
   * Room for one more wreck. The oldest goes -- and one the simulation is
   * still flying goes last, because what it hits is going to be reported.
   */
  makeRoom() {
    if (this.wrecks.length < 40) return;
    const i = this.wrecks.findIndex((w) => !w.f);
    this.wrecks.splice(i >= 0 ? i : 0, 1);
  }

  /**
   * One heavy out of her vic, on her way down: thirty metres of aeroplane,
   * falling slowly over on one wing with the smoke pouring off her.
   */
  heavyDown(o) {
    this.makeRoom();
    const fx = this.scene.effects;
    const vel = {
      x: o.vx ?? Math.sin(o.heading || 0) * o.speed, y: o.vy ?? 0, z: o.vz ?? Math.cos(o.heading || 0) * o.speed,
    };
    const m = planeMatrix(o.x, o.y, o.z, o.heading || 0, 0, -0.05, new THREE.Matrix4());
    if (o.burst) {
      // Blown up in the air: her tanks or her bomb load. A great flash and
      // every piece of her going outward, burning.
      fx.explosion(o.x, o.y, o.z, 2.2, vel);
      fx.debris(o.x, o.y, o.z, 30, 1.6, vel);
      fx.wreckSmoke(o.x, o.y, o.z, 1.5);
      audio.explosion(1.4, { x: o.x, y: o.y, z: o.z });
      this.heavyPieces.spawn(this.scene.heavies, o.kind,
        [['body'], ['aft', 'tail'], ['tailL'], ['tailR'], ['wingInL'], ['wingInR'], ['wingOutL'], ['wingOutR']],
        m, vel, { burst: true, fire: 0.7 });
      return;
    }
    fx.wreckSmoke(o.x, o.y, o.z, 1);
    const had = o.had || 0;
    const w = {
      heavy: true, kind: o.kind, x: o.x, y: o.y, z: o.z, f: o.f,
      vx: vel.x, vy: o.vy ?? -6, vz: vel.z,
      heading: o.heading || 0, pitch: -0.08,
      bank: (Math.random() < 0.5 ? -1 : 1) * (0.2 + Math.random() * 0.3),
      spin: (Math.random() - 0.5) * 0.5,
      tumble: (Math.random() < 0.5 ? -1 : 1) * (0.15 + Math.random() * 0.25),
      smoke: 0,
      trail: o.fp ? 1 : o.ck === 'pilot' ? 0.25 : o.why === 'crippled' ? 0.6 : o.why === 'fire' ? 1 : 0.6,
      holes: o.holes || null, span: o.span || 31, fp: o.fp || null,
      cut: (o.ct || 0) | had,
    };
    // A heavy that simply came apart in the air breaks where the holes say.
    if (!o.hw && (o.why === 'shot' || o.why === 'lost')) {
      w.cut = breakCut('shot', w.holes, Math.round(o.x * 3 + o.z * 7), w.cut);
    }
    fallFromWire(w, o.ck || null, o.cw);
    // What has come off her as she went, off her where she was.
    const groups = piecesOf(w.cut, had);
    if (groups.length) {
      this.heavyPieces.spawn(this.scene.heavies, o.kind, groups, m, vel,
        { seed: Math.round(o.x + o.z), fire: o.fp ? 0.6 : 0.2 });
      fx.wreckSmoke(o.x, o.y + 2, o.z, 1.2);
    }
    this.wrecks.push(w);
  }

  /**
   * Pieces shot off machines that are still flying: whatever a machine has
   * lost since she was last drawn is thrown off her where she is now.
   * `cuts` is the wire's list by station; `matrixOf(station)` where that
   * machine was just drawn, or null.
   */
  throwOff(id, kind, cuts, matrixOf, vel, heavy, mine = false) {
    if (!cuts) return;
    for (let st = 0; st < cuts.length; st++) {
      const now = cuts[st] || 0;
      const key = `${id}/${st}`;
      const had = this.cutSeen.get(key) || 0;
      if (now === had) continue;
      this.cutSeen.set(key, now | had);
      if (!(now & ~had)) continue;
      const m = matrixOf(st);
      if (!m) continue;
      const groups = piecesOf(now | had, had);
      if (!groups.length) continue;
      (heavy ? this.heavyPieces : this.pieces).spawn(heavy ? this.scene.heavies : this.scene.flights,
        kind, groups, m, vel, { seed: st * 7 + id, fire: 0.25 });
      const p = new THREE.Vector3().setFromMatrixPosition(m);
      this.scene.effects.wreckSmoke(p.x, p.y, p.z, heavy ? 0.9 : 0.5);
      if (mine) {
        const lost = now & ~had;
        this.hud.alert(lost & (CUT.tail | CUT.aft) ? 'Tail shot away'
          : lost & (CUT.tailL | CUT.tailR) ? 'Tailplane shot away, she turns badly'
            : 'Wing shot away');
      }
    }
  }

  /**
   * Fly the wrecks down.
   *
   * Nothing clever: what is left of her has a lot of drag and no lift, so she
   * goes over on her back or into a spin and falls, and the trail of smoke
   * off her is what anybody watching actually sees. She finishes in the water.
   */
  stepWrecks(dt) {
    const fx = this.scene.effects;
    const sea = (x, z) => this.scene.ocean.heightAt(x, z);
    this.pieces.step(dt, fx, sea);
    this.heavyPieces.step(dt, fx, sea);
    for (let i = this.wrecks.length - 1; i >= 0; i--) {
      const w = this.wrecks[i];
      const tr = w.trail === undefined ? 1 : w.trail;
      const span = w.span || (w.heavy ? 31 : 12);
      // A burning one burns on her, where she was burning when she went --
      // her tank, her fuselage, her tail, as many places as there were -- or
      // at her wing root or a heavy's inboard engine. Her smoke comes off
      // the end of the flame. Drawn where she was drawn this frame, before
      // she is moved on.
      w.fireTip = null;
      if (tr >= 1) {
        const wm = planeMatrix(w.x, w.y, w.z, w.heading, w.bank, w.pitch, WRECK_M);
        const spots = w.fp && w.fp.length >= 3 ? w.fp.length / 3 : 1;
        for (let k = 0; k < spots; k++) {
          const p = FIRE_P;
          if (w.fp && w.fp.length >= 3) {
            p.set(w.fp[k * 3] / 100 * span * 0.5, w.fp[k * 3 + 1] / 100 * span * 0.3, w.fp[k * 3 + 2] / 100 * span * 0.36);
          } else {
            const side = (w.fireSide ?? (w.fireSide = Math.random() < 0.5 ? -1 : 1));
            p.set(side * span * (w.heavy ? 0.11 : 0.12), w.heavy ? -0.6 : 0, w.heavy ? 0 : 0.4);
          }
          p.applyMatrix4(wm);
          const size = (w.heavy ? 1.8 : 1.1) * (k ? 0.75 : 1);
          const tip = this.scene.planeFires.burn(k ? (w.fireKeys || (w.fireKeys = []))[k] || (w.fireKeys[k] = {}) : w, p, FIRE_V.set(w.vx, w.vy, w.vz), size, 1,
            this.scene.camera.position, FIRE_T);
          if (tip && !k) {
            w.fireTip = w.fireTip || new THREE.Vector3();
            w.fireTip.copy(tip).sub(FIRE_V.set(w.x, w.y, w.z));
          } else if (tip && k) {
            w.runs = w.runs || [];
            const run = w.runs[k] || (w.runs[k] = {});
            fx.smokeRun(run, tip.x, tip.y, tip.z, { fire: 1, thick: 0.7, heavy: !!w.heavy });
          }
        }
        if (!w.fireTip) w.fireTip = null;
      }
      // Her fall: the same one the simulation flies (see crash.js).
      stepFall(w, dt);
      const track = Math.hypot(w.vx, w.vz);
      if (w.gl) {
        // Gliding down (nobody flying her, or a heavy held as long as her
        // crew can): she sits in her turn, banked for it, nose down the
        // slope she is sliding down.
        const want = Math.atan2((w.tr || 0) * (w.sp || track), 9.81);
        w.bank += (want - w.bank) * Math.min(1, dt * 0.6);
        w.pitch = Math.atan2(w.vy, Math.max(1, track));
        w.heading = wrapAngle(Math.atan2(w.vx, w.vz));
      } else if (w.ck === 'wing' && Math.abs(w.sd || 0) > 1.5) {
        // A flat spin: round and round about her middle, her nose not far
        // below the horizon, rocking a little as she goes.
        const sd = Math.sign(w.sd);
        w.heading = wrapAngle(w.heading + sd * 0.9 * dt);
        w.pitch += (-0.3 - w.pitch) * Math.min(1, dt * 0.6);
        w.rock = (w.rock || 0) + dt;
        w.bank = sd * 0.25 + Math.sin(w.rock * 1.7) * 0.12;
      } else if (w.ck === 'wing') {
        // Into the spin, rolling toward the wing that went, the nose well
        // down and going round.
        const sd = w.sd || 1;
        w.bank = wrapAngle(w.bank + sd * (w.heavy ? 1.6 : 3.2) * dt);
        w.pitch += (-1.15 - w.pitch) * Math.min(1, dt * 0.8);
        w.yaw = (w.yaw || 0) + sd * (w.heavy ? 0.7 : 1.5) * dt;
        w.heading = wrapAngle(w.heading + sd * (w.heavy ? 0.7 : 1.5) * dt);
      } else if (w.ck === 'tail' || w.ck === 'broke') {
        // Nothing to hold her nose up: over and straight down, rolling slowly.
        w.pitch += (-1.38 - w.pitch) * Math.min(1, dt * (w.heavy ? 0.7 : 1.2));
        w.bank = wrapAngle(w.bank + (w.tumble > 0 ? 1 : -1) * 0.5 * dt);
        if (track > 2) w.heading = wrapAngle(Math.atan2(w.vx, w.vz));
      } else {
        w.bank = wrapAngle(w.bank + w.tumble * dt);
        // Her nose follows where she is actually going.
        //
        // What is left of an aeroplane has no lift and a great deal of drag, so
        // she weathercocks into her own path -- and that path steepens as she
        // loses her way and keeps her fall, which is why she goes in nearly
        // vertically however level she was when she was hit.
        w.pitch = weathercock(w.pitch, track, w.vy, dt);
        w.yaw = (w.yaw || 0) + w.spin * dt;
        w.heading = track > 2 ? wrapAngle(Math.atan2(w.vx, w.vz) + w.yaw * 0.35)
          : wrapAngle(w.heading + w.spin * dt);
      }
      // As much as she is worth looking at: a burning machine leaves a column
      // with the fire streaming off the head of it, one gliding down on an
      // empty tank leaves almost nothing.
      w.run = w.run || {};
      const ft = w.fireTip;
      fx.smokeRun(w.run, w.x + (ft ? ft.x : 0), w.y + (ft ? ft.y : 0), w.z + (ft ? ft.z : 0), {
        fire: tr >= 1 ? 1 : tr >= 0.6 ? 0.45 : 0, thick: Math.max(0.35, tr), heavy: !!w.heavy,
      });
      const g = this.scene.ocean.heightAt(w.x, w.z);
      if (w.y <= g + 1) {
        // In. A hundred-knot aeroplane going into the sea throws a good deal
        // of water up, and then there is nothing there at all.
        fx.splash(w.x, w.z, w.heavy ? 420 : 260);
        fx.explosion(w.x, g + 3, w.z, w.heavy ? 1.1 : 0.6);
        this.strewn(w, g);
        this.wrecks.splice(i, 1);
      } else if (w.age > 240) {
        // One the simulation has stopped telling us about.
        this.wrecks.splice(i, 1);
      }
      w.age = (w.age || 0) + dt;
    }
  }

  /**
   * How high a squadron is: off the deck at first, then climbing to cruise.
   *
   * She starts at the height she leaves the round-down at, so the aeroplane the
   * player has just watched go down the deck carries straight on climbing when
   * the scene takes her over instead of dropping through twenty metres of air.
   */
  /**
   * Where a seaplane is drawn as she comes off the water or onto it.
   *
   * On the water she rides the swell; in the air she is at the height the
   * simulation flies her at, which starts a hand clear of the mean sea --
   * and the wave she was riding a moment ago can be a metre either side of
   * that. Switched from one to the other in a frame, she jumped. The gap is
   * carried on her instead and eased out over a second or two, so she is
   * seen to lift off the crest she was on and climb away from it.
   */
  seaEase(id, afloat, y, dt) {
    let e = this.seaLift.get(id);
    if (!e) { e = { af: afloat, y, dy: 0 }; this.seaLift.set(id, e); }
    if (e.af !== afloat) {
      e.af = afloat;
      const gap = e.y - y;
      // Only the step between the two: anything bigger is not her coming
      // off the water (a hoist, a snapshot after a long stall), and is not
      // dragged across the sky.
      e.dy = Math.abs(gap) < 6 ? gap : 0;
    }
    e.dy *= Math.pow(0.08, dt);
    if (Math.abs(e.dy) < 0.005) e.dy = 0;
    e.y = y + e.dy;
    return e.y;
  }

  /**
   * The spray off her floats on a run across the water: a bow wave each side
   * of each float ploughing up to the hump, a thin sheet planing on the step,
   * and almost nothing off the heels of her floats as she lifts.
   */
  waterRun(pl, kind, v, heading, dt) {
    if (v < 2.5) return;
    const x = v / unstickSpeed(kind);
    const depth = x < 0.42 ? 0.35 + 0.6 * (x / 0.42) : x < 0.75 ? 0.5 : 0.5 - 0.4 * ((x - 0.75) / 0.25);
    const vx = Math.sin(heading) * v, vz = Math.cos(heading) * v;
    const fx = this.scene.effects;
    if (!fx.skim) return;
    // Her floats are a pace or two either side of her for a float plane --
    // one float for a single-float machine or a hull, which throws it from
    // under her middle -- and a little ahead of her middle.
    const span = (AERO[kind] && AERO[kind].span) || 12;
    const twin = !['kor1', 'ro43', 'walrus', 'besson', 'loire', 'kingfisher'].includes(kind);
    const ax = Math.sin(heading), az = Math.cos(heading);
    const rx = az, rz = -ax;
    const sides = twin ? [-1, 1] : [0];
    for (const s of sides) {
      const off = s * span * 0.13;
      fx.skim(pl.x + rx * off + ax * 1.5, pl.z + rz * off + az * 1.5, vx, vz, Math.max(0.1, depth), dt);
    }
  }

  planeHeight(pl) {
    // A seaplane down on the water rides the swell, whatever height the
    // simulation keeps for her.
    if (pl.af && !pl.hk && this.scene?.ocean?.heightAt) return this.scene.ocean.heightAt(pl.x, pl.z) - 0.1;
    // She has a height, and the simulation flies her to it. It used to be
    // worked out here from how long she had been up, which meant every
    // aeroplane in the game climbed at the same rate to the same altitude
    // whatever she was and whatever she was doing -- and a dive bomber dived
    // by changing a number nothing else could see.
    return pl.y ?? 220;
  }

  /**
   * Where and how an aeroplane left a deck, in the world: off the end of the
   * integrated run on a carrier, off the end of the shot on a catapult. Kept
   * for the climb-out (see drawClimbOuts) and the hand-over to the flight the
   * simulation is flying.
   */
  leftDeck(v, deck, off = deck) {
    v.group.updateMatrixWorld(true);
    const at = new THREE.Vector3();
    const fwd = new THREE.Vector3(0, 0, 1);
    let pitch = 0;
    const pose = off.endPose, m = off.endMatrix;
    if (pose) {
      at.set(pose.x, pose.y, pose.z).applyMatrix4(v.group.matrixWorld);
      fwd.transformDirection(v.group.matrixWorld);
      pitch = pose.pitch || 0;
    } else {
      at.setFromMatrixPosition(m);
      fwd.transformDirection(m);
      pitch = Math.asin(clamp(fwd.y, -1, 1));
    }
    const P = v.cls && v.cls.planes ? v.cls.planes : {};
    const own = off === deck ? deck.plane || {} : off;
    const role = own.role || (P.group ? 'torpedo' : 'dive');
    const type = own.kind || (P.types && P.types[role]) || P.type || null;
    // A deck may give her speed off it once for all her aircraft or per role.
    // A helicopter goes up off the deck and away with the ship under her, so
    // she leaves at the ship's way and a little more.
    const ls = P.launchSpeed && typeof P.launchSpeed === 'object'
      ? (P.launchSpeed[role] ?? P.launchSpeed.torpedo) : P.launchSpeed;
    const rotor = !!(AERO[type] && AERO[type].rotor);
    // On the battle's own clock (see deckClock) the moment she left is now, on
    // this one, less however much of a frame ago it was: she is latched the
    // frame she goes.
    const t = v.group.userData.simClock
      ? this.time - (Number.isFinite(off.at) ? clamp(this.deckClock(v) - off.at, 0, 0.1) : 0)
      : off.at ?? deck.airborneAt ?? this.time;
    return {
      at, t, h: Math.atan2(fwd.x, fwd.z), pitch: clamp(pitch, -0.3, 0.35),
      // How far nose up her model is drawn sitting, how far her wheels had
      // come up, and which wing was down: what she is handed over with.
      sits: (pose && pose.sits) || 0, legs: (pose && pose.legs) ?? off.legs ?? 1, bank: off.bank || 0,
      v: rotor ? Math.max(ls ?? 4, (v.speedNow || 0) + 2) : ls ?? 44,
      role, kind: typeOf(type, role), load: kitLoadFor(typeOf(type, role), role, own.load || null), handed: false,
    };
  }

  /**
   * Where an aeroplane is that left a deck `left` describes: on along the line
   * she left it on, working up from her take-off speed, and climbing.
   */
  climbOutAt(left) {
    const since = Math.max(0, Math.min(CLIMB_OUT_MAX, this.time - left.t));
    const run = left.v * since + 0.8 * since * since;
    const flat = Math.cos(left.pitch);
    return {
      x: left.at.x + Math.sin(left.h) * run * flat,
      y: left.at.y + Math.max(4 * since, Math.sin(left.pitch) * run * 0.5),
      z: left.at.z + Math.cos(left.h) * run * flat,
    };
  }

  /**
   * The attitude to draw a flight just off a deck at, `want` being what she
   * would be flown at anywhere else.
   *
   * A carrier's aeroplane is modelled as she stands on her tail wheel, ten
   * degrees nose up or more, and she is flown off the deck with her tail up
   * and that taken off again. Put straight onto her flight's own attitude, on
   * top of the most a wing will give at the speed she comes off at, her nose
   * went up like a rearing horse the moment she was handed over. So it is
   * taken off for the climb away, and let come back over the next quarter of a
   * minute, by when she is a long way off and working up to her speed.
   */
  newlyUp(id, want) {
    const f = this.fresh.get(id);
    if (!f) return want;
    const k = clamp((this.time - f.t0 - 7) / 14, 0, 1);
    if (k >= 1 || this.time < f.t0) { this.fresh.delete(id); return want; }
    const climb = Math.min(want, 0.2) - f.sits;
    return climb + (want - climb) * k * k * (3 - 2 * k);
  }

  /**
   * The aeroplanes that have left a deck and are not on the wire yet.
   *
   * The deck model is struck below the instant her run is over, and the
   * flight the simulation puts up is drawn a few snapshots later, when the
   * picture's clock gets to the snapshot she first appears in. Between the two
   * there was no aeroplane at all: she went off the bow, vanished, and came
   * back a moment later. She is drawn here for that moment instead, flying
   * on from where the deck left her, and the flight is handed her place when
   * it comes on (see flyLaunched).
   */
  drawClimbOuts() {
    for (const [, v] of this.scene.shipViews) {
      const deck = v.group.userData.deck;
      if (!deck || !deck.lefts || !v.group.parent) continue;
      for (const left of deck.lefts) {
        // Until her flight is drawn and she has been handed to it: she is not
        // let go of after a fixed few seconds, which is the take-off where she
        // went off the bow, flew a little way and vanished.
        if (left.handed || this.time - left.t > CLIMB_OUT_MAX) continue;
        const e = this.climbOutAt(left);
        left.prop = (left.prop || 0) + 1.6;
        this.scene.flights.one(left.role, e.x, e.y, e.z, left.h, left.bank, left.pitch, 0,
          left.kind, { prop: left.prop, gear: clamp(left.legs + (this.time - left.t) / 3.4, 0, 1), load: left.load });
      }
    }
  }

  /**
   * The aircraft that have just left the deck.
   *
   * The deck run is integrated from the aeroplane's own weight and wing, and
   * the simulation puts her into the air at the point that run ends -- each
   * type at her own point, off her own profile (see the carriers' `runOut`).
   * So the aeroplane the simulation flies is in the place, and at the
   * attitude, of the aeroplane that just went off the bow, very nearly.
   *
   * Very nearly is not quite. The two clocks are within a frame or two of
   * each other and either can be first; a snapshot can be late; the ship can
   * be turning under her. So the gap between where the deck model left her
   * and where the simulation has her is carried on her for a moment and eased
   * out, rather than jumped -- and nothing else about her is touched: there
   * is still only the one aeroplane, flown by the simulation.
   *
   * It used to be a flight of several machines drawn round the one that had
   * just taken off, which is the aeroplane that took off, jumped, and had
   * three more appear beside her.
   */
  flyLaunched(planes, dt) {
    for (const [, v] of this.scene.shipViews) {
      const deck = v.group.userData.deck;
      if (!deck || !deck.pending) continue;
      const lefts = (deck.lefts ||= []);
      // Where each aeroplane was when she went, in the world, taken the frame
      // she goes. A deck keeps what has gone off it (`gone`), one entry a
      // launch, until it is read here: the word that her flight is up and the
      // order for the next one arrive in the same breath, a moment before the
      // picture has her off, and with room for one only the next order wiped
      // her out while she was still on her run -- she vanished, and came back
      // as her flight -- and a scout's flight was handed the aeroplane sitting
      // on the catapult across the ship.
      const latch = () => {
        if (Array.isArray(deck.gone)) for (const off of deck.gone.splice(0)) lefts.push(this.leftDeck(v, deck, off));
        // The Surcouf's one floatplane, put over the side with a derrick.
        else if (deck.airborne && (deck.endPose || deck.endMatrix) && deck.leftOf !== deck.launchAt) {
          deck.leftOf = deck.launchAt;
          lefts.push(this.leftDeck(v, deck));
        }
      };
      latch();
      for (let i = lefts.length - 1; i >= 0; i--) {
        if (lefts[i].handed || this.time - lefts[i].t > CLIMB_OUT_MAX) lefts.splice(i, 1);
      }
      if (!deck.pending.length) continue;
      // The first off the deck is the first flight the simulation put up, and
      // so on down the two of them.
      for (let i = 0; i < deck.pending.length;) {
        const id = deck.pending[i];
        const pl = planes.find((q) => q.i === id);
        // Not on the wire yet: waited for, for as long as the climb-out is drawn.
        if (!pl) { i++; continue; }
        // Her flight is already on the screen and the picture still has the
        // aeroplane she is on the deck: the battle's clock and the deck's have
        // come apart (a stall, a jump, a busy phone). She is put off the bow now
        // and handed over from there, rather than drawn twice and then lost.
        if (i >= lefts.length && v.group.userData.forceOff?.()) latch();
        const left = lefts[i];
        deck.pending.splice(i, 1);
        // One with nothing of hers left to hand to it is drawn by her flight alone.
        if (!left) continue;
        lefts.splice(i, 1);
        left.handed = true;
        // The difference between where the climb-out has got her to -- the
        // aeroplane on the screen this instant, flying on from the deck at the
        // speed she left it -- and where the simulation has her is carried on
        // her for a moment and eased out, so the aeroplane that went off the
        // bow is the one that flies on.
        const e = this.climbOutAt(left);
        this.handover.set(id, {
          t0: this.time, dx: e.x - pl.x, dy: e.y - (pl.y ?? e.y), dz: e.z - pl.z,
        });
        // And at the attitude she is drawn at, eased from there onto her own,
        // her wing down as it was and her wheels as far up as they had come.
        this.planePitch.set(id, left.pitch);
        this.planeTurn?.set(id, left.bank);
        this.fresh?.set(id, { t0: this.time, sits: left.sits });
        if (this.planeTrim) this.bayTrim(pl, 0).gear = clamp(left.legs + (this.time - left.t) / 3.4, 0, 1);
      }
      if (deck.pending.length) {
        deck.pendingAt = deck.pendingAt ?? this.time;
        if (this.time - deck.pendingAt < CLIMB_OUT_MAX) continue;
        deck.pending.length = 0;
      }
      deck.pendingAt = undefined;
      deck.flightId = 0;
      if (Array.isArray(deck.gone)) continue;
      deck.endMatrix = null;
      if (deck.launchAt === null) v.group.userData.stow?.();
    }
  }

  /**
   * What a shell does to the ship it hit.
   *
   * The rule is the one the simulation already works to and the one the guns
   * were designed round: only a round that gets through takes structure with
   * it. A shell that bounces off the belt, shatters on the plate or goes
   * clean through without bursting leaves a scar and a great deal of noise,
   * and the ship is the same shape afterwards. One that gets inside her and
   * bursts takes a piece of her away, roughly its own bore across for a clean
   * hole and several times that where the burst has blown the side in -- which
   * is exactly the area the simulation opens her to the sea by, so the hole
   * you can see and the hole she is flooding through are the same hole.
   *
   * Nothing here is a canned piece of damage. There is no list of places a
   * ship can be broken and no set of pre-built wrecked models: the geometry
   * that goes is the geometry the shell arrived at, wherever that was.
   */
  /**
   * A bomb through a deck, where it went through.
   *
   * The simulation settles whether a bomb hits at the moment it is released
   * -- there is nothing for it to run on and nothing to comb -- and the arc
   * is flown by the scene, so the place it arrives is known here and nowhere
   * else. A hit is a hole in the deck and a great deal of the deck in the
   * air.
   */
  bombThrough(x, y, z) {
    let hit = null;
    let best = 70;
    for (const v of this.scene.shipViews.values()) {
      const d = Math.hypot(v.group.position.x - x, v.group.position.z - z);
      if (d < v.cls.hull.length * 0.6 && d < best + v.cls.hull.length * 0.6) {
        hit = v; best = d;
      }
    }
    if (!hit) return;
    // A thousand pounds of bomb through a deck does not make a shell hole in
    // it. It takes a piece of the deck away -- plating, beams, and whatever
    // was standing on it -- so the burst is worked at the size it really is
    // and carries the power to shed the fittings round it as well.
    // It goes off on her and in her: an explosion, and the hole it made
    // coming down through her deck -- a hole and nothing else; what was
    // standing on that piece of deck falls in with it.
    this.scene.shipBurst(x, y + 2, z, blastScale(6000));
    {
      const p = new THREE.Vector3(x, y, z);
      hit.group.updateMatrixWorld(true);
      hit.group.worldToLocal(p);
      if (hit.plating) hit.holeAt(p.x, p.y, p.z, holeRadius('bomb', 454) * 0.45, null, null, 'out', 1.4);
    }
  }

  /**
   * Bring a carrier's own aeroplane back into her group, wherever she is.
   *
   * The model belongs to the ship; while she is flying she is parented to the
   * world instead, and anything that wants to run the deck evolution has to
   * have her back in the ship's frame first or it will be positioning a
   * world-space object with ship-space numbers.
   */
  /**
   * The clock a ship's deck is worked on.
   *
   * A deck whose aeroplanes are each a launch of their own (the Nimitz's: see
   * `simClock`) is worked on the battle's own clock, the moment the picture
   * on the screen is of. Worked on the screen's clock, a battle running behind
   * real time -- a busy phone, a slow worker -- had her off the bow seconds
   * before the simulation put her in the air: she flew her few seconds of
   * climb-out, vanished, and the flight she was came on later somewhere else.
   * On the battle's clock she goes off the bow in the picture the flight first
   * appears in, whatever pace the battle is going at, and stops when it stops.
   */
  deckClock(v) {
    if (!v.group.userData.simClock) return this.time;
    return this.renderST ?? this.time;
  }

  recallDeckPlane(v) {
    // Anything of hers still climbing out from an earlier run keeps flying:
    // those are copies, and the ship's own model is not out there with them.
    const deck = v.group.userData.deck;
    if (deck) deck.flightId = 0;
    v.group.userData.stow?.();
  }

  hideRest(mesh, from) {
    const dummy = this.scene.dummy;
    dummy.position.set(0, -10000, 0);
    dummy.scale.setScalar(0.001);
    dummy.updateMatrix();
    for (let i = from; i < mesh.count; i++) mesh.setMatrixAt(i, dummy.matrix);
  }

  updateCamera(dt) {
    const cam = this.scene.camera;
    // A hit being shown: the camera is at the ship it struck, which is glass
    // while it is (see render/pencam.js).
    if (this.penCam?.busy && this.penCam.aim(cam)) return;
    const ls = this.localShip;
    // Riding your own bombs down.
    //
    // The camera has to leave the aeroplane for this, and both the turret and
    // the cockpit below belong to her: a pilot who presses the bomb key and
    // stays in the cockpit watching his own tailplane has been given a key
    // that does nothing. She goes on flying herself down the wire while it is
    // up -- the stick is still read and still sent, see stepFlight -- so
    // coming off the camera puts you straight back at the controls.
    const riding = this.shellCam && this.watching && this.watching.kind === 'shell';
    // Aboard a heavy, on foot: his eye in her frame, carried with her.
    if (this.cabin) {
      const c = this.cabin;
      c.g.updateMatrixWorld(true);
      cam.fov = manFov(cam.aspect);
      cam.near = 0.03;
      cam.updateProjectionMatrix();
      cam.position.set(c.w.x, c.w.y, c.w.z).applyMatrix4(c.g.matrixWorld);
      CABIN_E.set(c.w.pitch, c.w.yaw + Math.PI, 0, 'YXZ');
      cam.quaternion.copy(c.g.quaternion).multiply(CABIN_Q.setFromEuler(CABIN_E));
      c.lamp.position.set(c.w.x, c.w.y + 0.2, c.w.z);
      this.input.orbiting = true;
      return;
    }
    // On his own two feet: a man's eye, a man's field of view, and a near
    // plane close enough that the rail in front of him is not cut away.
    if (this.man) {
      // Her wheelhouse's cut goes where she is now that she has been put
      // there this frame; a frame late and her plating shows through the
      // windows at thirty knots.
      if (this.man.room) {
        const mid = this.man.ship ?? this.shipId;
        const view = this.scene.shipViews.get(mid);
        if (view && view.bridge) this.placeBridge(view, mid);
      }
      if (this.periscope && this.periscope.camera(cam)) { this.input.orbiting = true; return; }
      const e = this.manEye();
      cam.fov = manFov(cam.aspect);
      cam.near = this.man.room ? 0.05 : 0.1;
      cam.updateProjectionMatrix();
      cam.up.set(0, 1, 0);
      cam.position.copy(e.pos);
      cam.lookAt(e.pos.x + e.dir.x * 100, e.pos.y + e.dir.y * 100, e.pos.z + e.dir.z * 100);
      this.input.orbiting = true;
      return;
    }
    // Behind one of her searchlights: the eye a little above and behind its
    // glass, looking down the beam.
    if (this.lamp && !riding) {
      const view = this.scene.shipViews.get(this.shipId);
      const e = view && view.lamps ? view.lamps.eye(this.lamp.k) : null;
      if (!e) this.leaveLamp(true);
      else {
        cam.fov = 58;
        cam.updateProjectionMatrix();
        cam.up.set(0, 1, 0);
        const flat = Math.hypot(e.dir.x, e.dir.z) || 1;
        const up = (e.size.D || 1) * 0.5 + 0.55, back = e.size.f * 2 + 1.1;
        cam.position.set(e.pos.x - (e.dir.x / flat) * back, e.pos.y + up, e.pos.z - (e.dir.z / flat) * back);
        cam.lookAt(e.pos.x + e.dir.x * 600, e.pos.y + e.dir.y * 600 + up, e.pos.z + e.dir.z * 600);
        this.input.orbiting = true;
        return;
      }
    }
    // In the bomb bay: under her belly, looking down and ahead, so the sea
    // straight beneath her is at the bottom of the picture and the point the
    // stick will fall on is up the middle. Forward is up the screen.
    if (this.bombSight && this.flight && !riding) {
      const f = this.flight;
      const p = f.pilot;
      const hit = this.bombImpact(f);
      const eyeY = Math.max(p.y - 4, 2);
      // How far below the horizon the aim point is. The view is pointed
      // halfway between that and straight down, and opened wide enough to
      // hold both.
      const a = Math.atan2(eyeY, Math.max(1, Math.hypot(hit.x - p.x, hit.z - p.z)));
      const dep = (Math.PI / 2 + a) / 2;
      cam.fov = clamp(((Math.PI / 2 - a) * 180 / Math.PI) * 1.2, 46, 80);
      cam.updateProjectionMatrix();
      const sx = Math.sin(p.heading), sz = Math.cos(p.heading);
      cam.position.set(p.x, eyeY, p.z);
      cam.up.set(sx, 0, sz);
      const c = Math.cos(dep), s = Math.sin(dep);
      cam.lookAt(p.x + sx * c * 1000, eyeY - s * 1000, p.z + sz * c * 1000);
      // The drag still flies her, as it does from the cockpit.
      this.input.orbiting = false;
      return;
    }
    // At a gunship's sight: see gunSightCamera.
    if (this.gsSight && !riding && this.gunSightCamera(cam, dt)) return;
    if (this.turret && !riding) {
      // In one of her turrets. The eye is on the mounting, the drag turns the
      // gunner's head, and the head does not go outside the cone the mounting
      // has -- so a tail gunner cannot look forward past his own fins and a
      // mid-upper cannot look down through his own wing. That clamp is what
      // makes a turret a turret rather than a free camera bolted to an
      // aeroplane, and it is the model's own arc, not a number chosen here.
      const eye = this.turretEye();
      if (!eye) { this.turret = null; this.hud.setAirGun(null); } else {
        const m = this.input.takeMouse();
        const t = this.turret;
        const arc = t.spec.arc === undefined ? Math.PI : (t.spec.arc * Math.PI) / 180;
        const up = ((t.spec.up === undefined ? 60 : t.spec.up) * Math.PI) / 180;
        const down = ((t.spec.down === undefined ? 30 : t.spec.down) * Math.PI) / 180;
        // Her own centreline for this mounting: a tail turret's cone is about
        // dead astern, everything else's is about dead ahead.
        const home = AFT_POSTS.has(t.name) ? Math.PI : 0;
        t.yaw = home + clamp(wrapAngle(t.yaw + m.x - home), -arc, arc);
        t.pitch = clamp(t.pitch + m.y, -up, down);
        cam.fov = 58;
        cam.updateProjectionMatrix();
        cam.up.set(0, 1, 0);
        cam.position.set(eye.x, Math.max(eye.y, 2), eye.z);
        const look = wrapAngle(eye.heading + t.yaw);
        const cp2 = Math.cos(t.pitch);
        cam.lookAt(
          eye.x + Math.sin(look) * cp2 * 600,
          eye.y - Math.sin(t.pitch) * 600,
          eye.z + Math.cos(look) * cp2 * 600,
        );
        this.input.orbiting = true;
        return;
      }
    }
    // In the cockpit: behind her and above, looking where the marker is.
    if (this.flight && !riding) {
      // Not where she is pointed: drag the view round and she is seen rolling
      // and pulling after it, and once she is on it the ring sits on the
      // marker. The horizon stays level, so what turns is the aeroplane.
      const f = this.flight;
      const p = f.pilot;
      const zoom = this.hud.fly && this.hud.fly.zoom;
      const want = zoom ? 30 : 62;
      cam.fov = lerp(cam.fov || 62, want, 1 - Math.pow(0.0005, Math.min(0.1, dt)));
      cam.updateProjectionMatrix();
      // Off her own span, so the camera stands where she can be seen: a heavy
      // is three times the aeroplane and wants three times the room.
      const { back, up } = this.chaseRig(p);
      const F = f.aimF;
      const U = f.aimU;
      // A little give in the rig, so a burst of buffet or a gust shakes her
      // in the frame instead of shaking the frame.
      const r = f.rig || (f.rig = { x: p.x, y: p.y, z: p.z });
      const kr = 1 - Math.pow(1e-6, Math.min(0.1, dt));
      r.x = lerp(r.x, p.x, kr);
      r.y = lerp(r.y, p.y, kr);
      r.z = lerp(r.z, p.z, kr);
      // Behind her down the line of the view and above her along the view's
      // own up -- which is under her when the view is upside down over the
      // top of a loop, so she stays in the same place in the picture.
      // Turned round her by however far the free camera has been dragged:
      // about the view's own up, then up and down over her.
      let cF = F, cU = U;
      if (f.lookYaw || f.lookPitch) {
        cF = { x: F.x, y: F.y, z: F.z };
        cU = { x: U.x, y: U.y, z: U.z };
        if (f.lookYaw) rotate(cF, U, f.lookYaw);
        if (f.lookPitch) {
          const rx = cF.y * cU.z - cF.z * cU.y, ry = cF.z * cU.x - cF.x * cU.z, rz = cF.x * cU.y - cF.y * cU.x;
          const ax = { x: rx, y: ry, z: rz };
          norm3(ax);
          rotate(cF, ax, -f.lookPitch);
          rotate(cU, ax, -f.lookPitch);
        }
      }
      // Near the end of her wing she shakes, and the eye with her: the one
      // warning of a stall there was.
      const bt = f.shakeT = ((f.shakeT || 0) + dt) % 1000;
      const jolt = (p.buffet || 0) ** 2 * 0.014 * back;
      const lift = up + jolt * (Math.sin(bt * 71) + 0.6 * Math.sin(bt * 113 + 1));
      const ex = r.x - cF.x * back + cU.x * lift;
      const ey = Math.max(r.y - cF.y * back + cU.y * lift, 3);
      const ez = r.z - cF.z * back + cU.z * lift;
      cam.position.set(ex, ey, ez);
      cam.up.set(cU.x, cU.y, cU.z);
      cam.lookAt(ex + cF.x * 1000, ey + cF.y * 1000, ez + cF.z * 1000);
      this.input.orbiting = false;
      return;
    }
    cam.up.set(0, 1, 0);
    const targetFov = this.scoped ? 16 : 58;
    this.fov = lerp(this.fov, targetFov, 1 - Math.pow(0.002, dt));
    cam.fov = this.fov;

    // Standing at a gun. The eye is on the mounting itself, the sight is fixed
    // in the middle of the screen, and the drag turns the layer's head -- the
    // gun follows him round, which is the way a gun sight works and not the
    // other way about.
    if (this.gun) {
      const m = this.input.takeMouse();
      // Round as far as the mounting trains and no further -- and with the
      // stops coming round with her as she turns under him.
      this.gunYaw = this.gunArcYaw(wrapAngle(this.gunYaw + m.x));
      // How far up and down the layer looks. A close-range mounting's sight is
      // its barrels, laid over open sights on an aeroplane, so it goes from
      // its depression stop to its elevation stop; a heavy gun's layer looks
      // at the sea and the ships on it, from a little above the horizon down
      // to the water alongside. (The sight's pitch is down-positive.)
      const st = this.gun.stops;
      const [hi, lo] = this.gun.auto && st ? [-st.max, -st.min] : [-0.30, 0.42];
      this.gunPitch = clamp(this.gunPitch + m.y, hi, lo);
      const eye = this.gunEye();
      if (eye) {
        this.input.orbiting = true;
        cam.position.set(eye.x, eye.y, eye.z);
        const cp = Math.cos(this.gunPitch);
        cam.lookAt(
          eye.x + Math.sin(this.gunYaw) * cp * 500,
          eye.y - Math.sin(this.gunPitch) * 500,
          eye.z + Math.cos(this.gunYaw) * cp * 500,
        );
        // A gun sight is a telescope. Narrow, so a ship at ten thousand yards
        // is something you can lay on rather than a speck.
        cam.fov = this.scoped ? 9 : 24;
        this.applyRecoil(cam);
        cam.updateProjectionMatrix();
        return;
      }
      // Her mounting has gone with the piece of ship it stood on.
      this.manGun(null);
    }

    // Watching something else. Either you are on her bridge looking out of her
    // windows, or you are standing off her watching her work; the drag turns
    // your head in the first and walks the orbit in the second.
    const watch = this.watchPoint();
    // Off a soldier, the near plane goes back out to where the sea wants it.
    if (cam.near < 2 && !(watch && watch.soldier)) { cam.near = 2; cam.updateProjectionMatrix(); }
    // Tell the pointer to stay free while the camera is off watching: a drag
    // turns the view and every control on the screen stays clickable.
    this.input.orbiting = !!watch;
    if (watch) {
      const m = this.input.takeMouse();
      const ease = 1 - Math.pow(0.0009, dt);
      this.watchFovNow = lerp(this.watchFovNow, this.watchFov, ease);
      this.watchDistNow = lerp(this.watchDistNow, this.watchDist, ease);
      // At the guns of a battery: the view is the sight, and where it is
      // pointed is where the guns are laid.
      if (this.commandBat && this.watching.kind === 'battery' && this.watching.id === this.commandBat.id) {
        this.batteryCamera(cam, watch, m, dt);
        cam.updateProjectionMatrix();
        return;
      }
      // A man is small: the near plane comes in to him while he is watched.
      const wantNear = watch.soldier ? 0.15 : 2;
      if (cam.near !== wantNear) { cam.near = wantNear; cam.updateProjectionMatrix(); }
      // With a soldier in hand, the view is his: see troops.js.
      if (this.troop && this.watching.kind === 'soldier' && this.watching.id === this.troop.id) {
        this.soldierCamera(cam, watch, m, dt);
        cam.updateProjectionMatrix();
        return;
      }
      this.watchYaw = wrapAngle(this.watchYaw + m.x);
      this.watchPitch = clamp(this.watchPitch + m.y, -0.42, 0.55);
      // Riding a missile in, the orbit swings round behind it on its own: it
      // is going somewhere, and what is ahead of it is the whole point.
      if (watch.chase && Number.isFinite(watch.h)) {
        this.watchYaw = wrapAngle(this.watchYaw + angleDelta(this.watchYaw, watch.h) * (1 - Math.exp(-2.5 * dt)));
      }
      if (this.watchPov) {
        // Where a lookout on her would actually be standing, and a little
        // forward of her middle so her own upperworks are not in the way.
        const eye = watch.y + watch.eye;
        cam.position.set(
          watch.x + Math.sin(this.watchYaw) * (watch.out ?? watch.span * 0.06),
          eye,
          watch.z + Math.cos(this.watchYaw) * (watch.out ?? watch.span * 0.06),
        );
        const dir = new THREE.Vector3(
          Math.sin(this.watchYaw) * Math.cos(this.watchPitch),
          -Math.sin(this.watchPitch),
          Math.cos(this.watchYaw) * Math.cos(this.watchPitch),
        );
        cam.lookAt(cam.position.clone().add(dir.multiplyScalar(2000)));
        cam.fov = this.watchFovNow;
      } else {
        // The drag walks the orbit round her and up and down it; the wheel
        // stands it off her or brings it in. Close enough to read the damage
        // on her plating, far enough to see the whole action she is in.
        // Down past the horizontal and under her: the orbit is allowed below
        // the water now, so you can come up under a hull and look at her
        // screws, or watch a torpedo run in from where it is running.
        this.watchEl = clamp(this.watchEl - m.y, -1.15, 1.28);
        const near = !!watch.close;
        const d = Math.max(near ? 3 : 8, watch.span * this.watchDistNow);
        const rise = watch.under ? 0.2 : near ? watch.span * 0.05 + 1.2 : watch.span * 0.25 + 6;
        const aim = watch.y + watch.span * (near ? 0.03 : 0.2);
        const flat = Math.cos(this.watchEl);
        cam.position.set(
          watch.x - Math.sin(this.watchYaw) * d * flat,
          watch.y + rise + d * Math.sin(this.watchEl),
          watch.z - Math.cos(this.watchYaw) * d * flat,
        );
        cam.lookAt(watch.x, aim, watch.z);
        cam.fov = 52;
        // Above the hill she stands on, and still looking at her. Walking the
        // orbit round a gun on a headland used to bury the camera in the slope.
        // Out of the ground, but not out of the water: the only floor down
        // here is the bottom.
        const floor = groundHeight(this.scene.world, cam.position.x, cam.position.z);
        // A soldier is watched from his own height, not from seven metres up.
        const bed = Math.max(floor + (watch.soldier ? 0.6 : 7), SEABED);
        if (cam.position.y < bed) {
          cam.position.y = bed;
          cam.lookAt(watch.x, aim, watch.z);
        }
        // And a fish is watched from down where she is: an orbit lifted over
        // her would only put the surface between the camera and her.
        if (watch.under && cam.position.y > watch.y + 0.8) {
          cam.position.y = watch.y + 0.8;
          cam.lookAt(watch.x, aim, watch.z);
        }
      }
      cam.updateProjectionMatrix();
      return;
    }
    // The thing being watched has sunk or been silenced: come home.
    if (this.watching) { this.watching = null; this.hud.setWatching(null); this.hud.setWatchBanner(null); }

    // Where the camera is standing. Your own hull unless it has been walked
    // off her, in which case it is wherever it was left.
    const fx = this.roam ? this.roam.x : ls.x;
    const fz = this.roam ? this.roam.z : ls.z;
    // On the water the sea is the floor; up a hill -- Monster One walked up
    // out of the sea onto high ground, a landing craft up a beach, the camera
    // walked off her onto a headland -- the ground is, and the orbit, the
    // bridge and the view from overhead all stand on it, so what is watched
    // stays in the middle of the screen rather than sinking off the bottom.
    const lift = this.liftAt('own', fx, fz);
    const wave = this.scene.ocean.heightAt(fx, fz);
    // What she stands on: half the swell under her afloat, the land ashore.
    const base = wave * 0.5 + lift;
    if (this.camMode === 'tactical') {
      const h = 2200 + lift;
      cam.position.set(fx - Math.sin(this.yaw) * 300, h, fz - Math.cos(this.yaw) * 300);
      cam.lookAt(fx, lift, fz);
    } else if (this.camMode === 'bridge' && !this.roam) {
      const fwd = this.cls.hull.length * 0.16;
      const eye = 14 + this.cls.hull.superstructure * 12;
      cam.position.set(
        ls.x + Math.sin(ls.heading) * fwd,
        base + eye,
        ls.z + Math.cos(ls.heading) * fwd,
      );
      const dir = new THREE.Vector3(
        Math.sin(this.yaw) * Math.cos(this.pitch), -Math.sin(this.pitch), Math.cos(this.yaw) * Math.cos(this.pitch),
      );
      cam.lookAt(cam.position.clone().add(dir.multiplyScalar(1000)));
    } else {
      // A real orbit round her, and the drag walks it up and down.
      //
      // It used to stand at a fixed height above the water and only tilt what
      // it looked at, so there was no way to get the camera under the surface
      // from your own bridge at all -- you could look down at the sea and that
      // was the end of it. The elevation is the drag now, and it is allowed
      // below the waterline: drop it under her and you are looking up at her
      // bottom and her screws with the sea over your head.
      const d = this.scoped ? this.camDistance * 0.55 : this.camDistance;
      const el = clamp(0.38 - this.pitch, -0.78, 1.25);
      const flat = Math.cos(el);
      const aim = base + (this.roam ? 0 : this.cls.hull.superstructure * 5 + 6);
      cam.position.set(
        fx - Math.sin(this.yaw) * d * flat,
        base + 6 + d * Math.sin(el),
        fz - Math.cos(this.yaw) * d * flat,
      );
      cam.lookAt(fx, aim, fz);
    }

    // Nothing puts the camera inside the ground.
    //
    // Orbiting a battery on a headland used to walk the camera straight into
    // the hillside: the view went to mud, and a captain who could not see
    // anything and could not get out of it concluded the camera would not move
    // at all. It is lifted to stand clear of whatever is under it, ashore or
    // afloat, wherever it has been asked to go.
    const floor = groundHeight(this.scene.world, cam.position.x, cam.position.z);
    cam.position.y = Math.max(cam.position.y, floor + 7, SEABED);

    if (this.shake > 0) {
      this.shake = Math.max(0, this.shake - dt * 1.8);
      const s = this.shake * 3.2;
      cam.position.x += (Math.random() - 0.5) * s;
      cam.position.y += (Math.random() - 0.5) * s;
      cam.position.z += (Math.random() - 0.5) * s;
    }
    // Not on the plot: a chart that jumps when the guns go off is not a chart.
    if (this.camMode !== 'tactical') this.applyRecoil(cam);
    cam.updateProjectionMatrix();
  }

  /**
   * Your own guns going off, felt through the camera. One a mounting: the
   * barrels of a turret fire together and kick once.
   */
  kick(cal) {
    const list = this.recoils || (this.recoils = []);
    if (list.length >= 6) list.shift();
    list.push({ at: this.recoilClock || 0, cal, roll: Math.random() < 0.5 ? -1 : 1 });
  }

  /**
   * Lay the kick over wherever the camera has just been put: tipped up a
   * little, rolled a touch, and the view opened out a shade, as if the whole
   * ship had been shoved back under the eye. Every camera is put fresh each
   * frame, so this is laid on fresh each frame and never builds up.
   */
  applyRecoil(cam) {
    const list = this.recoils;
    if (!list || !list.length) return;
    const now = this.recoilClock || 0;
    let k = 0;
    let roll = 0;
    for (let i = list.length - 1; i >= 0; i--) {
      const age = now - list[i].at;
      if (age > 1) { list.splice(i, 1); continue; }
      const r = recoilKick(age, list[i].cal);
      k += r;
      roll += r * list[i].roll;
    }
    if (k <= 0) return;
    // A broadside of four turrets is one heavier kick, not four on top of
    // one another.
    const cap = Math.min(1, 1.3 / k);
    k *= cap;
    roll *= cap;
    // In proportion to what the lens takes in, so it is the same slight jolt
    // through a gun sight as on the bridge, not ten times the size.
    const fov = THREE.MathUtils.degToRad(cam.fov);
    cam.rotateX(k * fov * 0.015);
    cam.rotateZ(roll * fov * 0.005);
    cam.fov *= 1 + 0.02 * k;
  }

  render() {
    // Whether the eye is in the water, decided fresh each frame from where the
    // camera actually ended up and what the sea is doing under it.
    const cam = this.scene.camera;
    const sea = this.scene.ocean.heightAt(cam.position.x, cam.position.z);
    // A man swimming has his eye just over the water he is drawn in, on the
    // clock it is drawn at -- not the one his last step was taken on, which a
    // slow frame leaves a wave behind.
    if (this.man && this.man.swimming) cam.position.y = sea + MAN.float;
    // Stood in her wheelhouse or her conning tower he is in a dry room,
    // whatever the sea outside it is doing.
    const under = cam.position.y < sea - 0.2 && !(this.man && this.man.room && !this.periscope?.looking);
    // How far off what is being looked at is: the water is thinned for her.
    let off = 100;
    if (under) {
      const w = this.watching ? this.watchPoint() : null;
      const at = w || this.roam || this.localShip || this.scene.shipViews.get(this.shipId)?.group.position;
      if (at) off = Math.hypot(at.x - cam.position.x, at.z - cam.position.z, (w ? w.y : 0) - cam.position.y);
    }
    this.scene.setUnderwater(under, off);
    // The glass: dry and out of the way on the chart, under the sea and
    // through a man's own eyes; streaming for a moment after coming up.
    if (this.lens) {
      const glass = this.camMode !== 'tactical' && !this.man;
      if (glass && this.wasUnder && !under) this.lens.sheet();
      this.wasUnder = under;
      this.lens.update(glass && !under);
      this.lens.el?.parentElement?.classList.toggle('chart', this.camMode === 'tactical');
    }
    this.scene.render();
  }

  /**
   * A splash, and whether any of it reaches the glass: how much does is how
   * close it fell to the eye against how much water a round of that bore
   * throws, and an eye high over the sea is above most of it.
   */
  splashOnGlass(x, z, cal = 152, opts = {}) {
    if (!this.lens || this.camMode === 'tactical' || this.man) return;
    const cam = this.scene.camera;
    const dx = x - cam.position.x;
    const dz = z - cam.position.z;
    const d = Math.hypot(dx, dz);
    const heavy = opts.kind === 'bomb' || opts.kind === 'torp' || opts.kind === 'dc' || opts.kind === 'break' ? 1.8 : 1;
    const reach = (25 + Math.max(20, cal) * 0.22) * heavy;
    const high = Math.max(0, cam.position.y - 12) / (reach * 0.6);
    const amount = Math.pow(Math.max(0, 1 - d / reach), 1.4) * Math.max(0, 1 - high);
    if (amount <= 0.02) return;
    // Which side of the view it came from: the camera's right is its local x.
    const right = new THREE.Vector3(1, 0, 0).applyQuaternion(cam.quaternion);
    const side = dx * right.x + dz * right.z;
    this.lens.spray(Math.min(1, amount), Math.abs(side) < d * 0.3 ? 0 : Math.sign(side));
  }

  resize(w, h) { this.scene.resize(w, h); this.lens?.resize(); }

  /**
   * Build every ship in the order of battle, one at a time, before the
   * battle is shown (see BattleScene.prebuild). Her own ship first, then her
   * side, then the enemy, who is built now and brought out when sighted
   * rather than built in the frame he is. `onEach(done, of)` is told as each
   * one is finished. A hull whose sculpt is not in yet is left to be drawn as
   * her stand-in when she is seen, as before.
   */
  prebuild(onEach = null) {
    const list = (this.roster || []).filter((r) => r && r.cls && r.alive !== false && SHIP_CLASSES[r.cls]);
    const rank = (r) => (r.id === this.shipId ? 0 : r.team === this.team ? 1 : 2);
    list.sort((a, b) => rank(a) - rank(b));
    this.building = true;
    return new Promise((resolve) => {
      let i = 0;
      const due = [];
      // Every ship's searchlight plan is still coming back from the card when
      // the last of them is built (see lampPlanAsync); the battle waits for
      // them a moment, so her lamps are fitted before she is shown, but never
      // long.
      const finish = () => {
        const done = () => { this.building = false; resolve(); };
        if (!due.length) return done();
        Promise.race([Promise.all(due), new Promise((r) => { setTimeout(r, 3000); })]).then(done, done);
      };
      const next = () => {
        if (this.disposed || !this.scene || i >= list.length) return finish();
        const r = list[i++];
        try {
          if (r.id === this.shipId) wantModel(r.cls);
          const v = shipReady(r.cls) ? this.scene.prebuild(r.id, r.cls, r.team, r.id === this.shipId) : null;
          if (v?.lampsDue) due.push(v.lampsDue);
          if (v && r.id === this.shipId) this.readyBoard(r.cls, v);
        } catch (e) {
          console.warn('Steel Currents: a ship could not be built ahead', e);
        }
        onEach?.(i, list.length);
        // A frame between each, so the loading screen is seen to move.
        setTimeout(next, 0);
      };
      // Her searchlights' models first, so she is given them here: in a battle
      // looking all through her plating for the grey to paint them was a hitch.
      Promise.race([loadLampKit(), new Promise((r) => { setTimeout(r, 3000); })]).then(next, next);
    });
  }

  /**
   * Her own damage board, made now, behind the loading screen: her shape read
   * off the ship just built, and the card given what it is drawn with. Then
   * raising the panel in a fight is nothing but showing it.
   */
  readyBoard(classId, view) {
    try {
      hologram(classId, view);
      if (this.board || typeof document === 'undefined') return;
      this.board = new DamageBoard(document.createElement('canvas'), classId);
      this.board.onHit((id) => this.pickHit(id, false));
      this.board.warm();
    } catch (e) {
      console.warn('Steel Currents: the damage board could not be made ahead', e);
    }
  }

  /** The ship being read out put on a board: three milliseconds a frame of the work, if she is not made yet. */
  buildBoard(board, shown) {
    const id = this.conned();
    const c = shown?.c || (id === this.shipId ? this.cls.id : null);
    if (c) board.build(c, this.scene.shipViews.get(id) || this.scene.parked?.get(id) || null, 3);
  }

  dispose() {
    this.disposed = true;
    this.moRules?.remove();
    this.moRules = null;
    this.building = false;
    this.director?.dispose();
    this.director = null;
    this.targetView?.dispose();
    // Off her bridge first: the cut round it is on materials the next
    // battle's ships are drawn with too.
    this.leaveMan(true);
    // The battery's keys are the page's, and outlive the battle.
    this.leaveBattery(true, false);
    this.leaveSoldier(true, false);
    this.infantry?.dispose();
    this.infantry = null;
    this.penCam?.stop();
    this.penCam?.el.remove();
    this.lens?.dispose();
    this.lens = null;
    this.off.forEach((f) => f());
    this.input.enabled = false;
    this.input.reset();
    this.input.releaseLock();
    audio.stopAmbience();
    this.hud.setSunk(false);
    this.hud.showScoreboard(null, 0, false);
    this.hud.setGunner?.(null, false, false);
    // And everything the battle put on the GPU, or the next one starts with
    // this one still in memory.
    try { this.scene.dispose(); } catch (e) { console.error('Steel Currents: clearing the battle', e); }
    this.hud.dispose?.();
    this.eventLog?.dispose();
    this.eventLog = null;
    this.abort?.abort();
    for (const b of [this.board, this.armsBoard, this.planeBoard]) { try { b?.dispose(); } catch { /* gone */ } }
    this.board = this.armsBoard = this.planeBoard = null;
    forgetHolograms(this.cls?.custom ? null : this.cls?.id);
    forgetModels();
    // A button's onclick on the page can still reach this battle until the
    // next one takes the button over; let it reach nothing heavy.
    this.snapshots = [];
    this.entities?.clear?.();
  }
}

/**
 * Somewhere in a town for a man to be put down: off to one side of its square,
 * clear of the fountain and the monument down its middle, looking across it;
 * else the open pavement nearest the middle of the town; else any paving in
 * it at all, however much of it the guns or the sea walls have left. Null
 * only if there is not a yard of street in the whole of it.
 */
export function standInTown(w, plan) {
  const ok = (u, v) => {
    const p = cityToWorld(plan.city, u, v);
    if (surfaceAt(w, p.x, p.z) === SURF.none || worksFloor(w, p.x, p.z).blocked) return null;
    return { x: p.x, z: p.z, yaw: plan.city.rot + Math.PI };
  };
  const sq = plan.blocks.find((b) => b.kind === 'square' && b.inner);
  if (sq) {
    const at = ok(sq.cu + (sq.inner.u1 - sq.inner.u0) * 0.22, sq.cv - (sq.inner.v1 - sq.inner.v0) * 0.05);
    if (at) return at;
  }
  for (let r = 0; r < 300; r += 6) {
    for (let a = 0; a < 12; a++) {
      const at = ok(Math.cos(a / 2) * r, plan.D * 0.08 + Math.sin(a / 2) * r);
      if (at) return at;
    }
  }
  // Every cell of the town's surface, nearest its middle first.
  const { nu, nv, surf, W, D } = plan;
  const cells = [];
  for (let j = 0; j < nv; j++) {
    for (let i = 0; i < nu; i++) {
      if (surf[j * nu + i] === SURF.none) continue;
      const u = -W / 2 + (i + 0.5) * (W / nu);
      const v = -D / 2 + (j + 0.5) * (D / nv);
      cells.push([u * u + v * v, u, v]);
    }
  }
  cells.sort((a, b) => a[0] - b[0]);
  for (const [, u, v] of cells) {
    const at = ok(u, v);
    if (at) return at;
  }
  return null;
}

/** The ground under a point, as a man stands on it. */
Battle.prototype.groundAt = function groundAt(x, z) {
  return footing(this.scene.world || this.world, x, z);
};
installTroops(Battle);
installImmersion(Battle);
