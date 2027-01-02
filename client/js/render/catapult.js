// The catapult evolution, which is the same aboard every ship that has one.
//
// A cruiser and a battleship both fly their scouts off the quarterdeck the same
// way -- train out, wind up, shoot -- and both of them have to do it on the
// simulation's clock, so that the aeroplane leaves the end of the girder on the
// tick her flight goes on the plot. The girders themselves differ from ship to
// ship and each builds her own; what happens on them does not, and this is it.
//
// A `rig` is the handful of figures that describe one ship's installation: how
// far the car sits back at rest, how much track it has ahead of it, how far the
// turntable trains out, and how long each part of the evolution takes.
//
// A catapult is stowed fore and aft pointing ahead, and trains out by `sgn`
// times the rig's figures -- unless it carries a `base`, the bearing it is
// stowed about instead: a Baltimore's point astern from turntables at their
// forward ends, and train out over her quarters.

import * as THREE from '../../../vendor/three.module.js';
import { audio } from '../audio.js';
import { AERO, catapultProfile } from './aero.js';
import { engineStart } from './deckengine.js';
import { propBlur, propRate } from './deckplane.js';
import { KIT } from './kitPlane.js';

/** Ease in and out, for anything that starts and stops. */
const smooth = (u) => { const c = Math.min(1, Math.max(0, u)); return c * c * (3 - 2 * c); };

/** How much track the buffers at the end of it need to stop the car in, once she has gone on without it. */
const BUFFER = 0.9;
/** And how much of it they take, short of the blocks at the very end of her rails. */
const STOP = 0.6;

/**
 * A shot, off the integrated one (aero.js) and off the film of one -- the De Ruyter's Fokker being
 * put off her, in a newsreel of May 1936 -- as rows of `[distance along the track, height, nose up,
 * off the car, bank]`.
 *
 * The charge is at its hardest as it goes, so the push is; she is off the car a metre short of the
 * end, where the buffers have it. Her nose comes up as she leaves it and goes on a little past where
 * her pilot wants it, comes back level inside a second, and she hangs there, a hand lower, while the
 * speed comes; and by the time she is climbing she has a wing down and is turning away.
 */
function shotRows(aero, stroke) {
  const base = catapultProfile(aero, stroke), { dt } = base;
  const from = base.rows.findIndex((r) => r[3]), vEnd = (base.rows[from][0] - base.rows[from - 1][0]) / dt;
  const rows = [[0, 0, 0, 0, 0]];
  // The push falling off by half along the stroke, and the same speed at the end of it.
  const k = (vEnd * vEnd) / (2 * stroke * 0.8);
  let v = 0, x = 0, t = 0;
  while (x < stroke) {
    t += dt;
    v += k * (1.1 - 0.6 * (x / stroke)) * Math.min(1, t / 0.06) * dt;
    x = Math.min(stroke, x + v * dt);
    const off = x > stroke - BUFFER;
    rows.push([x, 0, 0.012 * smooth(t / 0.12) + (off ? 0.02 : 0), off ? 1 : 0, 0]);
  }
  let nose = rows[rows.length - 1][2], rate = 0.35;
  for (let i = from; i < base.rows.length; i++) {
    const a = (i - from) * dt, [s, h, path] = base.rows[i];
    const want = path + 0.075 + 0.075 * Math.exp(-((a - 0.25) ** 2) / 0.05);
    rate += ((want - nose) * 90 - rate * 14) * dt;
    nose += rate * dt;
    const sag = 0.15 * (a / 0.65) * Math.exp(1 - a / 0.65);
    rows.push([s, h - sag, nose, 1, 0.03 * Math.sin(a * 5) * Math.exp(-a * 1.6) + 0.16 * smooth((a - 1) / 2.6)]);
  }
  return { dt, rows };
}

/** Which side of her a catapult throws its aeroplane out to: +1 starboard. */
function sideOf(c, R) {
  const x = Math.sin((c.base || 0) + c.sgn * R.OUT);
  if (Math.abs(x) > 0.1) return Math.sign(x);
  return Math.sign(c.group.position.x) || c.sgn || 1;
}

