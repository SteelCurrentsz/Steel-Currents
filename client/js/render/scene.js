// The battle world: sky, sea, islands, ship view-models and the camera rig.

import * as THREE from '../../../vendor/three.module.js';
import { Underwater } from './underwater.js';
import { Ocean, OCEAN_PRESETS, WAVES } from './ocean.js';
import { windAt } from '../../../shared/sea.js';
import { Weather } from './weather.js';
import { buildShip, shipReady } from './ships.js';
import { GunWreck } from './gunwreck.js';
import { GUN_PARTS, partMiddle } from '../../../shared/gunparts.js';
import { BATTERIES } from '../../../shared/batteries.js';
import { buildBattery } from './battery.js';
import { batteryReady, loadBatteries, releaseBatteries } from './batteryModel.js';
import { Effects } from './effects.js';
import { Flames } from './flames.js';
import { WorksView } from './works.js';
import { wallAt } from '../../../shared/works.js';
import { Shells, Flak, Bombs } from './ordnance.js';
import { dispersionOf } from '../../../shared/dispersion.js';
import { Rockets } from './rockets.js';
import { Missiles } from './missiles.js';
import { Hatches } from './hatches.js';
import { Torpedoes } from './torpedo.js';
import { Kaitens } from './kaiten.js';
import { DepthCharges } from './depthcharge.js';
import { AirMines } from './airmines.js';
import { Flights } from './planes.js';
import { Contrails, GunFlashes, PlaneFires } from './airfx.js';
import { Moorings } from './moorings.js';
import { SmokeScreens } from './smokescreen.js';
import { FunnelSmoke } from './funnelsmoke.js';
import { SmokeAir } from './smokeair.js';
import { Heavies } from './heavies.js';
import { Nukes } from './nuke.js';
import { NukeBlast } from './nukeblast.js';
import { linkPending } from './linkwarm.js';
import { Wake, WakeField } from './wakefield.js';
import { OilField } from './oil.js';
import { layMount, muzzleWorld, muzzleAim, glide } from './mounts.js';
import { Seakeeping } from './seakeeping.js';
import { meshSection, interiorMaterial } from './interior.js';
import { offerModel } from './targetview.js';
import { Plating, holeRadius, wallStandIn } from './plating.js';
import { holePlating, lineInside } from './shellholes.js';
import { GPU } from './gpusafe.js';
import { Fittings } from './pieces.js';
import { RUDDER_MAX } from './sternGear.js';
import { Crumple } from './crumple.js';
import { ShipFall } from './shipfall.js';
import { letGoGrids, forgetGrids } from './plategrid.js';
import { Wreckage } from './wreckage.js';
import { Breakers } from './breakers.js';
import { lampPlanAsync, ShipLamps, LampLights } from './searchlights.js';
import { SCOPES, ScopeMasts } from './scopemasts.js';
import { ExplosionSystem, filmScale } from './explosion.js';
import { cutMaterial, cutUniforms } from './sever.js';
import { Severance } from './sever.js';
import { Rupture, SNAP } from './rupture.js';
import { applyGunLook, LOOK } from './gunlooks.js';
import { Tossed, hullPiece, setTossHulls, pieceMaterial } from './toss.js';
import { ClawTear, CLAW_BREAK } from './clawtear.js';
import { SECTIONS, sectionAt, layFloor, freeboardOf } from '../../../shared/sim.js';
import { QUALITY, getSettings } from '../settings.js';
import { renderCulled } from './pixelcull.js';
import { UltraFX } from './ultrafx.js';
import { Bolts } from './ultrasky.js';
import { Halos } from './halos.js';
import { dressSky, skyGrade } from './cloudsky.js';
import { SeaMirror, MIRROR_GRADES } from './mirror.js';
import { SkyLight, HOURS, filmLight } from './skylight.js';
import { SunShadow, shadowGrade } from './sunshadow.js';
const BOLT_LOOK = new THREE.Vector3();
import { buildLodsNow, resetLods } from './lod.js';
import { bindWarm, unbindWarm, showWhenReady, cancelWarm } from './warmgate.js';
import { Scars, scarUniforms } from './scars.js';
import { Flora, ShoreMap, landLook, landMaterial, loadLand } from './land.js';
import {
  MAP_HALF, landMask, groundHeight, keelGround, getWeather, islandRadius, islandHeight,
  isleRings, isleSpokes, isleVertex, coastGrid, coastSplit, SHELF_DEEP, drawnGround, LIP_OUT,
} from '../../../shared/world.js';
import { SHIP_CLASSES } from '../../../shared/ships.js';
import { clamp } from '../../../shared/math.js';

const SKY = {
  night: { top: 0x050d1c, bottom: 0x1d3550, haze: 0x0b1a2b },
  dawn: { top: 0x20344e, bottom: 0x8f786c, haze: 0x5f5a58 },
  dusk: { top: 0x1d2b45, bottom: 0x735f5e, haze: 0x4d484e },
  // A wartime sky, not a holiday one: high haze and a lid of grey over the
  // blue, so the noon sea is heavy and cold rather than bright.
  day: { top: 0x3b566d, bottom: 0x98a6af, haze: 0x86939b },
};

/**
 * The sky. `overcast` is how far to pull it toward the flat grey lid a bad day
 * puts over the sea — 0 leaves the hour's own sky alone, 1 replaces it.
 */
/**
 * How thick a fog bank is: exponential-squared, so a ship at a mile is a grey
 * shape, at two she is a ghost, and past three there is nothing there.
 */
export const FOG_DENSITY = 0.0009;

/**
 * Whether what hits her leaves marks on the model: plating stripped off a
 * wrecked compartment, mountings knocked askew, soot. It does not -- a hit is
 * an explosion, and only a torpedo opens her side (see ShipView.punch).
 */
export const NO_MARKS = true;

