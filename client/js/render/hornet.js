// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Hornet, CV-8: the last of the three Yorktowns, laid down at Newport News in 1939 to her
// sisters' drawings because there was no time to draw a better ship, and in commission for a
// year and six days. In April 1942 she took sixteen Army B-25s to within six hundred and fifty
// miles of Tokyo and flew them off her deck -- the Doolittle raid -- with her own air group
// struck below because there was nowhere else to put it. At Midway her Torpedo Eight went in
// alone in their Devastators and one man of fifteen came back. She was sunk at Santa Cruz that
// October.
//
// She is drawn as she fought that last battle: unblistered, eight open 5-inch at the corners
// of her flight deck, five quadruple 1.1-inch, thirty-two Oerlikons, the CXAM out of the
// California over her tripod. Her hull, her island and every gun of hers were modelled in
// Blender off her class's own offsets, the Navy's booklet of general plans and photographs of
// her of 1941 and 1942 (build/ships/hornet.py), cut for the game by
// build/prepare-hornet-hull.mjs, and are put together by carrier.js with her planking, her three
// lifts, her hangar and her air group, and her deck evolution. What is only hers is here: the
// deckload, sixteen B-25s ranged aft in two staggered rows, which go off her one at a time
// before anything of hers can come up a lift.
//
// Local frame, as everywhere else: +Z is the bow, +Y is up, y = 0 is the waterline, and
// starboard is -X.

import * as THREE from '../../../vendor/three.module.js';
import * as D from './hornetHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { DECK_RUN } from '../../../shared/sim.js';
import { mitchell } from './planekit.js';
import { KIT } from './kitPlane.js';
import { mergeMoving } from './merge.js';
import { engineStart } from './deckengine.js';
import { AERO, launchProfile } from './aero.js';
import { propBlur, propRate, deckClock, rowSpeed } from './deckplane.js';

const SHIP = carrier({
  id: 'hornet', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: SATSUMA_GEAR, look: 'satsuma', weathered: true, lift: false,
  // The middle one stands seven and a half feet to starboard of her centreline, abaft her island.
  lifts: [
    { z: 81.31, hw: 7.50, hd: 6.77, ch: 0.5 },
    { z: -26.10, x: -2.33, well: true, hw: 6.81, hd: 7.50, ch: 0.5 },
    { z: -98.95, hw: 6.95, hd: 7.44, ch: 0.5 },
  ],
  // Her after lift is abaft her wires: aeroplanes are struck down by the one amidships.
  strike: 1,
  hangar: { y: 7.65, top: 13.11, z: [-106.5, 91.4], hw: 9.6, open: true, gallery: false, under: 7.35 },
  citadel: { z: [-73, 69], deck: 3.0, top: 3.4, foot: -3.2 },
  // Her deck is rolled down at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.25, 0.32] },
});