const PUFF = new THREE.Vector3();
/** A point in a catapult's own frame, in the world. */
function at(c, x, y, z) {
  c.group.updateMatrixWorld(true);
  return c.group.localToWorld(PUFF.set(x, y, z));
}

/**
 * The charge going off in the breech, which is the thing everybody on the quarterdeck sees of a
 * launch before they see the aeroplane go: a five-inch powder charge, so a flat bang, a flash at the
 * charge house and a ball of grey smoke. A German one is worked by compressed air, and has only a
 * thump and a cloud of white off it.
 */
function charge(deck, c) {
  const { fx, rig: R } = deck;
  const p = at(c, 0, 1.4, R.BACK + 0.9);
  if (typeof window !== 'undefined') {
    const w = { x: p.x, y: p.y, z: p.z };
    if (deck.air) audio.burst?.({ f: 900, q: 0.5, dur: 0.9, gain: 0.35, at: w, ref: 60 });
    else audio.gun?.(76, w);
  }
  if (!fx || !fx.smokeOver) return;
  if (deck.air) { fx.smokeOver(p.x, p.y, p.z, 0.3, { dark: 0, count: 3, life: 1.4 }); return; }
  fx.flash?.(p.x, p.y, p.z, 0.3);
  fx.smokeOver(p.x, p.y, p.z, 0.4, { dark: 0.42, count: 5, life: 3 });
}
/** And what is left of it, blown out along the girder behind the car. */
function trail(deck, c, along) {
  const { fx } = deck;
  if (!fx || !fx.spawn) return;
  const p = at(c, (Math.random() - 0.5) * 0.7, 0.9, along - 1.2), tone = deck.air ? 0xe4e8ea : 0x9a9a97;
  fx.spawn({ x: p.x, y: p.y, z: p.z, vx: (Math.random() - 0.5) * 2, vy: 0.7 + Math.random(), vz: (Math.random() - 0.5) * 2,
    size: 0.5, grow: 2.6, ttl: deck.air ? 0.8 : 1.8, color: tone, opacity: 0.42, drag: 0.8, lift: 0.6, billow: true });
}

/** The Mark 6 flight-deck catapult, as fitted to a cruiser or a battleship. */
export const RIG = {
  BACK: -5.0,      // the girder, in the turntable's own frame
  FRONT: 14.0,
  A: -3.4,         // where the car sits at rest, near the breech
  STROKE: 17.0,    // and how much track it has ahead of it
  REST: 0.10,      // trained fore and aft
  OUT: 1.16,       // and trained out to shoot
  PLANE_Y: 1.95,   // the aeroplane, on her cradle
  PLANE_Z: 0.2,
  TRAIN: 3.4,      // trained out and pointing off the bow
  RUNUP: 5.0,      // engine wound up, waiting for the flag
  HOME: 4.0,       // and trained back in afterwards
};

/** How far out her catapults are trained for one shot, `e` seconds into it: out before it, and home after. */
function trained(deck, s, t) {
  const R = deck.rig, pre = deck.run - deck.shotT, e = t - s.at;
  const early = Math.min(4, s.wait), out = pre * (R.TRAIN / R.RUNUP);
  if (e < -early) return 0;
  if (e < out) return smooth((e + early) / (out + early));
  if (e < deck.run) return 1;
  return 1 - smooth((e - deck.run) / R.HOME);
}

/**
 * Her launches, each from the order to the aeroplane away off the end of the track.
 *
 * A gun ship does not have a deck to run down: the catapult trains out on its
 * turntable until it is pointing off the quarter, the pilot winds the engine
 * right up against the holdback, and then a powder charge throws the whole
 * cradle down the girder. The whole thing is played on the same clock the
 * simulation launches on, so what the eye sees leave the ship and what the
 * plot says is in the air are the same event.
 *
 * Each girder has its own shot on its own clock. The order for the second of a
 * pair comes the moment the simulation has the first in the air, which is a
 * moment before the picture has it off the girder; with one clock between the
 * two of them that order took the first scout off her catapult where she was,
 * and her flight was handed the one still sitting across the ship.
 */
