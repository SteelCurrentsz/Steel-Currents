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
import { AERO, catapultProfile } from './aero.js';

/** Ease in and out, for anything that starts and stops. */
const smooth = (u) => { const c = Math.min(1, Math.max(0, u)); return c * c * (3 - 2 * c); };

// How far past the end of the track she takes to rotate, and how far she
// rotates: she leaves the cradle at the attitude it held her at, a few knots
// over the stall, and the pilot brings her nose up onto the wing at once --
// the angle of attack that keeps her in the air at that speed, on top of
// whatever her path is doing.
const ROTATE = 7;
const AOA = 0.07;

/**
 * Her attitude, nose up, off a row of the shot. On the track she is bolted to
 * the cradle and has its attitude, which is level; off it she flies her path
 * plus the angle of attack she needs, eased in over the first few metres.
 *
 * In three.js a turn about +X takes +Z (her nose) down, so the model is set
 * to minus this -- as the carriers' and the formations' aeroplanes are. Set to
 * plus it, she went off the end of the girder nose down while she climbed.
 */
function attitude(row, stroke) {
  const [s2, , th, flying] = row;
  if (!flying) return 0;
  return smooth((s2 - stroke) / ROTATE) * (th + AOA);
}

/** Which side of her a catapult throws its aeroplane out to: +1 starboard. */
function sideOf(c, R) {
  const x = Math.sin((c.base || 0) + c.sgn * R.OUT);
  if (Math.abs(x) > 0.1) return Math.sign(x);
  return Math.sign(c.group.position.x) || c.sgn || 1;
}

const PUFF = new THREE.Vector3();

/**
 * The cordite charge going off in the breech: a short flat bang and a ball of
 * grey smoke out of the charge house, which is the thing everybody on the
 * quarterdeck sees of a catapult launch before they see the aeroplane go.
 */