export function skyDome(time, radius = 20000, overcast = 0) {
  const cfg = SKY[time] || SKY.night;
  // Cloud is darker overhead than it is at the horizon, the same way clear sky
  // is, so the dome keeps its gradient rather than going to a flat wall.
  const lidTop = new THREE.Color(0x39434d);
  const lidBot = new THREE.Color(0x6d7a86);
  const geo = new THREE.SphereGeometry(1, 24, 16);
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide,
    depthWrite: false,
    uniforms: {
      top: { value: new THREE.Color(cfg.top).lerp(lidTop, overcast) },
      bottom: { value: new THREE.Color(cfg.bottom).lerp(lidBot, overcast) },
      // The haze lying along the horizon, and how much of it there is: the
      // colour the sea fades to, so the two meet with no line ruled between.
      haze: { value: new THREE.Color(cfg.haze).lerp(lidBot, overcast) },
      hazeK: { value: 0.92 },
      // Where a low sun is, and what it does to the haze over it. Nothing until
      // a battle fought at dawn or dusk says so.
      sunDir: { value: new THREE.Vector3(0, 1, 0) },
      sunGlow: { value: new THREE.Color(0, 0, 0) },
    },
    vertexShader: `varying vec3 vp; void main(){ vp = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
    fragmentShader: `
      uniform vec3 top; uniform vec3 bottom; uniform vec3 haze; uniform float hazeK; uniform vec3 sunDir; uniform vec3 sunGlow; varying vec3 vp;
      void main(){
        float h = clamp(vp.y * 0.5 + 0.5, 0.0, 1.0);
        vec3 c = mix(bottom, top, pow(h, 0.65));
        float up = max(vp.y, 0.0);
        c = mix(c, haze, hazeK * exp(-up * (5.0 + up * 14.0)));
        float mu = max(dot(normalize(vp), sunDir), 0.0);
        c += sunGlow * (pow(mu, 5.0) * 0.30 * exp(-up * 3.5) + pow(mu, 60.0) * 0.45 + pow(mu, 700.0) * 1.2);
        gl_FragColor = vec4(c, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`,
  });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.scale.setScalar(radius);
  mesh.frustumCulled = false;
  return mesh;
}

/**
 * The real coastline, built as ground.
 *
 * Raised off the same grid the simulation runs its collision against, so what
 * is drawn and what a hull runs aground on are one thing rather than two that
 * agree most of the time: a vertex at the middle of every cell of the mask
 * (see coastGrid), at the height the sim says the ground is there, and every
 * quad drawn that has any of it above the open seabed -- the land, and the
 * apron of shallows round it that carries the beach down under the water. The
 * coast then falls out of the grid where the height crosses the waterline
 * instead of being drawn as a separate line.
 *
 * Chosen quad by quad on the heights themselves, not on a sample of the mask:
 * a sample missed whatever land lay between the points it was taken at, and
 * the mesh ended there in mid-air with the sea showing through the hole.
 *
 * One mesh for the lot, its vertices shared between the quads that meet on
 * them, so the hillsides shade as hills rather than as a field of facets.
 */
/**
 * The burn an atomic burst on the ground leaves, as a colour laid over the
 * ground's own: glassed black-green on the crater floor, char up its walls,
 * grey ash on the rim, and blackened country going out from it.
 */
function burnsOf(world) {
  return (world.craters || []).filter((c) => c.nuke);
}

const CHAR = [0.055, 0.048, 0.042];
const GLASS = [0.07, 0.10, 0.08];
const ASH = [0.40, 0.37, 0.33];
/** The side of a shell hole, and what was thrown out of it. */
const DUG = [0.060, 0.046, 0.032];
const THROWN = [0.110, 0.088, 0.062];
const BURNT = [0.15, 0.12, 0.09];

/** What lies over the ground at a point, [r, g, b, how much of it]: see aOver in land.js. */
const CLEAN = [0, 0, 0, 0];
function scorch(burns, x, z) {
  if (!burns.length) return CLEAN;
  let bd = Infinity;
  for (const b of burns) bd = Math.min(bd, Math.hypot(x - b.x, z - b.z) / b.r);
  if (bd >= 2.8) return CLEAN;
  // The floor, fused to glass where the fireball sat on it.
  if (bd < 0.45) return [...mix(GLASS, CHAR, bd / 0.45), 1];
  if (bd < 0.86) return [...CHAR, 1];
  // Up the inside wall to the spoil on the rim, which is what fell back pale.
  if (bd < 1.0) return [...mix(CHAR, ASH, (bd - 0.86) / 0.14), 1];
  if (bd < 1.18) return [...ASH, 1];
  // Then the country it burnt: the thrown-out spoil gives way to blackened
  // scrub, which goes back to the ground's own colour.
  if (bd < 1.6) return [...mix(ASH, BURNT, (bd - 1.18) / 0.42), 1];
  const t = (bd - 1.6) / 1.2;
  return [...BURNT, 1 - t * t * (3 - 2 * t)];
}

/**
 * The same, and the made ground along a sea wall: the land's mesh is coarser
 * than the wall's walkway and stands up through it here and there, so there it
 * is paved too.
 */
const PAVED = [0.52, 0.49, 0.43, 1];
function laid(world, burns, x, z) {
  const c = scorch(burns, x, z);
  return !c[3] && world.works?.walls?.length && wallAt(world, x, z, 26) ? PAVED : c;
}

function mix(a, b, t) {
  return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
}

/** A builder below run straight through: what it builds, built now. */
function finish(job) {
  for (;;) {
    const r = job.next();
    if (r.done) return r.value;
  }
}

/**
 * The crater itself, at its own detail.
 *
 * The land meshes are a hundred-odd metres between vertices on a coastline and
 * a few dozen on an island, which draws a crater a few hundred metres across
 * as a dent. So each one is lofted again here as a fine radial mesh on the
 * same height field, laid a hand's breadth over the ground as drawn wherever
 * the drawn ground stands above the true one -- so it is never under it -- and
 * running out past its rim onto the scorched country, where it meets the
 * terrain's own colour and stops.
 */
function buildCraters(world, mat) { return finish(cratersJob(world, mat)); }

/**
 * The terrain builders are generators that stop every so often -- see
 * BattleScene.syncGround, which works them a few milliseconds a frame -- and
 * build exactly what they built when they ran straight through.
 */
function* cratersJob(world, mat) {
  const burns = burnsOf(world);
  const holes = (world.craters || []).filter((c) => !c.nuke);
  if (!burns.length && !holes.length) return null;
  const pos = [];
  const col = [];
  const idx = [];
  const nrm = [];
  const SP = 96;
  // Rings packed towards the rim, where the shape is.
  const RF = [0, 0.12, 0.24, 0.36, 0.48, 0.58, 0.67, 0.75, 0.82, 0.88, 0.93, 0.97, 1.0,
    1.03, 1.07, 1.12, 1.18, 1.25, 1.33, LIP_OUT, LIP_OUT + 0.12, LIP_OUT + 0.25];
  const NR = RF.length;
  for (const b of burns) {
    const base = pos.length / 3;
    const dry = new Uint8Array(SP * NR);
    for (let i = 0; i < SP; i++) {
      const a = (i / SP) * Math.PI * 2;
      for (let j = 0; j < NR; j++) {
        const f = RF[j];
        const x = b.x + Math.sin(a) * b.r * f;
        const z = b.z + Math.cos(a) * b.r * f;
        const g = keelGround(world, x, z);
        const h = Math.max(g, drawnGround(world, x, z)) + 0.35;
        // Under the water too, where the sea has got into it: the floor is
        // still burnt glass, seen through the sea that has filled it.
        dry[i * NR + j] = g > 0.15 || (b.wet && f < LIP_OUT) ? 1 : 0;
        pos.push(x, h, z);
        // The same burn as the land round it has, so it ends in it.
        col.push(...scorch(burns, x, z));
      }
      if ((i & 7) === 7) yield;
    }
    for (let i = 0; i < SP; i++) {
      const i2 = (i + 1) % SP;
      for (let j = 0; j < NR - 1; j++) {
        const a = i * NR + j;
        const bb = i * NR + j + 1;
        const c = i2 * NR + j;
        const d = i2 * NR + j + 1;
        // Not out over the sea: a burst on a beach does not glass the water.
        if (!(dry[a] && dry[bb] && dry[c] && dry[d])) continue;
        // Wound to be seen from above: the other way round it was never drawn at all.
        idx.push(base + a, base + bb, base + d, base + a, base + d, base + c);
      }
    }
  }
  const burnt = pos.length / 3;
  // A shell's hole is smaller than the squares the land is drawn in, so the
  // land alone hardly shows it. It is laid on as a bowl of its own: scorched
  // in the bottom, raw earth up the sides, and what came out of it thrown
  // about in tongues, lit by the lie of the true ground.
  const HF = [0, 0.3, 0.55, 0.78, 0.94, 1.08, 1.3, 1.7, 2.3], HS = 18, HR = HF.length;
  for (let n = 0; n < holes.length; n++) {
    const b = holes[n], base = pos.length / 3, dry = [];
    for (let i = 0; i < HS; i++) {
      const a = (i / HS) * Math.PI * 2;
      const tongue = 0.72 + 0.5 * Math.abs(Math.sin(a * 2.5 + b.x) * Math.cos(a * 4 + b.z));
      for (let j = 0; j < HR; j++) {
        const f = HF[j] * (j > 5 ? tongue : 1);
        const x = b.x + Math.sin(a) * b.r * f, z = b.z + Math.cos(a) * b.r * f;
        const g = keelGround(world, x, z), e = b.r * 0.16;
        dry.push(g > 0.15);
        pos.push(x, Math.max(g, drawnGround(world, x, z)) + (j < 6 ? 0.4 : [0.3, 0.2, 0.06][j - 6]), z);
        const nx = (keelGround(world, x - e, z) - keelGround(world, x + e, z)) / (2 * e);
        const nz = (keelGround(world, x, z - e) - keelGround(world, x, z + e)) / (2 * e);
        const l = Math.hypot(nx, 1, nz);
        nrm.push(nx / l, 1 / l, nz / l);
        const c = f < 0.55 ? mix(CHAR, DUG, f / 0.55) : f < 1.1 ? mix(DUG, THROWN, (f - 0.55) / 0.55) : THROWN;
        col.push(...c, j < 5 ? 1 : [0.85, 0.6, 0.28, 0][j - 5]);
      }
    }
    for (let i = 0; i < HS; i++) {
      for (let j = 0; j < HR - 1; j++) {
        const a = i * HR + j, c = ((i + 1) % HS) * HR + j;
        if (dry[a] && dry[a + 1] && dry[c] && dry[c + 1]) idx.push(base + a, base + a + 1, base + c + 1, base + a, base + c + 1, base + c);
      }
    }
    if ((n & 1) === 1) yield;
  }
  if (!idx.length) return null;
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('aOver', new THREE.Float32BufferAttribute(col, 4));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  geo.attributes.normal.array.set(nrm, burnt * 3);
  const m = new THREE.Mesh(geo, mat);
  m.renderOrder = 0;
  return m;
}

function buildCoast(world, mat) { return finish(coastJob(world, mat)); }

function* coastJob(world, mat) {
  const g = coastGrid(world);
  if (!g.m.any) return null;
  const { m, n, o, cell } = g;
  const N = n + 1;
  const hs = new Float32Array(N * N);
  const burns = burnsOf(world);
  for (let j = 0; j <= n; j++) {
    for (let i = 0; i <= n; i++) {
      // Two cells and more out to sea it is the open seabed, and nothing
      // built ashore or blown out of it reaches that far: no need to ask.
      const mi = Math.min(m.n - 1, Math.max(0, i - 1));
      const mj = Math.min(m.n - 1, Math.max(0, j - 1));
      hs[j * N + i] = m.dist[mj * m.n + mi] <= -cell * 2
        ? -SHELF_DEEP : keelGround(world, o + i * cell, o + j * cell);
    }
    if ((j & 3) === 3) yield;
  }
  // Deep enough that it is the open seabed and nothing need be drawn.
  const DEEP = 0.5 - SHELF_DEEP;
  const vid = new Int32Array(N * N).fill(-1);
  const pos = [];
  const col = [];
  const idx = [];
  const vert = (i, j) => {
    const k = j * N + i;
    if (vid[k] < 0) {
      vid[k] = pos.length / 3;
      const h = hs[k];
      pos.push(o + i * cell, h, o + j * cell);
      col.push(...laid(world, burns, o + i * cell, o + j * cell));
    }
    return vid[k];
  };
  for (let j = 0; j < n; j++) {
    for (let i = 0; i < n; i++) {
      const h00 = hs[j * N + i];
      const h10 = hs[j * N + i + 1];
      const h11 = hs[(j + 1) * N + i + 1];
      const h01 = hs[(j + 1) * N + i];
      if (h00 < DEEP && h10 < DEEP && h11 < DEEP && h01 < DEEP) continue;
      const a = vert(i, j);
      const b = vert(i + 1, j);
      const c = vert(i + 1, j + 1);
      const d = vert(i, j + 1);
      // Wound anticlockwise seen from above, so the ground faces the sky; and
      // split the way the height field is.
      if (coastSplit(h00, h10, h11, h01)) idx.push(a, c, b, a, d, c);
      else idx.push(a, d, b, b, d, c);
    }
    if ((j & 15) === 15) yield;
  }
  if (!idx.length) return null;

  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('aOver', new THREE.Float32BufferAttribute(col, 4));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  return new THREE.Mesh(geo, mat);
}

/**
 * The islands, as ground rather than as scenery.
 *
 * Each one is a radial mesh laid on the same rim the simulation collides with:
 * spokes out from the middle, rings along them, the height at every vertex
 * taken from `islandHeight`. So the beach a captain can see is the beach his
 * bow grounds on, and a coast battery placed on the high ground is standing on
 * high ground rather than hovering over a cone.
 *
 * The mesh runs on past the waterline to a shelf twenty-odd metres down, so
 * the island rises out of the seabed instead of out of a hole.
 *
 * All of them are welded into one geometry. A big battlefield carries over a
 * hundred islands, and a hundred islands is two hundred draw calls for
 * something that never moves.
 */
// The rings and spokes the mesh is built on live with the height field, in
// shared/world.js, because the gun pits have to know exactly where the drawn
// ground is: see drawnGround.

function buildIslands(world, mat) { return finish(islandsJob(world, mat)); }

function* islandsJob(world, mat) {
  const islands = world.islands || [];
  if (!islands.length) return null;
  const burns = burnsOf(world);
  const g = new THREE.Group();
  const pos = [];
  const col = [];
  const idx = [];

  for (const isle of islands) {
    // Enough spokes that the ridges and gullies the height field carries are
    // actually resolved rather than aliased into facets. Straight off the
    // shared height field and nothing added: the hill on the screen has to be
    // the hill the shells and the gun platforms are working from, or a battery
    // cut to one stands in the other. Which now includes what has been blown
    // out of it -- craters are in that field, so they are in the mesh without
    // anything here knowing what a crater is.
    const spokes = isleSpokes(isle);

    const nr = isleRings(isle).length;
    const px = new Float32Array(spokes * nr);
    const py = new Float32Array(spokes * nr);
    const pz = new Float32Array(spokes * nr);
    for (let i = 0; i < spokes; i++) {
      for (let j = 0; j < nr; j++) {
        const [x, y, z] = isleVertex(world, isle, spokes, i, j);
        const k = i * nr + j;
        px[k] = x; py[k] = y; pz[k] = z;
      }
      if ((i & 15) === 15) yield;
    }

    // Indexed, and with one shared vertex at the summit. Every ring vertex is
    // written once and referred to by all four triangles that meet on it, so
    // the normals average across them and the hill shades as a hill. Written
    // per-triangle instead, it comes out as a fan of hard radial facets --
    // which is what a spoked mesh looks like when nothing is welded.
    const base = pos.length / 3;
    const put = (i, j) => {
      const k = i * nr + j;
      pos.push(px[k], py[k], pz[k]);
      col.push(...laid(world, burns, px[k], pz[k]));
    };
    put(0, 0);                               // the summit, once
    const apex = base;
    const ring = (i, j) => base + 1 + i * (nr - 1) + (j - 1);
    for (let i = 0; i < spokes; i++) {
      for (let j = 1; j < nr; j++) put(i, j);
    }
    for (let i = 0; i < spokes; i++) {
      const i2 = (i + 1) % spokes;
      idx.push(apex, ring(i, 1), ring(i2, 1));
      for (let j = 1; j < nr - 1; j++) {
        const a = ring(i, j);
        const b = ring(i, j + 1);
        const c = ring(i2, j);
        const d = ring(i2, j + 1);
        idx.push(a, b, d, a, d, c);
      }
    }
    yield;
  }

  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('aOver', new THREE.Float32BufferAttribute(col, 4));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  const land = new THREE.Mesh(geo, mat);
  land.renderOrder = -1;
  g.add(land);
  return g;
}

/**
 * The ground a battery is built on.
 *
 * A gun position is cut into a hillside and the spoil thrown out round it: a
 * levelled floor at the pad height, and a bank of earth easing down -- or up,
 * where the hill climbs past it -- to meet the hill again. It was a flat disc
 * with a straight skirt in one colour, read off the true height field, and the
 * terrain on the screen is a coarse mesh that is not quite that field: the
 * skirt ended in mid-air over a hollow in the mesh or vanished into a bump in
 * it, and the whole thing looked like a green block set down on the hill.
 *
 * Now it is lofted onto the ground as drawn (drawnGround), so it meets the
 * terrain the captain can see exactly; it falls away on an eased curve rather
 * than a cone, so it reads as a mound of earth; and it is painted from trodden
 * earth on the floor into the terrain's own colour at its edge, so there is no
 * line where one stops and the other starts.
 *
 * `at` is the emplacement's world position; the mesh is built in the view's own
 * local frame, so its origin is the pad and its y is metres above or below it.
 */
function batteryApron(world, at, span, foot, look) {
  // The levelled floor is the emplacement's whole size: everything the gun is
  // built with has to stand on it. `foot` is what the model measures across
  // the ground; the datasheet span is the floor under that.
  const R = Math.max(3, span * 0.5, foot * 1.14);
  // How far the bank has to run out to come down to the ground, at about one
  // in two and a half -- a bank of spoil that has settled and grassed over,
  // not a heap. Measured just past the floor's edge: further out the bank is
  // lying along the hill anyway, and measuring the whole fall of the hillside
  // there built a mound the size of a hill on any slope.
  let drop = 0;
  for (let i = 0; i < 24; i++) {
    const a = (i / 24) * Math.PI * 2;
    const g0 = drawnGround(world, at.x + Math.sin(a) * R * 1.15, at.z + Math.cos(a) * R * 1.15);
    if (at.y - g0 > drop) drop = at.y - g0;
  }
  // But not without limit: a gun on the lip of a cliff would otherwise grow a
  // ramp a hundred metres across.
  const reach = Math.min(R * 5, Math.max(R * 1.9, R + drop * 2.5));
  // Rings out from the floor's edge, closer together where the bank turns.
  const BANK = 12;
  const rings = [0.45, 0.8, 1];
  const FLOOR = rings.length;
  for (let k = 1; k <= BANK; k++) {
    const t = k / BANK;
    rings.push(1 + (reach / R - 1) * t * t * (0.6 + 0.4 * t));
  }
  const SPOKES = 48;
  const pos = [];
  const idx = [];
  const col = [];
  const over = [];

  // Trodden earth and gravel on the floor; the spoil in the bank a little
  // lighter and drier than the ground it came out of; and at the edge the
  // ground's own colour.
  const EARTH = [0.37, 0.34, 0.28];
  const SPOIL = [0.42, 0.39, 0.31];
  const seed = Math.abs(Math.round(at.x * 0.37 + at.z * 0.11));
  const ph = [(seed % 61) / 61 * 6.28, (seed % 37) / 37 * 6.28, (seed % 23) / 23 * 6.28];
  // Spoil is thrown, not turned on a lathe: a ragged outline.
  const wob = (th) => 1
    + 0.12 * Math.sin(th * 3 + ph[0])
    + 0.07 * Math.sin(th * 5 - ph[1])
    + 0.04 * Math.sin(th * 9 + ph[2]);
  const grain = (n) => ((((n + seed) * 2654435761) >>> 0) % 1000) / 1000 * 0.08 - 0.04;
  const ease = (t) => t * t * (3 - 2 * t);

  pos.push(0, 0, 0);
  col.push(1, 1, 1, 1);
  over.push(...EARTH, 1);
  for (let i = 0; i < SPOKES; i++) {
    const th = (i / SPOKES) * Math.PI * 2;
    const sn = Math.sin(th);
    const cs = Math.cos(th);
    const rough = wob(th);
    for (let k = 0; k < rings.length; k++) {
      const f = rings[k];
      // How far out along the bank, 0 at the floor's edge and 1 at its foot.
      const t = f <= 1 ? 0 : (f - 1) / (reach / R - 1);
      const r = R * (f <= 1 ? f : 1 + (f - 1) * (1 + (rough - 1) * Math.min(1, t * 2)));
      const x = sn * r;
      const z = cs * r;
      let y = 0;
      let c = EARTH;
      if (t > 0) {
        const wx = at.x + x;
        const wz = at.z + z;
        // The ground there, relative to the pad, eased into from the floor:
        // flat off the edge of the floor, then down (or up) the bank, then
        // lying along the hill. The last ring is tucked a little under the
        // terrain so the bank ends in the ground rather than on it.
        const g = drawnGround(world, wx, wz) - at.y;
        y = g * ease(t);
        if (k === rings.length - 1) y = g;
        c = SPOIL;
      }
      const n = grain(i * 31 + k);
      pos.push(x, y, z);
      // And the foot of the bank fades into the hill rather than ending on
      // it: what shows through is the terrain's own colour and shading, so
      // there is no seam to see however the two meshes' facets fall.
      const alpha = 1 - ease(clamp((t - 0.5) / 0.5, 0, 1));
      col.push(1, 1, 1, alpha);
      // Grassed over again toward its foot.
      over.push(clamp(c[0] + n, 0, 1), clamp(c[1] + n, 0, 1), clamp(c[2] + n, 0, 1), 1 - ease(Math.min(1, t * 1.6)));
    }
  }
  const nr = rings.length;
  const ring = (i, k) => 1 + i * nr + k;
  const band = (k) => {
    for (let i = 0; i < SPOKES; i++) {
      const j = (i + 1) % SPOKES;
      idx.push(ring(i, k), ring(i, k + 1), ring(j, k + 1));
      idx.push(ring(i, k), ring(j, k + 1), ring(j, k));
    }
  };
  // The floor first, then the bank: they are drawn differently, below.
  for (let i = 0; i < SPOKES; i++) idx.push(0, ring(i, 0), ring((i + 1) % SPOKES, 0));
  for (let k = 0; k < FLOOR - 1; k++) band(k);
  const floor = idx.length;
  for (let k = FLOOR - 1; k < nr - 1; k++) band(k);
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 4));
  geo.setAttribute('aOver', new THREE.Float32BufferAttribute(over, 4));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  geo.addGroup(0, floor, 0);
  geo.addGroup(floor, idx.length - floor, 1);
  const earth = (more) => landMaterial(look, { vertexColors: true, ...more });
  const bank = earth({ transparent: true });
  // Over the hillside it is laid on, so the two do not fight for the same
  // fragments along the join. Not the floor: that stands well clear of the
  // hill (batteryRise), and drawn forward it covered the racers and base
  // plates let into it, which stand a few centimetres out of the ground.
  bank.polygonOffset = true;
  bank.polygonOffsetFactor = -2;
  bank.polygonOffsetUnits = -2;
  const mesh = new THREE.Mesh(geo, [earth(), bank]);
  mesh.renderOrder = 1;
  // Where to look to tell whether the ground under it has changed since.
  const probe = [];
  for (let i = 0; i < SPOKES; i += 3) {
    for (const k of [0, 3, 6, 9]) {
      const q = ring(i, Math.min(nr - 1, k + 3)) * 3;
      const x = at.x + pos[q];
      const z = at.z + pos[q + 2];
      probe.push([x, z, drawnGround(world, x, z)]);
    }
  }
  mesh.userData.probe = probe;
  return mesh;
}

/** A ship as it appears on screen: hull, turrets, wake ribbon, damage state. */
/**
 * Weld a handful of geometries into one, for a shape that has to be instanced.
 *
 * Instancing draws a single geometry many times, so a shape made of four boxes
 * has to become one box-worth of triangles first. Positions and normals only:
 * nothing here is textured.
 */
/**
 * The same weld, but keeping the parts in material groups.
 *
 * Takes `[geometry, materialIndex]` pairs and returns one geometry with a
 * group per index, so an instanced mesh can be painted in more than one colour
 * -- which is the difference between an aeroplane and a silhouette.
 */
function weldGroups(parts) {
  const pos = [];
  const nrm = [];
  const groups = [];
  for (const [g, mi] of parts) {
    const flat = g.index ? g.toNonIndexed() : g;
    const start = pos.length / 3;
    pos.push(...flat.getAttribute('position').array);
    nrm.push(...flat.getAttribute('normal').array);
    groups.push([start, pos.length / 3 - start, mi]);
    if (flat !== g) flat.dispose();
    g.dispose();
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.Float32BufferAttribute(nrm, 3));
  for (const [s2, c, mi] of groups) out.addGroup(s2, c, mi);
  return out;
}

function weld(parts) {
  const pos = [];
  const nrm = [];
  for (const g of parts) {
    const flat = g.index ? g.toNonIndexed() : g;
    pos.push(...flat.getAttribute('position').array);
    nrm.push(...flat.getAttribute('normal').array);
    if (flat !== g) flat.dispose();
    g.dispose();
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.Float32BufferAttribute(nrm, 3));
  return out;
}

// Scratch, so a shell hit does not allocate.
/** The same shape of damage at the same place on her, on every screen. */
function seedAt(x, y, z) {
  return (((Math.round(x * 13) * 73856093) ^ (Math.round(y * 13) * 19349663) ^ (Math.round(z * 13) * 83492791)) >>> 0) % 1000003;
}

const TMP = new THREE.Vector3();
// How many marks a ship's record keeps (see ShipView.remember).
const DAMAGE_LOG_MAX = 220;
const MOUNT_RAY = new THREE.Raycaster();

/** A mounting's own shape, in its own frame, as it stood when first asked. */
function mountBox(m) {
  if (m.userData.hitBox) return m.userData.hitBox;
  const box = new THREE.Box3();
  m.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(m.matrixWorld).invert();
  const rel = new THREE.Matrix4();
  m.traverse((o) => {
    if (!o.isMesh || !o.geometry || o.userData.scars) return;
    if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
    rel.multiplyMatrices(inv, o.matrixWorld);
    box.union(o.geometry.boundingBox.clone().applyMatrix4(rel));
  });
  // A hair over, as the battle's point of her lies on a box of her.
  if (!box.isEmpty()) box.expandByScalar(0.25);
  m.userData.hitBox = box;
  return box;
}

const TMP_AIM = new THREE.Vector3();

/**
 * A whole mounting, taken off her and handed to the wreckage batch.
 *
 * Fittings are shed out of the welded buffers they were merged into, one span
 * at a time (see pieces.js); a mounting was never welded, because it trains,
 * so it is still a live group of meshes with its own transforms. This walks
 * that group, bakes every mesh into the mounting's own frame, and hands back
 * the same shape of thing Fittings.shed does -- so a turret falls, tumbles and
 * goes into the sea by exactly the code that drops a funnel.
 *
 * A vertex budget, because a battleship's turret is a detailed object and the
 * batch has room for a few thousand vertices in all: past it the mounting is
 * dropped rather than starving everything else out of the air.
 */
const WRECK_VERTS = 2200;

function mountToWreck(m, frame = null) {
  m.updateMatrixWorld(true);
  // Baked in her own frame rather than the mounting's when she is given, so
  // it leaves trained the way it was trained and from wherever in her model
  // it hangs, rather than squared fore and aft at the top of her tree.
  let inv;
  let at = null;
  if (frame) {
    frame.updateMatrixWorld(true);
    const w = new THREE.Vector3().setFromMatrixPosition(m.matrixWorld);
    at = frame.worldToLocal(w.clone());
    inv = new THREE.Matrix4().copy(frame.matrixWorld).setPosition(w).invert();
  } else {
    inv = new THREE.Matrix4().copy(m.matrixWorld).invert();
  }
  const local = new THREE.Matrix4();
  const v = new THREE.Vector3();
  const pos = [];
  const col = [];
  const idx = [];
  let full = false;
  m.traverse((o) => {
    if (full || !o.isMesh || !o.geometry?.attributes?.position) return;
    const geo = o.geometry;
    const P = geo.attributes.position;
    const I = geo.index;
    if (pos.length / 3 + P.count > WRECK_VERTS) { full = true; return; }
    local.multiplyMatrices(inv, o.matrixWorld);
    const base = pos.length / 3;
    // Her own paint, near enough: one colour per mesh off its material, taken
    // down because everything that leaves a magazine explosion is burnt.
    const first = Array.isArray(o.material) ? o.material[0] : o.material;
    const c = first && first.color ? first.color : null;
    for (let i = 0; i < P.count; i++) {
      v.fromBufferAttribute(P, i).applyMatrix4(local);
      pos.push(v.x, v.y, v.z);
      col.push(c ? c.r * 0.42 : 0.24, c ? c.g * 0.42 : 0.24, c ? c.b * 0.42 : 0.25);
    }
    if (I) for (let i = 0; i < I.count; i++) idx.push(base + I.array[i]);
    else for (let i = 0; i < P.count; i++) idx.push(base + i);
  });
  if (!idx.length) return null;
  const p = at || m.position;
  return {
    pos: new Float32Array(pos), col: new Float32Array(col),
    idx: new Uint32Array(idx),
    // Where it stood on her, and where the blast came from: under it.
    x: p.x, y: p.y, z: p.z,
    from: { x: p.x, y: p.y - 12, z: p.z },
    force: 4.4,
  };
}

/** How far a box launcher is raised to fire, in radians: see BOX_ELEV in sim.js. */
const LAUNCHER_ELEV = 0.6;

const CELL_GEO = new THREE.CircleGeometry(0.3, 16);
const CELL_MAT = new THREE.MeshBasicMaterial({ color: 0x08090a });

const LAY_ZERO = { x: 0, y: 0, z: 0 };
const LAY_OUT = { b: 0, up: 0, far: 0, x: 0, y: 0, z: 1 };
const MARK_OUT = { x: 0, y: 0, z: 0, vx: 0, vy: 0, vz: 0 };
/** An aeroplane off the picture as something to lay a gun on: where she is and how she is going. */
export function markOf(p) {
  const v = p.s || 0;
  MARK_OUT.x = p.x; MARK_OUT.y = p.y ?? 220; MARK_OUT.z = p.z;
  MARK_OUT.vx = Math.sin(p.h || 0) * v; MARK_OUT.vy = p.vy || 0; MARK_OUT.vz = Math.cos(p.h || 0) * v;
  return MARK_OUT;
}

/** The mark over a boat that is down: a small diamond, one picture for all of them. */
let deepTexture = null;
function deepPicture() {
  if (deepTexture) return deepTexture;
  const cv = document.createElement('canvas');
  cv.width = 64;
  cv.height = 64;
  const g = cv.getContext('2d');
  g.beginPath();
  g.moveTo(32, 8);
  g.lineTo(56, 32);
  g.lineTo(32, 56);
  g.lineTo(8, 32);
  g.closePath();
  g.fillStyle = 'rgba(255,255,255,0.28)';
  g.fill();
  g.lineJoin = 'round';
  g.lineWidth = 11;
  g.strokeStyle = 'rgba(0,0,0,0.55)';
  g.stroke();
  g.lineWidth = 6;
  g.strokeStyle = '#fff';
  g.stroke();
  deepTexture = new THREE.CanvasTexture(cv);
  deepTexture.colorSpace = THREE.SRGBColorSpace;
  return deepTexture;
}

export class ShipView {
  /**
   * Down, there is nothing else of her to see, and a ring lying flat on the
   * sea is a line from a bridge a mile off: she has a diamond standing over
   * her too, the same size on the glass however far off she is, through a scope
   * or from the bridge. Built the first time she goes under.
   */
  showDeep(on, camera) {
    if (!on) { if (this.deepMark) this.deepMark.visible = false; return; }
    if (!this.deepMark) {
      const mark = new THREE.Sprite(new THREE.SpriteMaterial({
        map: deepPicture(), color: this.marker.material.color,
        transparent: true, opacity: 0.95, depthWrite: false, sizeAttenuation: false,
        fog: false, toneMapped: false,
      }));
      mark.raycast = () => {};
      // Stood on its foot, so however far off she is none of it is in the sea.
      mark.center.set(0.5, -0.1);
      mark.position.y = 5;
      mark.renderOrder = 20;
      this.marker.add(mark);
      this.deepMark = mark;
    }
    this.deepMark.visible = true;
    this.deepMark.scale.setScalar(0.052 / camera.projectionMatrix.elements[5]);
  }

  constructor(scene, classId, team, isSelf, ocean = null, quality = undefined,
    wakes = null, wreck = null) {
    const built = buildShip(classId);
    offerModel(classId, built);
    this.group = built.group;
    this.turrets = built.turrets;
    // Everything else aboard that trains. The main battery is laid off the
    // snapshot; so are the secondary mountings and the tubes, because the
    // simulation trains those too. The light battery is laid here, off the
    // aircraft the scene is already drawing: a Bofors is not worth a wire
    // message and there are sixty of them on a battleship.
    this.secMounts = built.secMounts || [];
    this.aaMounts = built.aaMounts || [];
    // Which gun each of them is, in the order they are in: how fast its rounds
    // go is how far ahead it is laid, and how close they lie is its tracer.
    this.aaGuns = [];
    for (const g of SHIP_CLASSES[classId]?.aa?.guns || []) for (const m of g.mounts || []) this.aaGuns.push(g);
    // Stowed clear of her: a mounting stowed on a bearing where its barrels
    // have to be up to clear her sits with them up, and comes back to that.
    for (const m of this.aaMounts) {
      const node = m.userData.gunNode;
      const sector = m.userData.sector;
      if (!m.userData.lift || !sector || !node || node === m) continue;
      const floor = layFloor(m.userData.lift, sector.stow);
      if (-(m.userData.elevRest || 0) < floor) {
        m.userData.elevRest = -floor;
        node.rotation.x = -floor;
      }
    }
    this.torpMounts = built.torpMounts || [];
    // Her anti-submarine rocket launchers, if she has any: laid where the
    // simulation last fired each (see holdRbu), stowed otherwise.
    this.rbuMounts = built.rbuMounts || [];
    // Her anti-aircraft rocket mountings, if she has any: laid where the
    // simulation has each (see layRockets).
    this.rocketMounts = built.rocketMounts || [];
    // What she was built with, and how she carries her mountings when she is not
    // fighting: her picture on the damage board is read off her (boardhull.js).
    this.group.userData.asBuilt = true;
    for (const c of this.group.children) c.userData.built = true;
    for (const m of [...(this.turrets || []), ...this.secMounts, ...this.aaMounts, ...this.torpMounts, ...this.rbuMounts, ...this.rocketMounts]) {
      if (!m) continue;
      m.userData.stowed = [m.rotation.x, m.rotation.y];
      const gun = m.userData.gunNode;
      if (gun && gun !== m) gun.userData.stowed = [gun.rotation.x, gun.rotation.y];
    }
    // The outer doors of a submarine's tubes, if she has any. Nothing else in
    // the game has them.
    this.tubeCaps = built.tubeCaps || null;
    // How deep she is, and how far her doors are open: both come off the wire
    // and both are eased toward rather than snapped to, so a boat rises and
    // falls instead of teleporting between snapshots.
    this.depth = 0;
    this.depthWant = 0;
    this.capOpen = 0;
    this.capWant = 0;
    this.classId = classId;
    this.cls = SHIP_CLASSES[classId];
    this.team = team;
    this.isSelf = isSelf;
    this.fireTimer = 0;
    this.sinking = 0;
    // Her own motion in the water, which is hers and not the sea's.
    this.sea = new Seakeeping(this.cls.hull);
    // A hull whose sculpt had not come down when she was first drawn is the
    // stand-in generated off her class (see buildModel). The battle swaps
    // her for her own model once it lands (see Game), but only while there
    // is nothing on the stand-in to lose: anything that marks her -- a hole,
    // a scorch, a mounting shot away, her breaking up -- keeps her as she is.
    this.standIn = !shipReady(classId);
    this.marked = false;
    if (this.standIn) this.watchForMarks();
    scene.add(this.group);

    const len = this.cls.hull.length;
    // The wake is laid in the world rather than towed behind her, so it stays
    // where she has been and curves when she does.
    // Her screws. They are tagged in the model rather than returned by it,
    // so a hull can be given as many shafts as she actually had without every
    // builder having to hand them back up through three signatures.
    this.screws = [];
    this.rudders = [];
    this.group.traverse((o) => {
      if (o.userData.screw) this.screws.push(o);
      if (o.userData.rudder) this.rudders.push(o);
    });
    this.helm = 0;

    this.wake = new Wake({ length: len, beam: this.cls.hull.beam });
    if (wakes) wakes.add(this.wake);
    this.wakes = wakes;

    // A marker so friend and foe are readable at a glance from the bridge.
    const ringGeo = new THREE.RingGeometry(len * 0.62, len * 0.68, 28);
    ringGeo.rotateX(-Math.PI / 2);
    this.marker = new THREE.Mesh(ringGeo, new THREE.MeshBasicMaterial({
      color: isSelf ? 0xe6cf9c : team === 0 ? 0x6fd3a0 : 0xe2564f,
      transparent: true, opacity: 0.35, depthWrite: false,
    }));
    this.marker.position.y = 1.5;
    this.group.add(this.marker);
    this.deepMark = null;   // see showDeep

    // Which of her compartments have had the structure shot out of them, so
    // that whatever was standing on one is only let go of once. See
    // setCondition -- nothing is taken off her here.
    this.gone = new Set();
    // Her plating, triangle by triangle: what a shell actually takes out of
    // her. See plating.js -- this is what makes a hole a hole rather than a
    // compartment disappearing.
    this.plating = new Plating(this.group, quality);
    // How deep she is wherever she is cut: her armour, and the frames and
    // beams it is built on behind it (see Walls in plating.js).
    this.plating.thickAt = (y, z, ny) => this.cutDepth(y, z, ny);
    // And her as the pieces she is made of: her funnels, her masts, her boats,
    // her lockers, every fitting bolted to her. The plating above is what a
    // hole is cut in; this is what is bent, blackened and knocked off her.
    // See pieces.js. `wreck` is where a piece goes when it parts from her.
    this.fittings = new Fittings(this.group, { detail: quality > 4 ? 0.6 : 1 });
    // And the shell holes in her plating, cut where they are in her shaders
    // (see shellholes.js) -- after her fittings have been given their own
    // copies of her paint, which the holes are then cut into.
    this.holes = GPU.holeShader ? holePlating(this.plating.parts) : null;
    // Her steel bending where it is hit, and torn back off the holes rather
    // than vanishing (see crumple.js); and what is left standing on nothing
    // coming down (see shipfall.js).
    this.deckY = freeboardOf(this.cls);
    this.crumple = new Crumple(this);
    this.fall = new ShipFall(this);
    // The lids over her missiles, and where each comes out (see hatches.js).
    this.hatches = this.cls.missiles ? new Hatches(this.group, this.cls.id || classId) : null;
    // The sea coming in through whichever of those holes it reaches. Made
    // when she is first holed; see opened.
    this.ocean = ocean;
    this.wreck = wreck;
    // What a loose piece of her lands on and slides along (see wreckage.js).
    this.group.userData.surfaceUnder = (x, y, z, above) => this.surfaceUnder(x, y, z, above);
    // How she is floating, off the wire: deeper, over, and down by the head.
    this.sinkY = 0;
    this.heelBy = 0;
    this.leanBy = 0;
    this.rockBy = 0;
    this.trimBy = 0;
    // Set once she has stopped floating; see founder.
    this.going = null;
    // A piece of her cut off by another ship's stem, if one has been. See
    // cutHer and sever.js.
    this.severed = null;
    // Blown apart by her own magazine, if she has been. See blowApart and
    // rupture.js.
    this.rupture = null;
    // How hard she is burning, nought to one, put here off the wire every
    // frame. The founder reads it: a ship that goes down with fires still in
    // her does not simply go down.
    this.burning = 0;
    // What she does on the way down that somebody outside her has to hear.
    // Her back going, the magazine that fire finally reached, the oil coming
    // up out of her bunkers. Pushed here in her own frame and drained by the
    // battle, which is the thing that owns the noise and the water. See
    // stepFounder.
    this.throes = [];
    // Everything on her, sorted by the compartment it belongs to, so opening
    // her up is a walk over one short list rather than the whole ship.
    this.byPart = new Map();
    const half = this.cls.hull.length / 2;
    const file = (k, child) => {
      if (!k) return;
      if (!this.byPart.has(k)) this.byPart.set(k, []);
      const list = this.byPart.get(k);
      if (!list.includes(child)) list.push(child);
    };
    for (const child of this.group.children) {
      let k = null;
      if (child.isMesh) k = meshSection(child);
      // A mounting that trains was never welded, so it has no compartment on
      // it -- but it is bolted to a piece of deck like everything else, and it
      // goes when that piece of deck goes.
      if (!k && child.userData.dynamic) k = sectionAt(child.position.z / half);
      file(k, child);
    }
    // And every mounting she carries, whether or not the scene is the thing
    // that lays it. A main turret is laid off the wire rather than off a
    // `dynamic` flag, so it was in none of these lists and nothing that
    // happened to the ship ever reached it: a Cleveland whose forward
    // magazine had been blown out of her still had Turret One sitting on the
    // hole, training and elevating, in her yard paint.
    for (const m of [...this.turrets, ...this.secMounts, ...this.aaMounts,
      ...this.torpMounts]) {
      if (!m) continue;
      m.userData.mounting = true;
      m.userData.laid = true;
      file(sectionAt(m.position.z / half), m);
    }
  }

  /**
   * Let go of what a wrecked length of her can no longer hold up.
   *
   * `sk` is what the wire carries for every ship: what is left of each of her
   * compartments, in tenths.
   *
   * There used to be a great deal more here. A compartment at nothing had its
   * plating switched off, forty metres of hull was torn out of her in a
   * second, and a flash and a shower of wreckage were put on top of it -- all
   * of it triggered by a number reaching zero rather than by anything that
   * actually happened to her, so every ship in the game came apart at the same
   * point in her life and in the same way. That is gone. Her plating comes off
   * where shells took it off and nowhere else; see shellDamage and
   * plating.js.
   *
   * What is left is the one thing that is not a canned effect: a boat whose
   * davits, whose boat deck and whose ship's side have all been shot away has
   * nothing holding it, so it goes over the side -- as itself, under gravity,
   * like every other piece of her. Safe to call every frame.
   */
  setCondition(sk) {
    // Nothing shot away is taken off her any more: a shell or a bomb that
    // gets in is an explosion and a mark on the damage board, and the ship
    // stands as she was built until the sea takes her.
    if (!sk || NO_MARKS || this.rupture) return;
    for (let i = 0; i < SECTIONS.length; i++) {
      const k = SECTIONS[i].k;
      const gone = sk[i] <= 0;
      if (gone === this.gone.has(k)) continue;
      if (gone) this.gone.add(k); else this.gone.delete(k);
      // The superstructure is not a length of hull. A ship whose upperworks
      // have been shot away still has a bridge, funnels and masts standing on
      // her, burnt and bent about; she does not lose them all at once.
      if (k === 'works') continue;
      // Her mountings are bolted to the piece of deck that has gone -- so they
      // are wrecked, not switched off. A turret whose barbette has been shot
      // out of the ship does not vanish: it sits there burnt out, canted over,
      // its guns down on the stops, and it is still fifty feet of steel on her
      // deck. Nothing on this ship is ever taken away by being made invisible.
      for (const o of this.byPart.get(k) || []) {
        if (!o.userData.dynamic && !o.userData.mounting) continue;
        if (gone) this.wreckMount(o); else this.mendMount(o);
      }
      if (!gone) continue;
      const half = this.cls.hull.length / 2;
      this.shed(this.fittings.shedSection(
        SECTIONS[i].from * half, SECTIONS[i].to * half));
    }
  }

  /**
   * A mounting that is finished, still standing where it stood.
   *
   * Burnt through, canted off its roller path, and with its guns down on the
   * stops -- which is what a wrecked turret looks like and is a great deal
   * more use to somebody looking at the ship than an empty ring of deck. It
   * stops training and stops elevating from here: `laid` is what the lay code
   * checks before it moves anything.
   */
  wreckMount(m) {
    if (m.userData.wrecked) return;
    m.userData.wrecked = true;
    // The deck under it gone: the one thing short of its magazine that
    // knocks a mounting off its bearings. See gunlooks.js.
    this.lookMount(m, 'gone', LOOK.WRECKED);
  }

  /** Damage control got to it after all: it trains again. */
  mendMount(m) {
    if (!m.userData.wrecked) return;
    m.userData.wrecked = false;
    this.lookMount(m, 'gone', 0);
  }

  /** Which list a mounting is in, by the wire's name for it. */
  mountList(kind) {
    return kind === 'main' ? this.turrets : kind === 'sec' ? this.secMounts
      : kind === 'aa' ? this.aaMounts : null;
  }

  /**
   * What one of the things that can happen to a mounting says about it, and
   * the mounting drawn as the worst of them: `src` is who says (the wire's
   * gun states, a bomb through its roof, the deck under it gone) and `lv` how
   * bad (see LOOK in gunlooks.js).
   */
  lookMount(m, src, lv) {
    if (!m || m.userData.gone) return;
    const said = m.userData.said || (m.userData.said = {});
    said[src] = lv;
    let worst = 0;
    for (const k in said) worst = Math.max(worst, said[k]);
    const kind = this.turrets.includes(m) ? 'main' : this.secMounts.includes(m) ? 'sec'
      : this.aaMounts.includes(m) ? 'aa' : '';
    if ((m.userData.look ?? 0) === worst) return;
    applyGunLook(m, worst, kind, this.classId);
  }

  /**
   * What state each of her guns is in, off the wire: `gs` is a digit a
   * mounting, main battery then a slash then secondaries, then (while a bomb
   * has hurt one) a slash and her light guns. Absent is all sound.
   */
  setGunStates(gs) {
    if (gs === this.gsWas) return;
    this.gsWas = gs;
    const [main, sec, aa] = (gs || '').split('/');
    this.turrets.forEach((m, i) => this.lookMount(m, 'wire', Number((main || '')[i]) || 0));
    this.secMounts.forEach((m, i) => this.lookMount(m, 'wire', Number((sec || '')[i]) || 0));
    // Her light guns, after a second slash: only those a bomb has burst on.
    this.aaMounts.forEach((m, i) => this.lookMount(m, 'wire', Number((aa || '')[i]) || 0));
  }

  /**
   * A mounting with the deck under it shot away: it drops into the hole.
   *
   * Nothing under it went off, so it is not thrown and it does not go: many
   * tons of it settle through what is left of the deck and stop there, canted
   * over, burnt out, its guns on the stops, for as long as she floats. Only
   * its magazine takes a gun off a ship (tossMount). The battle has already
   * decided it is finished (see undercut in sim.js); `kind` and `i` are how
   * the wire names it.
   */
  dropMount(kind, i) {
    if (this.rupture) return false;
    const list = this.mountList(kind);
    const m = list && list[i];
    if (!m || m.userData.gone || m.userData.fell) return false;
    m.userData.fell = true;
    this.lookMount(m, 'fell', LOOK.WRECKED);
    const foot = m.userData.footR || 2, side = m.position.x >= 0 ? 1 : -1;
    (this.settling || (this.settling = [])).push({
      m, t: 0, y: m.position.y, x: m.rotation.x, z: m.rotation.z,
      dy: Math.min(1.3, 0.12 + foot * 0.16), rz: -side * 0.09, rx: (i % 2 ? 1 : -1) * 0.05,
    });
    return true;
  }

  /** Guns going down into the holes under them: dropped, and brought up hard. */
  settle(dt) {
    this.settling = this.settling.filter((q) => {
      q.t += dt;
      // Falls, fetches up, and rocks once on what stopped it.
      const f = Math.min(1, (q.t / 0.45) ** 2), rock = q.t > 0.45 ? Math.exp(-(q.t - 0.45) * 4) * Math.sin((q.t - 0.45) * 14) * 0.12 : 0;
      if (q.m.userData.gone) return false;
      q.m.position.y = q.y - q.dy * f;
      q.m.rotation.x = q.x + q.rx * (f + rock);
      q.m.rotation.z = q.z + q.rz * (f + rock);
      return q.t < 2.2;
    });
  }

  /** The empty barbette of a gun its magazine has blown off her: it burns (see game.js). */
  openBarbette(at, kind) {
    const s = kind === 'main' ? 1 : kind === 'sec' ? 0.55 : 0.3;
    (this.barbettes || (this.barbettes = [])).push({ x: at.x, y: at.y, z: at.z, s, t: 0, life: 22 + 40 * s });
  }

  /**
   * Every mounting a bomb has come down on and finished: `wk` off the wire.
   * It is still there -- burnt out, canted on its roller path, guns down.
   */
  setKnocked(wk) {
    if (!wk || !wk.length || this.rupture) return;
    for (const key of wk) {
      const c = key.indexOf(':');
      const kind = key.slice(0, c);
      const list = kind === 'main' ? this.turrets : kind === 'sec' ? this.secMounts
        : kind === 'aa' ? this.aaMounts : null;
      const m = list && list[Number(key.slice(c + 1))];
      // Finished where it stands -- out of action, burnt, its guns on the
      // stops -- but not lifted off its roller path.
      if (m && !m.userData.gone) this.lookMount(m, 'ko', LOOK.DISABLED);
    }
  }

  /**
   * A mounting thrown off her: lifted by the magazine under it (`how` 'mag'),
   * or torn out by Monster One's jaws or claws ('bite', 'claw') and flung
   * along (dx, dz) in the world. It goes up as itself, turns over, and comes
   * down in the sea. See toss.js.
   */
  tossMount(kind, i, how = 'mag', dx = 0, dz = 0, seed = 0, pw = 0.6, mouth = null) {
    if (this.rupture) return false;
    const list = this.mountList(kind);
    const m = list && list[i];
    if (!m || m.userData.gone) return false;
    // Her claws drag it out with the piece of her it stands on: it goes when
    // that breaks off, not before (see tearOut).
    if (how === 'claw') {
      if (m.userData.clawing) return true;
      m.userData.clawing = true;
      (this.clawQueue || (this.clawQueue = [])).push({ t: CLAW_BREAK + 0.05, args: [kind, i, 'clawNow', dx, dz, seed, pw, mouth] });
      return true;
    }
    if (how === 'clawNow') how = 'claw';
    const world = this.group.parent;
    if (!world) return false;
    // Wrecked by what threw it: blackened, the gunhouse stove in, the guns
    // bent in the cradle.
    applyGunLook(m, LOOK.WRECKED, kind, this.classId);
    m.userData.gone = true;
    m.userData.laid = false;
    const rnd = (() => { let q = (seed % 2147483646) + 1; return () => ((q = (q * 16807) % 2147483647) / 2147483647); })();
    // Its own way, and the ship's.
    const h = this.group.rotation.y;
    const v = this.speedNow || 0;
    let vx = Math.sin(h) * v, vz = Math.cos(h) * v;
    this.group.updateMatrixWorld(true);
    const at = m.getWorldPosition(new THREE.Vector3());
    const box = new THREE.Box3().setFromObject(m);
    const r = box.isEmpty() ? 2 : box.getSize(new THREE.Vector3()).length() / 2;
    const big = r > 4;
    const dl = Math.hypot(dx, dz);
    const local = this.group.worldToLocal(at.clone());
    const tossed = this.tossed || (this.tossed = new Tossed());
    // In Monster One's jaws: carried off in them, and crushed in them (see
    // Tossed.addMouth).
    if (how === 'bite' && mouth && mouth.mouthPoint) {
      tossed.addMouth(m, world, mouth, { sink: big ? 3.5 : 2.5, seed });
      return true;
    }
    // Ripped out by her claws: in the fist nearer it, crushed, and let fall.
    if (how === 'claw' && mouth && mouth.palmPoint) {
      const pl = mouth.palmPoint(1, new THREE.Vector3()), pr = mouth.palmPoint(-1, new THREE.Vector3());
      const side = mouth.ripSide || (at.distanceToSquared(pl) <= at.distanceToSquared(pr) ? 1 : -1);
      tossed.addHand(m, world, mouth, { side, sink: big ? 3.5 : 2.5 });
      return true;
    }
    // Its magazine lifts it clear of her. Only lying far over does a gun with
    // little under it slide off across her deck instead.
    const heel = Math.abs(this.group.rotation.z);
    // (Her claws do not leave it on the deck: she throws it aside, below.)
    const slideOdds = how === 'mag' && heel > 0.5 ? 1 - pw : 0;
    if (rnd() < slideOdds) {
      // Toward the side it stood nearest, or the low side, or where it was pushed.
      let side = local.x >= 0 ? 1 : -1;
      if (heel > 0.12) side = this.group.rotation.z > 0 ? -1 : 1;
      if (dl > 1e-3) {
        const sx = new THREE.Vector3(1, 0, 0).applyQuaternion(this.group.quaternion);
        side = (dx * sx.x + dz * sx.z) >= 0 ? 1 : -1;
      }
      const halfBeam = this.cls.hull.beam / 2;
      tossed.addSlide(m, this.group, world, {
        side, push: 0.8 + pw * 2.5 + rnd(), edge: halfBeam * 0.92,
        yaw: (rnd() - 0.5) * 0.25, sink: big ? 3.5 : 2.5, vel: { x: vx, z: vz },
      });
      return true;
    }
    let vy, out;
    if (how === 'mag') {
      // Straight up off its roller path, and far enough over the side to
      // come down in the sea and not on her deck. How hard is how much went
      // under it: a big magazine heaves a heavy turret up a few tens of
      // metres; a light mounting goes higher.
      vy = (big ? 19 + rnd() * 8 : 18 + rnd() * 10) * (0.65 + 0.6 * pw);
      this.openBarbette(local, kind);
      const flight = (2 * vy) / 9.81;
      const clear = Math.max(0, this.cls.hull.beam / 2 - Math.abs(local.x)) + r + 4;
      out = clear / flight * (1.1 + rnd() * 0.4);
    } else {
      // Torn out by her claws and thrown aside: up out of its ring and
      // away, far enough to clear her side and come down in the sea.
      vy = 6 + rnd() * 4;
      const flight = (2 * vy) / 9.81;
      const clear = this.cls.hull.beam / 2 + Math.abs(local.x) + r + 10;
      out = clear / flight * (1.05 + rnd() * 0.35);
    }
    if (dl < 1e-3) {
      const side = new THREE.Vector3(local.x >= 0 ? 1 : -1, 0, 0).applyQuaternion(this.group.quaternion);
      dx = side.x; dz = side.z;
    } else { dx /= dl; dz /= dl; }
    vx += dx * out;
    vz += dz * out;
    tossed.add(m, world, {
      vx, vy, vz,
      // A thousand tons turns over slowly -- a quarter turn on the way up and
      // over -- and even a light mounting turns over, not end over end.
      spin: (rnd() < 0.5 ? -1 : 1) * (big ? 0.25 + rnd() * 0.35 : 0.6 + rnd() * 0.9),
      axis: new THREE.Vector3(-dz, (rnd() - 0.5) * 0.4, dx),
      sink: big ? 3.5 : 2.5,
      hot: how === 'mag' ? 2.2 + rnd() * 2 : 0,
    });
    return true;
  }

  /**
   * A light mounting that was welded into her model rather than built as its
   * own object, thrown all the same: whatever of her stands where it stood
   * (the world point `x, y, z`) is torn off and thrown up and over the side.
   */
  tossWelded(x, y, z, how = 'mag', dx = 0, dz = 0) {
    if (this.rupture || !this.fittings || !this.wreck) return false;
    this.group.updateMatrixWorld(true);
    const p = this.group.worldToLocal(TMP.set(x, y, z));
    const cuts = this.fittings.blast(p.x, p.y + 0.5, p.z, 3.5, how === 'mag' ? 9 : 7);
    if (!cuts) return false;
    const h = this.group.rotation.y;
    const v = this.speedNow || 0;
    const dl = Math.hypot(dx, dz);
    const out = how === 'mag' ? 4 : 14;
    for (const cut of cuts) {
      cut.force = Math.max(cut.force || 0, how === 'mag' ? 4.5 : 2.5);
      this.wreck.add(cut, this.group,
        Math.sin(h) * v + (dl > 1e-3 ? (dx / dl) * out : 0),
        Math.cos(h) * v + (dl > 1e-3 ? (dz / dl) * out : 0));
    }
    return true;
  }

  /**
   * Mountings the battle says were thrown off her: `tz` off the wire. Thrown
   * by the event when it came (see tossMount); one that never had its event
   * -- we were not watching -- is simply not there.
   */
  setTossed(tz) {
    if (!tz || !tz.length || this.rupture) return;
    const now = performance.now();
    for (const key of tz) {
      const c = key.indexOf(':');
      const list = this.mountList(key.slice(0, c));
      const m = list && list[Number(key.slice(c + 1))];
      if (!m || m.userData.gone) continue;
      // A moment's grace for the event that throws it, which can come a
      // frame or two after the state that says it has gone.
      if (!m.userData.tossSeen) { m.userData.tossSeen = now; continue; }
      if (now - m.userData.tossSeen < (m.userData.clawing ? 3000 : 1500)) continue;
      m.visible = false;
      m.userData.gone = true;
      m.userData.laid = false;
    }
  }

  /**
   * Monster One's teeth or claws in her: a rent torn out of her side at
   * (lx, ly, lz) in her own frame, `r` across, the plating and whatever was
   * standing on it coming away along (dx, dz).
   *
   * Her claws do not take it at once: they go in, the steel cracks between
   * them and round them, and the piece breaks off (see clawtear.js), which
   * is when the rent is torn. Her teeth take it at once, and the piece comes
   * away in her jaws (`rig`, her MonsterRig) to be gnawed and thrown away.
   * `fx` is { dig(point), broke(point) } for the battle's smoke and noise.
   */
  tearOut(lx, ly, lz, r, seed = 0, dx = 0, dz = 0, claw = false, rig = null, fx = null) {
    if (this.rupture || !this.group.parent) return;
    this.readyToTear();
    if (claw && this.plating) {
      const world = (p) => this.group.localToWorld(p.clone());
      const tear = new ClawTear(this, {
        lx, ly, lz, r, seed,
        onDig: (p) => { if (fx && fx.dig) fx.dig(world(p)); },
        onBreak: (c, n) => {
          this.tearNow(lx, ly, lz, r, seed, dx, dz, true, null, { c, n });
          if (fx && fx.broke) fx.broke(world(c));
        },
      });
      (this.clawTears || (this.clawTears = [])).push(tear);
      return;
    }
    this.tearNow(lx, ly, lz, r, seed, dx, dz, claw, rig);
  }

  /**
   * Monster One's hand closing on her at a point in the world: where each of
   * her claws comes down the plating is driven in -- four fingers in a row
   * and her thumb across from them, round a broad dish where her palm bears
   * on her. Dented, not holed: nothing comes off her for a grip.
   */
  clawDents(wx, wy, wz, seed = 0) {
    if (!this.plating || this.rupture) return false;
    // She has hold of her now, and is about to tear her: what tearing her
    // needs worked out once is worked out on the next frame, not in the frame
    // the piece comes away.
    this.readyToTear();
    this.group.updateMatrixWorld(true);
    const p = this.group.worldToLocal(new THREE.Vector3(wx, wy, wz));
    const near = this.plating.nearest(p.x, p.y, p.z, 22);
    if (!near) return false;
    const c = new THREE.Vector3(near[0], near[1], near[2]);
    const n = new THREE.Vector3(near[3], near[4], near[5]);
    if (n.lengthSq() < 1e-6) n.set(p.x >= 0 ? 1 : -1, 0, 0);
    n.normalize();
    const a = new THREE.Vector3(0, 0, 1);
    if (Math.abs(n.z) > 0.8) a.set(0, 1, 0);
    a.addScaledVector(n, -a.dot(n)).normalize();
    const b = new THREE.Vector3().crossVectors(n, a).normalize();
    let q = (seed % 2147483646) + 1;
    const rnd = () => ((q = (q * 16807) % 2147483647) / 2147483647);
    // The palm.
    this.plating.dent(c.x, c.y, c.z, 5.5, 0.35);
    // The claws: fingers along her, a hand's span apart, and the thumb.
    const pts = [];
    for (let k = 0; k < 4; k++) pts.push([(k - 1.5) * 2.6 + (rnd() - 0.5) * 0.6, 3 + (rnd() - 0.5) * 0.8]);
    pts.push([(rnd() - 0.5) * 2, -3.2]);
    for (const [u, v] of pts) {
      const at = c.clone().addScaledVector(a, u).addScaledVector(b, v);
      const f = this.plating.nearest(at.x, at.y, at.z, 3);
      if (!f) continue;
      this.plating.dent(f[0], f[1], f[2], 2.4, 0.42 + rnd() * 0.18);
    }
    return true;
  }

  /**
   * Which corners of her plating are the same corner, across every buffer
   * she is drawn in (see Plating.cornerIds): wanted for the edge of the first
   * rent torn in her, and the best part of a tenth of a second to work out
   * for a big hull. Put on a frame of its own ahead of that edge, once.
   */
  readyToTear() {
    const P = this.plating;
    if (!P || this.cornersQueued) return;
    if (P.cornerOf && P.cornerOf.size >= P.parts.length) return;
    this.cornersQueued = true;
    (this.jobs || (this.jobs = [])).push(() => { if (this.plating) this.plating.cornerIds(); });
  }

  /** The rent itself, and what came out of it: see tearOut. */
  tearNow(lx, ly, lz, r, seed = 0, dx = 0, dz = 0, claw = false, rig = null, face = null) {
    if (this.rupture || !this.group.parent) return;
    if (this.fall) { this.fall.before(); this.fall.poke(lx, ly, lz, r * 1.4); }
    const world = this.group.parent;
    this.group.updateMatrixWorld(true);
    // What is standing on the piece she has hold of comes away with it --
    // and nothing else of her: no burst flinging her fittings about, only
    // what her teeth or her claws are actually in.
    const carried = this.fittings ? this.fittings.takeNear(lx, ly, lz, r * 0.85) : [];
    // The piece itself, out of her plating: torn, as any hole is torn, with
    // its edge bent in and its cut face showing her frames (see Plating.sweep
    // and edgeWalls), and every triangle of it kept to be carried off.
    let went = 0;
    let tris = [];
    // A frame's worth of work at a time (see `jobs`): the piece comes out
    // now, its torn edge is made on the next frame, and whatever it left
    // hanging loose drops on the one after that, with its own edge after.
    const later = (fn) => (this.jobs || (this.jobs = [])).push(fn);
    if (this.plating) this.plating.batch(() => {
      // (Both tears' edges made once: see Plating.batch.)
      [went, tris] = this.plating.take(() => {
        let n = this.plating.tear(lx, ly, lz, r, seed);
        // Torn twice, a little apart: teeth and claws are more than one point.
        // (A mouthful is kept to what her jaws close round.)
        const k = rig ? 0.4 : 1;
        n += this.plating.tear(lx, ly + r * 0.3 * k, lz + r * (seed % 2 ? 0.6 : -0.6) * k, r * 0.7 * k, seed + 7);
        return n;
      });
      if (went > 0) {
        this.opened(lx, ly, lz, r);
        later(() => { if (!this.rupture && this.plating) this.plating.batch(() => this.dropUnsupported(lx, ly, lz, r * 1.4), later); });
      }
    }, later);
    if (!tris.length && !carried.length) return;
    const piece = hullPiece(tris, carried);
    if (!piece) return;
    this.group.add(piece);
    showWhenReady(piece);
    const tossed = this.tossed || (this.tossed = new Tossed());
    // In her jaws: hers to gnaw on and throw away.
    if (rig && rig.mouthPoint) {
      rig.mouthFull = Math.max(rig.mouthFull || 0, 2.6);
      tossed.addMouth(piece, world, rig, { sink: 2.2, own: true, seed });
      return;
    }
    // In her claws: wrenched out and thrown aside, out over the water and
    // clear of her, the way her hand went or out the way her side faces.
    let q = (seed % 2147483646) + 1;
    const rnd = () => ((q = (q * 16807) % 2147483647) / 2147483647);
    const h = this.group.rotation.y;
    const v = this.speedNow || 0;
    const nrm = face && face.n ? face.n.clone() : new THREE.Vector3(lx >= 0 ? 1 : -1, 0, 0);
    const wn = nrm.transformDirection(this.group.matrixWorld);
    let ox = dx, oz = dz;
    const dl = Math.hypot(dx, dz);
    if (dl < 1e-3) { ox = wn.x; oz = wn.z; } else { ox /= dl; oz /= dl; }
    const ol = Math.hypot(ox, oz) || 1;
    ox /= ol; oz /= ol;
    const vy = 7 + rnd() * 4;
    const flight = (2 * vy) / 9.81;
    const clear = this.cls.hull.beam / 2 + Math.abs(lx) + piece.userData.size + 12;
    const out = (clear / flight) * (1 + rnd() * 0.4);
    tossed.add(piece, world, {
      vx: Math.sin(h) * v + ox * out, vy, vz: Math.cos(h) * v + oz * out,
      spin: (rnd() < 0.5 ? -1 : 1) * (0.5 + rnd() * 0.7),
      axis: new THREE.Vector3(-oz, (rnd() - 0.5) * 0.4, ox),
      sink: 2.4, own: true,
    });
  }

  /**
   * Taken apart by an atomic burst at (bx, bz) in the world: not a burnt-out
   * hull but pieces -- her length broken into three, four or five, each
   * thrown away from the burst, rolled over and going down on its own, and
   * every gun on her torn off and scattered. See Rupture's shatter.
   */
  shatter(bx, bz, force = 0) {
    if (this.rupture || this.severed || !this.group.parent) return false;
    this.rupture = new Rupture(this, 0, 0, {
      v: this.speedNow || 0, h: this.group.rotation.y,
    }, { shatter: { x: bx, z: bz, force, deck: freeboardOf(this.cls) } });
    return true;
  }

  /** Every mounting the battle says has gone through her deck: `dn` off the wire. */
  setFallen(dn) {
    if (!dn || !dn.length) return;
    for (const key of dn) {
      const c = key.indexOf(':');
      this.dropMount(key.slice(0, c), Number(key.slice(c + 1)));
    }
  }

  /**
   * Her magazine goes, and the turret over it goes with it.
   *
   * The one thing that does take a mounting off a ship, because it is the one
   * thing that ever did: the charges under it let go and the whole turret --
   * a thousand tons of it on a battleship -- is lifted off its roller path and
   * thrown clear. It is not hidden, it is put into the air with everything
   * else, and it comes down in the sea.
   *
   * `z0` and `z1` are the length of her that has gone, in her own frame.
   */
  blowOut(z0, z1) {
    const mid = (z0 + z1) / 2;
    // The mountings standing on it go first, before the plating and the deck
    // fittings: they are the biggest things on that piece of her and the
    // wreckage batch has room for a few of them, so they get it rather than
    // the ready-use lockers.
    const standing = [];
    for (const o of this.group.children) {
      if (!o.userData.dynamic && !o.userData.mounting) continue;
      if (o.userData.gone) continue;
      if (o.position.z < z0 || o.position.z > z1) continue;
      standing.push(o);
    }
    let thrown = 0;
    for (const o of standing) {
      // A gun goes up whole, on its own magazine.
      const kind = this.turrets.includes(o) ? 'main' : this.secMounts.includes(o) ? 'sec' : this.aaMounts.includes(o) ? 'aa' : null;
      if (kind && !this.rupture && this.tossMount(kind, this.mountList(kind).indexOf(o), 'mag', 0, 0, Math.floor(Math.random() * 1e6), 0.7)) { thrown++; continue; }
      const was = this.wreck ? this.wreck.live.length : 0;
      const cut = this.wreck ? mountToWreck(o) : null;
      // Straight up and a little outboard, which is where they went.
      if (cut) {
        this.wreck.add(cut, this.group,
          (this.speedNow || 0) * Math.sin(this.group.rotation.y),
          (this.speedNow || 0) * Math.cos(this.group.rotation.y));
      }
      if (!this.wreck || this.wreck.live.length === was) {
        // Nowhere to throw it -- no batch, or no room left in it. Then it
        // stays where it stood, burnt out. Nothing on this ship is ever taken
        // away by being made invisible.
        this.wreckMount(o);
        continue;
      }
      o.visible = false;
      o.userData.gone = true;
      o.userData.laid = false;
      thrown++;
    }
    // Then the plating over it, and everything bolted to it.
    this.plating.strip(z0, z1);
    this.shed(this.fittings.shedSection(z0, z1));
    return { mid, thrown };
  }

  /**
   * Her magazine goes and takes her apart with it: the length of her over it
   * thrown up out of the sea, the turrets on it higher still, and her two
   * ends left to go down on their own. `zc` is the middle of the magazine in
   * her own frame and `tons` what was in it. See rupture.js.
   *
   * Returns false when she cannot be blown apart -- she is already in pieces
   * -- and the caller falls back to opening up the length of her that went.
   */
  blowApart(zc, tons) {
    if (this.rupture || this.severed) return false;
    this.rupture = new Rupture(this, zc, tons, {
      v: this.speedNow || 0, h: this.group.rotation.y,
    });
    return true;
  }

  /** Once a frame, after she is posed. The splashes what was thrown made. */
  stepRupture(dt) {
    if (this.settling && this.settling.length) this.settle(dt);
    if (this.fall) this.fall.step(dt);
    // Work on her held over from a frame that had enough to do: one a frame.
    if (this.jobs && this.jobs.length) {
      const job = this.jobs.shift();
      if (!this.rupture) job();
    }
    // Her claws in her, and the cracks running.
    if (this.clawTears && this.clawTears.length) {
      this.clawTears = this.clawTears.filter((c) => {
        if (this.rupture || c.step(dt)) return true;
        c.dispose();
        return false;
      });
    }
    // Guns her claws are dragging out of her, which go when the piece does.
    if (this.clawQueue && this.clawQueue.length) {
      for (const c of this.clawQueue) c.t -= dt;
      const due = this.clawQueue.filter((c) => c.t <= 0);
      this.clawQueue = this.clawQueue.filter((c) => c.t > 0);
      for (const c of due) this.tossMount(...c.args);
    }
    // Whatever was standing on something that has come off her drops.
    if (this.fittings && this.fittings.lost && this.fittings.lost.length && !this.rupture) {
      this.shed(this.fittings.unsupported());
    }
    const a = this.rupture ? this.rupture.step(dt) : null;
    const ocean = this.ocean;
    const b = this.tossed ? this.tossed.step(dt, ocean && ocean.heightAt ? (x, z) => ocean.heightAt(x, z) : null,
      this.wreck && this.wreck.groundAt) : null;
    return a && b ? a.concat(b) : a || b;
  }

  /**
   * How she is floating, and how she goes down.
   *
   * `fl` is what the wire carries: how much deeper the water in her has put
   * her, how far over she is lying, and how far down by the head or the stern.
   * Three numbers, and they are the whole of it -- there is no canned sinking
   * here to play. A ship with her forward magazine open goes down by the bow;
   * one with two torpedoes in the same side rolls over; one flooded evenly
   * settles upright. It is the same code in all three cases.
   */
  setFloating(fl, dt = 0) {
    if (!fl) return;
    // Eased toward what the battle says, never stepped onto it: a list that
    // jumps a degree when a compartment floods is a ship jerking, not a ship
    // going over. A short lag -- a third of a second -- and no overshoot.
    const k = dt > 0 ? 1 - Math.exp(-dt / 0.35) : 1;
    const ease = (was, to) => (Number.isFinite(was) ? was + (to - was) * k : to);
    this.sinkY = ease(this.sinkY, fl[0] || 0);
    this.heelBy = ease(this.heelBy, fl[1] || 0);
    this.trimBy = ease(this.trimBy, fl[2] || 0);
    // And how far she is leaning out of a turn, on top of any list.
    this.leanBy = fl[3] || 0;
    // And how far a wave off a near miss is rolling her (see waterBlow).
    this.rockBy = fl[4] || 0;
  }

  /**
   * She has gone. From here she is under her own weight of water.
   *
   * The attitude she is in when she stops floating is the attitude she goes
   * down in, and it goes on developing: the end that is heavy goes first, the
   * list she has runs on over, and she gathers way downwards as the last of
   * the air goes out of her.
   */
  founder(ev = {}) {
    if (this.going) return;
    // From exactly where she is. The battle has been settling her, listing
    // her and trimming her for as long as she took to go (see stepSinking in
    // sim.js): the picture of her last few metres carries on from that, it
    // does not start a sinking of its own from level.
    const heel = -this.group.rotation.z;
    const trim = this.group.rotation.x;
    const down0 = Math.max(0, -this.group.position.y);
    // What she is going down as. Both come off the wire and both came out of
    // the fight: `wrecked` is how much of her structure has been shot out of
    // her, nought to one, and `water` is how full of sea her compartments are.
    const wrecked = clamp(ev.wrecked != null ? ev.wrecked : 0.4, 0, 1);
    const water = clamp(ev.water != null ? ev.water : 0.5, 0, 1);
    // Over on her beam ends when she stopped floating. She is not going to
    // settle with a list on: she is going to keep rolling, and finish upside
    // down. Half the ships that did that floated bottom-up for hours.
    const capsizing = !!ev.capsize || Math.abs(heel) > 1.0;
    this.going = {
      t: 0,
      heel,
      trim,
      broke: ev.broke != null ? ev.broke : null,
      wrecked,
      capsizing,
      // How fast she goes down, in metres a second, and how fast that rate
      // itself grows.
      //
      // A ship does not sink at a rate somebody picked: she sinks as fast as
      // the sea can get into her, and that is entirely a matter of how much of
      // her is open to it. A hull shot to pieces from end to end has nothing
      // left holding air and is gone inside a minute; one that has settled
      // through a single hole with the rest of her sound takes ten times as
      // long about it, and there is a long while when only her deck edge is
      // awash. This used to be one curve, and every ship in the game went down
      // at the same speed however she had been fought.
      //
      // A ship rolling over is the exception: she goes over first and down
      // afterwards, because the air trapped under her is still holding her up.
      // The battle says how fast, when it knows: the same rate it was
      // settling her at.
      rate: ev.rate != null ? Math.max(0.08, ev.rate)
        : (0.10 + wrecked * 1.45 + water * 0.40) * (capsizing ? 0.35 : 1),
      accel: ev.rate != null ? 0.0015 : (0.015 + wrecked * 0.24) * (capsizing ? 0.55 : 1),
      // The battle sank her this far, and how she was lying is how she goes
      // the rest of the way: nothing is added to it here.
      follow: ev.rate != null,
      down: down0,
      // How far down the bottom lets her go, where there is a bottom: a ship
      // lost inshore settles on it with her upperworks out of the sea.
      floor: Number.isFinite(ev.floor) ? Math.max(down0, ev.floor) : Infinity,
      rest: null,
      roll: 0,
      // Still alight when she went. The sea reaches the fire before the fire
      // is put out by it, and what the fire has been sitting next to for the
      // last ten minutes is her magazines. The fuse is deliberately not the
      // same twice.
      fuse: 2.5 + Math.random() * 8,
      blown: false,
      // The clock on her oil. See stepFounder.
      oil: 0.4,
    };
    if (this.going.broke != null && !this.rupture) this.breakHer(this.going.broke, true);
  }

  /**
   * Her back goes, and she is two pieces, torn apart at `at` (-1 stern .. 1
   * stem): the end of her that was up in the air falls back into the sea, and
   * the other goes on down. See rupture.js. `late` when she parted before
   * anybody here was watching.
   */
  breakHer(at, late = false) {
    if (this.rupture || !this.group.parent || this.cls.monster) return false;
    this.rupture = new Rupture(this, 0, 0, undefined, { snap: at * this.cls.hull.length / 2, late });
    return true;
  }

  /**
   * A point of her own frame, out in the world on whichever piece of her it is
   * now: her pieces lie each its own way once she has come apart. False where
   * there is nothing of her left to stand it on, or it is under the sea.
   */
  onHer(v) {
    const p = this.rupture ? this.rupture.pieceAt(v.z) : this.group;
    if (!p) return false;
    if (p === this.group) p.updateMatrix();
    v.applyMatrix4(p === this.group ? p.matrix : p.matrixWorld);
    return v.y > -0.5;
  }

  /**
   * A piece of her has been cut off: by another ship's stem through her side,
   * or her own bow torn away against something stronger. See cutHer in sim.js.
   *
   * `at` is the station she parted at (-1 stern .. 1 stem) and `keep` the side
   * of it that is still her. From here she is drawn torn open at the break,
   * her insides in section, and the piece that went is let go into the sea
   * beside her with `motion` -- { v, h }, the way she had on her -- to drift
   * off and go down on its own. Without `motion` she parted before anybody
   * here was watching, and the piece is long gone.
   */
  cutHer(at, keep, motion = null) {
    if (this.severed || this.rupture) return null;
    const z = at * this.cls.hull.length / 2;
    this.severed = new Severance(this, z, keep, motion);
    return this.severed;
  }

  /**
   * Once a frame, after she is posed: the tear follows her and the piece that
   * went drifts and settles. Returns where its broken end is, or null.
   */
  stepCut(dt, others = null) {
    return this.severed ? this.severed.step(dt, others && others.values()) : null;
  }

  /**
   * A collision has opened her plating, at a point in her own frame -- a stem
   * crumpled back on itself, a gash along her side. The plating goes where it
   * went, and what is behind it is her inside.
   */
  stove(x, y, z, r, seed = 0, what = null) {
    if (!this.plating || this.rupture) return 0;
    this.remember(['stove', [x, y, z, r, seed, what]]);
    if (this.fall) this.fall.before();
    const half = this.cls.hull.length / 2;
    // Her own stem driven into something: her bow (or her stern, going
    // astern) crushed back on itself, concertina'd, twisted and dropped.
    if (this.crumple && (what === 'smash' || what === 'dent') && Math.abs(z) > half * 0.55) {
      const went = this.crumple.crush(Math.sign(z), Math.min(half * 0.2, Math.max(0.6, r * 1.2)), seed);
      if (went > 0) {
        this.opened(x, y, z, r);
        if (this.fall) this.fall.poke(x, y, z, r * 1.5);
        return went;
      }
    }
    // The plate round where she was struck stoved in and creased.
    const near = this.plating.nearest(x, y, z, Math.max(7, r * 3));
    const thick = near ? this.plateAt(near[1], near[2], near[4]) : 0.02;
    // Her side driven in and torn open: not cut away, but split into tongues
    // of her own plate from where she was struck, bent in and hanging.
    const went = near && this.crumple ? this.crumple.blow([near[0], near[1], near[2]], [near[3], near[4], near[5]], r * 1.1, {
      thick: Math.min(thick, 0.1), seed: seed + 3, power: 1.15, depth: r * 0.65,
      limit: Math.max(1, this.cls.hull.beam * 0.3), soot: 0.2,
    }) : 0;
    if (went > 0) this.opened(x, y, z, r);
    if (this.fall) this.fall.poke(x, y, z, r * 1.5);
    return went;
  }

  /**
   * She has a hole in her at a point in her own frame, `r` across: line the
   * inside of her plating so the hole shows her inside rather than the sea
   * through the other side (see lineInside).
   */
  opened(x, y, z, r, n = null) {
    if (this.plating) lineInside(this.plating.parts, this.holes ? this.holes.U : null);
  }

  /** A collision too light to open her: her plating scraped for `len` metres. */
  scrapeAt(x, y, z, len, w, seed = 0) {
    if (!this.plating) return 0;
    return this.plating.scratch(x, y, z, len, w, seed);
  }

  /**
   * One step of going down. Returns false once there is nothing left to draw.
   *
   * Everything in here follows from the three things the founder was handed --
   * how she was lying, how much of her had been shot away, and how much water
   * was in her -- plus one thing read live off the wire every frame, which is
   * whether she is still burning. Nothing is scripted and nothing is timed:
   * two ships never go down the same way because no two were fought the same
   * way. What comes out of it goes into `throes`, which the battle drains and
   * turns into noise, splash and wreckage; see game.js.
   */
  stepFounder(dt) {
    const g = this.going;
    if (!g) return true;
    g.t += dt;
    const k = g.t;
    const len = this.cls.hull.length;
    const half = len / 2;
    // She goes at the rate her damage set, and gathers way downwards as the
    // last of the air comes out of her.
    g.down += (g.rate + g.accel * k) * dt;
    if (g.down >= g.floor) {
      // On the bottom. She stops where she is and lies as she was lying when
      // she touched: nothing more to go down, and nothing to roll her further.
      g.down = g.floor;
      if (!g.rest) g.rest = { trim: this.group.rotation.x, heel: -this.group.rotation.z };
    }
    const down = g.down;

    // How far over. A ship that still has some stability left settles with the
    // list she had and works a little further over as she goes; one that has
    // lost it keeps going, past her beam ends, and finishes bottom up.
    let heel;
    if (g.follow) {
      heel = g.heel;
    } else if (g.capsizing) {
      g.roll = Math.min(1, g.roll + dt * 0.055);
      const e = g.roll * g.roll * (3 - 2 * g.roll);
      const over = Math.PI - Math.abs(g.heel);
      heel = g.heel + Math.sign(g.heel || 1) * over * e;
    } else {
      heel = g.heel + Math.sign(g.heel || 1) * Math.min(1.1, k * 0.06);
    }
    // And how far down by the head or the stern. The flooded end goes on
    // getting heavier as the sea works aft through her, so the trim runs away:
    // a ship that went down by the bow ends up standing on it.
    // -- until, past thirty-five degrees, her back goes (see SNAP).
    let trim = g.follow ? g.trim : g.trim + Math.sign(g.trim || 0.2)
      * Math.min(1.35, k * 0.05 * (1 + g.wrecked * 0.8));
    if (Math.abs(trim) > SNAP) {
      trim = Math.sign(trim) * SNAP;
      this.group.rotation.x = trim;
      if (!this.rupture) this.breakHer(-0.25 * Math.sign(trim));
    }

    // She does not blow up because she was burning: that comes from the
    // battle, and reaches her as an event.

    // Her oil.
    //
    // Every bunker she has left is being opened by the sea as she goes down,
    // and fuel oil is lighter than water: it comes straight up behind her.
    // Hardest while she is actually going and then a long seep out of the
    // wreck, which is why the water over a sinking is still black an hour
    // later. Burning, if she was.
    // And what was lying about her decks and will float, coming up as she goes
    // from under it: most of it as the sea closes over her.
    if (!g.rest && down > this.cls.hull.draft * 0.6 && (g.flotsam = (g.flotsam ?? 0) + dt) > 1.2 && (g.strewn = g.strewn || 0) < 7) {
      g.flotsam = 0;
      g.strewn++;
      this.throes.push({ kind: 'flotsam', n: Math.min(12, 3 + Math.round(len * 0.03)) });
    }
    g.oil -= dt;
    if (g.oil <= 0) {
      g.oil = 1.1;
      const gush = Math.max(0.12, 1 - k / 45);
      this.throes.push({
        kind: 'oil',
        volume: len * len * 0.0075 * (0.35 + g.wrecked) * gush,
        burning: (this.burning || 0) > 0.28,
      });
    }

    // Her own frame goes on settling as one ship would, broken or not: the
    // pieces of her are laid off it (see Rupture.step).
    this.group.position.y = -down;
    this.group.rotation.x = g.rest ? g.rest.trim : trim;
    this.group.rotation.z = -(g.rest ? g.rest.heel : heel);
    // Gone when the highest part of her is well under -- and a wreck on the
    // bottom in shallow water is never that: she stays, for as long as the
    // battle does.
    return g.rest ? true : down < this.cls.hull.length * 0.5 + 20;
  }

  /**
   * A shell got through, here. Take the plating it went through with it.
   *
   * The point is in the world -- it is where the round actually burst -- and
   * it is put into her own frame through her matrix, so her heel, her trim
   * and how deep she is sitting are all already in it. A hit that opens her
   * below the waterline opens her below the waterline, and stays there.
   *
   * Returns how much plating went, so the caller can tell a hit that opened
   * her up from one that burst against something already blown away.
   */
  punch(wx, wy, wz, r, soft = 0.55, power = 0, how = 'in') {
    if (!this.plating || this.rupture) return 0;
    const p = TMP.set(wx, wy, wz);
    this.group.updateMatrixWorld(true);
    this.group.worldToLocal(p);
    let px = p.x, py = p.y, pz = p.z;
    this.remember(['punch', [px, py, pz, r, soft, power, how]]);
    // Her side as she is drawn, abreast of where it went off.
    const side = this.sidePlate(px, py, pz);
    if (side) [px, py, pz] = side;
    if (this.fall) this.fall.before();
    const near = this.plating.nearest(px, py, pz, Math.max(7, r * 3));
    if (!near) return 0;
    const out = how === 'out';
    const thick = this.plateAt(near[1], near[2], near[4]);
    // Her side driven in, rucked up, torn from the middle and laid back in
    // tongues: every scrap of it still hers and still fast to her.
    const went = this.crumple ? this.crumple.blow([px, py, pz], [near[3], near[4], near[5]], r, {
      out, thick: Math.min(thick, 0.1), seed: seedAt(px, py, pz), power: 1 + Math.min(1, power * 0.1),
      depth: r * 0.6, limit: Math.max(1, this.cls.hull.beam * 0.3), soot: 0.45,
    }) : 0;
    if (went > 0) {
      this.opened(px, py, pz, r);
      if (this.fall) this.fall.poke(px, py, pz, r);
      return went;
    }
    // A device that has lost its graphics once has no marks made on her
    // plating (see gpusafe.js): there the plate is only taken out.
    if (!GPU.marks) {
      const cut = this.plating.punch(px, py, pz, r, soft);
      if (cut > 0) this.opened(px, py, pz, r);
      return cut;
    }
    return went;
  }

  /** Down, in her own frame: her heel and her trim, for steel hanging off her. */
  localDown() {
    const q = this.group.getWorldQuaternion(new THREE.Quaternion()).invert();
    const d = new THREE.Vector3(0, -1, 0).applyQuaternion(q);
    return [d.x, d.y, d.z];
  }

  /**
   * The deck or roof of her under a point in her own frame, for something
   * loose to land on and slide along: [y, nx, ny, nz], or null over the side
   * or over a hole. See Plating.floorUnder.
   */
  surfaceUnder(x, y, z, above = 0.5) {
    if (!this.plating || this.rupture) return null;
    const f = this.plating.floorUnder(x, y, z, above);
    if (!f || !this.holes) return f;
    // A hole cut in her shaders is not in her triangles: nothing lies on it.
    for (const h of this.holes.list) {
      if (Math.abs(h[5]) < 0.5) continue;
      const r = h[3];
      if (Math.abs(h[1] - f[0]) > r + 0.5) continue;
      if ((h[0] - x) * (h[0] - x) + (h[2] - z) * (h[2] - z) < r * r) return null;
    }
    return f;
  }

  /**
   * Everything that was standing on a piece of her that has just gone: a
   * locker, a boat, a light, a rail, whose foot was on the plating the hole
   * took. It is not thrown -- nothing hit it -- it simply drops, over the side
   * or down through the hole, under its own weight (see wreckage.js).
   */
  dropUnsupported(x, y, z, r) {
    if (this.rupture) return;
    // Plating the holes have cut loose from the rest of her.
    let fell = this.plating ? this.plating.islands(x, y, z, r) : [];
    if (!fell.length) fell = null;
    const F = this.fittings;
    if (!F || !F.pieces) { if (fell) this.shed(fell); return; }
    for (let b = Math.round((z - r) / 8) - 1; b <= Math.round((z + r) / 8) + 1; b++) {
      for (const piece of F.buckets.get(b) || []) {
        if (!piece.on || !piece.fitting) continue;
        const foot = piece.cy - piece.r;
        if (Math.hypot(piece.cx - x, piece.cz - z) > r + piece.r * 0.35) continue;
        if (foot < y - r * 0.9 || foot > y + r * 0.6) continue;
        const cut = F.shed(piece, piece.cx, piece.cy + 1, piece.cz, 0);
        cut.drop = true;
        (fell || (fell = [])).push(cut);
      }
    }
    if (fell) this.shed(fell);
  }

  /**
   * What a round did to her, where it struck, as the simulation called it:
   * a hole for one that got in, and a mark for one that did not.
   *
   *   ricochet   a gouge where it skidded along her. No damage, no hole.
   *   shatter    a dent where it broke up, and the scrapes of its pieces.
   *   overpen    clean through: a hole its own size, and the plating dished
   *              in round it.
   *   pen        a hole where it burst, about its own bore across.
   *   citadel    a great ragged opening, many times its bore.
   *   he         a high-explosive shell that beat the plate: a hole for a
   *              heavy one, a dent for a light one.
   *   splash     one that did not: a dent and its paint scraped off.
   *
   * A hole is a hole and only a hole -- no ring of soot, no torn collar, no
   * wreckage thrown out of it.
   */
  hitMark(ev) {
    // Blown apart, she is drawn as her wreck (see rupture.js), and her own
    // model is not there to be marked or to shed anything.
    if (!this.plating || this.rupture) return;
    const bore = (ev.cal || 152) / 1000;
    // Where it struck in her own frame: given (`at`, a hit kept for a ship
    // that was not drawn when it landed, see remember), or off the world.
    let x, y, z;
    if (Array.isArray(ev.at)) [x, y, z] = ev.at;
    else {
      const p = TMP.set(ev.x, ev.y ?? 8, ev.z);
      this.group.worldToLocal(p);
      x = p.x; y = p.y; z = p.z;
    }
    // Kept, so a model of her built again (sighted again, or her own model
    // in for her stand-in) carries every mark she had.
    this.remember(['hit', { ...ev, at: [x, y, z] }]);
    // The shell's way in her own frame, for which way a gouge runs.
    const v = ev.lv ? new THREE.Vector3(ev.lv[0], ev.lv[1], ev.lv[2]) : null;
    const dir = v && v.lengthSq() > 1 ? [v.x, v.y, v.z] : null;
    const seed = ((Math.round(x * 7) * 73856093) ^ (Math.round(z * 7) * 19349663)) >>> 0;
    this.quiet = (this.quiet || 0) + 1;
    try { this.hitMarkAt(ev, x, y, z, dir, bore, seed); } finally { this.quiet--; }
  }

  hitMarkAt(ev, x, y, z, dir, bore, seed) {
    // Where it struck her as she is drawn: the first steel on its way in.
    // The battle's point is on a box round her, metres off her plating.
    let on = this.plateOnPath(x, y, z, dir, bore);
    // A round whose way in met one of her mountings before any of her
    // plating struck that. The mounting shows it by its own damaged look,
    // off the wire, and nothing is cut under it, where it would not be seen.
    // One that hurt her is seen on the deck beside it.
    const m = this.mountHit(x, y, z, dir, on);
    if (m) {
      if (ev.kind === 'ricochet' || ev.kind === 'shatter') return;
      on = this.besideMount(m, dir) || this.sidePlate(x, y, z, dir);
      if (!on) return;
    }
    if (on) [x, y, z] = on;
    // The plate it came in through, as thick as it is: the first of the
    // layers the battle walked it through.
    const thick = Array.isArray(ev.pl) && ev.pl[0] ? (ev.pl[0][1] || 0) / 1000 : null;
    // (Left off on a device that has lost its graphics: see gpusafe.js.)
    const mark = GPU.marks ? (k) => this.plating.mark(x, y, z, k, dir, bore, seed, on) : () => {};
    switch (ev.kind) {
      case 'ricochet':
      case 'shatter':
        mark(ev.kind);
        if (ev.kind === 'shatter') this.dentPlate(on, Math.max(0.7, bore * 3), seed);
        return;
      case 'splash':
        // Burst on her without getting in: the plate stove in under it.
        mark('dent');
        this.dentPlate(on, Math.max(0.9, bore * 6), seed);
        return;
      case 'overpen':
        mark('dent');
        this.holeAt(x, y, z, Math.max(0.7, bore * 1.6), dir, thick, 'in', 1, on);
        return;
      case 'he':
        // It beat the plate and did its damage: a hole, however light the
        // shell. A dent for a five-inch round that had wrecked what was
        // behind the plate read as nothing having happened.
        this.holeAt(x, y, z, bore >= 0.2 ? Math.max(1, holeRadius('he', ev.cal) * 0.55)
          : Math.max(0.75, holeRadius('he', ev.cal) * 0.55), dir, thick, 'in', 1, on);
        return;
      case 'pen':
        // No smaller than reads as a hole on plating cut as coarsely as hers:
        // a five-inch shell's own bore takes out a sliver and looks like a
        // crack in the paint.
        this.holeAt(x, y, z, Math.max(1, holeRadius('pen', ev.cal) * 1.3), dir, thick, 'in', 1, on);
        return;
      case 'citadel': {
        // The worst a shell can do short of her magazine: a big ragged
        // opening, longer one way than the other.
        const r = Math.max(2.2, holeRadius('citadel', ev.cal) * 0.6);
        this.holeAt(x, y, z, r, dir, thick, 'in', 1, on);
        return;
      }
      default:
    }
  }

  /**
   * A hole at a point in her own frame, and whatever was standing on it falls.
   *
   * `dir` is the way the shell was going, in her frame, and `thick` the plate
   * it went through in metres -- off her armour where the battle did not say.
   */
  holeAt(x, y, z, r, dir = null, thick = null, how = 'in', power = 1, on = null) {
    if (!this.plating || this.rupture) return 0;
    this.remember(['hole', [x, y, z, r, dir, thick, how, power, on]]);
    // On what is seen of her there: a burst from above (a bomb, a magazine
    // on her deck) on the topmost deck or roof over the point -- a carrier's
    // flight deck, the top of a deckhouse -- not on whatever lies under it.
    if (!on && how === 'out') on = this.plateFromAbove(x, y, z, r);
    if (on) {
      on = this.clearOfHoles(on, r);
      [x, y, z] = on;
      if (on.r) r = on.r;
    }
    // On her plating, not in the air beside it: the hit is reported off the
    // battle's box of her, and her real side can be a metre or two inboard
    // -- or, on a fine-ended hull or high in her upperworks, a good deal
    // more. Wherever it is, it goes on the nearest steel of hers.
    const near = on || this.plating.nearest(x, y, z, Math.max(6, r * 2.5))
      || this.plating.nearest(x, y, z, Math.max(20, r * 6));
    if (!near) return 0;
    let [cx, cy, cz, nx, ny, nz] = near;
    // Facing out of her: against the shell, or failing that up off a deck
    // and outboard off a side.
    const facing = dir ? -(nx * dir[0] + ny * dir[1] + nz * dir[2])
      : Math.abs(ny) > 0.6 ? ny : nx * cx;
    if (facing < 0) { nx = -nx; ny = -ny; nz = -nz; }
    // Where it struck on that plate, not the middle of the nearest piece of
    // it, which on a long strip of side can be a metre away.
    const off = (x - cx) * nx + (y - cy) * ny + (z - cz) * nz;
    cx = x - nx * off; cy = y - ny * off; cz = z - nz * off;
    if (thick == null) thick = this.plateAt(cy, cz, ny);
    if (this.fall) this.fall.before();
    const out = how === 'out';
    const seed = seedAt(cx, cy, cz);
    // Her plate holed and torn open: driven in by a round that came in from
    // outside, blown up and out by a burst under it, and laid back in tongues
    // of itself. All of it hers, and all of it still fast to her.
    // Nothing there with a face to bend (a rod, a bracket): it is marked, and
    // that is where she was hit.
    const miss = () => {
      this.plating.mark(cx, cy, cz, 'dent', dir, Math.max(0.2, r / 5), seed, [cx, cy, cz, nx, ny, nz]);
      if (this.holes) this.holes.open(cx, cy, cz, r, nx, ny, nz, thick);
    };
    const went = this.crumple ? this.crumple.blow([cx, cy, cz], [nx, ny, nz], r, {
      miss, out, thick: Math.min(thick, 0.12), seed, power: clamp(0.85 + power * 0.15, 0.85, 1.4),
      depth: r * (out ? 0.55 : 0.5), way: dir, soot: out ? 0.7 : 0.5,
      limit: Math.max(0.8, this.cls.hull.beam * 0.25),
    }) : 0;
    if (!went && !GPU.marks) this.plating.punch(cx, cy, cz, r, 0.45);
    else if (!this.crumple) miss();
    this.opened(cx, cy, cz, r, [nx, ny, nz]);
    if (this.fall) this.fall.poke(cx, cy, cz, r);
    return 1;
  }

  /** `punch` at a point in her own frame. */
  punchLocal(x, y, z, r, soft = 0.55, power = 0, how = 'in') {
    if (!this.plating || this.rupture) return 0;
    const p = this.group.localToWorld(new THREE.Vector3(x, y, z));
    return this.punch(p.x, p.y, p.z, r, soft, power, how);
  }

  /**
   * A burst on her that did not get through the plate it went off on (a
   * bomb stopped by her armoured deck): the plate dished up and out round
   * it, and scraped, at a point in her own frame. No hole.
   */
  dishAt(x, y, z, r) {
    if (!this.plating || this.rupture) return 0;
    this.remember(['dish', [x, y, z, r]]);
    if (this.fall) this.fall.before();
    const near = this.plateFromAbove(x, y, z, r)
      || this.plating.nearest(x, y, z, Math.max(20, r * 6));
    if (!near) return 0;
    const [cx, cy, cz] = near;
    let [nx, ny, nz] = [near[3], near[4], near[5]];
    if ((Math.abs(ny) > 0.6 ? ny : nx * cx) < 0) { nx = -nx; ny = -ny; nz = -nz; }
    const seed = seedAt(cx, cy, cz);
    this.dentPlate([cx, cy, cz, nx, ny, nz], Math.max(1.5, r * 1.6), seed);
    if (GPU.marks) this.plating.mark(cx, cy, cz, 'dent', null, Math.max(0.3, r / 4), seed, [cx, cy, cz, nx, ny, nz]);
    if (this.fall) this.fall.poke(cx, cy, cz, r);
    return 1;
  }

  /**
   * Kept for her: what has been done to her, so a model of her built again
   * -- she went out of sight and came back, or her own model came in for
   * the stand-in she was drawn as -- is put back as she was (see replay).
   * Only what is done to her from outside; what that does in turn (the
   * holes a hit makes) is not kept twice.
   */
  remember(entry) {
    if (this.quiet || !this.log) return;
    this.log.push(entry);
    this.log.made = (this.log.made || 0) + 1;
    if (this.log.length > DAMAGE_LOG_MAX) this.log.shift();
  }

  /**
   * Out of sight, and put by as she is till she is sighted again (see
   * BattleScene.park): her wake is let go, and nothing of hers carries on from
   * where she was last seen.
   */
  putBy() {
    this.group.visible = false;
    this.wake.pts = [];
    this.wake.mesh.visible = false;
    this.lamps?.set(null, 10, null);
    // (What was thrown off her is in the scene's own frame, and she steps it.)
    if (this.tossed) { this.tossed.dispose(); this.tossed = null; }
    this.log && (this.known = this.log.made || 0);
  }

  /** Sighted again: on the water where she is now, and what was done to her out of sight put on her. */
  bringOut() {
    this.group.visible = true;
    if (this.known === undefined) return;      // (built ahead, and never yet seen)
    const log = this.log || [], since = Math.min(log.length, (log.made || 0) - this.known);
    if (since > 0) this.replayQ = (this.replayQ || []).concat(log.slice(log.length - since));
    this.known = undefined;
    this.sea = new Seakeeping(this.cls.hull);
    this.spray = null;
    // Her guns are found laid where they are, not swinging round to it.
    for (const t of this.turrets) if (t && t.userData.lay) t.userData.lay.seen = undefined;
  }

  /** Her plating off the graphics card: she is not coming back (see BattleScene.letGoOf). */
  letGo() {
    const P = this.plating;
    for (const part of [...P.parts, ...(P.within || [])]) part.mesh.geometry.dispose();
    if (P.cut) P.cut.mesh.geometry.dispose();
    this.empty();
  }

  /**
   * Nothing left on her. What was worked out about a class when the first of
   * her was built is kept for good, and on a carrier it knows that first
   * ship's deck: a whole ship, and the battle she was in, with it.
   */
  empty() {
    this.group.clear();
    this.group.userData.surfaceUnder = null;
  }

  /** One kept mark put back on her, as it was first made. */
  /**
   * What a hit about to be drawn will ask of her plating, laid out beforehand
   * a stretch at a time till `until`: true once there is nothing left of it to
   * do. Found all at once, the plate a shell met was the longest frame of a
   * battle on a big ship.
   */
  ready(entry, until) {
    const P = this.plating;
    if (!P || this.rupture) return true;
    if (!this.readying || this.readying.entry !== entry) {
      const [k, a] = entry;
      let z0 = NaN, z1 = NaN;
      if (k === 'hit') {
        const v = a.lv, l = v ? Math.hypot(v[0], v[1], v[2]) : 0;
        const z = Array.isArray(a.at) ? a.at[2] : NaN, d = l > 1 ? v[2] / l : 0;
        z0 = z - d * 70; z1 = z + d * (this.cls.hull.beam * 1.8 + 12);
      } else if (k === 'torp') z0 = z1 = a[1];
      else if (k !== 'stove') z0 = z1 = a[2];
      const due = () => performance.now() >= this.readying.until;
      this.readying = { entry, until, it: Number.isFinite(z0 + z1) ? P.layOut(Math.min(z0, z1) - 1, Math.max(z0, z1) + 1, due, 1) : null };
    }
    const r = this.readying;
    r.until = until;
    return !r.it || !!r.it.next().done;
  }

  replayOne(entry) {
    this.readying = null;
    const [k, a] = entry;
    this.quiet = (this.quiet || 0) + 1;
    try {
      if (k === 'hit') this.hitMark(a);
      else if (k === 'hole') this.holeAt(...a);
      else if (k === 'punch') this.punchLocal(...a);
      else if (k === 'dish') this.dishAt(...a);
      else if (k === 'torp') this.torpMark(...a);
      else if (k === 'stove') this.stove(...a);
    } catch (e) {
      console.warn('Steel Currents: putting her damage back', e);
    } finally { this.quiet--; }
  }

  /**
   * The plate at `on` stove in, `r` metres across the middle of it, by
   * something that did not get through: deep enough to be seen whatever
   * armour is behind it, since it did her harm.
   */
  dentPlate(on, r, seed) {
    if (!on || !this.crumple || !GPU.marks) return;
    if (this.fall) this.fall.before();
    const R = Math.max(1.2, r);
    this.crumple.blow(on.slice(0, 3), on.slice(3, 6), R, { thick: 0.02, seed, depth: R * 0.32, zone: R * 1.9, arms: 0, soot: 0.45, inside: false });
  }

  /**
   * The first of what a line meets that is a plate and not a rail, a wire or
   * the edge of something: her plating is there round the point as well.
   * [x, y, z, nx, ny, nz], or null.
   */
  firstPlate(x, y, z, d, far, r) {
    const P = this.plating;
    const met = P.along(x, y, z, d[0], d[1], d[2], far);
    if (!met.length) return null;
    // Four more lines round it, a little way off.
    const s = Math.min(0.9, Math.max(0.35, r * 0.5));
    const a = Math.abs(d[1]) < 0.9 ? [d[2], 0, -d[0]] : [1, 0, 0];
    const k = a[0] * d[0] + a[1] * d[1] + a[2] * d[2];
    for (let i = 0; i < 3; i++) a[i] -= d[i] * k;
    const l = Math.hypot(a[0], a[1], a[2]);
    for (let i = 0; i < 3; i++) a[i] /= l;
    const b = [d[1] * a[2] - d[2] * a[1], d[2] * a[0] - d[0] * a[2], d[0] * a[1] - d[1] * a[0]];
    const round = [a, b, a.map((v) => -v), b.map((v) => -v)].map((q) => P.along(
      x + q[0] * s, y + q[1] * s, z + q[2] * s, d[0], d[1], d[2], far));
    let last = -1;
    for (const h of met) {
      if (h[0] - last < 0.02) continue;
      last = h[0];
      const n = [h[4], h[5], h[6]];
      let holds = 0;
      for (const list of round) {
        if (list.some((q) => Math.abs((q[1] - h[1]) * n[0] + (q[2] - h[2]) * n[1] + (q[3] - h[3]) * n[2]) < 0.35
          && Math.hypot(q[1] - h[1], q[2] - h[2], q[3] - h[3]) < 6)) holds++;
      }
      if (holds >= 3) return h.slice(1);
    }
    return null;
  }

  /**
   * The plate a round struck, off the battle's point of her and the way it
   * was going: the first steel of hers on its path, from outside her
   * to right through her. One the path carries clear over
   * her drawn shape (the box is higher and wider than she is) struck her
   * side where it came in.
   */
  plateOnPath(x, y, z, dir, r) {
    if (dir) {
      const l = Math.hypot(dir[0], dir[1], dir[2]);
      const d = [dir[0] / l, dir[1] / l, dir[2] / l];
      // From well outside her: the battle's box of her can be lower than she
      // is (a carrier's flight deck) as well as wider.
      const back = 70;
      const on = this.firstPlate(x - d[0] * back, y - d[1] * back, z - d[2] * back, d,
        back + this.cls.hull.beam * 1.8 + 12, r);
      if (on && this.shows(on)) return on;
    }
    return this.sidePlate(x, y, z, dir) || this.plateFromAbove(x, y, z, r);
  }

  /**
   * Whether a plate can be seen from outside her: out of the water, floating
   * as she is now, and with nothing of hers over it or, failing that, before
   * it. (A round can go in by an open hangar side and strike the far wall.)
   */
  shows(on) {
    if (this.group.localToWorld(TMP.set(on[0], on[1], on[2])).y <= 0.4) return false;
    const [x, y, z, nx, ny, nz] = on;
    const P = this.plating, o = 0.3;
    const clear = (dx, dy, dz) => !P.along(x + nx * o, y + ny * o, z + nz * o, dx, dy, dz, 90).length;
    return (ny > 0.3 && clear(0, 1, 0)) || clear(nx, ny, nz) || clear(Math.sign(x) || 1, 0, 0);
  }

  /**
   * Her side abreast of a point, met from outboard: at that height, and
   * failing any plate there (over her deck, or off the end of her) lower
   * down it and further in from her ends.
   */
  sidePlate(x, y, z, dir = null) {
    const side = Math.sign(dir && Math.abs(dir[0]) > 1e-3 ? -dir[0] : x) || 1;
    const out = this.cls.hull.beam + 8;
    const heights = [Math.max(y, 0.8), this.deckY + 2, this.deckY * 0.7, this.deckY * 0.45]
      .filter((h, i) => i === 0 || h < y + 2);
    if (heights.length === 1) heights.push(this.deckY * 0.45);
    for (let i = 0; i < 12; i++) {
      const zz = z - Math.sign(z) * Math.min(Math.abs(z), i * 2.5);
      for (const h of heights) {
        const on = this.firstPlate(side * out, h, zz, [-side, 0, 0], out, 0.8);
        if (on) return on;
      }
    }
    return null;
  }

  /**
   * The topmost deck or roof of her over a point, which is what a bomb comes
   * down on: a little in toward her middle where the point is over her side,
   * and beside a mounting that stands on it.
   */
  plateFromAbove(x, y, z, r) {
    const top = this.deckY + 90;
    for (let i = 0; i < 14; i++) {
      const xx = x - Math.sign(x) * Math.min(Math.abs(x), i * 0.8);
      const zz = z - Math.sign(z) * Math.min(Math.abs(z), i * 1.2);
      const on = this.firstPlate(xx, top, zz, [0, -1, 0], top + 2, r);
      if (!on || on[4] < 0.35) continue;
      const m = this.mountHit(on[0], on[1], on[2], [0, -1, 0], on);
      if (!m) return on;
      const by = this.besideMount(m, null);
      if (by) return by;
    }
    return null;
  }

  /**
   * The deck beside a mounting that was struck, on the side the round came
   * from: the nearest of it that no mounting stands over.
   */
  besideMount(at, dir) {
    const l = dir ? Math.hypot(dir[0], dir[2]) : 0;
    const first = l > 1e-3 ? Math.atan2(-dir[2], -dir[0]) : Math.atan2(at[2] > 0 ? -1 : 1, 0);
    for (let d = 2; d <= 14; d += 2) {
      for (const a of [0, 0.7, -0.7, 1.5, -1.5, Math.PI]) {
        const x = at[0] + Math.cos(first + a) * d, z = at[2] + Math.sin(first + a) * d;
        const on = this.firstPlate(x, at[1] + 6, z, [0, -1, 0], at[1] + 8, 1);
        if (!on || on[4] < 0.5) continue;
        if (!this.mountHit(on[0], on[1], on[2], [0, -1, 0], on)) return on;
      }
    }
    return null;
  }

  /**
   * A hole laid inside one she has already would change nothing that is
   * seen: it goes at the edge of the old one, which it makes bigger.
   */
  clearOfHoles(on, r) {
    const list = this.holes ? this.holes.list : [];
    const under = (p) => list.find((h) => Math.hypot(h[0] - p[0], h[1] - p[1], h[2] - p[2]) < h[3] * 1.15);
    const h = under(on);
    if (!h) return on;
    const n = [on[3], on[4], on[5]];
    const u = new THREE.Vector3(0, 0, 1).cross(new THREE.Vector3(...n));
    if (u.lengthSq() < 1e-3) u.set(1, 0, 0);
    u.normalize();
    const v = new THREE.Vector3(...n).cross(u);
    const seed = seedAt(on[0], on[1], on[2]);
    for (let i = 0; i < 8; i++) {
      const a = ((seed % 8) + i * 3) * Math.PI / 4;
      const d = h[3] * 1.2 + r * 0.6;
      const p = [0, 1, 2].map((k) => h[k] + (u.getComponent(k) * Math.cos(a) + v.getComponent(k) * Math.sin(a)) * d);
      const q = this.firstPlate(p[0] + n[0] * 2, p[1] + n[1] * 2, p[2] + n[2] * 2, n.map((c) => -c), 4, r);
      if (q && !under(q) && (q[1] > 0.4 || on[1] <= 0.4)) return q;
    }
    const big = on.slice();
    big.r = Math.max(r, h[3] * 1.25);
    return big;
  }

  /**
   * A torpedo's hole, off the battle's point of it in her own frame. It goes
   * off under water, where the sea hides what it does; but it opens her side
   * from there up past her waterline, and that much of it is drawn high
   * enough to be seen, however deep she is floating.
   */
  torpMark(x, z) {
    if (!this.plating || this.rupture) return 0;
    this.remember(['torp', [x, z]]);
    const r = holeRadius('torpedo', 1000);
    // Her waterline there, up her side.
    const sea = -this.group.localToWorld(TMP.set(x, 0, z)).y;
    const y = Math.min(sea + 0.4, this.deckY - 1);
    this.quiet = (this.quiet || 0) + 1;
    try {
      return this.punchLocal(x, y, z, r, 0.4);
    } finally { this.quiet--; }
  }

  /**
   * Whether a round struck one of her mountings on its way in.
   *
   * The battle has her as a box and says where on the box the round landed;
   * a turret standing on her deck can be in the way of that. So the round's
   * path is followed in, over the last stretch before where it landed, and
   * the first mounting of hers it meets is the one it struck. Without a path,
   * one whose own shape the point is inside. `on` is the plate it struck, if
   * any: a mounting beyond that was not in its way. Returns where on the
   * mounting, in her own frame, or null.
   */
  mountHit(x, y, z, dir, on = null) {
    const mounts = [...(this.turrets || []), ...(this.secMounts || []), ...(this.aaMounts || []),
      ...(this.torpMounts || [])].filter((m) => m && m.visible !== false && this.carries(m));
    if (!mounts.length) return null;
    this.group.updateMatrixWorld(true);
    if (on) [x, y, z] = on;
    const P = this.group.localToWorld(new THREE.Vector3(x, y, z));
    let hit = null;
    const pick = (list) => {
      for (const h of list) {
        const o = h.object;
        if (!o.isMesh || o.isInstancedMesh || o.userData.scars) continue;
        let shown = true;
        for (let q = o; q && q !== this.group; q = q.parent) if (!q.visible) { shown = false; break; }
        if (!shown) continue;
        if (o.material && (Array.isArray(o.material) ? o.material[0] : o.material).transparent) continue;
        return h;
      }
      return null;
    };
    if (dir) {
      const d = new THREE.Vector3(dir[0], dir[1], dir[2]).transformDirection(this.group.matrixWorld);
      const back = 40;
      MOUNT_RAY.set(P.clone().addScaledVector(d, -back), d);
      MOUNT_RAY.near = 0;
      MOUNT_RAY.far = back + (on ? 0 : 1.2);
      hit = pick(MOUNT_RAY.intersectObjects(mounts, true));
    }
    if (!hit && !on) {
      // No path, or nothing on it: inside a mounting's own shape, it struck
      // that, from outside it toward its middle.
      for (const m of mounts) {
        const box = mountBox(m);
        const q = m.worldToLocal(P.clone());
        if (!box.containsPoint(q)) continue;
        const c = m.localToWorld(box.getCenter(new THREE.Vector3()));
        const out = P.clone().sub(c);
        if (out.lengthSq() < 1e-4) out.set(0, 1, 0);
        out.normalize();
        MOUNT_RAY.set(P.clone().addScaledVector(out, 12), out.negate());
        MOUNT_RAY.near = 0;
        MOUNT_RAY.far = 14;
        hit = pick(MOUNT_RAY.intersectObject(m, true));
        if (hit) break;
      }
    }
    if (!hit || !hit.face) return null;
    const at = this.group.worldToLocal(hit.point.clone());
    return [at.x, at.y, at.z];
  }

  /** Whether a mounting is still on her (not shot off into the sea). */
  carries(m) {
    for (let o = m; o; o = o.parent) if (o === this.group) return true;
    return false;
  }

  /**
   * How deep she is where she has been cut, metres, and how much of that is
   * the plate itself: her armour (plateAt), and behind it what it is built
   * on -- the frames of her side, the beams under her deck, the backing and
   * the inner skin behind a belt -- which is most of what makes a hole in
   * her side look like a hole in a ship and not in a sheet of paper.
   */
  cutDepth(y, z, ny) {
    const plate = Math.max(0.025, this.plateAt(y, z, ny));
    const deckY = freeboardOf(this.cls);
    const big = Math.min(1, this.cls.hull.length / 250);
    let frame;
    if (Math.abs(ny) > 0.6) frame = 0.2 + 0.15 * big;
    else if (y > deckY + 1.5) frame = 0.1 + 0.06 * big;
    else frame = 0.3 + 0.25 * big + (plate > 0.12 ? 0.18 : 0);
    return { depth: plate + frame, plate };
  }

  /** How thick her plating is at a height and a station, metres: her armour. */
  plateAt(y, z, ny) {
    const A = this.cls.armor || {};
    const half = this.cls.hull.length / 2;
    const deckY = freeboardOf(this.cls);
    const mm = Math.abs(ny) > 0.6 ? (A.deck ?? 20)
      : y > deckY + 1.5 ? (A.superstructure ?? 12)
        : Math.abs(z) > half * 0.62 ? (A.bow ?? 20) : (A.belt ?? 20);
    return mm / 1000;
  }

  /**
   * Pieces that have parted from her, into the air.
   *
   * They leave with her way on them, because a funnel blown off a ship doing
   * thirty knots does not stop dead where it was standing.
   */
  shed(pieces) {
    if (!pieces || !this.wreck) return;
    const h = this.group.rotation.y;
    const v = this.speedNow || 0;
    for (const cut of pieces) {
      this.wreck.add(cut, this.group, Math.sin(h) * v, Math.cos(h) * v);
    }
  }

  /**
   * An atomic blast across her, from a burst at (bx, bz) in the world, as
   * hard as `bite` (its share of her life; one and over is her finished).
   *
   * The one thing that does mark her paint: the side of her facing the burst
   * is charred black by the flash, her plating is dished in along it by the
   * shock, what is standing loose on her deck -- boats, rafts, rails, ready-use
   * lockers -- is torn off and thrown downwind into the sea, and close in her
   * upperworks are holed. Her mountings are wrecked by the battle and come
   * over the wire (see blastMounts in sim.js).
   *
   * A generator, worked a little at a time (see Battle.stepBlasts): a whole
   * fleet is struck in the same second, and each ship of it is a few hundred
   * thousand triangles to go over.
   */
  *blastSteps(bx, bz, bite) {
    if (this.rupture || !this.group) return;
    const k = Math.min(1, Math.max(0, bite));
    if (k < 0.04) return;
    this.group.updateMatrixWorld(true);
    const at = new THREE.Vector3(bx, Math.max(40, this.group.position.y + 60), bz);
    this.group.worldToLocal(at);
    const side = Math.sign(at.x) || 1;
    const half = this.cls.hull.length / 2;
    const beam = this.cls.hull.beam / 2;
    const fb = freeboardOf(this.cls);
    const top = fb + 8 + 10 * (this.cls.hull.superstructure || 1);
    // Where along her a point is in reach of the flash: the bow and the stern
    // that point at the burst get it too, but the side does most.
    const step = Math.max(8, half / 14);
    // The flash: charred along the side facing it and across her decks.
    for (let z = -half; z <= half; z += step) {
      const taper = 1 - 0.55 * Math.pow(Math.abs(z) / half, 3);
      const x = side * beam * taper;
      for (const y of [fb * 0.55, fb + 4, top - 4]) {
        const r = step * 1.25;
        const amt = Math.min(0.92, 0.35 + 0.8 * k) * (y > fb + 2 ? 1 : 0.85);
        if (this.plating) this.plating.scorch(x * (y > fb + 2 ? 0.4 : 1), y, z, r, amt);
        if (this.fittings) this.fittings.scorch(x * 0.5, y, z, r * 1.4, amt);
        yield;
      }
    }
    // The shock: her side dished in between the frames, along its length.
    if (this.plating && GPU.marks) {
      const dents = Math.round(8 + 26 * k);
      for (let i = 0; i < dents; i++) {
        const u = ((i * 0.6180339) % 1) * 2 - 1;
        const z = u * half * 0.9;
        const taper = 1 - 0.55 * Math.pow(Math.abs(z) / half, 3);
        const y = fb * (0.35 + 0.6 * (((i * 0.7548776) % 1)));
        this.plating.dent(side * beam * taper, y, z, 2.6 + 3.5 * k, 0.12 + 0.5 * k);
        yield;
      }
    }
    yield;
    // What is standing loose on her, torn off and thrown downwind.
    if (this.fittings && this.wreck) {
      const out = [];
      const from = { x: at.x, y: Math.max(fb, at.y * 0.2), z: at.z };
      let looked = 0;
      for (const piece of [...this.fittings.pieces]) {
        if (++looked % 40 === 0) yield;
        if (!piece.on || !piece.fitting) continue;
        // The side facing the burst first, and the higher the more exposed.
        const facing = Math.sign(piece.cx || side) === side ? 1 : 0.45;
        const high = Math.min(1.4, 0.7 + Math.max(0, piece.cy - fb) / 20);
        const roll = ((Math.abs(piece.cx * 13.7 + piece.cz * 7.3 + piece.cy * 3.1)) % 1);
        if (roll > k * 1.25 * facing * high) continue;
        out.push(this.fittings.shed(piece, from.x, from.y, from.z, 1.2 + 2.8 * k));
        yield;
      }
      if (out.length) {
        // Thrown with the wind of it: away from the burst, as hard as it was.
        const dx = this.group.position.x - bx, dz = this.group.position.z - bz;
        const d = Math.hypot(dx, dz) || 1;
        const v = 18 + 45 * k;
        const h = this.group.rotation.y;
        const sv = this.speedNow || 0;
        for (const cut of out) {
          this.wreck.add(cut, this.group, Math.sin(h) * sv + (dx / d) * v, Math.cos(h) * sv + (dz / d) * v);
          yield;
        }
      }
    }
    yield;
    // Close in, her upperworks holed through on the side it came from.
    if (k > 0.45 && this.plating) {
      const holes = Math.round(3 + 10 * (k - 0.45));
      for (let i = 0; i < holes; i++) {
        const u = ((i * 0.3819660 + 0.17) % 1) * 2 - 1;
        const z = u * half * 0.55;
        const y = fb + 2 + (top - fb - 4) * ((i * 0.7548776) % 1);
        const near = this.plating.nearest(side * beam * 0.5, y, z, 8);
        if (near) this.holeAt(near[0], near[1], near[2], 1.4 + 2.6 * k, null, null, 'in', 1.2, near);
        yield;
      }
    }
  }

  /**
   * Fire on her: whatever is standing in it blackens, and goes on blackening.
   *
   * Called every frame a compartment is alight, with the heat, so a fire that
   * has been burning for two minutes leaves a ship that is black there and a
   * flash fire leaves a ship that is barely marked.
   */
  scorchAt(x, y, z, r, amount) {
    // Nothing on her is discoloured by what hits her or burns in her: the
    // fire is drawn as fire, and her paint stays her paint.
    if (NO_MARKS) return;
    if (this.fittings) this.fittings.scorch(x, y, z, r, amount);
    // And the deck itself, which is the thing the fire is actually standing
    // on. Only her boats, her davits and her ready-use lockers used to
    // blacken; the plating they were bolted to stayed the colour it was
    // painted, so a compartment could burn for five minutes and leave a ship
    // with a scorched searchlight on a clean grey deck.
    if (this.plating) this.plating.scorch(x, y, z, r, amount);
  }


  /**
   * Turn her screws.
   *
   * At the rate her speed sets, near enough: a ship's shaft revolutions and
   * her speed are very nearly proportional over the working range, so a hull
   * making thirty knots turns them at about twice the rate she does at
   * fifteen, and a ship stopped stops them. Going astern they turn the other
   * way, which is the whole point of going astern.
   *
   * Wound rather than set, so a screw keeps whatever angle it was at from one
   * frame to the next; and wrapped, or the angle grows until a float cannot
   * hold the difference between one frame and the next and the blades judder.
   */
  spinScrews(speed, dt) {
    if (!this.screws.length) return;
    // Revolutions per second at her full speed, off her own size: a destroyer
    // turns small screws fast and a battleship turns great slow ones.
    const top = Math.max(1, this.cls.maxSpeed);
    const rpsMax = 6.4 - Math.min(3.6, this.cls.hull.length / 90);
    const rate = (speed / top) * rpsMax * Math.PI * 2;
    for (const sc of this.screws) {
      sc.rotation.z = (sc.rotation.z + rate * (sc.userData.screw.hand || 1) * dt)
        % (Math.PI * 2);
    }
  }

  /**
   * Put her rudders over: `rud` is the simulation's, -1 to 1, and she swings
   * her stern away from the side they go to. Followed rather than set, at the
   * pace a steering engine works one, so a step in the wire is not a jerk.
   */
  steer(rud, dt) {
    if (!this.rudders.length) return;
    const want = Math.max(-1, Math.min(1, rud || 0)), step = 0.9 * dt;
    this.helm += Math.max(-step, Math.min(step, want - this.helm));
    for (const r of this.rudders) r.rotation.y = -this.helm * RUDDER_MAX;
  }

  /**
   * Lay everything on her that trains, in both axes.
   *
   * Three batteries and three different kinds of fire control, which is what
   * they were:
   *
   *   the main battery   laid by her gunnery officer on the target she is
   *                      engaging, all turrets together, bearing and elevation
   *                      both off the wire because the simulation solves the
   *                      ballistics and nothing else can;
   *   the secondaries    in local control, each mounting on its own target,
   *                      likewise off the wire;
   *   the light battery  no control at all worth the name -- each mounting
   *                      follows the nearest aeroplane it can see and bear on,
   *                      and elevates to it, which the client works out for
   *                      itself because it is the client that knows where in
   *                      the sky the aeroplane actually is.
   *
   * Every one of them lays independently. A quadruple 2 cm follows an
   * aeroplane across the sky in a second and a half; a twin 10.5 cm takes four
   * to do the same; an eight-inch turret takes fifteen and does not elevate
   * past its loading angle unless it has something to shoot at. That is the
   * difference you watch, so the rates are the guns' own.
   */
  layMounts(sec, secElev, torp, planes, dt, turretElev, rbu, rbuElev) {
    // The main battery's elevation. Her bearings are set from the wire in the
    // caller -- they always were -- and this is the other half of the same lay.
    if (turretElev) {
      for (let i = 0; i < this.turrets.length && i < turretElev.length; i++) {
        const t = this.turrets[i];
        // Burnt out, or thrown off her by the magazine under it. Either way
        // there is nobody in it and it does not move again.
        if (t.userData.laid === false) continue;
        const node = t.userData.gunNode;
        if (!node || node === t) continue;
        // Barrels run out along +Z of the cradle, so raising them is a
        // negative rotation about X.
        // A knocked cradle sits a little off what it is laid at.
        const wantEl = -turretElev[i] + (t.userData.gunSag || 0);
        const st = t.userData.lay || (t.userData.lay = {});
        node.rotation.x += glide(st, 'e', wantEl - node.rotation.x, 0.35 * dt, dt, 0.004);
      }
    }
    if (sec) {
      for (let i = 0; i < this.secMounts.length && i < sec.length; i++) {
        if (this.secMounts[i].userData.laid === false) continue;
        const sag = this.secMounts[i].userData.gunSag || 0;
        const el = secElev ? secElev[i] : null;
        layMount(this.secMounts[i], sec[i],
          sag && el !== null && el !== undefined ? el - sag : el, 0.9 * dt, 0.7 * dt, dt);
      }
    }
    if (torp) {
      for (let i = 0; i < this.torpMounts.length && i < torp.length; i++) {
        if (this.torpMounts[i].userData.laid === false) continue;
        layMount(this.torpMounts[i], torp[i], 0, 0.7 * dt, 0.7 * dt, dt);
      }
    }
    if (this.rbuMounts.length) {
      const now = performance.now() / 1000;
      this.rbuMounts.forEach((m, i) => {
        if (m.userData.laid === false) return;
        const hold = m.userData.hold;
        const sector = m.userData.sector;
        let want = sector ? sector.stow : (m.userData.rest || 0);
        let up = 0;
        // Trained where the simulation has it -- coming round onto a torpedo
        // or a boat before it fires -- or, off an older snapshot that does not
        // say, held on the bearing it last fired on.
        if (rbu && Number.isFinite(rbu[i])) { want = rbu[i]; up = rbuElev ? rbuElev[i] || 0 : 0; }
        else if (hold && hold.until > now) { want = hold.b - this.group.rotation.y; up = hold.up; }
        if (sector) {
          let o = want - sector.angle;
          while (o > Math.PI) o -= Math.PI * 2;
          while (o < -Math.PI) o += Math.PI * 2;
          want = sector.angle + Math.max(-sector.arc, Math.min(sector.arc, o));
        }
        // A shade quicker than the launcher itself, so the drawing keeps up
        // with the snapshots rather than lagging them round.
        layMount(m, want, up, (m.userData.trainRate || 0.7) * 1.4 * dt, 0.7 * dt, dt);
      });
    }
    if (!this.aaMounts.length) return;
    // A light gun on a turret's roof goes round with the turret: it is put
    // where its spot on the roof has trained to, and is laid in her frame
    // like every other. (The King George V's Oerlikons on A, B and Y.)
    for (const m of this.aaMounts) {
      const ride = m.userData.ride;
      if (!ride) continue;
      const t = ride.turret;
      const c = Math.cos(t.rotation.y), s = Math.sin(t.rotation.y);
      m.position.set(t.position.x + ride.x * c + ride.z * s, t.position.y + ride.y, t.position.z - ride.x * s + ride.z * c);
    }
    // The nearest aeroplane, in her own frame -- bearing, and how far up.
    // Kept on the one it has until another is a good deal nearer: a light
    // battery swinging back and forth between two aeroplanes at much the
    // same range, every frame, is not following either of them.
    let want = null;
    let up = null;
    let best = Infinity;
    let pick = null;
    let held = null;
    for (const p of planes || []) {
      if (p.tm === this.team) continue;
      const dx = p.x - this.group.position.x;
      const dz = p.z - this.group.position.z;
      const d2 = dx * dx + dz * dz;
      if (d2 > 36e6) continue;
      if (p.i != null && p.i === this.aaOn) held = { p, d2 };
      if (d2 > best) continue;
      best = d2;
      pick = { p, d2 };
    }
    if (held && pick && pick.p !== held.p && pick.d2 > held.d2 * 0.55) pick = held;
    this.aaOn = pick ? pick.p.i : null;
    const E = this.aaEngaged;
    // A light gun swings fast, and the smaller it is the faster it swings.
    const now = performance.now() / 1000;
    // What the battle says her battery is firing on, where it says; else the
    // nearest of theirs.
    let mark = null;
    if (E) { if (E.until > now) mark = E.at(); else this.aaEngaged = null; }
    if (!mark && pick) mark = markOf(pick.p);
    let nth = -1;
    for (const m of this.aaMounts) {
      nth++;
      if (!m || m.userData.laid === false) continue;
      // A dual-purpose gun laid where it last fired (see holdLight), which on
      // a ship is nowhere near the nearest aeroplane.
      const hold = m.userData.hold;
      if (hold && hold.until > now) {
        want = hold.b - this.group.rotation.y;
        up = hold.up ?? 0.03;
      } else {
        // From where this gun stands, and as far ahead of her as its own rounds
        // take to get there: her tracer goes the way the barrels point.
        const at = hold && hold.on && hold.till > now ? hold.on() : null;
        const lay = at || mark ? this.lightLay(m, nth, at || mark) : null;
        want = lay ? lay.b - this.group.rotation.y : null;
        up = lay ? lay.up : null;
      }
      // A close-in weapon comes round four times as fast as a man winds one.
      const rate = hold && hold.till > now ? 3.6 : m.userData.trainRate || 1.6;
      // A mounting that knows its own arc and stops -- surveyed off her
      // structure, in her own frame -- is laid inside them: onto the aeroplane
      // if it bears, onto the nearer end of the arc if it does not, and back
      // to where it is stowed when there is nothing up. And it gets there
      // without passing through its stops: bearings are read from the middle
      // of its arc and it trains between them without wrapping, so a gun
      // whose arc runs round her stern goes round her stern, not through her
      // funnel because that way is shorter.
      const sector = m.userData.sector;
      if (sector) {
        const fromMid = (b) => {
          let o = b - sector.angle;
          while (o > Math.PI) o -= Math.PI * 2;
          while (o < -Math.PI) o += Math.PI * 2;
          return o;
        };
        let to = fromMid(sector.stow);
        let lift = null;
        if (want !== null) {
          to = Math.max(-sector.arc, Math.min(sector.arc, fromMid(want)));
          const stops = m.userData.stops;
          lift = stops ? Math.max(stops.min, Math.min(stops.max, up)) : up;
        }
        const from = fromMid(m.rotation.y);
        const lst = m.userData.lay || (m.userData.lay = {});
        const step = glide(lst, 't', to - from, rate * dt, dt, 0.01);
        const next = sector.angle + from + step;
        // Where her structure is in the way of the barrels -- the rim of the
        // next tub, a boat, a rail -- they are held up over it, and they come
        // up before the mounting swings on over it rather than after.
        const clear = m.userData.lift;
        if (clear) {
          const floor = Math.max(layFloor(clear, m.rotation.y), layFloor(clear, next));
          const node = m.userData.gunNode;
          const now = node && node !== m ? -node.rotation.x : 0;
          if (now >= floor - 0.01) m.rotation.y = next;
          if (floor > -Infinity) {
            lift = Math.max(lift === null ? -(m.userData.elevRest || 0) : lift, floor);
          }
        } else {
          m.rotation.y = next;
        }
        // Elevation only: the bearing is already where it is going.
        layMount(m, m.rotation.y, lift, 0, rate * 0.8 * dt, dt);
        continue;
      }
      const rest = m.userData.rest || 0;
      let aim = null;
      if (want !== null) {
        let off = want - rest;
        while (off > Math.PI) off -= Math.PI * 2;
        while (off < -Math.PI) off += Math.PI * 2;
        // Round as far as her own structure lets her, and no further; a gun
        // that cannot reach the aeroplane stays where it is pointing.
        aim = rest + Math.max(-1.9, Math.min(1.9, off));
      }
      layMount(m, aim, aim === null ? null : up, rate * dt, rate * 0.8 * dt, dt);
    }
  }

  /**
   * Hold one of her light mountings on a world bearing, and at an elevation
   * (null for a surface shot), for `secs` -- what a dual-purpose gun of her
   * light battery is laid on when it fires, which the simulation says and the
   * nearest aeroplane does not.
   */
  /**
   * Her box launchers, raised and lowered as the wire has them: each box
   * swung up about the hinge at its inboard end. `ml` is how far up each is,
   * 0 stowed and 1 raised to fire.
   */
  layLaunchers(ml, dt) {
    const L = this.group.userData.launchers;
    if (!L || !ml) return;
    for (let i = 0; i < L.length && i < ml.length; i++) {
      const b = L[i];
      // Eased between snapshots, so a box swings up rather than stepping.
      b.raise += Math.max(-dt * 0.6, Math.min(dt * 0.6, ml[i] - b.raise));
      b.lift.rotation.x = -b.raise * LAUNCHER_ELEV;
    }
  }

  /**
   * One of the four round covers on the end of box `i` burst through, as each
   * Tomahawk goes: a black mouth where it was.
   */
  boxCell(i) {
    const b = this.group.userData.launchers?.[i];
    if (!b) return;
    b.fired = b.fired || [];
    const n = b.fired.length;
    if (n >= 4) return;
    const m = new THREE.Mesh(CELL_GEO, CELL_MAT);
    m.position.set(n % 2 ? 0.53 : -0.19, n < 2 ? 1.32 : 0.67, b.len - 0.07);
    b.lift.add(m);
    b.fired.push(m);
  }

  /** Which way a raised box points, in the world: a unit vector out of its mouth. */
  launcherLine(i) {
    const b = this.group.userData.launchers?.[i];
    if (!b) return new THREE.Vector3(0, 1, 0);
    b.lift.updateWorldMatrix(true, false);
    return new THREE.Vector3(0, 0, 1).transformDirection(b.lift.matrixWorld);
  }

  /** Where the outboard end of one of her raised boxes is, in the world. */
  launcherMouth(i, out = new THREE.Vector3()) {
    const b = this.group.userData.launchers?.[i];
    if (!b) return null;
    out.set(0, b.h * 0.6, b.len);
    return b.lift.localToWorld(out);
  }

  /**
   * Her anti-aircraft rocket mountings, trained and elevated where the
   * simulation has them (`train`, `elev` off the wire, her own frame), each
   * inside its arc; one on a turret's roof put where the roof has gone round
   * to first. Stowed when the wire says nothing.
   */
  layRockets(train, elev, dt) {
    const list = this.rocketMounts;
    if (!list || !list.length) return;
    for (let i = 0; i < list.length; i++) {
      const m = list[i];
      if (m.userData.laid === false) continue;
      const ride = m.userData.ride;
      if (ride) {
        const t = ride.turret;
        const c = Math.cos(t.rotation.y), s = Math.sin(t.rotation.y);
        m.position.set(t.position.x + ride.x * c + ride.z * s, t.position.y + ride.y, t.position.z - ride.x * s + ride.z * c);
      }
      const sector = m.userData.sector;
      let want = sector ? sector.stow : 0;
      let up = null;
      if (train && Number.isFinite(train[i])) { want = train[i]; up = elev ? elev[i] : null; }
      if (sector) {
        let o = want - sector.angle;
        while (o > Math.PI) o -= Math.PI * 2;
        while (o < -Math.PI) o += Math.PI * 2;
        want = sector.angle + Math.max(-sector.arc, Math.min(sector.arc, o));
      }
      layMount(m, want, up, (m.userData.trainRate || 0.5) * 1.4 * dt, 0.7 * dt, dt);
    }
  }

  /** Hold one of her rocket launchers on a world bearing and an elevation for `secs`. */
  holdRbu(i, bearing, up, secs) {
    const m = this.rbuMounts && this.rbuMounts[i];
    if (!m || !Number.isFinite(bearing)) return;
    m.userData.hold = { b: bearing, up: up || 0, until: performance.now() / 1000 + secs };
  }

  /**
   * Which way one of her light guns has to point to hit `mark` ({x, y, z} and its
   * velocity vx, vy, vz), off where the gun is: `b` a world bearing, `up`, and `far`.
   * One answer, used again: it is asked for every gun, every frame.
   */
  lightLay(m, i, mark) {
    const g = this.group, h = g.rotation.y, c = Math.cos(h), s = Math.sin(h);
    const own = m.parent === g ? m.position : LAY_ZERO;
    const x = g.position.x + own.x * c + own.z * s, z = g.position.z - own.x * s + own.z * c, y = g.position.y + own.y + 1;
    let dx = mark.x - x, dy = mark.y - y, dz = mark.z - z;
    const v = dispersionOf(this.aaGuns[i]).v;
    let T = Math.hypot(dx, dy, dz) / v;
    dx += (mark.vx || 0) * T; dy += (mark.vy || 0) * T; dz += (mark.vz || 0) * T;
    LAY_OUT.far = Math.hypot(dx, dy, dz);
    T = LAY_OUT.far / v;
    dy += 4.905 * T * T;
    const flat = Math.hypot(dx, dz) || 1;
    LAY_OUT.b = Math.atan2(dx, dz);
    LAY_OUT.up = Math.atan2(dy, flat);
    LAY_OUT.x = dx / Math.hypot(flat, dy); LAY_OUT.y = dy / Math.hypot(flat, dy); LAY_OUT.z = dz / Math.hypot(flat, dy);
    return LAY_OUT;
  }

  /** Her light battery put on what `at()` gives, for `secs`. */
  engage(key, at, secs) {
    const now = performance.now() / 1000, E = this.aaEngaged;
    if (E && E.until > now && E.key !== key && E.at()) return E;
    return (this.aaEngaged = { key, at, until: now + secs });
  }

  /** One light gun kept on what `at()` gives, wherever that goes, for `secs`: a Phalanx on its missile. */
  trackLight(i, at, secs) {
    const m = this.aaMounts && this.aaMounts[i];
    if (!m) return;
    const hold = m.userData.hold || (m.userData.hold = { b: 0, up: 0, until: 0 });
    hold.on = at;
    hold.till = performance.now() / 1000 + secs;
  }

  /**
   * The light guns that are on `mark` now: laid on it to within `off` radians, their
   * rounds able to get there, their muzzles out of the sea. Numbers in her list.
   */
  lightOn(mark, off, out = [], skip = null) {
    out.length = 0;
    this.aaMounts.forEach((m, i) => {
      if (!m || m.userData.laid === false || !m.userData.muzzles?.length || (skip && skip.has(i))) return;
      const L = this.lightLay(m, i, mark);
      if (this.aaGuns[i]?.range && L.far > this.aaGuns[i].range * 1.1) return;
      const x = L.x, y = L.y, z = L.z;
      muzzleAim(m, TMP_AIM);
      if (TMP_AIM.x * x + TMP_AIM.y * y + TMP_AIM.z * z < Math.cos(off)) return;
      out.push(i);
    });
    return out;
  }

  holdLight(i, bearing, up, secs) {
    const m = this.aaMounts && this.aaMounts[i];
    if (!m || !Number.isFinite(bearing)) return;
    m.userData.hold = { b: bearing, up, until: performance.now() / 1000 + secs };
  }

  /**
   * The world points the barrels of one of her batteries are pointing from.
   *
   * `kind` is 'turret', 'sec', 'aa' or 'torp'; `which` picks one mounting out
   * of the battery, or every mounting laid within `spread` radians of a world
   * bearing when a bearing is given instead. This is what puts a muzzle flash
   * on the muzzle and tracer at the end of a barrel -- straight off the scene
   * graph, so it is where the gun actually is with the ship rolling under it.
   *
   * `aims`, if given, is filled alongside with the line each of those barrels
   * is laid on, which is the way its blast goes.
   */
  muzzles(kind, which, out = [], aims = null) {
    const list = kind === 'turret' ? this.turrets
      : kind === 'sec' ? this.secMounts
        : kind === 'torp' ? this.torpMounts : this.aaMounts;
    out.length = 0;
    if (aims) aims.length = 0;
    if (!list || !list.length) return out;
    const take = (m) => {
      if (!m || !m.userData.muzzles) return;
      const aim = aims ? muzzleAim(m, new THREE.Vector3()) : null;
      for (let i = 0; i < m.userData.muzzles.length; i++) {
        out.push(muzzleWorld(m, i, new THREE.Vector3()));
        if (aims) aims.push(aim);
      }
    };
    if (typeof which === 'number') take(list[which]);
    else for (const m of list) take(m);
    return out;
  }

  /**
   * The mountings of a battery that are laid within `spread` of a world
   * bearing -- the ones actually shooting at the thing on that bearing.
   */
  bearingOn(kind, bearing, spread = 0.5) {
    const list = kind === 'turret' ? this.turrets
      : kind === 'sec' ? this.secMounts
        : kind === 'torp' ? this.torpMounts : this.aaMounts;
    const hit = [];
    if (!list) return hit;
    for (const m of list) {
      if (!m.userData.muzzles) continue;
      muzzleAim(m, TMP_AIM);
      let d = Math.atan2(TMP_AIM.x, TMP_AIM.z) - bearing;
      while (d > Math.PI) d -= Math.PI * 2;
      while (d < -Math.PI) d += Math.PI * 2;
      if (Math.abs(d) <= spread) hit.push(m);
    }
    return hit;
  }

  /** Whatever marks her from now on is noted in `marked` (see standIn). */
  watchForMarks() {
    for (const k of ['founder', 'breakHer', 'blowApart', 'blowOut', 'cutHer', 'stove', 'holeAt',
      'scorchAt', 'scrapeAt', 'dropMount']) {
      const f = this[k];
      if (typeof f !== 'function') continue;
      this[k] = (...a) => { this.marked = true; return f.apply(this, a); };
    }
  }

  dispose(scene) {
    this.disposed = true;
    // The light the battle lent her is given back, dark, and stays in the
    // scene for the next (see monsterLight).
    const rig = this.group.userData.monster;
    if (rig && rig.light && rig.light.userData.lent) {
      rig.light.intensity = 0;
      rig.light.userData.lent = false;
      rig.light = new THREE.PointLight(rig.light.color, 0, rig.light.distance, rig.light.decay);
    }
    if (this.severed) this.severed.dispose();
    if (this.rupture) this.rupture.dispose();
    if (this.tossed) this.tossed.dispose();
    if (this.clawTears) { for (const c of this.clawTears) c.dispose(); this.clawTears = null; }
    if (this.fall) this.fall.dispose();
    if (this.crumple) this.crumple.dispose();
    scene.remove(this.group);
    if (this.wakes) this.wakes.remove(this.wake);
    this.wake.dispose();
    forgetGrids(this.plating.parts.concat(this.plating.within || []));
  }

  /**
   * How deep a boat is, and what her tubes are doing.
   *
   * Both are eased rather than set: the wire arrives fifteen times a second and
   * a door that snapped from shut to open between two of them is a door nobody
   * ever sees move. The depth is eased for the same reason and because a boat
   * going down takes fifteen seconds to do it -- the snapshots are a sampling of
   * that, not the thing itself.
   */
  setDive(depth, tubeOpen) {
    this.depthWant = depth || 0;
    this.capWant = (tubeOpen || 0) > 0 ? 1 : 0;
  }

  /** Ease her toward it, and swing the doors. Called once a frame. */
  stepDive(dt) {
    if (!this.cls.dive) return;
    const k = Math.min(1, dt * 3.2);
    this.depth += (this.depthWant - this.depth) * k;
    this.capOpen += (this.capWant - this.capOpen) * Math.min(1, dt * 4.5);
    if (!this.tubeCaps) return;
    // Ninety degrees is a door standing straight out of the bow, which is where
    // a bow cap goes: they hinge outboard so the mouth of the tube is clear.
    const a = this.capOpen * 1.48;
    for (const c of this.tubeCaps.bow) c.node.rotation.y = -c.hand * a;
    for (const c of this.tubeCaps.stern) c.node.rotation.y = c.hand * a;
  }
}

export class BattleScene {
  constructor(renderer, world, quality = 'medium') {
    const q = QUALITY[quality] || QUALITY.medium;
    this.q = q;
    // Ultra Graphics (see ultrafx.js, ultrasky.js). Not on a graphics card
    // that has already let go of the page once. Ultra Graphics Lite (every
    // effect, cheaper: q.ultra === 'lite') is let off only after a second loss.
    const lite = q.ultra === 'lite';
    this.ultraLite = lite;
    const ultra = !!q.ultra && GPU.level <= (lite ? 1 : 0);
    this.renderer = renderer;
    this.world = world;
    this.scene = new THREE.Scene();
    this.time = world.time || 'night';

    const preset = OCEAN_PRESETS[this.time] ? this.time : 'night';
    // What the sky is doing. It thickens the air, takes the sun off the water
    // and puts a lid over the whole thing -- and the same numbers shorten the
    // range a lookout can pick a ship up at, over in the simulation.
    const wx = getWeather(world.weather);
    this.wx = wx;
    // How much of the hour's own sky is left. A thunderstorm at noon is not a
    // dark night; it is a grey day, and the two look nothing alike.
    // Curved, because the first tenth of cloud takes far more of the colour
    // out of a sea than the last tenth does.
    const overcast = Math.pow(1 - wx.light, 0.72);

    // The sky rides with the camera.
    //
    // It used to be pinned to the middle of the battlefield, which is up to
    // sixteen thousand metres from wherever a captain actually is; the far side
    // of the dome then stood further off than the far plane and was clipped
    // clean away, and what showed through the hole was the black behind the
    // world -- a hard-edged wedge of night sitting over the sea in broad
    // daylight. Carried on the camera it is always the same distance off in
    // every direction, which is what a sky is.
    this.sky = skyDome(preset, q.drawDistance * 0.8, overcast);
    // And a typhoon on top of that, which is dark whatever the hour: the
    // cloud is miles deep. It is a share of the light that is left, so it
    // stacks with the hour's own -- a typhoon at night is darker than night.
    const dark = wx.dark ?? 1;
    this.dark = dark;
    if (dark < 1) {
      this.sky.material.uniforms.top.value.multiplyScalar(dark * 0.85);
      this.sky.material.uniforms.bottom.value.multiplyScalar(dark);
    }
    this.scene.add(this.sky);
    this.ocean = new Ocean(preset, q.oceanSize, q.oceanSegments, { lite: !!q.oceanLite });
    this.ocean.reach = q.drawDistance * 0.79;
    // Ultra: the sun's glitter and glow in the water (see ULTRA in ocean.js).
    if (ultra) {
      this.ocean.material.defines.ULTRA = '';
      this.ocean.material.uniforms.uUltraSun.value = (preset === 'night' ? 0.08 : preset === 'day' ? 1 : 0.75)
        * Math.max(0, 1 - overcast) * dark;
      this.ocean.material.needsUpdate = true;
    }
    this.ocean.setSeaState(world.sea ?? 2, wx);
    // What the ships have done to that water. Nothing of it is in the scene:
    // it is drawn into a map of its own and the ocean reads it, so a wake is
    // the sea being displaced rather than a shape drawn on top of it.
    this.wakes = new WakeField({ size: q.wakeMap || 1024 });
    // And what a wreck has done to it. Same scheme, its own map: fuel oil out
    // of a hull that has been opened, spreading and thinning on the surface.
    // The ocean reads this one too, so the slick is the water being oily
    // rather than a shape drawn over it. See oil.js.
    this.oil = new OilField({ size: Math.max(512, (q.wakeMap || 1024) / 2) });
    // Water under cloud is not blue: it takes its colour off the sky, and the
    // sky has gone grey. Everything the sea reads its colour from is pulled the
    // same way, so the two go on agreeing.
    {
      const u = this.ocean.material.uniforms;
      const dull = (target, k) => (c) => c.lerp(new THREE.Color(target), k);
      dull(0x69747e, overcast)(u.uSkyTint.value);
      dull(0x39434d, overcast)(u.uZenith.value);
      dull(0x121a20, overcast * 0.88)(u.uDeep.value);
      dull(0x27343c, overcast * 0.92)(u.uShallow.value);
      dull(0x78838d, overcast * 0.90)(u.uFogColor.value);
      dull(0xb4bdc6, overcast * 0.70)(u.uLightColor.value);
      if (dark < 1) {
        for (const c of [u.uSkyTint, u.uZenith, u.uDeep, u.uShallow, u.uFogColor]) c.value.multiplyScalar(dark);
        u.uLightColor.value.multiplyScalar(Math.sqrt(dark));
      }
    }
    {
      // The reflected pool sits opposite the light, out toward the horizon.
      const d = OCEAN_PRESETS[preset].lightDir;
      this.ocean.setGlare(-d.x * 5200, -d.z * 5200, 3200);
    }
    this.scene.add(this.ocean.mesh);

    const p = OCEAN_PRESETS[preset];
    const fogCol = new THREE.Color(p.fogColor).lerp(new THREE.Color(0x78838d), overcast * 0.90)
      .multiplyScalar(dark);
    this.scene.fog = new THREE.FogExp2(fogCol, p.fog * 0.7 * wx.fog);
    // A fog bank. Not a weather: it lies over whatever the sky is doing, and
    // shuts the battle down to a couple of miles. It is the air itself gone
    // thick, so it is drawn as the air -- every surface fading into it with
    // range, the horizon gone, the sky the same grey as the sea where they
    // meet -- rather than as a cloud of drifting particles, which is what
    // smoke looks like and not what fog does. Lit by what light there is: a
    // pale grey at noon, a dull one at dusk, nearly black at night.
    if (world.fog) {
      const lit = (preset === 'day' ? 1 : preset === 'night' ? 0.16 : 0.5)
        * Math.sqrt(wx.light) * dark;
      fogCol.lerp(new THREE.Color(0x9aa3ab).multiplyScalar(lit), 0.85);
      this.scene.fog.color.copy(fogCol);
      this.scene.fog.density = Math.max(this.scene.fog.density, FOG_DENSITY);
      const ou = this.ocean.material.uniforms;
      ou.uFogDensity.value = Math.max(ou.uFogDensity.value, FOG_DENSITY);
      ou.uFogColor.value.copy(fogCol);
      ou.uFogPatch.value = 1;
      // The sky goes into it too: there is no horizon, only the grey getting
      // thicker the lower you look.
      const su = this.sky.material.uniforms;
      su.top.value.lerp(fogCol, 0.7);
      su.bottom.value.copy(fogCol);
    }
    // What haze there is on the horizon is the haze the sea goes into.
    this.sky.material.uniforms.haze.value.copy(this.ocean.material.uniforms.uFogColor.value);
    // The sky itself: the sun or the moon and the stars, and real cloud, worked
    // out once and hung there (see cloudsky.js). The sea reads it too.
    {
      const { mat, clouds } = dressSky(this.sky, {
        preset, weather: world.weather, lightDir: p.lightDir, overcast, dark, fog: !!world.fog, grade: skyGrade(q),
      });
      this.skyMat = mat;
      this.clouds = clouds;
      Object.assign(this.ocean.material.uniforms, clouds.uniforms);
      this.ocean.material.needsUpdate = true;
    }
    // Kept, so the view can be put back the way it was when the camera comes up.
    this.airFog = { color: fogCol.clone(), density: this.scene.fog.density,
      sky: this.scene.background || null };
    // An overcast has no sun path on the water and very little glitter.
    this.ocean.material.uniforms.uSpecular.value = p.specular * (0.22 + 0.78 * wx.light);

    // The light, by the hour (HOURS in skylight.js). The sun is a good deal
    // stronger than the sky, as it is; what the sky gives is taken off the sky
    // that is drawn, so the side turned to a low sun is lit gold and the other
    // goes blue, not black.
    const H = HOURS[preset] || HOURS.night;
    const key = new THREE.Color(H.sunCol).lerp(new THREE.Color(0xcdd5dc), Math.min(1, overcast * 1.2));
    const sun = new THREE.DirectionalLight(key, H.sun * wx.light * dark);
    sun.position.copy(p.lightDir).multiplyScalar(3000);
    this.scene.add(sun);
    this.sun = sun;
    // A little of the old even light under it, which reaches where the sky's
    // can't be told to. Held up more than the sun: under cloud the light is all
    // sky, which is why an overcast day is flat rather than dark, and a ship in
    // a typhoon is not a black shape on a black sea.
    const hemi = new THREE.HemisphereLight(H.sky, H.ground, H.fill * (0.45 + 0.55 * wx.light) * (0.35 + 0.65 * dark));
    this.scene.add(hemi);
    filmLight(sun, hemi, preset);
    this.skyLight = new SkyLight(renderer, this.scene).set({
      sky: this.skyMat, clouds: this.clouds, haze: this.ocean.material.uniforms.uFogColor.value,
      sea: this.ocean.material.uniforms.uDeep.value.clone().lerp(this.ocean.material.uniforms.uSkyTint.value, 0.16),
      strength: H.env * (1 + 0.35 * overcast),
    });
    // The sea from inside it: how far it can be seen through, and the sun in it.
    const hour = preset === 'day' ? 1 : preset === 'night' ? 0.17 : 0.42;
    this.water = new Underwater(this.scene, { sheets: this.q.particles < 0.6 ? 12 : 24 });
    this.water.setLight({
      sun: p.lightDir,
      shine: world.fog ? 0 : Math.max(0, 1 - overcast * 1.1) * dark * (preset === 'day' ? 1 : preset === 'night' ? 0.45 : 0.8),
      day: hour * (0.45 + 0.55 * wx.light) * (0.4 + 0.6 * dark),
      grey: overcast,
      // Wind mixes air and silt into it.
      rough: 1 + 0.1 * Math.max(0, (world.sea ?? 2) - 2) + (wx.short ? 0.35 : 0),
      sky: this.ocean.material.uniforms.uSkyTint.value,
    });
    // In the water light comes from all round, off the water itself.
    this.hemi = hemi;
    this.airHemi = { color: hemi.color.clone(), ground: hemi.groundColor.clone(), intensity: hemi.intensity };

    // The land's materials, made once and kept across every redraw of the
    // ground: they carry the holes the keels' trenches are drawn in (see
    // scars.js).
    this.scarU = scarUniforms();
    this.landLook = landLook(world, { fine: q.particles >= 0.8, snow: wx.fall === 'snow', wet: wx.fall && wx.fall !== 'snow' ? 1 : 0 });
    this.isleMat = landMaterial(this.landLook, { scars: this.scarU });
    this.coastMat = landMaterial(this.landLook, { scars: this.scarU });
    const over = (k) => landMaterial(this.landLook, { polygonOffset: true, polygonOffsetFactor: -k, polygonOffsetUnits: -k * 2 });
    this.craterMat = over(5);
    const isles = buildIslands(world, this.isleMat);
    if (isles) this.scene.add(isles);
    this.isleMesh = isles;
    // A battlefield has either a real coastline or invented islands, never
    // both, and the islands raise themselves above at their own detail. Running
    // the mask terrain over them as well would lay a hundred-and-fifty-metre
    // staircase on top of a three-hundred-metre island.
    const coast = world.land?.length ? buildCoast(world, this.coastMat) : null;
    if (coast) this.scene.add(coast);
    this.coastMesh = coast;
    // And any atomic crater in it, at its own detail.
    this.craterMesh = buildCraters(world, this.craterMat);
    if (this.craterMesh) this.scene.add(this.craterMesh);
    // And the trenches keels have cut in it.
    this.scars = new Scars(this.scene, world, over(1), this.scarU);
    // How deep the water lies, for the sea to be shaded by; and what grows.
    if (isles || coast) {
      loadLand(q.particles < 1 ? 0.5 : 1);
      this.shore = new ShoreMap(world, { size: q.particles < 1 ? 512 : 1024 });
      this.shore.setMeshes([isles, coast, this.craterMesh]);
      this.ocean.material.uniforms.uTropic.value = this.landLook.u.uTropic.value;
      this.flora = new Flora(this.scene, world, q, { sun: p.lightDir, snow: wx.fall === 'snow',
        shade: world.fog ? 0 : 0.62 * Math.max(0, 1 - overcast * 1.1) * dark * (preset === 'night' ? 0.5 : 1) });
    }
    // What the ground looked like when it was last drawn. The simulation bumps
    // this every time a shell takes a piece out of it; see syncGround.
    this.groundRev = world.groundRev || 0;
    this.groundWait = 0;
    this.addBorder();

    this.effects = new Effects(this.scene, q.particles, { flashLights: ultra ? (lite ? 8 : 12) : 6 });
    // What falls out of the sky comes down on the ground where there is some.
    this.effects.groundAt = (x, z) => groundHeight(world, x, z);
    // What a round that gets into a ship does that can be seen: it goes off
    // inside her, fire and soot and the pieces it throws. See explosion.js.
    this.bursts = new ExplosionSystem(this.scene, { film: filmScale(q) });
    // And lent to the effects: every blast there is is played from them.
    this.effects.bursts = this.bursts;
    // Every blast leaves the same cold wreckage and black smoke a shell
    // bursting in a ship does.
    this.bursts.remains = (x, y, z, k) => this.effects.burstRemains(x, y, z, k);
    // The waves a splash throws go into the sea itself, through the wake map.
    this.effects.splashes.setWaves(this.wakes.rings);
    // And the ships, so a splash stays at a ship's side and what it throws
    // comes aboard her.
    this.effects.splashes.setHulls(() => this.shipViews.values());
    this.effects.splashes.setSea(this.ocean);
    // The gun smoke is lit by the same hour and cloud as everything else, and
    // drifts down the wind the sea is running before.
    {
      const [dx, dz] = WAVES[0].dir;
      // In a gale the smoke goes the way the gale is going, and fast.
      const speed = Math.max(2 + 1.3 * (world.sea ?? 2), (wx.wind || 0) * 0.55);
      this.effects.blasts.setAtmosphere({
        preset, overcast, sunDir: p.lightDir, wind: { x: dx * speed, z: dz * speed },
      });
      // And the smoke off fires, funnels and bursts leans on the same wind.
      this.effects.wind = { x: dx * speed, z: dz * speed };
      this.bursts.wind = this.effects.wind;
      this.effects.splashes.wind = this.effects.wind;
      // The sea against the ships: kept off their decks, and thrown up their
      // sides as spray under the same sky and down the same wind.
      // And the white water out of every splash, under the same sky.
      this.effects.splashes.setAtmosphere({ preset, overcast, sunDir: p.lightDir });
      this.breakers = new Breakers(this.scene, this.ocean, { intensity: q.particles });
      this.breakers.setAtmosphere({
        preset, overcast, sunDir: p.lightDir, wind: { x: dx * speed, z: dz * speed },
      });
    }
    // Flame is geometry, not a billboard: see flames.js.
    this.flames = new Flames(this.scene, q.particles);
    this.flames.effects = this.effects;
    // The town and the sea walls, if the battle has them. See works.js.
    this.worksView = world.works
      ? new WorksView(this.scene, world, { effects: this.effects, flames: this.flames, flora: this.flora, time: this.time,
        grade: q.particles < 1 || q.oceanLite ? 'lite' : q.particles > 1.5 ? 'deep' : 'mid', wet: wx.fall === 'rain' ? 1 : 0, snow: wx.fall === 'snow' ? 1 : 0 })
      : null;
    // What a searchlight's beam has to light in the air: next to nothing on
    // a clear night, a great deal in rain, and a solid bar of light in fog.
    this.lampHaze = world.fog ? 1 : wx.fall === 'rain' ? 0.6 + 0.15 * (wx.drop || 1) / 2
      : wx.fall === 'snow' ? 0.7 : 0.22;
    this.lampLights = new LampLights(this.scene, this.ocean);
    this.weather = new Weather(this.scene, wx, {
      count: Math.round(9000 * q.particles),
      wind: wx.blow ? windAt(world, 0) : null,
    });

    this.camera = new THREE.PerspectiveCamera(58, 1, 2, q.drawDistance);
    // Ultra Graphics: sun shadows and a finishing chain (see ultrafx.js).
    // Not on a graphics card that has already let go of the page once.
    this.ultra = null;
    this.halos = new Halos(this.scene, (preset === 'day' ? 0.75 : preset === 'night' ? 1.5 : 1.2) * (wx.fall || world.fog ? 1.35 : 1));
    // Lightning you can see, where there is lightning.
    this.bolts = wx.lightning > 0 ? new Bolts(this.scene) : null;
    this.ocean.material.uniforms.uRain.value = wx.fall === 'rain' ? Math.min(1, 0.45 + 0.35 * (wx.drop || 1)) : 0;
    // The sun's shadows, in every mode that has them: none where no sun gets
    // through to throw any.
    this.shadow = null;
    {
      const grade = shadowGrade(q);
      if (grade && !world.fog && wx.light * dark > 0.3) this.shadow = new SunShadow(renderer, this.scene, this.camera, sun, grade);
    }
    const plain = !ultra && !!q.post && !getSettings().plainHigh && GPU.level < 1;
    if (ultra || plain) {
      try {
        this.ultra = new UltraFX(renderer, this.scene, this.camera, sun, { night: preset === 'night', lite, plain });
        // How much sun gets through the weather, for the shafts and the flare.
        this.ultra.sunShow = world.fog ? 0 : Math.max(0, 1 - overcast * 1.1) * dark;
        // Fire and flashes past white, so they bloom; the guns brighter still,
        // and the light they throw over the ship.
        this.ultra.boostAdditive(this.scene, 2.2);
        this.effects.blasts.mat.defines.HDR = '1.6';
        this.effects.blasts.mat.needsUpdate = true;
        this.effects.flashGain = 1.8;
      } catch (e) {
        console.warn('Steel Currents: Ultra Graphics unavailable', e);
        this.ultra = null;
      }
    }
    // The ships and the land in the water (mirror.js), under the chain alone.
    this.mirror = this.ultra ? new SeaMirror(renderer, this.scene, this.ocean, MIRROR_GRADES[plain ? 'high' : lite ? 'lite' : 'ultra']) : null;
    this.shipViews = new Map();
    // The guns ashore. Built the first time one turns up in a snapshot, which
    // is also the first frame of the battle -- both sides sited them before it
    // started, so there is nothing to wait for.
    this.batteryViews = new Map();

    // The shells in the air: real projectiles, laid along their own line of
    // flight and sized off the bore that fired them. See ordnance.js.
    // Room for a fleet action: five ships with secondary batteries in local
    // control put a great many small shells in the air at once, and a shell
    // that is not drawn is a salvo the spotter cannot see.
    this.shells = new Shells(this.scene, 900);
    // And the rockets, which are not shells: fins, a motor and a trail.
    this.rockets = new Rockets(this.scene, 240);
    this.rockets.fire.wind = this.effects.wind || { x: 0, z: 0 };
    // And the guided missiles: a Tomahawk or a Harpoon, its flame and its trail.
    this.missiles = new Missiles(this.scene);
    this.missiles.onSplash = (x, z) => this.effects.splash(x, z, 90);
    this.missiles.glow = (x, y, z, size) => this.effects.gunFlash(x, y, z, size);
    // The light battery's tracer and the black puffs it leaves behind.
    this.flak = new Flak(this.scene, 1200);
    // What the dive bombers let go of, on the way down.
    this.bombs = new Bombs(this.scene, 64);

    // The fish in the water, each drawn as the torpedo it is and running at
    // its depth under the sea. See torpedo.js.
    this.torpedoes = new Torpedoes(this.scene, this.ocean, 48);
    // And the Kaiten, drawn off the owner's model of one, at the depth its
    // pilot holds it. See kaiten.js.
    this.kaitens = new Kaitens(this.scene);
    // And the depth charges going down, which is the other half of the same
    // fight: the fish is what a boat does to a ship and this is what the ship
    // does back. See depthcharge.js.
    this.charges = new DepthCharges(this.scene, 128);
    // The UP's mines coming down on their parachutes, wires and all.
    this.airMines = new AirMines(this.scene, 480);

    // The squadrons in the air: the same aircraft that sit on the Enterprise's
    // deck, in flight trim, as many of them as the flight actually has. See
    // planes.js.
    this.flights = new Flights(this.scene, 240);
    // What they leave in the air: vapour off their tips and contrails off
    // their engines, and the flash of their guns, on them. See airfx.js.
    this.contrails = new Contrails(this.scene);
    // And a ship making smoke: what comes out of her funnels. See smokescreen.js.
    this.smokeScreens = new SmokeScreens(this.scene, 2600, { thrift: this.q.particles < 0.8 });
    // And what comes up them as she steams, the wind it goes on the fires' own. See funnelsmoke.js.
    this.funnelSmoke = new FunnelSmoke(this.scene, 1500, { thrift: this.q.particles < 0.8 });
    this.funnelSmoke.wind = this.flames.wind;
    this.funnelSmoke.cold = this.world?.weather === 'snow' ? 1 : 0;
    // The one air all of it goes off in: round the ships, the hills and the
    // houses, shoved by what goes off and cut by what flies through. See smokeair.js.
    this.smokeAir = new SmokeAir({ ships: () => this.shipViews.values(), world: this.world });
    this.effects.airs = this.bursts.air = this.flames.air = this.smokeScreens.air = this.funnelSmoke.air = this.smokeAir;
    this.gunFlashes = new GunFlashes(this.scene);
    // And a burning aeroplane's fire, on her where she was hit.
    this.planeFires = new PlaneFires(this.scene);
    // Burning pieces of aeroplanes burn as the aeroplanes do (see breakup.js).
    this.effects.planeFires = this.planeFires;
    // The lines of the ships lying at a harbour's quay.
    this.moorings = new Moorings(this.scene, world);
    // And the heavy squadrons, which are nobody's carrier aircraft: their own
    // batch, their own models and their own spacing. See heavies.js.
    this.heavies = new Heavies(this.scene, 27);
    // And an atomic bomb going off, which is nothing like anything else here.
    // See nuke.js.
    this.nukes = new Nukes(this.scene, this.effects, { particles: q.particles });
    this.nukeBlast = new NukeBlast({ world, bursts: this.bursts, flora: this.flora, works: () => this.worksView, pieces: this.effects.pieces, effects: this.effects }, q.particles);
    // And whatever is made in the middle of the battle -- a hull's torn faces
    // and insides, the pieces torn out of her -- compiled as it is made and
    // shown once it is ready, not built in the frame it is first drawn.
    bindWarm(this.renderer, this.camera, this.scene);
    // A light each for as many Monster Ones as a battle has (one a side),
    // in the scene and dark from the start, whether she is in it or not. A
    // light that comes with her changes how many lights there are, and with
    // it every shader drawn so far -- and every one compiled ahead of time --
    // is built again: at the moment she comes in, and again, piecemeal, as
    // each thing first drawn after that is drawn.
    this.monsterLights = [0, 1].map(() => {
      const l = new THREE.PointLight(0x8fd0ff, 0, 700, 2);
      l.userData.lent = false;
      this.scene.add(l);
      return l;
    });
    // And the torn faces of a hull's cut edges, drawn with nothing in them
    // from the start, so their shader is built now and not at the first rent.
    this.scene.add(wallStandIn());
    // And what a hull is torn into -- the piece out of her side in Monster
    // One's jaws, the sheets an atomic burst strips off her -- the same way.
    {
      const g = new THREE.BufferGeometry();
      for (const k of ['position', 'normal', 'color']) g.setAttribute(k, new THREE.BufferAttribute(new Float32Array(9), 3));
      const m = new THREE.Mesh(g, pieceMaterial());
      m.frustumCulled = false;
      m.userData.alwaysDraw = true;
      this.scene.add(m);
    }
    // And the wakes', into the map they are drawn into.
    this.wakes?.warm?.(this.renderer);
    // And the oil a wreck leaves, which a burst makes a great deal of at once.
    this.oil?.warm?.(this.renderer);
    // And the bomb's own shaders, now, in the background, rather than in the
    // frame it goes off -- after every light the battle starts with is in,
    // Monster One's included, because the lights are part of every shader
    // (and compiled again if they change: see Nukes.update).
    this.nukes.warm(this.renderer, this.camera);

    // The ship itself, in the air, when something big lets go: plating, deck
    // beams and ready-use rounds thrown up and out and falling back into the
    // sea. See debris.js.
    // The pieces of a ship that can be named, in the air: a funnel knocked
    // off a cruiser goes over the side as a funnel. See wreckage.js. The
    // anonymous plating below is the rest of what comes off her.
    this.wreck = new Wreckage(this.scene, this.ocean,
      (x, y, z, speed) => this.effects.splashes.splash(x, z, 30 + speed * 4));
    // Ashore, what falls lands on the ground, and slides down it where it is steep.
    this.wreck.groundAt = this.effects.groundAt;
    // (The effects' own: every burst throws out of the one pool.)
    this.debris = this.effects.pieces;
    this.debris.ocean = this.ocean;
    this.debris.ships = () => this.shipViews.values();

    this.dummy = new THREE.Object3D();
  }

  /**
   * What is thrown off a ship by a magazine burns as it goes: fire and black
   * smoke off a turret in the air, laid by how far it has gone.
   */
  trailThrown(view, dt) {
    const off = (f) => {
      if (!(f.hot > 0) || f.wet || (f.state && f.state !== 'air')) return;
      f.hot -= dt;
      const p = f.obj.position, L = f.last2 || (f.last2 = p.clone()), size = Math.min(5, f.size * 0.5);
      const step = size * 0.4, gap = p.distanceTo(L);
      if (gap < step) return;
      const n = Math.min(5, Math.floor(gap / step)), k = Math.min(1, f.hot / 1.2);
      for (let i = 1; i <= n; i++) {
        const u = i / n, r = () => (Math.random() - 0.5) * size * 0.4;
        this.effects.trails.puff(L.x + (p.x - L.x) * u + r(), L.y + (p.y - L.y) * u + r(), L.z + (p.z - L.z) * u + r(), r(), 0.5, r(), {
          life: 1.6 + Math.random() * 2.4, size: size * (0.7 + 0.3 * k), grow: size * 0.7, burn: 0.42 * k, tone: 0.05 + 0.12 * Math.random(),
        });
      }
      L.copy(p);
    };
    if (view.tossed) for (const f of view.tossed.live) off(f);
    if (view.rupture && view.rupture.flyers) for (const f of view.rupture.flyers) off(f);
  }

  /**
   * Put the camera under the water, or take it back out.
   *
   * Underwater is not just a camera position: the light goes green and stops
   * carrying, the surface becomes a ceiling you look up through rather than an
   * opaque sheet, and the sky is not there any more.
   */
  setUnderwater(on, off = 100) {
    this.lookOff = off;
    if (this.under === on) return;
    this.under = on;
    this.ocean.setUnder(on);
    // The sky is a dome, not a background colour, so it has to be taken away
    // rather than painted over -- and there is no sky under water.
    this.water?.set(on);
    // Nor any rain falling through it.
    if (this.weather?.mesh) this.weather.mesh.visible = !on;
    if (this.sky) this.sky.visible = !on;
    if (!this.airFog) return;
    if (on) {
      this.scene.fog = this.water.fog;
      this.scene.background = null;
      const day = this.water.light.g / 0.068;
      this.hemi.color.setRGB(0.42, 0.72, 0.78);
      this.hemi.groundColor.setRGB(0.16, 0.34, 0.40);
      this.hemi.intensity = 0.25 + 1.5 * day;
      this.skyLight.dim(0);
    } else {
      this.scene.fog = new THREE.FogExp2(this.airFog.color, this.airFog.density);
      this.scene.background = this.airFog.sky || null;
      this.hemi.color.copy(this.airHemi.color);
      this.hemi.groundColor.copy(this.airHemi.ground);
      this.hemi.intensity = this.airHemi.intensity;
      this.skyLight.dim(1);
    }
  }

  addBorder() {
    const H = this.world?.half || MAP_HALF;
    const pts = [[-H, -H], [H, -H], [H, H], [-H, H], [-H, -H]];
    const pos = [];
    for (let i = 1; i < pts.length; i++) {
      pos.push(pts[i - 1][0], 8, pts[i - 1][1], pts[i][0], 8, pts[i][1]);
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    this.border = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({
      color: 0xe2564f, transparent: true, opacity: 0.35,
    }));
    this.scene.add(this.border);
  }

  /** The edge is marked for whoever is coming up to it: from across the battle it was a red line ruled along the horizon. */
  showBorder() {
    const b = this.border;
    if (!b) return;
    const H = this.world?.half || MAP_HALF, p = this.camera.position;
    const off = Math.min(Math.abs(H - Math.abs(p.x)), Math.abs(H - Math.abs(p.z)));
    b.material.opacity = 0.35 * (1 - THREE.MathUtils.smoothstep(off, 900, 2600));
    b.visible = b.material.opacity > 0.01;
  }

  getShipView(id, classId, team, isSelf) {
    let v = this.shipViews.get(id);
    // Drawn as her stand-in, and her own model is in now: she is built again
    // as herself, if nothing has happened to the stand-in worth keeping.
    if (v && v.standIn && !v.marked && !v.sinking && !(v.sinkY > 0.3) && !v.rupture && !v.severed && shipReady(classId)) {
      this.removeShipView(id);
      v = null;
    }
    if (!v) {
      // Built ahead, behind the loading screen, and waiting for her to be
      // sighted (see prebuild): brought out as she is.
      const p = this.parked && this.parked.get(id);
      if (p) {
        this.parked.delete(id);
        if (p.classId === classId && p.team === team && p.isSelf === isSelf
          && !(p.standIn && shipReady(classId))) {
          v = p;
          v.bringOut();
        } else {
          p.dispose(this.scene);
        }
      }
    }
    if (!v) v = BattleScene.prototype.makeShipView.call(this, classId, team, isSelf);
    if (!this.shipViews.has(id)) {
      this.shipViews.set(id, v);
      // What has been done to her so far, kept by the battle, and put back
      // on this model of her a few marks a frame (see pumpReplays): a ship
      // that went out of sight, or was not yet drawn when she was struck,
      // comes back into the picture with every hole she has.
      const log = this.damageLog(id);
      // (One that was put by has all of it on her but what is newest: bringOut.)
      if (v.log !== log) {
        v.log = log;
        v.replayQ = log.length ? log.slice() : null;
      }
      if (typeof window !== 'undefined') {
        setTimeout(() => { if (this.shipViews.get(id) === v) this.warmCuts([v]); }, 2500);
      }
    }
    return v;
  }

  /** The record of what has been done to ship `id`, kept across her models. */
  damageLog(id) {
    if (!this.damageLogs) this.damageLogs = new Map();
    let log = this.damageLogs.get(id);
    if (!log) { log = []; this.damageLogs.set(id, log); }
    return log;
  }

  /**
   * Damage done to a ship, in her own frame. Drawn on her model over the next
   * frames, a hit a frame, so a salvo landing together does not stop the
   * picture (see pumpReplays); or, with no model of her in the picture (not
   * sighted, or not yet built), kept for when she has one.
   */
  logDamage(id, entry) {
    const v = this.shipViews.get(id);
    if (v) { v.remember(entry); (v.replayQ || (v.replayQ = [])).push(entry); return; }
    const log = this.damageLog(id);
    log.push(entry);
    log.made = (log.made || 0) + 1;
    if (log.length > DAMAGE_LOG_MAX) log.shift();
  }

  /**
   * How many milliseconds of a frame may go on work that can wait (`spare`):
   * a hit's crumpling, the ground after a shell. Seven while frames are
   * coming at the screen's own rate, down to four when they are running long,
   * so that a great deal going on at once never makes a slow frame slower.
   */
  pace() {
    const now = performance.now(), ms = Math.min(60, now - (this.pacedAt || now));
    this.pacedAt = now;
    this.beat = (this.beat ?? 16) * 0.92 + ms * 0.08;
    this.spare = Math.max(4, Math.min(7, 7 - (this.beat - 17) * 0.25));
  }

  /** Put kept damage back on rebuilt ships, a few milliseconds a frame. */
  pumpReplays(budget = this.spare ?? 6) {
    ShipFall.frame();
    const all = [];
    let waiting = 0;
    for (const v of this.shipViews.values()) {
      const n = (v.replayQ ? v.replayQ.length : 0) + (v.crumple && v.crumple.job ? 1 : 0);
      if (n) { all.push(v); waiting += n; }
    }
    if (!waiting) return;
    // A little more of the frame the more is waiting, so a ship under fire keeps up.
    const until = performance.now() + budget + Math.min(3, waiting * 0.2);
    // The ship nearest the eye first, where it is seen; every third frame
    // another, turn about, or the nearest would starve the rest.
    const turn = (this.pumpAt = (this.pumpAt || 0) + 1);
    const eye = this.camera && this.camera.position;
    const far = (v) => v.group.position.distanceToSquared(eye) * (v.group.visible ? 1 : 1e6);
    if (all.length > 1 && eye) {
      all.sort((a, b) => far(a) - far(b));
      if (turn % 3 === 0) all.unshift(...all.splice(Math.floor(turn / 3) % all.length, 1));
    }
    for (const v of all) {
      const C = v.crumple;
      if (C && C.job && (v.rupture || v.disposed)) C.job = null;
      for (;;) {
        // One at a time on a ship: each blow falls on what the last one left.
        if (C && C.work(until)) return;
        if (!v.replayQ || !v.replayQ.length || performance.now() >= until) break;
        if (!v.ready(v.replayQ[0], until)) return;
        v.replayOne(v.replayQ.shift());
      }
      if (v.replayQ && !v.replayQ.length) v.replayQ = null;
      if (performance.now() >= until) return;
    }
  }

  /** A ship's view, built: her model, and her searchlights off it. */
  makeShipView(classId, team, isSelf) {
    const v = new ShipView(this.scene, classId, team, isSelf, this.ocean, this.q.plating,
      this.wakes, this.wreck);
    if (v.crumple) v.crumple.later = true;
    // What her steel does when it comes down: the crash and the dust of it
    // on her deck, the splash of it over her side (see shipfall.js).
    v.fallFx = {
      land: (x, y, z, speed, size) => {
        const k = Math.min(1.8, 0.3 + size * 0.2) * Math.min(1, 0.3 + speed / 10);
        this.effects.dust(x, y + 0.3, z, k);
        if (speed > 4) this.effects.strike(x, y, z, 8 + Math.min(30, speed * 2));
      },
      splash: (x, z, speed, size) => this.effects.splashes.splash(x, z, 30 + speed * 3 + size * 25),
    };
    // Monster One's breath lights the sea and the ships round her with a
    // light the battle has had from the start.
    const rig = v.group.userData.monster;
    if (rig && rig.light) rig.light = this.monsterLight(rig.light);
    // Her searchlights, found off her own model and dark until somebody
    // switches one on. See searchlights.js. Her plan is read back from the
    // card in the background (lampPlanAsync) and her lamps are fitted when it
    // is in, rather than the page standing still while it is fetched.
    v.lamps = null;
    const haze = this.lampHaze;
    v.lampsDue = lampPlanAsync(v, this.renderer).then((plan) => {
      if (v.disposed) return;
      try { v.lamps = new ShipLamps(v, plan, haze); } catch { v.lamps = null; }
      // Fitted after her cut shaders may already have been compiled (see
      // warmCuts): the lamps' own are compiled now, or a magazine blowing her
      // apart compiled three of them in the frame it went up.
      if (v.lamps && this.cutWarm && typeof window !== 'undefined') {
        try { this.warmCuts([v]); } catch { /* compiled when first drawn */ }
      }
    }, () => {});
    // A boat's periscopes, down in their wells till she wants them.
    v.masts = v.cls && SCOPES[v.cls.id] ? new ScopeMasts(v) : null;
    return v;
  }

  /**
   * Build a ship of the battle before she is seen, and keep her out of the
   * picture until she is (see getShipView).
   *
   * A ship's view is a few hundred milliseconds of building, and longer for
   * the first of a class. Built when she first came into the snapshot, every
   * one of them was a stall: the whole fleet in the first frame of the
   * battle, after the loading screen had come down, and then every enemy
   * again in the frame his lookouts first sighted her. So the order of battle
   * is built behind the loading screen, a ship at a time (see Battle.prebuild),
   * and each is brought out ready when she is first sighted.
   */
  prebuild(id, classId, team, isSelf) {
    if (this.shipViews.has(id) || (this.parked && this.parked.has(id))) return null;
    const v = BattleScene.prototype.makeShipView.call(this, classId, team, isSelf);
    v.group.visible = false;
    (this.parked || (this.parked = new Map())).set(id, v);
    // And the coarser copies of her she is drawn with at range (see lod.js),
    // made here behind the loading screen rather than a frame at a time once
    // the battle is up.
    try { buildLodsNow(v.group); } catch (e) { console.warn('Steel Currents: ship detail levels', e); }
    return v;
  }

  /** One of the battle's own lights, made like `own`, for Monster One; `own` itself, put on her, if all are out. */
  monsterLight(own) {
    const l = (this.monsterLights || []).find((x) => !x.userData.lent && x.parent === this.scene);
    if (!l) return own;
    // (Put on her by her first pose, if that came first: taken off again
    // before it is ever drawn.)
    if (own.parent) own.parent.remove(own);
    l.color.copy(own.color);
    l.distance = own.distance;
    l.decay = own.decay;
    l.intensity = 0;
    l.userData.lent = true;
    return l;
  }

  removeShipView(id) {
    const v = this.shipViews.get(id);
    if (v) { v.dispose(this.scene); this.shipViews.delete(id); this.dropWarm(v); }
  }

  /**
   * A ship lost sight of. She used to be thrown away and built again when she
   * was sighted next, a few hundred milliseconds of it in the one frame, and
   * then every hit she had ever had put back on her: now she is kept, out of
   * the picture, as she was. One coming to pieces is not, nor any on a card
   * that has already run out of room.
   */
  park(id) {
    const v = this.shipViews.get(id);
    if (!v) return;
    if (v.standIn || v.going || v.rupture || v.severed || v.cls.monster || GPU.level > 0) { this.letGoOf(id); return; }
    this.shipViews.delete(id);
    v.putBy();
    (this.parked || (this.parked = new Map())).set(id, v);
  }

  /** A ship nobody will see again, out of the picture and out of memory. */
  letGoOf(id) {
    const v = this.shipViews.get(id) || this.parked?.get(id);
    if (!v) return;
    this.shipViews.delete(id);
    this.parked?.delete(id);
    v.dispose(this.scene);
    v.letGo();
    this.dropWarm(v);
  }

  /**
   * A coast battery, standing where it was sited.
   *
   * Two nodes: the ground it stands on, and the mounting turning on that
   * ground. With the concrete gone these are open gun pits -- a pedestal, a
   * racer and a revetment of sandbags -- and the pit turns with the gun, which
   * is nearer the truth than swinging a barrel over a revetment that stays put.
   * The apron and the ring belong to the ground and do not move.
   */
  getBatteryView(id, batteryId, team, at = null) {
    let v = this.batteryViews.get(id);
    // Its model was still coming down when it was first seen: ask again until
    // it is in (a fetch that failed is tried afresh every few seconds), then
    // stand the gun up on its ground.
    if (v && v.pending) {
      if (batteryReady(batteryId)) { this.removeBatteryView(id); v = null; }
      else loadBatteries([batteryId]).catch(() => {});
    }
    if (!v) {
      const built = buildBattery(batteryId);
      if (built.pending) loadBatteries([batteryId]).catch(() => {});
      const group = new THREE.Group();
      group.add(built.group);
      this.scene.add(group);
      // What turns is the mounting, not the emplacement. The whole model used
      // to be hung in a spinning group, so a battery coming onto a target
      // dragged its revetment, its decking and its ammunition round with the
      // barrel -- everything in the pit orbiting the pintle, which is what a
      // gun training at an odd angle looked like. A piece whose model has no
      // separate mounting falls back to turning the lot, which is right for a
      // field carriage and harmless for anything else.
      const spin = built.turn.length ? built.turn : [built.group];

      // Whose it is, read from a mile away: the same ring a hull carries.
      const ringGeo = new THREE.RingGeometry(built.span * 0.62, built.span * 0.72, 28);
      ringGeo.rotateX(-Math.PI / 2);
      const marker = new THREE.Mesh(ringGeo, new THREE.MeshBasicMaterial({
        color: team === 0 ? 0x6fd3a0 : 0xe2564f,
        transparent: true, opacity: 0.4, depthWrite: false,
      }));
      marker.position.y = 1.5;
      // After the ground it stands on, which is drawn blended now.
      marker.renderOrder = 2;
      group.add(marker);

      v = {
        group, spin, marker, span: built.span, foot: built.foot, batteryId, team, 
        apron: null, apronY: NaN, apronRev: -1,
        // A rocket launcher's rails and rockets, worked from the wire.
        launcher: built.launcher,
        guns: built.guns,
        roll: built.roll || null,
        fired: -1,
        tank: !!built.group.userData.tank,
        pending: !!built.pending,
        elev: built.launcher ? built.launcher.travel : 0,
        shut: 0,
      };
      this.batteryViews.set(id, v);
    }
    // The ground it stands on, cut to fit the hill it stands on -- and cut
    // again when that changes: a crater in the bank, or the ground going out
    // from under the gun and dropping it, would otherwise leave the old
    // earthwork standing in the air round it or the gun sunk inside it.
    const rev = this.world.groundRev || 0;
    if (at && rev !== v.apronRev && Math.abs(at.y - v.apronY) <= 0.05) {
      // Most craters are nowhere near it. Only the ground it was laid on is
      // worth looking at again, and only when it has actually moved.
      v.apronRev = rev;
      if (v.apronProbe?.some(([x, z, h]) => Math.abs(drawnGround(this.world, x, z) - h) > 0.3)) {
        v.apronY = NaN;
      }
    }
    if (at && !(Math.abs(at.y - v.apronY) <= 0.05)) {
      if (v.apron) {
        v.group.remove(v.apron);
        v.apron.geometry.dispose();
        for (const m of v.apron.material) m.dispose();
      }
      // In the town, the street furniture on the site went with the houses.
      if (!v.apron) this.worksView?.clearProps(at.x, at.z, v.span * 0.8 + 3);
      v.apron = batteryApron(this.world, at, v.span, v.foot, this.landLook);
      v.group.add(v.apron);
      // Its field of fire is cleared: nothing grows before a gun. A tank only wants room to stand.
      this.flora?.keepClear(at.x, at.z, v.tank ? 6 : Math.max(70, v.span * 2.5));
      v.apronY = at.y;
      v.apronRev = rev;
      v.apronProbe = v.apron.userData.probe;
    }
    return v;
  }

  /**
   * A round going off inside a ship, `scale` off the damage it did (see
   * blastScale in game.js): a five-inch hit is a burst the height of her
   * funnel, a battleship's shell in her magazine spaces is a fireball over
   * her whole superstructure.
   */
  shipBurst(x, y, z, scale = 1) {
    // The way the gun-camera film and the newsreels show it: a hard flash,
    // black tongues of wreckage and smoke thrown up out of her round a short
    // dirty fire, and the smoke going on coming off the place after.
    const size = 5 + 7 * scale;
    this.bursts.blast(x, y, z, { size, power: Math.min(1, 0.2 + scale / 2.5) });
    this.effects.burstLight(x, y + 3, z, size);
    this.effects.burstRemains(x, y, z, scale);
  }

  /** Put off finishing compiled shaders (see linkPending) for `sec` seconds. */
  holdLinks(sec) {
    this.linkHold = Math.max(this.linkHold || 0, sec);
  }

  /**
   * A magazine going up. Drawn whole by Effects.magazine now, in the same
   * grim burst as every other blast; kept so older callers need no change.
   */
  magazineBurst() {}

  /**
   * What has been done to a gun ashore, put on her (see gunwreck.js): a blow
   * the battle has just told of, or, for one only now drawn, all she has had.
   */
  gunBlow(ev, batteryId) {
    const logs = this.gunLogs ||= new Map();
    let log = logs.get(ev.id);
    if (!log) logs.set(ev.id, log = []);
    ev.parts = GUN_PARTS[batteryId];
    if (!ev.parts) return;
    // Rifle fire only marks her paint, and enough of it is enough.
    if (ev.cal >= 30 || log.length < 60) log.push(ev);
    if (log.length > 90) log.splice(log.findIndex((q) => q.cal < 30) >= 0 ? log.findIndex((q) => q.cal < 30) : 0, 1);
    const v = this.batteryViews.get(ev.id);
    if (v && !v.pending && !v.tank) this.gunWreck(v, ev.id, false).hit(ev);
  }

  /** The keeper of her damage, made when there is some; and what she had before she was drawn put on her. */
  gunWreck(v, id, past = true) {
    if (!v.wreck) {
      v.wreck = new GunWreck(v, {
        scene: this.scene,
        // Her pit's own floor, and the ground past it.
        floor: (x, z) => (Math.hypot(x - v.group.position.x, z - v.group.position.z) < v.foot + 2
          ? v.group.position.y + 0.05 : Math.max(0, drawnGround(this.world, x, z))),
      });
      const log = this.gunLogs?.get(id) || [];
      for (const ev of past ? log : log.slice(0, -1)) v.wreck.hit(ev, true);
    }
    return v.wreck;
  }

  /** Her damage a frame on. `gd` is what the battle says is broken in her, `al` whether she still fights. */
  stepGun(v, id, dt, gd, al) {
    if (v.pending || v.tank) return;
    if (!v.wreck) {
      if (!gd && al) return;
      // Hurt before anybody here was watching: something like what did it.
      if (!this.gunLogs?.get(id)?.length && gd) {
        const parts = GUN_PARTS[v.batteryId];
        const log = [];
        for (let i = 0; i < parts.length; i++) {
          const l = +gd[i] || 0, m = partMiddle(v.batteryId, i, 0);
          if (l < 2 || !m || /crew|ammo/.test(parts[i])) continue;
          log.push({ id, s: 0, at: m, w: [0.5, -0.5, -0.7], on: i, cal: Math.min(203, BATTERIES[v.batteryId].caliber), th: 1, br: [[i, l]], parts });
        }
        (this.gunLogs ||= new Map()).set(id, log);
      }
      this.gunWreck(v, id);
      if (!al) v.wreck.finish(true);
    }
    if (!al) v.wreck.finish();
    // Her ready charges, paint and rubber burning a while after she is hard hit.
    if (v.wreck.burn > 0) {
      v.wreck.burn -= dt;
      const { p } = v.wreck.place(0, [0, 0.4, -0.12 * Math.min(12, v.span)]);
      this.flames.at(`gun:${id}`, p.x, p.y, p.z, Math.min(0.8, 0.15 + v.wreck.burn / 40), Math.min(6, 2.2 + v.span * 0.12));
    }
    v.wreck.update(dt, this.spare ? Math.min(4, Math.max(1.2, this.spare)) : 2);
  }

  removeBatteryView(id) {
    const v = this.batteryViews.get(id);
    v?.wreck?.dispose();
    if (v) { this.scene.remove(v.group); v.roll?.dispose(); this.batteryViews.delete(id); }
  }

  resize(w, h) {
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
    this.bursts?.resize(h, this.camera.fov);
  }

  update(dt) {
    this.ultraDt = dt;
    this.pace();
    this.pumpReplays();
    const eye = this.camera.position;
    // The hulls what is thrown about can hit (see toss.js): only worth
    // listing while there is anything in the air.
    {
      let any = false;
      for (const v of this.shipViews.values()) if (v.tossed && v.tossed.live.length) { any = true; break; }
      if (any) {
        for (const v of this.shipViews.values()) if (v.cls && v.deckTop == null) v.deckTop = freeboardOf(v.cls) + 1;
        setTossHulls(this.shipViews.values(), (x, y, z, size) => this.debris?.burst(x, y, z, 1 + size * 0.4, 0.4));
      } else setTossHulls([]);
    }
    // Height is left alone: a dome that rose and fell with the bridge would
    // slide the horizon up and down the sky as the camera climbed.
    if (this.sky) this.sky.position.set(eye.x, 0, eye.z);
    this.ocean.update(dt);
    // After the sea has moved and before anything is drawn on it: where every
    // ship is now is where the sea has to keep out of her this frame.
    this.breakers.update(dt, this.camera, this.shipViews.values());
    this.nukeBlast.update(dt, eye);
    this.smokeAir.begin(dt, eye, this.effects.wind);
    this.effects.update(dt, this.camera);
    this.bursts.update(dt, this.camera);
    // The air the smoke goes off on.
    if (this.world) {
      const w = windAt(this.world, this.ocean?.clock ?? this.flames.time);
      this.flames.wind.x = w.x + this.nukeBlast.gust.x * 0.5;
      this.flames.wind.z = w.z + this.nukeBlast.gust.z * 0.5;
    }
    this.worksView?.update(dt, this.camera);
    this.flames.update(dt, this.camera);
    this.wreck.update(dt);
    this.flak.update(dt, this.camera);
    this.bombs.update(dt, this.camera);
    this.nukes.update(dt, this.camera, this.ocean?.clock);
    // The shaders compiled ahead of time and not yet drawn with, finished a
    // little at a time while nothing much is happening, not in the frame they
    // are first wanted (see linkwarm.js). Not while a burst is in its first
    // violent seconds; but once it is only a cloud hanging there -- which is
    // minutes -- the work goes on, or a second warhead found everything
    // compiled since the first still to be linked as its shock got there.
    // The same for a magazine going up: its seconds of fire are the worst
    // moment for one of these to land in (see holdLinks).
    if (this.linkHold > 0) this.linkHold = Math.max(0, this.linkHold - dt);
    if (!this.nukes.busy && !(this.linkHold > 0)) linkPending(this.renderer);
    {
      const all = this.torpsNow || [];
      this.torpedoes.update(dt, all.filter((tp) => tp.k !== 'kaiten'));
      this.kaitens.update(dt, all.filter((tp) => tp.k === 'kaiten'));
    }
    for (const v of this.shipViews.values()) v.hatches?.update(dt);
    this.missiles.update(this.missilesNow || [], dt);
    this.charges.update(dt, this.chargesNow || []);
    this.airMines.update(dt, this.airMinesNow || []);
    this.weather.update(dt, eye);
    this.clouds.update(dt);
    this.skyMat.uniforms.uFlash.value = this.weather.flash ? Math.min(3, this.weather.flash.intensity) : 0;
    this.ocean.material.uniforms.uFlash.value = this.skyMat.uniforms.uFlash.value;
    if (this.bolts) this.bolts.update(this.weather.bolt || 0, eye, this.camera.getWorldDirection(BOLT_LOOK));
    this.oil.update(dt);
    // The lamps that are lit, for the few real lights and the sea's pools.
    {
      const lit = this.litLamps || (this.litLamps = []);
      lit.length = 0;
      for (const v of this.shipViews.values()) {
        if (!v.lamps || !v.group.visible) continue;
        v.lamps.range(v.group.position.distanceTo(this.camera.position));
        v.masts?.update(v.depth || 0, dt);
        v.lamps.lamps.forEach((l, k) => { if (l.on) lit.push({ lamps: v.lamps, k }); });
      }
      this.lampLights.update(lit, this.camera);
    }

    // Burning oil, standing on the water rather than on any ship. She may have
    // gone down a quarter of an hour ago and the sea over her still be alight,
    // which is what the men in the water were actually afraid of.
    //
    // The sheet of light under it belongs to the ocean, which reads the oil
    // map and glows where the oil is alight; this is the flame itself, and the
    // smoke, which on burning fuel oil is thick, black and enormous.
    for (let i = 0; i < this.oil.slicks.length; i++) {
      const sl = this.oil.slicks[i];
      if (sl.burn < 0.06) continue;
      const r = sl.radius;
      const heat = Math.min(1, sl.burn * sl.fade * 1.15);
      if (heat < 0.05) continue;
      // Three patches burning across it rather than one column in the middle:
      // oil burns where it lies thick enough to, which is in the windrows.
      for (let j = 0; j < 3; j++) {
        const a = (j / 3) * Math.PI * 2 + i * 1.7;
        const d = r * (0.14 + 0.42 * (((j * 7 + i * 3) % 5) / 5));
        this.flames.at(`oil${i}:${j}`, sl.x + Math.cos(a) * d, 0.5,
          sl.z + Math.sin(a) * d, heat * 0.85, Math.max(9, r * 0.42));
      }
    }
  }

  /**
   * Redraw the ground if anything has taken a piece out of it.
   *
   * The height field carries craters now, and the terrain mesh is lofted
   * through that field -- so a crater appears by rebuilding the mesh and in no
   * other way. That is not free: a coastal battlefield is fifty thousand
   * quads. So it is done on a revision number rather than on every frame, and
   * held off for a moment after the last change, because a salvo of nine puts
   * nine holes in the same hillside inside a second and there is no sense
   * rebuilding the island nine times.
   */
  syncGround(dt) {
    if (this.scars) this.scars.sync(dt);
    // A rebuild under way is worked a few milliseconds a frame. The ground is
    // one mesh for every island in the battle, and built in one go it was a
    // frame of a third of a second every time a shell took a piece out of a
    // hill -- and more after an atomic burst. What it builds is the same; it
    // goes up when it is finished, a frame or two later.
    if (this.groundJob) return this.workGround();
    const rev = this.world.groundRev || 0;
    if (rev === this.groundRev) return false;
    this.groundWait -= dt;
    if (this.groundWait > 0) return false;
    this.groundRev = rev;
    this.groundWait = 0.45;
    const world = this.world;
    const jobs = [];
    if (this.craterMesh || world.craters?.length) {
      jobs.push({ k: 'craterMesh', job: cratersJob(world, this.craterMat) });
    }
    if (this.isleMesh) jobs.push({ k: 'isleMesh', job: islandsJob(world, this.isleMat) });
    if (this.coastMesh) jobs.push({ k: 'coastMesh', job: world.land?.length ? coastJob(world, this.coastMat) : null });
    this.groundJob = { jobs, done: new Map() };
    return this.workGround();
  }

  /** Work the ground's rebuild for a few milliseconds; put it up when it is done. */
  workGround() {
    const g = this.groundJob;
    const until = performance.now() + Math.min(4, this.spare ?? 4);
    for (const j of g.jobs) {
      if (g.done.has(j.k)) continue;
      if (!j.job) { g.done.set(j.k, null); continue; }
      for (;;) {
        const r = j.job.next();
        if (r.done) { g.done.set(j.k, r.value || null); break; }
        if (performance.now() > until) return false;
      }
    }
    this.groundJob = null;
    for (const j of g.jobs) {
      const old = this[j.k];
      const made = g.done.get(j.k);
      if (old) {
        this.scene.remove(old);
        if (j.k === 'craterMesh') {
          old.geometry.dispose();
        } else {
          old.traverse((o) => { if (o.geometry) o.geometry.dispose(); });
        }
      }
      if (made) this.scene.add(made);
      this[j.k] = made;
    }
    // The trenches are lofted on the land as drawn, and that has just moved.
    if (this.scars) this.scars.invalidate();
    this.shore?.setMeshes([this.isleMesh, this.coastMesh, this.craterMesh]);
    return true;
  }

  render() {
    // The wake map first: the water is about to be displaced by it, so it has
    // to describe this frame rather than the last one.
    this.wakes.render(this.renderer, this.camera);
    this.wakes.bind(this.ocean.material.uniforms);
    this.ocean.prepare(this.renderer);
    this.ocean.lightBy(this.effects.lights, this.camera);
    // The glow round them in the air, which Ultra gets from its bloom.
    this.halos.update(this.effects.lights, this.camera, !!this.ultra || !!this.under);
    // The sky's cloud, some more of it, until all of it is up: most of it behind
    // the loading screen, and after that a little at a time.
    this.skyFrames = (this.skyFrames || 0) + 1;
    this.clouds.prepare(this.renderer, this.skyFrames < 24 ? 8 : 2);
    if (this.shore) {
      const t = this.ocean.material.uniforms.uTime.value;
      this.shore.update(this.renderer, this.camera, this.ocean.material.uniforms);
      this.landLook.u.uLandTime.value = t;
      // The first pictures of a battle are drawn behind the loading screen.
      this.landFrames = (this.landFrames || 0) + 1;
      this.flora.update(this.camera, t, this.landFrames < 12 ? 40 : 2.5);
      this.flora.group.visible = !this.under;
    }
    // And the oil, which the water is about to be shaded by. Costs nothing at
    // all until there is a wreck making some.
    this.oil.render(this.renderer, this.camera);
    this.oil.bind(this.ocean.material.uniforms);
    if (this.under) {
      const at = this.camera.position, over = [];
      for (const v of this.shipViews.values()) {
        const g = v.group;
        if (!g || !g.visible || !v.cls) continue;
        over.push({ x: g.position.x, z: g.position.z, heading: g.rotation.y, length: v.cls.hull.length, beam: v.cls.hull.beam });
      }
      this.water.update(this.camera, this.ocean.heightAt(at.x, at.z), this.ocean.material.uniforms.uTime.value, this.lookOff, over);
    }
    // An atomic burst's cloud, and its fire's light on the sea.
    this.nukes.prepare(this.renderer, this.camera, { wind: this.nukeBlast.live.length ? this.nukeBlast.calm : this.effects.wind, off: !!this.under });
    {
      const u = this.ocean.material.uniforms;
      this.nukes.fireOn(u.uNukeAt.value, u.uNukeTint.value);
    }
    this.water.begin();
    // What has gone off under the sea, if the eye is down there to see it.
    this.effects.underwater.prepare(this.renderer, this.camera, this.water);
    if (this.ultra) this.ultra.under = !!this.under;
    this.showBorder();
    this.skyLight.update();
    this.shadow?.update(this.ultraDt || 1 / 60, this.ultraRoots(), this.groundMeshes());
    if (this.ultra) {
      // Drawn first, it leaves every matrix as the frame wants it: they are not worked out twice.
      const set = this.mirror?.render(this.camera, this.ultraRoots(), this.groundMeshes(), { off: !!this.under, shadow: this.shadow });
      this.scene.matrixWorldAutoUpdate = !set;
      try { renderCulled(this.renderer, this.scene, this.camera, () => this.ultra.render()); } finally { this.scene.matrixWorldAutoUpdate = true; }
    } else {
      renderCulled(this.renderer, this.scene, this.camera);
    }
    this.water.end();
    // And the shock of an atomic burst, over all of it (see nuke.js).
    this.nukes.renderShock(this.renderer, this.camera);
  }

  /**
   * Every ship's materials as they are drawn once she has been cut or blown
   * apart, compiled while nothing is happening. A torn hull is drawn with its
   * own shaders -- the tear is cut into them -- and they used to be compiled
   * the instant a magazine went up, on top of everything else that instant
   * costs. The materials are kept until the battle ends, because a program
   * nobody holds is thrown away.
   */
  warmCuts(views = this.shipViews.values()) {
    views = [...views];
    const w = this.cutWarm || (this.cutWarm = { mats: new Set(), owned: new Map(), bare: null, seen: new Set(), U: cutUniforms(0, 1, 0.5) });
    const scene = new THREE.Scene();
    // Her insides, too: built only when she is opened up, and cut with her.
    const inside = new THREE.Group();
    // (Her insides carry no normals; neither does this.)
    if (!w.bare) { w.bare = new THREE.BoxGeometry(1, 1, 1); w.bare.deleteAttribute('normal'); w.bare.deleteAttribute('uv'); }
    inside.add(new THREE.Mesh(w.bare, interiorMaterial()));
    for (const view of [{ group: inside }, ...views]) {
      if (!view || !view.group) continue;
      const hold = (m, q) => this.holdWarm(view, m, q);
      view.group.traverse((o) => {
        if (!(o.isMesh || o.isInstancedMesh) || !o.material) return;
        for (const q of Array.isArray(o.material) ? o.material : [o.material]) {
          const key = `${q.uuid}|${o.isInstancedMesh ? 1 : 0}`;
          if (w.seen.has(key)) continue;
          w.seen.add(key);
          // And as it is drawn once a blast has charred her (see blastSteps):
          // the same material, coloured per vertex.
          if (!q.vertexColors && !q.isShaderMaterial && !o.isInstancedMesh) {
            const vc = q.clone();
            vc.vertexColors = true;
            hold(vc, q);
            const vm = new THREE.Mesh(o.geometry, vc);
            vm.frustumCulled = false;
            scene.add(vm);
          }
          // Once, and cut again: a magazine tears her across twice, and a
          // piece of a piece is cut a third time -- each its own shader.
          let m = q;
          for (let depth = 0; depth < 3; depth++) {
            m = cutMaterial(m, w.U);
            if (!m) break;
            hold(m, q);
            // On her own geometry: what attributes it has is part of the
            // shader too.
            const mesh = o.isInstancedMesh ? new THREE.InstancedMesh(o.geometry, m, 1) : new THREE.Mesh(o.geometry, m);
            mesh.frustumCulled = false;
            scene.add(mesh);
          }
        }
      });
    }
    // Her plating as it is drawn once it has been holed (see shellholes.js):
    // put on her at the first hit, and compiled now rather than then.
    for (const view of views) {
      for (const [geo, m] of (view && view.holes && view.holes.warm) || []) {
        const key = `${m.uuid}|holes`;
        if (!geo || w.seen.has(key)) continue;
        w.seen.add(key);
        this.holdWarm(view, m, m);
        const mesh = new THREE.Mesh(geo, m);
        mesh.frustumCulled = false;
        scene.add(mesh);
      }
    }
    if (!scene.children.length) return;
    // Compiled under the battle's own lights and fog, which are part of
    // what a shader is: without them these would be the wrong programs.
    try {
      const r = this.renderer;
      const done = r.compileAsync ? r.compileAsync(scene, this.camera, this.scene) : r.compile(scene, this.camera, this.scene);
      done?.catch?.(() => {});
    } catch { /* drawn the first time it is needed instead */ }
  }

  /** A shader made ready for `view`, off her material `q`, held till the battle or she is over. */
  holdWarm(view, m, q) {
    const w = this.cutWarm;
    w.mats.add(m);
    let list = w.owned.get(view);
    if (!list) w.owned.set(view, list = []);
    list.push([m, q]);
  }

  /**
   * And hers let go of with her. A material knows the plate it is drawn on, so
   * any of these kept the whole of a ship that had gone: her hull, everything
   * torn in it, and the tables of both. What ships still here are drawn with
   * too stays ready for them.
   */
  dropWarm(view) {
    const w = this.cutWarm, list = w && w.owned.get(view);
    if (!list) return;
    w.owned.delete(view);
    const used = new Map();
    for (const views of [this.shipViews.values(), this.parked?.values() || []]) {
      for (const v of views) {
        if (v !== view) v.group.traverse((o) => { for (const q of Array.isArray(o.material) ? o.material : [o.material]) if (q && !used.has(q)) used.set(q, v); });
      }
    }
    for (const [m, q] of list) {
      const heir = used.get(q);
      if (heir) { this.holdWarm(heir, m, q); continue; }
      w.mats.delete(m);
      m.dispose();
    }
  }

  /**
   * The battle is over: give back everything it put on the GPU.
   *
   * The renderer outlives the battle -- the harbour, the yard and the next
   * action all draw with it -- and it holds on to every geometry, material,
   * texture and render target it has ever been handed until each is disposed.
   * Nothing was, so every battle left its fleet behind in memory: some five
   * hundred meshes and well over a hundred megabytes a time, until a phone
   * that had fought three or four actions ran out and the page died. Anything
   * shared with what comes next (a hull kept for the targeting panel, a
   * texture made once) is simply uploaded again the next time it is drawn.
   */
  /**
   * Ultra Graphics taken off in the middle of a battle, because the device
   * could not keep up with it (see the check in main.js): the finishing
   * chain, the shadows, the sea's Ultra shading, the sun on the smoke and the
   * fires past white. The Ultra sky and its lightning stay: they cost little.
   */
  dropUltra() {
    if (!this.ultra) return;
    try { this.ultra.dispose(); } catch { /* half built */ }
    this.ultra = null;
    this.mirror?.dispose();
    this.mirror = null;
    UltraFX.unboostAdditive(this.scene);
    const bm = this.effects?.blasts?.mat;
    if (bm && bm.defines && 'HDR' in bm.defines) { delete bm.defines.HDR; bm.needsUpdate = true; }
    if (this.effects) this.effects.flashGain = 1;
    const om = this.ocean.material;
    if ('ULTRA' in om.defines) {
      delete om.defines.ULTRA;
      om.needsUpdate = true;
    }
  }

  /** Everything told what it casts and takes, so its shaders are compiled as they will be drawn. The target they are drawn into. */
  readyToWarm() {
    if (this.shadow) {
      for (const g of this.ultraRoots()) this.shadow.tag(g);
      for (const v of this.parked?.values() || []) this.shadow.tag(v.group);
      for (const g of this.groundMeshes()) this.shadow.tag(g, false);
    }
    return this.ultra ? this.ultra.target : null;
  }

  /** What the sun's shadows only fall on. */
  groundMeshes() { return [this.isleMesh, this.coastMesh, this.craterMesh]; }

  /** What the sun throws shadows from: the ships and the guns ashore. */
  ultraRoots() {
    const out = [];
    for (const v of this.shipViews.values()) out.push(v.group);
    for (const v of this.batteryViews.values()) out.push(v.group);
    return out;
  }

  dispose() {
    // Nothing of this battle is waiting to have its detail levels made.
    resetLods();
    releaseBatteries();
    if (this.ultra) { this.ultra.dispose(); this.ultra = null; }
    this.mirror?.dispose();
    this.mirror = null;
    this.shadow?.dispose();
    this.skyLight?.dispose();
    if (this.bolts) { this.bolts.dispose(); this.bolts = null; }
    this.halos?.dispose();
    this.effects?.underwater?.dispose();
    if (this.water) { this.water.dispose(); this.water.on = false; }
    this.clouds?.dispose();
    unbindWarm(this.scene);
    const keep = new Set([this.renderer, this.camera, this.scene, this.world]);
    const free = (v) => {
      if (!v || typeof v !== 'object' || keep.has(v) || v.isObject3D) return;
      if (v.isMaterial || v.isBufferGeometry || v.isTexture) return;
      if (typeof v.dispose === 'function') { try { v.dispose(); } catch { /* half built */ } }
    };
    for (const v of Object.values(this)) free(v);
    for (const views of [this.shipViews.values(), this.parked?.values() || []]) {
      for (const view of views) {
        for (const v of Object.values(view)) free(v);
        view.disposed = true;
      }
    }
    const geos = new Set(), mats = new Set(), texs = new Set();
    const texOf = (x) => { if (x && x.isTexture) texs.add(x); };
    this.scene.traverse((o) => {
      if (o.geometry) geos.add(o.geometry);
      const m = o.material;
      for (const x of Array.isArray(m) ? m : m ? [m] : []) mats.add(x);
      if (o.isInstancedMesh || o.isBatchedMesh) { try { o.dispose(); } catch { /* gone */ } }
    });
    for (const m of mats) {
      for (const k of Object.keys(m)) texOf(m[k]);
      if (m.uniforms) for (const u of Object.values(m.uniforms)) texOf(u && u.value);
    }
    if (this.cutWarm) {
      for (const m of this.cutWarm.mats) mats.add(m);
      if (this.cutWarm.bare) geos.add(this.cutWarm.bare);
      this.cutWarm = null;
    }
    texOf(this.scene.background);
    texOf(this.scene.environment);
    for (const g of geos) g.dispose();
    for (const m of mats) m.dispose();
    for (const t of texs) if (!t.userData?.shared) t.dispose();   // (the films are every scene's: sheets.js)
    this.scene.clear();
    for (const views of [this.shipViews.values(), this.parked?.values() || []]) for (const v of views) v.empty();
    this.shipViews.clear();
    this.parked?.clear();
    this.damageLogs?.clear();
    this.gunLogs?.clear();
    letGoGrids();
    if (this.renderer.renderLists) this.renderer.renderLists.dispose();
    queueMicrotask(() => this.letGo());
  }

  /**
   * Hold on to nothing. The page's own buttons keep the last battle they were
   * wired to until the next one takes them over, and a battle keeps its scene:
   * its ships' plating, its aircraft and its effects stayed in memory (300 MB
   * and more) all through the title and the building of the next, which a
   * tablet hasn't the room for. Run once whatever called dispose() has
   * finished with this frame.
   */
  letGo() {
    const keep = new Set(['renderer', 'camera', 'scene', 'world', 'q', 'shipViews', 'batteryViews']);
    for (const k of Object.keys(this)) {
      const v = this[k];
      if (!keep.has(k) && v && (typeof v === 'object' || typeof v === 'function')) this[k] = null;
    }
    this.shipViews.clear();
    this.batteryViews.clear();
  }
}