export function stepCatapults(deck, t) {
  const R = deck.rig, pr = deck.profile, pre = deck.run - deck.shotT;
  const dt = Math.max(0, Math.min(0.5, t - (deck.lastT ?? t)));
  deck.lastT = t;
  // Both catapults train out on the order and both come back in afterwards --
  // she is flying off aircraft, and that is a quarterdeck evolution, not one
  // man's job on one girder.
  let out = 0;
  for (const c of deck.cats) if (c.shot) out = Math.max(out, trained(deck, c.shot, t));
  for (const c of deck.cats) {
    // A heavy thing on a big ring: it rocks a hair as it is stopped.
    const s = c.shot, e = s ? t - s.at : -Infinity;
    const stopped = e - pre * (R.TRAIN / R.RUNUP);
    const rock = stopped > 0 && e < deck.run ? 0.004 * Math.exp(-stopped * 3) * Math.sin(stopped * 11) : 0;
    if (c.roof) {
      // On a turret's roof: she lies as she was stowed on it however it has
      // trained, and swings from there out to her own bearing off the bow.
      const stow = (c.base || 0) + c.sgn * R.REST - c.laid;
      const to = (c.base || 0) + c.sgn * R.OUT - c.roof.rotation.y - stow;
      c.group.rotation.y = stow + out * Math.atan2(Math.sin(to), Math.cos(to));
    } else c.group.rotation.y = (c.base || 0) + c.sgn * (R.REST + (R.OUT - R.REST) * out + (R.OUT !== R.REST ? rock : 0));
    if (!s) {
      // Sitting on her cradle, waiting her turn.
      c.car.position.z = R.A;
      if (!c.gone) {
        c.plane.position.set(0, R.PLANE_Y, R.PLANE_Z);
        c.plane.rotation.set(0, 0, 0);
        c.plane.visible = true;
      }
      if (c.engine && c.engine.rate > 0 && c.prop) c.prop.rotation.z += engineStart(c.engine, false, 0, 0, dt) * dt;
      continue;
    }
    if (s.gone) {
      // She is away, and her flight is being drawn on from where the shot left
      // her. The model on the cradle is not a second aeroplane: it is put out
      // of sight until she is craned back aboard. The car is brought back down
      // the track as the girder is trained in.
      const u = (e - deck.run) / R.HOME;
      c.car.position.z = R.A + (R.STROKE - BUFFER + STOP - 0.1) * (1 - smooth(u));
      c.plane.visible = false;
      if (u >= 1) c.shot = null;
      continue;
    }
    c.plane.visible = true;
    let power = 0, speed = 0;
    if (e < pre) {
      // Trained out with her engine started and coming up; then right up, held
      // back on her cradle and shaking, her tail light.
      power = smooth((e - pre * 0.45) / (pre * 0.35));
      const w = e * 6.283;
      c.car.position.z = R.A;
      c.plane.position.set(0, R.PLANE_Y + 0.004 * power * Math.sin(w * 6.1), R.PLANE_Z);
      c.plane.rotation.set(power * (0.004 * Math.sin(w * 5.3) + 0.0025 * Math.sin(w * 7.9 + 1)) + 0.004 * power, 0, power * 0.003 * Math.sin(w * 6.7));
    } else {
      power = 1;
      if (!s.fired) { s.fired = true; c.fired = true; charge(deck, c); }
      place(deck, c, (e - pre) * deck.hurry);
      speed = 30;
      const along = c.car.position.z;
      if (e - pre < 0.7 && (s.puff = (s.puff || 0) - dt) <= 0) { s.puff = 0.03; trail(deck, c, along); }
      if (e >= deck.run) letGo(deck, c, s.at + deck.run);
    }
    if (c.prop) {
      if (!c.blur) c.blur = propBlur(c.prop);
      const rate = propRate(engineStart(c.engine || (c.engine = {}), true, t - s.order, power, dt, deck.fx, c.plane, deck.exhaust), speed, 30);
      c.prop.rotation.z += rate * dt;
      c.blur(rate);
    }
  }
}