export const { WORKS, LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const hornetSurfaceY = SHIP.surfaceY;
export const hornetParts = SHIP.parts;

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const ease = (k) => { const c = clamp(k, 0, 1); return c * c * (3 - 2 * c); };
/** Her wheels are at a B-25's origin: how far over the planking she is put. */
const ON = 0.04;

// ------------------------------------------------------------ the deckload --

/** How many B-25s she carries on her deck. */
export const B25_COUNT = 16;
/**
 * Where each of them is ranged, the first to go first, how she is turned on
 * the deck, and how she taxis from there to where she starts her run: from
 * abaft her island to her round-down, the first already on the line with a
 * hundred and thirty metres of deck in front of her, the rest in two
 * staggered rows angled in under each other's wings the way the Doolittle
 * deckload was, every one of them at her full 20.6 m of span and every wheel
 * on the deck.
 *
 * Each taxis under her own power, steered: straight on along the way she is
 * pointing for `s0` metres, then round in one S-bend onto the line, her nose
 * along her path all the way and never round tighter than a circle of
 * eight and a half metres, to `spot`, where she runs up and goes. `l1` and `l2`
 * are how far her bend reaches out of her heading at each end of it, as
 * fractions of the deck it covers. Packed off her own shape, aeroplane by
 * aeroplane, with what each sweeps on her taxi and her run kept clear of
 * every one ranged behind her by a third of a metre, and of her island.
 */
export const DECKLOAD = [
  { x: 2, z: -11, yaw: 0, spot: -11, s0: 0, l1: 0, l2: 0 },
  { x: 11, z: -21, yaw: -0.1, spot: -1, s0: 0, l1: 0.4, l2: 0.45 },
  { x: -5, z: -27.25, yaw: 0.7, spot: -10, s0: 0, l1: 0.4, l2: 0.75 },
  { x: 9.5, z: -38, yaw: -0.1, spot: -12, s0: 0, l1: 0.4, l2: 0.45 },
  { x: -8.5, z: -40.5, yaw: 0.5, spot: -15, s0: 0, l1: 0.3, l2: 0.45 },
  { x: 2.5, z: -51, yaw: 0.3, spot: -25, s0: 0, l1: 0.4, l2: 0.35 },
  { x: -9.5, z: -55.75, yaw: 0.7, spot: -30, s0: 5, l1: 0.4, l2: 0.35 },
  { x: 10.5, z: -61.5, yaw: -0.5, spot: -36, s0: 0, l1: 0.3, l2: 0.45 },
  { x: -7, z: -68.75, yaw: 0.2, spot: -43, s0: 0, l1: 0.4, l2: 0.45 },
  { x: 8, z: -75.25, yaw: -0.1, spot: -50, s0: 0, l1: 0.4, l2: 0.45 },
  { x: -5, z: -84.75, yaw: -0.3, spot: -59, s0: 0, l1: 0.4, l2: 0.35 },
  { x: 8.5, z: -90.25, yaw: -0.5, spot: -65, s0: 0, l1: 0.4, l2: 0.35 },
  { x: -7, z: -99, yaw: -0.2, spot: -73, s0: 0, l1: 0.5, l2: 0.45 },
  { x: 9, z: -104.25, yaw: -0.5, spot: -79, s0: 0, l1: 0.4, l2: 0.35 },
  { x: -4.5, z: -113.75, yaw: 0.1, spot: -88, s0: 3, l1: 0.4, l2: 0.45 },
  { x: 10, z: -117.75, yaw: -0.4, spot: -92, s0: 0, l1: 0.7, l2: 0.25 },
];
/** Where she starts her run from. */
export const b25Spot = (i) => DECKLOAD[i].spot;
/** The line the B-25s run down, a little to port of her centreline so a wingtip clears her island. */
export const B25_LANE = 2.0;
/** How fast a B-25 taxis, metres a second: a man walking briskly beside her wingtip. */
const B25_TAXI_SPEED = 2.6;

const b25Paths = new Map();
/**
 * Her taxi from where she is ranged to her spot, as `pose(u)` -- where she is
 * and which way she points with `u` of the way gone, by distance -- and how
 * far it is.
 */
export function b25Taxi(i) {
  if (b25Paths.has(i)) return b25Paths.get(i);
  const d = DECKLOAD[i];
  const pts = [];
  const sx = Math.sin(d.yaw), cz = Math.cos(d.yaw);
  for (let s = 0; s < d.s0; s += 0.25) pts.push([d.x + sx * s, d.z + cz * s, d.yaw]);
  const a = [d.x + sx * d.s0, d.z + cz * d.s0];
  const D = d.spot - a[1];
  if (D > 0.5) {
    const p1 = [a[0] + sx * D * d.l1, a[1] + cz * D * d.l1], p2 = [B25_LANE, d.spot - D * d.l2], p3 = [B25_LANE, d.spot];
    for (let k = 0; k <= 100; k++) {
      const u = k / 100, v = 1 - u;
      const x = v * v * v * a[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u * u * u * p3[0];
      const z = v * v * v * a[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u * u * u * p3[1];
      const dx = 3 * v * v * (p1[0] - a[0]) + 6 * v * u * (p2[0] - p1[0]) + 3 * u * u * (p3[0] - p2[0]);
      const dz = 3 * v * v * (p1[1] - a[1]) + 6 * v * u * (p2[1] - p1[1]) + 3 * u * u * (p3[1] - p2[1]);
      pts.push([x, z, Math.atan2(dx, dz)]);
    }
  } else pts.push([d.x, d.z, d.yaw]);
  // Measured along, so she goes at an even pace round the bend.
  const at = [0];
  for (let k = 1; k < pts.length; k++) at.push(at[k - 1] + Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]));
  const length = at[at.length - 1];
  const pose = (u) => {
    const want = Math.max(0, Math.min(1, u)) * length;
    let k = 1;
    while (k < at.length - 1 && at[k] < want) k++;
    const f = at[k] > at[k - 1] ? (want - at[k - 1]) / (at[k] - at[k - 1]) : 1;
    const A = pts[k - 1], B = pts[Math.min(k, pts.length - 1)];
    return { x: A[0] + (B[0] - A[0]) * f, z: A[1] + (B[1] - A[1]) * f, yaw: A[2] + (B[2] - A[2]) * f };
  };
  const out = { pose, length, time: length / B25_TAXI_SPEED };
  b25Paths.set(i, out);
  return out;
}

/** The sixteen B-25s ranged on her deck, each its own group so it can go. */
function deckload(g) {
  return DECKLOAD.map((d) => {
    const holder = new THREE.Group();
    holder.userData.dynamic = true;
    // Sixteen of her drawn whole is most of a million triangles: past
    // sixty metres each is her coarse one.
    const p = new THREE.LOD();
    p.position.set(d.x, fdY(d.z) + ON, d.z);
    p.rotation.y = d.yaw;
    p.addLevel(mitchell(new THREE.Group(), 0, 0, 0, 0, false, {}), 0);
    const far = mitchell(new THREE.Group(), 0, 0, 0, 0, false, { lod: true });
    far.visible = false;
    p.addLevel(far, 60, 0.05);
    p.userData.dynamic = true;
    holder.add(p);
    g.add(holder);
    return holder;
  });
}

// Her engines started where she is ranged, the taxi round onto the line -- as long as her own
// path is (see b25Taxi) -- and the run-up against the brakes with her flaps full down.
const START = 1.6;
const RUNUP = 2.0;
const taxied = (i) => START + b25Taxi(i).time;
const rolls = (i) => taxied(i) + RUNUP;

/**
 * One B-25's evolution, `run` seconds into it on her own clock: engines, the taxi, the run-up
 * with her brakes on, and the run itself flown out of the profile her own weight and wing were
 * integrated into. Leaves her where she stands; returns her power and how fast she is going.
 */
function fly(deck, run) {
  const { plane, b25: i, spot, profile: pr } = deck;
  const p = plane.group, gear = plane.gear || (() => {});
  if (run < taxied(i)) {
    // Steered round onto the line, her nose along her path, off slowly and onto it slowly.
    const at = b25Taxi(i).pose(ease(Math.max(0, run - START) / (taxied(i) - START)));
    gear(0);
    p.position.set(at.x, fdY(at.z) + ON, at.z);
    p.rotation.set(0, at.yaw, 0);
    return [run < START ? 0.12 : 0.24, 0];
  }
  if (run < rolls(i)) {
    const power = 0.3 + 0.7 * Math.min(1, (run - taxied(i)) / RUNUP);
    p.position.set(B25_LANE, fdY(spot) + ON, spot);
    p.rotation.set(-0.006 * Math.sin((run - taxied(i)) * 22) * power, 0, 0);
    return [power, 0];
  }
  const k = clamp(Math.round((run - rolls(i)) / pr.dt), 0, pr.rows.length - 1);
  const [s, h, th, up] = pr.rows[k];
  const z = spot + s;
  p.position.set(B25_LANE, Math.max(fdY(Math.min(z, FD_FWD)), FD) + ON + h, z);
  p.rotation.set(-th, 0, 0);
  const off = pr.bow >= 0 ? run - rolls(i) - pr.bow : -1;
  gear(up && off > 0 ? Math.min(1, off / 3.0) : 0);
  return [1, rowSpeed(pr, k)];
}

export function buildHornet() {
  const built = SHIP.build();
  const g = built.group, deck = g.userData.deck, plane = deck.plane;
  // The one that goes rides the group her own aeroplanes do; the sixteen stand where they are ranged.
  const body = mitchell(plane.group, 0, 0, 0, 0, false, {});
  const prop = body.userData.prop || null;
  plane.kinds.mitchell = {
    body, prop, props: body.userData.props || (prop ? [prop] : []), wings: null,
    fold: null, gear: body.userData.gear || null, blur: propBlur(prop), exhaust: KIT.mitchell.exhaust,
  };
  make('torpedo', tbd(plane, 0, 0, 0, 0, true, false, {}), KIT.devastator.exhaust);
  make('fighter', hellcat(plane, 0, 0, 0, 0, false, {}), KIT.hellcat.exhaust);
  make('dive', sbd(plane, 0, 0, 0, 0, false, {}), KIT.dauntless.exhaust);
  const b25 = mitchell(plane, 0, 0, 0, 0, false, {});
  make('mitchell', b25, KIT.mitchell.exhaust);
  const out = { group: plane, kinds, role: 'torpedo' };
  out.pick = (role) => {
    const r = kinds[role] ? role : 'torpedo';
    for (const [k, v] of Object.entries(kinds)) v.body.visible = k === r;
    const k = kinds[r];
    out.role = r;
    out.prop = k.prop; out.props = k.props; out.wings = k.wings; out.fold = k.fold; out.gear = k.gear;
    out.blur = k.blur; out.exhaust = k.exhaust;
  body.visible = false;
  const b25s = deckload(g);
  mergeMoving(g);
  Object.assign(deck, { b25: 0, b25Left: B25_COUNT, hold: true, flush: 1 });
  const profiles = new Map();
  const profile = (i) => {
    if (!profiles.has(i)) profiles.set(i, launchProfile(AERO.mitchell, FD_FWD - b25Spot(i)));
    return profiles.get(i);
  };
  const own = { step: g.userData.step, launch: g.userData.launch, recover: g.userData.recover };
  const bombing = () => plane.role === 'mitchell' && deck.launchAt != null && !deck.airborne;
  /**
   * How many B-25s are still on her deck, off the wire. Those that have gone are gone from the
   * front of the deckload; the one on the line is drawn by the deck plane and not where she was
   * ranged. While any is left no lift moves: they are standing on two of them.
   */
  g.userData.deckload = (n) => {
    deck.b25Left = clamp(n | 0, 0, B25_COUNT);
    deck.hold = deck.b25Left > 0;
    const flying = bombing() ? deck.b25 : -1;
    b25s.forEach((h, i) => { h.visible = i >= B25_COUNT - deck.b25Left && i !== flying; });
  };
  g.userData.launch = (t, role, dur = DECK_RUN, kind = null, index = null, load = null) => {
    if (kind !== 'mitchell') { own.launch(t, role, dur, kind, index, load); return; }
    const i = clamp(index ?? (B25_COUNT - deck.b25Left), 0, B25_COUNT - 1);
    plane.pick('mitchell');
    const pr = profile(i), end = pr.rows[pr.rows.length - 1], spot = b25Spot(i);
    Object.assign(deck, {
      launchAt: t, landAt: null, stowed: false, airborne: false, engine: {}, dur, b25: i, spot, profile: pr,
      endPose: { x: B25_LANE, y: FD + end[1] + ON, z: spot + end[0], pitch: end[2] },
    });
    b25s[i].visible = false;
    plane.group.visible = true;
  };
  g.userData.recover = (t, role = null) => own.recover(t, role === 'mitchell' ? null : role);
  g.userData.step = (t) => {
    if (!bombing()) { own.step(t); return; }
    const dt = clamp(t - (deck.lastT ?? t), 0, 0.5), at = deck.launchAt, pr = deck.profile;
    // Her lifts, held flush under the rest of them.
    const hold = deck.hold;
    deck.launchAt = null; deck.hold = true;
    own.step(t);
    deck.launchAt = at; deck.hold = hold;
    if (plane.group.parent !== g) return;
    const raw = rolls(deck.b25), flown = pr.rows.length * pr.dt;
    const clock = deckClock(raw, flown, deck.dur ?? DECK_RUN), run = clock.at(t - at);
    if (run < 0) return;
    if (run >= raw + flown) {
      deck.airborneAt = t;
      deck.airborne = true;
      plane.group.visible = false;
      if (plane.gear) plane.gear(1);
      return;
    }
    plane.group.visible = true;
    const [power, speed] = fly(deck, run);
    const rate = propRate(engineStart(deck.engine || (deck.engine = {}), run >= 1.2, t - at - 1.2 / clock.pace,
      power, dt, deck.fx, plane.group, plane.exhaust), speed, pr.vr);
    for (const h of plane.props || []) h.rotation.z += rate * dt;
    if (plane.blur) plane.blur(rate);
  };
  g.userData.b25s = b25s;
  return built;
}

/** Kept for the tests and for anything that only wants the lifts moved. */
export const stepLifts = (lifts, t) => stepDeck({ lifts, plane: null, launchAt: null }, t);