function charge(deck, c) {
  const fx = deck.fx;
  if (!fx || !fx.smokeOver) return;
  c.group.updateMatrixWorld(true);
  PUFF.set(0, 1.4, deck.rig.BACK + 0.9);
  c.group.localToWorld(PUFF);
  fx.smokeOver(PUFF.x, PUFF.y, PUFF.z, 0.35, { dark: 0.5, count: 4, life: 2.6 });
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

/**
 * Her launch, from the order to the aeroplane leaving the end of the track.
 *
 * A gun ship does not have a deck to run down: the catapult trains out on its
 * turntable until it is pointing off the quarter, the pilot winds the engine
 * right up against the holdback, and then a powder charge throws the whole
 * cradle down the girder. The whole thing is played on the same clock the
 * simulation launches on, so what the eye sees leave the ship and what the
 * plot says is in the air are the same event.
 */
export function stepCatapults(deck, t) {
  const R = deck.rig;
  const pr = deck.profile;
  const shot = pr.rows.length * pr.dt;
  // Paced so the aeroplane leaves the track at exactly the moment the
  // simulation puts her squadron up, however long the integrated shot takes.
  const pace = (R.RUNUP + shot) / deck.run;
  const run = deck.launchAt === null ? -1 : (t - deck.launchAt) * pace;
  // Both catapults train out on the order and both come back in afterwards --
  // she is flying off aircraft, and that is a quarterdeck evolution, not one
  // man's job on one girder.
  let out = 0;
  if (run >= 0) {
    if (run < R.TRAIN) out = smooth(run / R.TRAIN);
    else if (run < R.RUNUP + shot) out = 1;
    else out = 1 - smooth((run - R.RUNUP - shot) / R.HOME);
  }
  for (const c of deck.cats) {
    if (c.roof) {
      // On a turret's roof: she lies as she was stowed on it however it has
      // trained, and swings from there out to her own bearing off the bow.
      const stow = (c.base || 0) + c.sgn * R.REST - c.laid;
      const to = (c.base || 0) + c.sgn * R.OUT - c.roof.rotation.y - stow;
      c.group.rotation.y = stow + out * Math.atan2(Math.sin(to), Math.cos(to));
    } else c.group.rotation.y = (c.base || 0) + c.sgn * (R.REST + (R.OUT - R.REST) * out);
    if (deck.live !== c || run < 0) {
      // Sitting on her cradle with the engine ticking over, waiting her turn.
      c.car.position.z = R.A;
      if (!c.gone) {
        c.plane.position.set(0, R.PLANE_Y, R.PLANE_Z);
        c.plane.rotation.set(0, 0, 0);
        c.plane.visible = true;
        if (c.prop) c.prop.rotation.z += 0.04;
      }
      continue;
    }
    let along = R.A;
    let y = 0;
    let pitch = 0;
    let turning = 30;
    if (run < R.TRAIN) {
      // Trained out on the turntable, engine coming up as she goes round.
      turning = 3 + 14 * out;
    } else if (run < R.RUNUP) {
      // Held on the holdback with the engine wound right up: she shakes.
      pitch = 0.005 * Math.sin((run - R.TRAIN) * 26);
    } else if (run < R.RUNUP + shot) {
      // The shot itself, read off the integrated profile.
      turning = 34;
      if (!c.fired) { c.fired = true; charge(deck, c); }
      const i = Math.min(pr.rows.length - 1,
        Math.max(0, Math.round((run - R.RUNUP) / pr.dt)));
      const row = pr.rows[i];
      const [s2, h] = row;
      along = R.A + s2;
      y = h;
      // Level on the cradle down the track, then nose up onto the wing and
      // climbing away off the end of the girder.
      pitch = attitude(row, R.STROKE);
      // Off the end of the girder and climbing away. She is handed over at the
      // end of the profile, which the pacing above puts on the same tick the
      // simulation puts her flight on the plot.
      if (!c.gone && s2 > R.STROKE + 34 && run >= R.RUNUP + shot - pr.dt) {
        deck.airborne = true;
        // Where the shot left her, latched at the moment it did. Whatever
        // flies her next reads this rather than trying to catch the model at
        // that instant -- see startFlyoff.
        c.plane.updateMatrixWorld(true);
        deck.endMatrix = c.plane.matrixWorld.clone();
        c.gone = true;
      }
    } else {
      // Gone. A frame can step clean over the last row of the profile, so the
      // hand-over is latched here as well: past the end of the shot she is
      // away, whether or not a frame landed on the moment she left the track.
      //
      // And where she left it is latched with it. The window for catching her
      // on the last row is a few milliseconds wide, so most launches stepped
      // over it -- and with no pose to hand over from, nothing flew on from
      // the girder: the model vanished and the flight appeared somewhere else.
      if (!c.gone) {
        const row = pr.rows[pr.rows.length - 1];
        const [s2, h] = row;
        c.car.position.z = R.A + R.STROKE;
        c.plane.position.set(0, R.PLANE_Y + h, R.PLANE_Z + Math.max(0, R.A + s2 - (R.A + R.STROKE)));
        c.plane.rotation.set(-attitude(row, R.STROKE), 0, 0);
        c.plane.updateMatrixWorld(true);
        deck.endMatrix = c.plane.matrixWorld.clone();
      }
      deck.airborne = true;
      c.gone = true;
      turning = 0;
    }
    c.car.position.z = Math.min(R.A + R.STROKE, along);
    if (!c.gone) {
      // Past the end of the girder there is no car under her: she carries on
      // along the line of the track on her own.
      c.plane.position.set(0, R.PLANE_Y + y,
        R.PLANE_Z + Math.max(0, along - (R.A + R.STROKE)));
      c.plane.rotation.set(-pitch, 0, 0);
      c.plane.visible = true;
      if (c.prop) c.prop.rotation.z += turning * 0.05;
    } else {
      // She is away, and her flight is being drawn out where the shot left
      // her. The model on the cradle is not a second aeroplane: it is put out
      // of sight until she is craned back aboard.
      //
      // It used simply to stop being positioned, which left it hanging in the
      // air over the quarterdeck exactly where the shot ended -- a scout that
      // took off and then paused, levitating, for the rest of the battle.
      c.plane.visible = false;
    }
  }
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
  const deck = {
    cats, rig, live: null, launchAt: null, airborne: false, plane: null,
    // Which flight in the air the aeroplane off the catapult is.
    flightId: 0,
    // Flights whose wheels have left the track and are waiting for a model to
    // be handed to them. A queue, because the order can arrive a frame either
    // side of the evolution ending.
    pending: [],
    endMatrix: null,
    aero, run,
    profile: catapultProfile(AERO[aero], rig.STROKE),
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
  g.userData.launch = (t, role, dur = run, _k, _n, _ld, side, given) => {
    if (Number.isFinite(given)) t = given;
    const turn = (list) => list.find((c) => !c.gone && c !== deck.live)
      || list.find((c) => !c.gone) || list[0];
    const there = side ? cats.filter((c) => sideOf(c, rig) === side) : [];
    const next = (there.length ? turn(there) : null)
      || cats.find((c) => !c.gone && c !== deck.live) || deck.live || cats[0];
    deck.live = next;
    deck.launchAt = t + Math.max(0, (dur ?? run) - run);
    deck.airborne = false;
    deck.endMatrix = null;
    if (next) {
      next.gone = false;
      next.fired = false;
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
        const at = next.group.position;
        g.userData.landingSpot = [at.x + Math.sin(r) * rig.A * scale,
          deckY + (rig.PLANE_Y + 0.6) * scale, at.z + Math.cos(r) * rig.A * scale];
      } else {
        g.userData.landingSpot = [next.sgn * catX,
          deckY + (rig.PLANE_Y + 0.6) * scale, catZ + rig.A * scale];
      }
    }
  };
  // Whatever was flying her is finished with her: she is back on her cradle,
  // craned aboard and bolted down for the next shot.
  g.userData.recover = () => {
    const c = g.userData.deckPlaneOwner || deck.live;
    deck.airborne = false;
    deck.launchAt = null;
    if (!c) return;
    c.gone = false;
    if (c.plane.parent !== c.car) c.car.add(c.plane);
    c.plane.position.set(0, rig.PLANE_Y, rig.PLANE_Z);
    c.plane.rotation.set(0, 0, 0);
    c.plane.visible = true;
    c.car.position.z = rig.A;
    c.group.rotation.y = (c.base || 0) + c.sgn * rig.REST - (c.roof ? c.laid : 0);
  };
  // A gun ship has no hangar and no lift: there is nowhere for a scout to go
  // but back on her cradle, so being struck below and being craned aboard are
  // the same evolution. The carrier tells the two apart; she does not.
  g.userData.stow = g.userData.recover;
  // The simulation has her flight on the plot and the picture still has her on
  // the girder -- the battle's clock jumped, or the picture fell behind it.
  // She is let go from wherever she is on it now, and the game hands her from
  // there to her flight (see flyLaunched), rather than being drawn twice and
  // then vanishing off the end of the track.
  g.userData.forceOff = () => {
    const c = deck.live;
    if (!c || c.gone || deck.launchAt === null) return false;
    c.plane.updateMatrixWorld(true);
    deck.endMatrix = c.plane.matrixWorld.clone();
    deck.airborne = true;
    c.gone = true;
    c.plane.visible = false;
    return true;
  };
  return deck;
}