/** Her and her car `k` seconds into the shot. */
function place(deck, c, k) {
  const R = deck.rig, { rows, dt } = deck.profile;
  const f = Math.max(0, Math.min(rows.length - 1, k / dt)), i = Math.min(rows.length - 2, Math.floor(f)), u = f - i;
  const [s, h, up, off, bank] = rows[i].map((v, j) => v + (rows[i + 1][j] - v) * u);
  // The car is stopped in the buffers and comes back off them a hand.
  const end = R.STROKE - BUFFER;
  let along = s;
  if (off > 0 || s > end) {
    const over = Math.max(0, k - deck.offAt), stop = (2 * STOP) / deck.vOff;
    const q = Math.min(1, over / stop);
    along = end + STOP * (1 - (1 - q) * (1 - q)) - 0.1 * smooth((over - stop) / 0.35);
  }
  c.car.position.z = R.A + along;
  // Past the end of the girder there is no car under her: she carries on
  // along the line of the track on her own.
  c.plane.position.set(0, R.PLANE_Y + h, R.PLANE_Z + (s - along));
  c.plane.rotation.set(-up, 0, bank * deck.lean(c));
}

/** Off and away at `when`: where the shot left her, kept for whatever flies her next. */
function letGo(deck, c, when) {
  const s = c.shot;
  if (!s || s.gone) return;
  c.plane.updateWorldMatrix(true, false);
  const m = c.plane.matrixWorld.clone();
  s.gone = true;
  c.gone = true;
  c.plane.visible = false;
  deck.gone.push({ endMatrix: m, at: when, role: s.role, load: s.load, bank: -c.plane.rotation.z, side: s.side });
  if (deck.gone.length > 4) deck.gone.shift();
  if (deck.live === c) { deck.endMatrix = m; deck.airborne = true; deck.airborneAt = when; }
}

/**
 * Wire a ship's catapults up: what a launch is, and what comes after one.
 *
 * The scene only tells her when the order was given. She knows what a launch
 * looks like, plays it herself, and says when the aeroplane has left the track
 * -- which is the only moment the simulation and the model have to agree on.
 */
export function fitCatapults(g, {
  cats, rig = RIG, deckY, catX, catZ, run, aero, scale = 1,
}) {
  const profile = shotRows(AERO[aero], rig.STROKE);
  const offI = profile.rows.findIndex((r) => r[3]);
  const whole = (profile.rows.length - 1) * profile.dt, shotT = Math.min(whole, run - 3.4);
  const deck = {
    cats, rig, live: null, launchAt: null, airborne: false, plane: null,
    // Which flight in the air the aeroplane off the catapult is.
    flightId: 0,
    // Flights whose wheels have left the track and are waiting for a model to
    // be handed to them, and the aeroplanes that have left it, each where it
    // did. Queues, because the order can arrive a frame either side of the
    // evolution ending.
    pending: [], gone: [],
    endMatrix: null,
    aero, run, profile,
    // The shot is flown in its own time at the end of it; the rest is what is left.
    // One that is long about climbing away (the Walrus) is hurried, rather than her run-up lost.
    shotT, hurry: whole / shotT,
    offAt: offI * profile.dt, vOff: (profile.rows[offI][0] - profile.rows[offI - 1][0]) / profile.dt,
    exhaust: KIT[aero] && KIT[aero].exhaust,
    // She turns away from the ship: the wing that goes down is the one on the side she is thrown to.
    lean: (c) => sideOf(c, rig),
  };
  g.userData.deck = deck;
  g.userData.catapults = cats;
  g.userData.deckPlane = cats.length ? cats[0].plane : null;
  g.userData.step = (t) => stepCatapults(deck, t);
  // Played on the battle's own clock, the moment the picture is of (see the
  // game's deckClock): on the screen's clock a battle running behind real time
  // had her leave the track seconds before her flight came on, or her flight
  // on the plot while she still sat on the cradle -- two of her for a moment,
  // then one gone.
  g.userData.simClock = true;
  // `dur` is how long the simulation gives her from the order to leaving the
  // track. Longer than her own evolution -- the second machine of a squadron
  // -- she waits on her cradle for the difference rather than playing the
  // whole shot slowly.
  //
  // `side` is the side the simulation will put her flight on, +1 starboard:
  // she is thrown off the girder that points there. Without it (an old
  // server, a test) the two are used turn and turn about, which is what keeps
  // one of them free while the other is being reloaded by the crane.
  //
  // `given` is the moment on the battle's clock the order was given, when the
  // word says: it comes in with the newest snapshot, a moment before the
  // picture gets to it, and started from the picture's clock instead she left
  // the track that moment before her flight came on.
  g.userData.launch = (t, role, dur = run, _k, _n, load, side, given) => {
    if (Number.isFinite(given)) t = given;
    // One free first: not still being shot off, and with a scout on it.
    const turn = (list) => list.find((c) => !c.gone && !busy(c)) || list.find((c) => !busy(c)) || list[0];
    const there = side ? cats.filter((c) => sideOf(c, rig) === side) : [];
    const next = turn(there.length ? there : cats.filter((c) => c !== deck.live).concat(cats.filter((c) => c === deck.live)));
    // Its last shot not over in the picture: let go from wherever it has got to.
    if (busy(next)) letGo(deck, next, t);
    const wait = Math.max(0, (dur ?? run) - run);
    deck.live = next;
    deck.launchAt = t + wait;
    deck.airborne = false;
    deck.endMatrix = null;
    next.shot = { order: t, at: t + wait, wait, role: role || null, load: load || null, side: sideOf(next, rig), gone: false };
    next.gone = false;
    next.fired = false;
    next.engine = {};
    if (next.plane.parent !== next.car) next.car.add(next.plane);
    next.plane.visible = true;
    g.userData.deckPlane = next.plane;
    g.userData.deckPlaneOwner = next;
    deck.plane = { group: next.plane, prop: next.prop };
    // Where she comes back to: her own cradle, not a spot on the deck.
    // In the ship's own frame. A ship drawn larger than she was built has
    // her girders scaled with her, so the offsets along one are too.
    if (next.base) {
      // Along her own girder, from her own turntable, stowed.
      const r = next.base + next.sgn * rig.REST;
      const p = next.group.position;
      g.userData.landingSpot = [p.x + Math.sin(r) * rig.A * scale,
        deckY + (rig.PLANE_Y + 0.6) * scale, p.z + Math.cos(r) * rig.A * scale];
    } else {
      g.userData.landingSpot = [next.sgn * catX,
        deckY + (rig.PLANE_Y + 0.6) * scale, catZ + rig.A * scale];
    }
  };
  const busy = (c) => !!c.shot && !c.shot.gone;
  // Whatever was flying her is finished with her: she is back on her cradle,
  // craned aboard and bolted down for the next shot. One whose shot is still
  // being played is not hers to be put back on.
  g.userData.recover = () => {
    const own = g.userData.deckPlaneOwner || deck.live;
    const c = own && !busy(own) ? own : cats.find((q) => q.gone && !busy(q));
    if (!cats.some(busy)) { deck.airborne = false; deck.launchAt = null; }
    if (!c) return;
    c.gone = false;
    c.shot = null;
    if (c.plane.parent !== c.car) c.car.add(c.plane);
    c.plane.position.set(0, rig.PLANE_Y, rig.PLANE_Z);
    c.plane.rotation.set(0, 0, 0);
    c.plane.visible = true;
    c.car.position.z = rig.A;
    c.group.rotation.y = (c.base || 0) + c.sgn * rig.REST - (c.roof ? c.laid : 0);
  };
  // A gun ship has no hangar and no lift: there is nowhere for a scout to go
  // but back on her cradle, and nothing to be cleared before the next order.
  g.userData.stow = () => {};
  // The simulation has her flight on the plot and the picture still has her on
  // the girder -- the battle's clock jumped, or the picture fell behind it.
  // The first of those still there is let go from wherever she is on it now,
  // and the game hands her from there to her flight (see flyLaunched), rather
  // than being drawn twice and then vanishing off the end of the track.
  g.userData.forceOff = () => {
    const c = cats.filter(busy).sort((p, q) => p.shot.at - q.shot.at)[0];
    if (!c) return false;
    letGo(deck, c, deck.lastT ?? c.shot.at);
    return true;
  };
  return deck;
}
