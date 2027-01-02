// An aeroplane with somebody in it, and the instructor who flies her.
//
// This used to be the client's alone: the one aeroplane under the player's
// hands was flown on a wing, a stick and a throttle, and every other fighter
// in the battle was a point on the chart turning at whatever its sustained
// rate came to. Nothing the simulation flew could roll past the vertical, go
// over the top of a loop, or get out of the way of a fighter on its tail.
//
// It lives in `shared` now so that both sides fly on it: the cockpit under a
// thumb, and the simulation's own fighter pilots when they are in a fight
// (see shared/dogfight.js). Same wing, same stick, same limits.

import {
  G, rollRate, rollTau, pitchTau, pitchRate, stallSpeed,
  thrust, drag, brakeDrag, clFor, alphaFor, wrapAngle, hovers, postStall, RHO,
} from './aero.js';
import { isSeaplane, alightFault, stepAfloat, waterTrim } from './alight.js';

/**
 * Heavy, and by the book (28 Dec 2026, the owner's asking: "heavy, inspired by
 * War Thunder and real life"). She used to be given two and a half times her
 * real roll and elevator and twelve g at any speed whatever, so nothing she
 * did cost her anything and every type flew alike. Now what she can do is what
 * her own wing, spar, ailerons and engine will do, and a hard turn is paid for
 * in speed. The player's and the simulation's pilots fly on the same figures.
 *
 * `AGILITY` is how much quicker than her book rates she rolls and answers.
 */
export const AGILITY = 1;

/** What the wing will give at this speed, in g: speed over stall, squared. */
export function wingPull(a, v) {
  const vs = stallSpeed(a);
  return (v * v) / (vs * vs);
}

/**
 * How heavy her controls have gone, 1 for not at all.
 *
 * An aileron worked by a man's arm takes more of him the faster the air goes
 * by, and past `stiff` (a share of her top speed) he can no longer put it
 * hard over: the Zero and the 109 all but locked solid in a dive, and a
 * Corsair or a Mustang still rolled. A jet with powered controls has none.
 */
export function stickWeight(a, v) {
  if (a.jet) return 1;
  const from = (a.stiff ?? 0.92) * a.vMax;
  return v <= from ? 1 : (from / v) ** 2;
}

/** The roll she can really be given at this speed: book, less what his arm can't hold. */
export function rollNow(a, v) { return rollRate(a, v) * stickWeight(a, v); }

/**
 * What the man himself will stand. Past `tolerance` g the blood leaves his
 * head: he greys out in a few seconds, sooner the harder she is pulled, and
 * can hold no more than that until he has let up. A G suit is worth two.
 */
export function tolerance(a) { return a.jet ? 7 : 4.8; }
const GREY_RATE = 0.14;
const GREY_BACK = 0.3;

/**
 * The wing and spar a pilot is flying to at this speed: her wing, and the
 * least of her spar, his arm on the elevator and his own head.
 */
function reach(p, v) {
  const a = p.a;
  let limit = a.gLimit ?? 5.5;
  limit = Math.max(Math.min(limit, 2.5), limit * Math.sqrt(stickWeight(a, v)));
  const dim = smooth(0.55, 1, p.grey || 0);
  const soft = Math.min(limit, tolerance(a) - 0.6);
  return [wingPull(a, v), limit + (soft - limit) * dim];
}

/**
 * The air breaking away from a wing pulled near its limit, which is a great
 * deal more drag than the lift alone would cost: what a turn on the edge of
 * the buffet is paid for with. On her own wing area.
 */
function burble(a, cl) {
  const k = Math.max(0, cl / a.clMax - 0.62) / 0.38;
  return 0.055 * k * k;
}

/** How far round her engine's torque rolls her, slow and wide open (rad/s). */
const TORQUE = 0.16;

/**
 * Past the stall on purpose: how fast her nose can be thrown up off her path
 * (radians a second), the most a machine that cannot do it gets before she
 * departs, how long a departure lasts, and how much drag a wing broadside on
 * to the air makes.
 */
const PS_RATE = 1.9;
const PS_RATE_WEAK = 1.3;
const PS_WEAK_MAX = 0.45;
const PS_RELAX = 1.7;
const DEPART_S = 3.2;
const PS_CD = 1.1;

/** How long her dive brakes take to run all the way out, or all the way in. */
export const BRAKE_RUN = 1.5;

/** The most the rudder will skid her flight path round, in radians a second. */
const YAW_RATE = 0.24;

/**
 * The load she needs to hold her height at this bank, given its cosine.
 *
 * One over the cosine, which runs away towards the vertical, so a pilot pulls
 * as hard as he is going to past about seventy-five degrees and accepts going
 * downhill -- and on her back it is a push. It used to be cut off at four and a
 * half g and then turned straight over to minus four and a half the instant
 * she passed ninety degrees, which is nine g asked for in a single frame: she
 * bucked every time a hard turn went a degree past the vertical. Through the
 * last few degrees it now runs down to nothing and out the other side, which
 * is what a pilot's hand on the stick does.
 */
const HOLD_MAX = 4.5;
const HOLD_KNEE = 0.1;
export function holdG(cb) {
  if (Math.abs(cb) >= HOLD_KNEE) return Math.max(-HOLD_MAX, Math.min(HOLD_MAX, 1 / cb));
  return cb * (HOLD_MAX / HOLD_KNEE);
}

/**
 * An aeroplane with somebody in it.
 *
 * `Airborne` above is an autopilot: hand it a point and it goes there. This is
 * the other thing -- a flight model driven by a stick and a throttle, which is
 * what a player needs. It is deliberately the *simplified* model that a mobile
 * flight game uses, because that is what was asked for and because a full
 * six-degree-of-freedom aeroplane on a thumbstick is unflyable:
 *
 *   - the stick commands a pitch rate and a roll rate, not a control surface;
 *   - an instructor coordinates the turn with rudder, holds the nose up in a
 *     bank, and rolls the wings level when the stick is released;
 *   - the wing still has to do the work. Speed comes from thrust against drag
 *     and gravity down the flight path, the turn rate falls out of the bank
 *     and the speed the way a real coordinated turn does, and pulling harder
 *     than the wing will carry buffets and then stalls her.
 *
 * So she flies on her own energy: dive and she goes fast, haul her round at
 * low speed and she mushes and falls out of it. That is the part that has to
 * be real for the flying to be worth doing at all.
 */
export class Pilot {
  constructor(aero, {
    x = 0, y = 300, z = 0, heading = 0, speed = null, agility = AGILITY, kind = null, afloat = false,
  } = {}) {
    this.a = aero;
    // Which machine she is, and whether she can come down on the water: a
    // seaplane meeting the sea the right way alights on it rather than going
    // into it (see shared/alight.js), and sits on it, taxis on it and gets
    // off it again under the same stick and throttle.
    this.kind = kind;
    this.floats = isSeaplane(kind);
    this.afloat = this.floats && !!afloat;
    // What she did wrong, if she went into the sea when she could have put
    // down on it: the pilot is told.
    this.fault = null;
    // How much livelier than her book figures she is (see AGILITY).
    this.agility = agility;
    this.x = x; this.y = y; this.z = z;
    this.heading = heading;
    this.pitch = 0;
    this.bank = 0;
    this.v = speed === null ? aero.vMax * 0.75 : speed;
    this.throttle = 1;
    // Her dive brakes, on a type that has them: whether the pilot has them
    // selected, and how far out they have got. They take a second and a half
    // to run out on their jacks and as long to come in, and nothing happens
    // on a type built without them.
    this.brakeCmd = false;
    this.brakes = 0;
    // The hover hold, on a machine that can hang in the air (a helicopter,
    // and a VTOL aeroplane): selected, she bleeds off her way and holds the
    // height she was at, going neither up nor down nor anywhere across, and
    // the stick only turns her nose. Moving the throttle again lets her go.
    this.hover = false;
    this.hoverY = 0;
    // What the stick is asking for, -1 to 1: nose up positive, right roll
    // positive.
    this.stickPitch = 0;
    this.stickRoll = 0;
    // The rudder, -1 to 1, positive the way positive roll turns her. Only the
    // instructor uses it (see `instruct`): the last few degrees onto a target
    // are trodden on with the feet, not rolled into, which is what makes a
    // mouse-aimed fighter sit steady on a mark instead of hunting round it.
    this.stickYaw = 0;
    // How fast she is actually rolling, in radians a second. A rate rather
    // than an angle, because that is what an aileron commands -- and a state
    // rather than a number worked out each frame, because she has inertia and
    // takes a moment to wind up to it and a moment to stop.
    this.roll = 0;
    // How hard the wing is being asked to work, in g, and how close that is to
    // letting go. The HUD reads both.
    this.g = 1;
    // The same, as her airframe has settled to it: what the angle her nose
    // stands off her path is drawn from. A wing takes a moment to take up a
    // load, and drawn off the instant figure her nose jerked up and down by
    // degrees in a frame whenever the stick was thrown from a pull to a push.
    this.gSeen = 1;
    this.stall = 0;
    // The shaking a wing gives as it nears its limit, 0 to 1, which comes
    // before the stall and is the pilot's warning of it; and how far gone his
    // sight is with the g he has been pulling.
    this.buffet = 0;
    this.grey = 0;
    this.alive = true;
    // The gale she is flying in, when there is one: {x, z} of wind in metres a
    // second and `rough`, how hard it throws her about. Set from outside every
    // frame (see shared/sea.js windAt); null in any weather short of one.
    this.gale = null;
    this.galeT = Math.random() * 100;
    // Past the stall: how far her nose stands off her flight path beyond what
    // her wing is working at (radians, toward her canopy; a cobra is about
    // two, a kulbit goes right round), what a manoeuvre wants it at (null for
    // nothing), the g the manoeuvre wants her path held at meanwhile (null
    // for level), the power off, and a pivot on her rudder (radians a second).
    this.ps = 0;
    this.psWant = null;
    this.psG = null;
    this.idle = false;
    this.pivot = 0;
    // And a departure: seconds left of a spin she flicked into by asking a
    // wing that cannot do it to fly past the stall, and which way it goes.
    this.depart = 0;
    this.spinDir = 1;
    // Flown by hand (the player's): the instructor will haul her past the
    // buffet when the mark is dragged well above her nose, which is how a
    // cobra, a kulbit and the start of a bell are flown. The simulation's own
    // pilots fly those as set pieces instead.
    this.manual = false;
    // How long the stick has been held past what the wing will give, on a
    // machine that cannot fly there: long enough and she departs.
    this.overT = 0;
    // Sliding backwards down her own track after stopping on her tail.
    this.slide = false;
  }

  /** Whether this machine is one that can be flown past the stall. */
  get postStall() { return postStall(this.a); }

  /**
   * The wing has let go and she has flicked over: the stick does nothing for
   * a few seconds while she spins, and then she is hers again.
   */
  departNow() {
    this.depart = DEPART_S;
    this.spinDir = this.roll >= 0 ? 1 : -1;
    this.slide = false;
    this.overT = 0;
    this.clearPost();
    this.man = null;
  }

  /** Back to ordinary flying: nothing past the stall asked for. */
  clearPost() {
    this.psWant = null;
    this.psG = null;
    this.idle = false;
    this.pivot = 0;
  }

  /**
   * The top of a Kvochur bell: standing on her tail with no way left on her,
   * she starts going backwards. Her path turns end for end and her nose stays
   * where it is -- pointing up, now a half turn off a path that points down.
   */
  tailSlide() {
    this.frame();
    const F = this.F, U = this.U;
    F.x = -F.x; F.y = -F.y; F.z = -F.z;
    U.x = -U.x; U.y = -U.y; U.z = -U.z;
    this.ps += Math.PI;
    if (this.psWant !== null) this.psWant += Math.PI;
    this.v = 8;
    this.roll = 0;
    this.angles();
  }

  /** The speed below which this wing will not hold her up in level flight. */
  get vStall() { return stallSpeed(this.a); }

  /**
   * Whether she is being held up by her rotor rather than flown on her wing:
   * on a machine that can hover, whenever the hover hold is on or she is
   * going too slowly for the wing to carry her.
   */
  rotorBorne() {
    return hovers(this.a) && (this.hover || this.v < this.vStall * ROTOR_BAND);
  }

  /** Hover hold on or off. Only a machine that can hang in the air has one. */
  setHover(on) {
    const want = !!on && hovers(this.a);
    if (want && !this.hover) this.hoverY = this.y;
    this.hover = want;
    return this.hover;
  }

  /**
   * The angle her nose is at, which is not the angle she is going.
   *
   * `pitch` is her flight path -- where the aeroplane is actually travelling.
   * What you see of her is that plus the angle of attack her wing is working
   * at, and the difference is several degrees at cruise and fifteen or more
   * hanging on the stall. Drawn on the flight path alone she flew like a dart:
   * nose exactly along the path at every speed, and level flight at the point
   * of the stall drawn dead level.
   */
  get attitude() {
    // Off her nose as a direction, so it stays right all the way round a loop
    // and on her back -- where the angle of attack lowers the nose against the
    // earth rather than raising it.
    const n = this.body().n;
    return Math.asin(Math.max(-1, Math.min(1, n.y)));
  }

  /**
   * Her flight path and her way up, as vectors in the world.
   *
   * These are what she is actually flown on. `heading`, `pitch` and `bank`
   * are worked out from them after every step, for everything that reads her
   * as three angles -- and if anything writes to those three angles, the
   * frame is rebuilt from what was written before the next step.
   *
   * Three angles is how she used to be flown, and three angles cannot go
   * through the vertical: at ninety degrees of pitch the heading means
   * nothing, and every loop had to be folded over the top by hand -- heading
   * swung round half a turn and bank flipped on its back in the one step --
   * which is where she twitched at the top of every loop and the bottom of
   * every split-S, and why a turn near the vertical came out at the wrong
   * rate. A direction and an up have no such place.
   */
  frame() {
    if (!this.F || this.heading !== this._h || this.pitch !== this._p || this.bank !== this._b) {
      const ch = Math.cos(this.heading), sh = Math.sin(this.heading);
      const cg = Math.cos(this.pitch), sg = Math.sin(this.pitch);
      const cb = Math.cos(this.bank), sb = Math.sin(this.bank);
      this.F = { x: sh * cg, y: sg, z: ch * cg };
      const u0x = -sh * sg, u0y = cg, u0z = -ch * sg;
      this.U = { x: cb * u0x + sb * ch, y: cb * u0y, z: cb * u0z - sb * sh };
      this._h = this.heading; this._p = this.pitch; this._b = this.bank;
    }
    return this;
  }

  /** Write the three angles back from the frame. */
  angles() {
    const F = this.F, U = this.U;
    const fy = Math.max(-1, Math.min(1, F.y));
    this.pitch = Math.asin(fy);
    // Straight up or straight down the heading is wherever it was: what
    // changes going through the vertical is the bank, and it is read off the
    // way up against that heading.
    if (Math.hypot(F.x, F.z) > 1e-5) this.heading = Math.atan2(F.x, F.z);
    const ch = Math.cos(this.heading), sh = Math.sin(this.heading);
    const cg = Math.cos(this.pitch), sg = Math.sin(this.pitch);
    const u0x = -sh * sg, u0y = cg, u0z = -ch * sg;
    this.bank = Math.atan2(U.x * ch - U.z * sh, U.x * u0x + U.y * u0y + U.z * u0z);
    this._h = this.heading; this._p = this.pitch; this._b = this.bank;
  }

  /**
   * Where her nose is pointed, and the way up through her canopy, as unit
   * vectors: her flight path turned up toward her lift by the angle her wing
   * is working at. This is what she is drawn at and what her guns are laid
   * on, all the way round a loop and upside down.
   */
  body() {
    this.frame();
    const F = this.F, U = this.U;
    const a = this.attitudeAlpha();
    const c = Math.cos(a), s = Math.sin(a);
    return {
      n: { x: F.x * c + U.x * s, y: F.y * c + U.y * s, z: F.z * c + U.z * s },
      u: { x: U.x * c - F.x * s, y: U.y * c - F.y * s, z: U.z * c - F.z * s },
    };
  }

  /** The angle her nose stands off her flight path, toward her lift. */
  attitudeAlpha() {
    // On her floats: tail down a little lying still, bows up ploughing over
    // the hump, nearly level planing on the step, and lifted onto the heels
    // of her floats as her pilot eases her off (see waterTrim).
    if (this.afloat) return waterTrim(this.kind, this.v, this.stickPitch / 0.2);
    const g = this.gSeen ?? this.g;
    const a = alphaFor(this.a, this.v, Math.max(0.2, Math.abs(g)));
    // Past the stall the wing has let go, and she stops flying at an angle of
    // attack and starts falling at one.
    //
    // And it goes through nothing on its way from loaded one way to loaded
    // the other, as a wing does. Turned over on the sign of the load instead,
    // the nose jumped the whole of twice her angle of attack in one frame
    // every time she was pushed over the top of a climb or eased out of a
    // dive -- which is the twitch she had going up and coming down.
    const sign = Math.max(-1, Math.min(1, g / 0.6));
    // Held up by her rotor (or her lift jets) and not her wing, her nose is
    // wherever she is putting it, not hanging off her path.
    if (this.rotorBorne()) return 0;
    return a * (1 - 0.7 * this.stall) * sign + (this.ps || 0);
  }

  /** Down on the water and sitting on it, level, on her heading. */
  settle(seaAt) {
    this.afloat = true;
    this.y = seaAt - 0.1;
    this.pitch = 0; this.bank = 0; this.roll = 0;
    this.g = 1; this.gSeen = 1; this.stall = 0;
    this.F = null;
    this.frame();
  }

  /**
   * A moment on the water: she taxis on her throttle and turns on her water
   * rudder -- the stick's turn, rolled or trodden -- and with enough way on
   * her and her nose pulled up she flies off it.
   */
  waterStep(s, seaAt, solid) {
    const st = { v: this.v, heading: this.heading };
    const rudder = Math.max(-1, Math.min(1, this.stickYaw + this.stickRoll));
    const up = stepAfloat(this.kind, st, { throttle: this.throttle, rudder, off: this.stickPitch > 0.2, dt: s });
    const x0 = this.x, y0 = this.y, z0 = this.z;
    this.v = st.v;
    this.heading = st.heading;
    this.x += Math.sin(this.heading) * this.v * s;
    this.z += Math.cos(this.heading) * this.v * s;
    this.y = seaAt - 0.1;
    this.pitch = 0; this.bank = 0; this.roll = 0;
    this.g = 1; this.gSeen = 1; this.stall = 0;
    // Taxied up a beach or into a harbour wall.
    const hit = solid ? solid(x0, y0 + 0.5, z0, this.x, this.y + 0.5, this.z) : null;
    if (hit) {
      this.x = hit.x; this.z = hit.z;
      this.alive = false;
      this.struck = hit;
      return;
    }
    if (up) {
      // Unstuck: off the heels of her floats and climbing. Her path starts
      // up at the angle she was rotated to less what her wing now holds, so
      // her nose does not jump as the water lets go of her -- and she is put
      // a hand clear of the wave tops, which the picture eases her up through
      // rather than drawing as a step.
      const trim = waterTrim(this.kind, this.v, 1);
      this.afloat = false;
      this.y = seaAt + 0.6;
      this.pitch = Math.max(0, trim - alphaFor(this.a, this.v, 1));
    }
    this.F = null;
    this.frame();
  }

  /**
   * One step of flying.
   *
   * Sub-stepped, because a stick hard over at three hundred knots turns her
   * fast enough that a whole frame of it in one go is visibly wrong.
   */
  step(dt, seaAt = 0, solid = null) {
    const h = Math.min(dt, 1 / 60);
    for (let n = 0, steps = Math.max(1, Math.ceil(dt / h - 1e-9)); n < steps && this.alive; n++) {
      const s = Math.min(h, dt - n * h);
      if (s <= 0) break;
      this.substep(s, seaAt, solid);
    }
    return this;
  }

  /**
   * `solid`, if given, says whether the line she flew this substep went into
   * anything hard ashore -- a hill, a house -- and where: she stops there,
   * as she does on the sea.
   */
  substep(s, seaAt, solid = null) {
    const a = this.a;
    if (this.afloat) { this.waterStep(s, seaAt, solid); return; }
    if (this.rotorBorne()) { this.rotorStep(s, seaAt, solid); return; }
    this.frame();
    const F = this.F, U = this.U;
    const vs = this.vStall;
    const able = postStall(a);
    // A manoeuvre called off half flown leaves nothing behind it.
    if (!this.man && (this.psWant !== null || this.psG !== null || this.idle || this.pivot)) this.clearPost();
    // Her nose thrown up off her path, as fast as it will go, or let back
    // down onto it. A machine that cannot fly there departs on the way.
    //
    // Or by hand: the stick held hard back past what the wing will give.
    // Fast, that is only the spar's limit and she pulls round at it; slow,
    // the wing is what runs out, and a modern fighter's nose goes on up off
    // her path -- a cobra, and held on, a kulbit -- while anything else
    // buffets, and held there departs.
    const wing0 = Math.max(0.15, wingPull(a, this.v));
    const spar0 = a.gLimit ?? 5.5;
    const ask0 = holdG(Math.cos(this.bank)) + this.stickPitch * (spar0 - 1);
    const over = this.manual && this.psWant === null && !(this.depart > 0) && !this.slide && !this.man
      && this.stickPitch > 0.8 && ask0 > wing0 * 1.05 && wing0 < spar0;
    // (Only near the stall itself. Any faster she shakes, and mushes round.)
    if (over && !able && this.v < vs * 1.3) {
      this.overT += s;
      if (this.overT > 1.1) this.departNow();
    } else this.overT = 0;
    // Stood on her tail with no way left: she slides back down it, and a
    // modern fighter's nose falls through forward -- the Kvochur bell. Any
    // other machine whips over and spins.
    if (!this.man && !this.slide && !(this.depart > 0) && F.y > 0.8 && this.v < 12) {
      if (able) { this.tailSlide(); this.slide = true; } else this.departNow();
    }
    if (this.slide && Math.abs(this.ps) < 0.3) this.slide = false;
    if (this.psWant !== null) {
      const r = (able ? PS_RATE : PS_RATE_WEAK) * s;
      this.ps += Math.max(-r, Math.min(r, this.psWant - this.ps));
      if (!able && Math.abs(this.ps) > PS_WEAK_MAX) this.departNow();
    } else if (over && able) {
      this.ps += PS_RATE * Math.min(1, (this.stickPitch - 0.8) / 0.15) * s;
      if (this.ps >= Math.PI * 2) this.ps -= Math.PI * 2;
    } else if (this.ps) {
      // Let go, she comes back onto her path the shorter way round -- on
      // over the top, past half a somersault -- and off a tail slide,
      // forward through the horizon.
      const r = PS_RELAX * (this.depart > 0 ? 1.6 : 1) * s;
      const to = !this.slide && this.ps > Math.PI ? Math.PI * 2 : 0;
      const d = to - this.ps;
      this.ps = Math.abs(d) <= r ? 0 : this.ps + Math.sign(d) * r;
    }
    // Departed: she is spinning, and the stick is hers, not the pilot's.
    if (this.depart > 0) {
      this.depart = Math.max(0, this.depart - s);
      this.stickPitch = 0.35;
      this.stickRoll = this.spinDir;
      this.stickYaw = this.spinDir * 0.6;
    }
    const post = this.psG !== null || Math.abs(this.ps) > 0.3;
    // How much authority she has: a control surface works on dynamic pressure,
    // so an aeroplane near the stall is soggy and one going flat out is
    // vicious. Below the stall she has almost nothing.
    const q = Math.min(1.6, Math.max(0.12, (this.v / (vs * 1.7)) ** 2));

    // Roll: the stick asks for a rate of roll, not an angle of bank.
    //
    // It is an aileron: she keeps going round for as long as it is held,
    // which is what makes a roll, a barrel roll, a roll off the top and plain
    // inverted flight things she can be flown through. The rate is hers --
    // her helix angle wound up over her own span at her own speed -- and she
    // does not get to it at once: there is an aeroplane's worth of inertia to
    // start turning, and the air has to damp her into a steady roll.
    const held = Math.abs(this.stickRoll) > 0.03;
    const want = held
      ? this.stickRoll * rollNow(a, this.v) * this.agility
      // Hands off she rolls level on her own dihedral, and slowly -- and only
      // from the right way up. An aeroplane on her back does not right
      // herself: she hangs there until the pilot rolls her out.
      : (Math.abs(this.bank) < Math.PI * 0.55
        ? Math.max(-0.16, Math.min(0.16, -this.bank * 0.6)) : 0);
    const kr = 1 - Math.exp(-s / (rollTau(a, this.v) / this.agility));
    // Slow and wide open, a big airscrew tries to turn the aeroplane round
    // itself instead: a pilot holds it off, and hands off he does not.
    const slow = a.jet || a.gLimit <= 3.2 ? 0 : 1 - smooth(1.15, 1.7, this.v / vs);
    this.roll += (want - TORQUE * slow * Math.min(1, this.throttle) - this.roll) * kr;
    // Positive roll is positive bank: her lift swung round toward the wing
    // she turns with, about her own flight path.
    rotate(U, F, -this.roll * s);

    // Pitch. The stick asks for g; the wing decides whether it gets it.
    const rate = pitchRate(a) * q * this.agility;
    // In a turn she needs more than one g just to hold her height, and the
    // instructor feeds that in so she does not fall out of every turn -- the
    // other way on her back, where holding her level is a push. Past about
    // seventy degrees of bank the g needed runs away, and what a pilot does
    // there is pull as hard as he is going to and accept going downhill.
    const hold = holdG(Math.cos(this.bank));
    // Full back stick asks for everything the structure was stressed to.
    const [wing, limit] = reach(this, this.v);
    let askG = hold + this.stickPitch * (limit - 1);
    // The most this wing can pull at this speed, which is a different question
    // from the most the structure will stand.
    const wingG = Math.max(0.15, wing);
    let maxG = Math.min(wingG, limit);
    // And the most it will take the other way: a wing is built to be loaded
    // one way up.
    let minG = -Math.min(wingG, limit * 0.45);
    const T0 = thrust(a, this.v, this.throttle) * (this.idle ? 0.08 : 1);
    if (post) {
      // Past the stall the wing is a plate broadside on to the air, and what
      // holds her path is what is left of its lift and, on a modern fighter,
      // her engines pointed up her nose: her path is held where the
      // manoeuvre wants it (level, unless it says otherwise) as far as that
      // will go.
      const vec = able ? (T0 * Math.abs(Math.sin(this.ps))) / (a.mass * G) : 0;
      const cap = Math.min(limit, Math.max(0.15, wingG * 0.8) + vec);
      askG = this.psG ?? (this.slide ? 0 : hold);
      maxG = cap; minG = -cap;
    }
    const kp = 1 - Math.exp(-s / (pitchTau(a, this.v) / this.agility));
    this.g += (Math.max(minG, Math.min(askG, maxG)) - this.g) * (post ? Math.max(kp, 0.3) : kp);
    this.gSeen += (this.g - this.gSeen) * (1 - Math.exp(-s / 0.12));
    // Buffet and departure: asking the wing for more than it has.
    this.stall = post
      ? (able ? 0.25 : 1)
      : Math.max(0, Math.min(1, (askG - wingG) / Math.max(1, wingG * 0.5)));
    if (this.depart > 0) this.stall = 1;
    this.buffet = Math.max(this.stall, wingG < limit * 1.4 ? smooth(0.82, 1, Math.abs(this.g) / wingG) : 0);
    // And what the g is doing to the man in her.
    const tol = tolerance(a);
    this.grey = Math.max(0, Math.min(1, this.grey
      + (this.g > tol ? (this.g - tol) * GREY_RATE : -GREY_BACK * Math.min(1, tol - this.g)) * s));

    // Where she is being pulled: her lift along her way up, the rudder's skid
    // along her wing, and gravity -- and the part of that square to her path
    // swings the path round, which is a turn, a climb, a loop or a dive
    // depending only on which way her lift is pointed.
    const v = Math.max(18, this.v);
    const W = cross(U, F);
    const yaw = this.stickYaw * YAW_RATE * Math.min(1.2, q) * v;
    let ax = G * this.g * U.x + yaw * W.x;
    let ay = G * this.g * U.y + yaw * W.y - G;
    let az = G * this.g * U.z + yaw * W.z;
    const along = ax * F.x + ay * F.y + az * F.z;
    ax -= along * F.x; ay -= along * F.y; az -= along * F.z;
    const acc = Math.hypot(ax, ay, az);
    if (this.pivot) {
      // A stall turn: no way on her to speak of, and her rudder in the
      // slipstream cartwheels her round on the spot.
      rotate(F, U, this.pivot * s);
    } else if (acc > 1e-6) {
      // Rate-limited, because an aeroplane has mass and a tailplane: she
      // swings her nose as fast as her elevator will move it and no faster.
      const w = Math.min(acc / v, Math.max(rate, 0.35));
      const axis = cross(F, { x: ax / acc, y: ay / acc, z: az / acc });
      rotate(F, axis, w * s);
      rotate(U, axis, w * s);
    }

    // Energy: thrust against drag and the component of weight along the path.
    const cl = Math.min(a.clMax, clFor(a, this.v, Math.abs(this.g)));
    // Her engines push along her nose, not her path: past the stall less of
    // it goes the way she is going, and beyond a right angle it holds her back.
    const T = T0 * (this.ps ? Math.cos(this.ps) : 1);
    // A skid is draggy, which is the price of treading her round.
    if (a.brake) {
      const want = this.brakeCmd ? 1 : 0;
      this.brakes += Math.max(-s / BRAKE_RUN, Math.min(s / BRAKE_RUN, want - this.brakes));
    } else this.brakes = 0;
    const D = drag(a, this.v, cl) * (1 + this.stall * 2.2 + Math.abs(this.stickYaw) * 0.25)
      + 0.5 * RHO * this.v * this.v * a.wing * burble(a, cl)
      + brakeDrag(a, this.v, this.brakes)
      // And her whole wing broadside on, past the stall: the cobra's brake.
      + (this.ps ? 0.5 * RHO * this.v * this.v * a.wing * PS_CD * Math.sin(this.ps) ** 2 : 0);
    this.v += ((T - D) / a.mass - G * F.y) * s;
    this.v = Math.max(8, Math.min(a.vMax * 1.55, this.v));

    // A stalled wing drops the nose whether the pilot likes it or not --
    // toward the earth, which on her back is toward her own canopy -- and a
    // wing goes first.
    if ((this.stall > 0.35 && this.v < vs * 1.05 && !(able && post)) || this.depart > 0) {
      const down = cross(F, { x: 0, y: -1, z: 0 });
      const dl = Math.hypot(down.x, down.y, down.z);
      if (dl > 1e-4) {
        const ang = 1.1 * this.stall * s;
        rotate(F, down, ang);
        rotate(U, down, ang);
      }
      rotate(U, F, -(this.roll >= 0 ? 1 : -1) * 0.5 * this.stall * s);
    }

    // A gale throws her about: the gusts kick her wings over and drop her and
    // lift her, and low over the sea that is a thing to be fighting all the
    // time. The air she is flying in is on its way somewhere, too, and carries
    // the whole of her with it.
    const gl = this.gale;
    let gx = 0, gz = 0, gy = 0;
    if (gl) {
      this.galeT += s;
      const t = this.galeT;
      const k = gl.rough || 0;
      gx = gl.x || 0; gz = gl.z || 0;
      rotate(U, F, -k * (0.32 * Math.sin(t * 2.3 + 0.4) + 0.18 * Math.sin(t * 5.7 + 1.9)) * s);
      const wing = cross(U, F);
      const kick = -k * (0.10 * Math.sin(t * 1.7 + 2.1) + 0.06 * Math.sin(t * 4.3)) * s;
      rotate(F, wing, kick);
      rotate(U, wing, kick);
      gy = k * (2.4 * Math.sin(t * 1.13) + 1.3 * Math.sin(t * 3.7 + 0.8));
    }
    orthonormal(F, U);

    const x0 = this.x, y0 = this.y, z0 = this.z;
    this.x += (F.x * this.v + gx) * s;
    this.z += (F.z * this.v + gz) * s;
    this.y += (F.y * this.v + gy) * s;
    const hit = solid ? solid(x0, y0, z0, this.x, this.y, this.z) : null;
    if (hit) {
      this.x = hit.x; this.y = hit.y; this.z = hit.z;
      this.alive = false;
      this.struck = hit;
      this.angles();
      return;
    }
    // A seaplane meeting it the way a seaplane should is down on it: see
    // shared/alight.js. Her floats are her lowest point, so she meets it
    // with them and not with a couple of metres of air under her.
    if (this.floats && this.y < seaAt + 0.3) {
      const vy = F.y * this.v + gy;
      this.angles();
      const fault = alightFault(this.kind, { v: this.v, vy, pitch: this.pitch, bank: this.bank });
      if (!fault) { this.settle(seaAt); return; }
      this.fault = fault;
    }
    // The sea is hard.
    if (this.y < seaAt + (this.floats ? 0.3 : 2)) {
      this.y = seaAt + (this.floats ? 0.3 : 2);
      if (F.y < 0) { F.y = 0; orthonormal(F, U); }
      this.alive = false;
    }
    this.angles();
  }
}

/**
 * The speeds, as a multiple of her wing's stall speed, below which a machine
 * that can hover is flown on her rotor rather than her wing. Above it she is
 * an aeroplane again, flown as one. Not much over the stall: a rotor type's
 * stand-in wing is so draggy near it that her engine cannot hold her there,
 * and handed over too early she slowed back out of it and flickered between
 * the two.
 */
const ROTOR_BAND = 1.6;
/** How fast she turns on her pedals in the hover, radians a second. */
const PEDAL_RATE = 0.8;
/** How fast she goes up or down on the collective going slowly, m/s. */
const ROTOR_CLIMB = 7;
/** The furthest her nose is put up or down hanging in the air, radians. */
const ROTOR_NOSE = 0.35;

/**
 * One step on her rotor: hanging in the air, or going slowly enough that the
 * wing she is otherwise flown on would not hold her up.
 *
 * She does not fall here. With the hover hold on she bleeds off whatever way
 * she had, holds the height it was selected at, and the stick turns her nose
 * round on the spot (and up or down, for her guns) without moving her. With it
 * off she is a helicopter going slowly: the throttle pulls her ahead, the
 * stick turns her and takes her up or down, and once she is going fast enough for the wing to hold her and pull her on
 * she is handed back to the wing.
 */
Pilot.prototype.rotorStep = function rotorStep(s, seaAt, solid) {
  const a = this.a;
  this.frame();
  this.angles();
  this.roll = 0;
  this.stall = 0;
  this.g += (1 - this.g) * (1 - Math.exp(-s / 0.3));
  this.gSeen += (this.g - this.gSeen) * (1 - Math.exp(-s / 0.12));
  // Her nose round on the pedals, toward wherever the stick is asking.
  const turn = Math.max(-1, Math.min(1, this.stickYaw + this.stickRoll));
  this.heading = wrapAngle(this.heading + turn * PEDAL_RATE * s);
  // Wings level: she hangs under her rotor.
  this.bank *= Math.exp(-s / 0.5);
  let vy;
  if (this.hover) {
    // Her way off her, and her height held where she was.
    this.v *= Math.exp(-s / 1.2);
    if (this.v < 0.05) this.v = 0;
    this.hoverY = Math.max(this.hoverY, seaAt + 6);
    vy = Math.max(-4, Math.min(4, (this.hoverY - this.y) * 1.5));
    // The nose put up or down where her guns are wanted, which moves her
    // nowhere with no way on her.
    const want = Math.max(-ROTOR_NOSE, Math.min(ROTOR_NOSE, this.pitch + this.stickPitch * 0.8 * s));
    this.pitch = want;
  } else {
    // Ahead on the throttle, against the air.
    this.v += (thrust(a, this.v, this.throttle) / a.mass - 0.08 * this.v) * s;
    this.v = Math.max(0, this.v);
    vy = this.stickPitch * ROTOR_CLIMB;
    // Her nose a few degrees down going ahead, level in the hover.
    const want = -0.07 * Math.min(1, this.v / 30);
    this.pitch += (want - this.pitch) * (1 - Math.exp(-s / 0.6));
  }
  this.frame();
  const F = this.F;
  const fl = Math.hypot(F.x, F.z) || 1;
  // A gale still knocks her about a little; her pilot holds her on station
  // against the drift of it.
  let gy = 0;
  if (this.gale) {
    this.galeT += s;
    gy = (this.gale.rough || 0) * 0.6 * Math.sin(this.galeT * 1.13);
  }
  const x0 = this.x, y0 = this.y, z0 = this.z;
  this.x += (F.x / fl) * this.v * s;
  this.z += (F.z / fl) * this.v * s;
  this.y += (vy + gy) * s;
  const hit = solid ? solid(x0, y0, z0, this.x, this.y, this.z) : null;
  if (hit) {
    this.x = hit.x; this.y = hit.y; this.z = hit.z;
    this.alive = false;
    this.struck = hit;
    return;
  }
  if (this.y < seaAt + 2) {
    this.y = seaAt + 2;
    this.alive = false;
  }
};

function cross(a, b) {
  return { x: a.y * b.z - a.z * b.y, y: a.z * b.x - a.x * b.z, z: a.x * b.y - a.y * b.x };
}

/** Turn `v` about the unit vector `ax` by `ang` radians, in place. */
function rotate(v, ax, ang) {
  const l = Math.hypot(ax.x, ax.y, ax.z);
  if (l < 1e-9 || !ang) return v;
  const kx = ax.x / l, ky = ax.y / l, kz = ax.z / l;
  const c = Math.cos(ang), s = Math.sin(ang);
  const d = (kx * v.x + ky * v.y + kz * v.z) * (1 - c);
  const x = v.x * c + (ky * v.z - kz * v.y) * s + kx * d;
  const y = v.y * c + (kz * v.x - kx * v.z) * s + ky * d;
  const z = v.z * c + (kx * v.y - ky * v.x) * s + kz * d;
  v.x = x; v.y = y; v.z = z;
  return v;
}

/** Unit `F`, and `U` square to it and unit, against creeping arithmetic. */
function orthonormal(F, U) {
  let l = Math.hypot(F.x, F.y, F.z) || 1;
  F.x /= l; F.y /= l; F.z /= l;
  const d = U.x * F.x + U.y * F.y + U.z * F.z;
  U.x -= F.x * d; U.y -= F.y * d; U.z -= F.z * d;
  l = Math.hypot(U.x, U.y, U.z);
  if (l < 1e-6) {
    // Degenerate: pick any up square to her path.
    const t = Math.abs(F.y) < 0.9 ? { x: 0, y: 1, z: 0 } : { x: 1, y: 0, z: 0 };
    const w = cross(F, t);
    const u = cross(w, F);
    l = Math.hypot(u.x, u.y, u.z) || 1;
    U.x = u.x / l; U.y = u.y / l; U.z = u.z / l;
    return;
  }
  U.x /= l; U.y /= l; U.z /= l;
}


/**
 * The instructor: fly her at a point in the sky.
 *
 * This is mouse-aim, the way the big air-combat games fly a fighter from a
 * mouse or a thumb. The player does not hold a stick at all. He drags the
 * view, a marker sits where he is looking, and this works the stick, the
 * ailerons and the rudder to put the aeroplane's nose on it: rolling her into
 * the turn so her lift is pointed at the mark and pulling, treading the last
 * few degrees on with the rudder, and keeping her wings level when the mark is
 * dead ahead. Look left and she goes left; look up and she climbs.
 *
 * It is a pilot, not a cheat. Everything it does goes through the same stick,
 * throttle and wing as a pilot's hands would -- she still turns at the rate
 * her wing gives her, bleeds speed in a hard turn, and will not be pulled past
 * what the wing will carry. It just never asks for more than that: the pull is
 * held to the edge of the buffet, so she does not stall out of a turn the way
 * a thumb on a stick would have her.
 *
 * `aim` is a unit vector, in the world, of where the player wants her nose.
 * Headings run the game's way round: positive bank turns her towards rising
 * heading.
 */
export function instruct(p, aim) {
  // On her rotor there is no wing to roll and pull: her nose is put round on
  // the pedals onto the mark, and up or down onto it on the collective (or,
  // in the hover, by tilting her nose there).
  if (p.rotorBorne && p.rotorBorne()) {
    const yawErr = wrapAngle(Math.atan2(aim.x, aim.z) - p.heading);
    const aimGamma = Math.asin(Math.max(-1, Math.min(1, aim.y)));
    p.stickRoll = 0;
    p.stickYaw = Math.max(-1, Math.min(1, yawErr * 2.5));
    p.stickPitch = Math.max(-1, Math.min(1, (aimGamma - (p.hover ? p.pitch : 0)) * 3));
    return Math.acos(Math.max(-1, Math.min(1, aim.x * Math.sin(p.heading) * Math.cos(p.pitch)
      + aim.y * Math.sin(p.pitch) + aim.z * Math.cos(p.heading) * Math.cos(p.pitch))));
  }
  // (Anything flown without a frame of its own is read off its three angles.)
  if (p.frame) p.frame();
  const F = p.F || pathOf(p);
  const U = p.U || upOf(p);
  // Her own axes: forward down her flight path, up through her canopy, and
  // out along the wing she turns towards with positive bank. Taken off the
  // vectors she is flown on, not rebuilt from three angles, so they mean the
  // same thing pointing straight up as they do level.
  const W = cross(U, F);
  // Where the mark is, in her own frame.
  const c = aim.x * F.x + aim.y * F.y + aim.z * F.z;
  const b = aim.x * U.x + aim.y * U.y + aim.z * U.z;
  const s = aim.x * W.x + aim.y * W.y + aim.z * W.z;
  const off = Math.acos(Math.max(-1, Math.min(1, c)));

  const a = p.a;
  const v = Math.max(20, p.v);
  const [wingG, limit] = reach(p, v);
  const span = Math.max(1, limit - 1);
  const agility = p.agility || 1;
  const rmax = Math.max(0.1, rollNow(a, p.v) * agility);
  // How long she takes to answer the ailerons and the elevator. The stick is
  // worked against where she will be once she has answered, not where she is:
  // she has a roll on and a pull on, and a pilot who waits until the wing is
  // where he wants it before he takes them off goes past it, comes back, and
  // goes past it again -- which on the screen is an aeroplane that wags.
  const tauR = rollTau(a, p.v) / agility;
  const tauP = pitchTau(a, p.v) / agility;
  const cb = Math.cos(p.bank);
  // The g she needs just to hold her height in the bank she is in, which the
  // flight model feeds in on its own (see Pilot.substep).
  const hold = holdG(cb);
  // And never past the buffet: the most the wing will give, less that.
  const top = Math.max(0, (Math.min(wingG * 0.97, limit) - hold) / span);

  // ---- a mark near the horizon: a turn ------------------------------------
  // Bank into it the way a pilot does -- as far as the wing will hold her up
  // and no further, so she comes round on the edge of the buffet without
  // falling out of it -- and work the nose up or down onto it with the stick.
  const yawErr = wrapAngle(Math.atan2(aim.x, aim.z) - p.heading);
  const aimGamma = Math.asin(Math.max(-1, Math.min(1, aim.y)));
  // How far the mark is round from her, as an angle in the sky rather than a
  // difference of headings: up off the horizon the same heading difference is
  // a great deal less of a turn, and flown as though it were not she banked
  // hard for a mark only a few degrees off her nose and swung past it.
  const side = yawErr * Math.cos(aimGamma);
  // Slow, he stays further off the edge of it, where the turn costs least:
  // held on the buffet she winds down until she falls out of the sky.
  // A heavy bomber is flown further off it still: she answers so slowly that
  // the wing had let go before her pilot could ease her out of the turn.
  const big = (a.gLimit ?? 5.5) <= 3.2;
  const can = Math.min(limit * (big ? 0.8 : 1),
    wingG * ((big ? 0.82 : 0.95) - 0.2 * (1 - smooth(1.3, 1.9, v / stallSpeed(a)))));
  // What she has to do to get there, as a push across her flight path: round
  // toward the mark along the horizon, and up or down onto it -- with the
  // nose worked against where it will be once the pull she has on has taken
  // effect, not where it is.
  const climbing = (G * (p.g * cb - Math.cos(p.pitch))) / v;
  const gErr = aimGamma - p.pitch - climbing * tauP;
  // And no more bank than she can take off again before she is round: a torpedo
  // bomber takes three seconds over it and goes on turning all the while, so
  // she has to begin well before a fighter does, or she swings past the mark.
  const out = Math.min(1.45, Math.acos(Math.exp((-Math.abs(side) * v * rmax * 0.5) / G)));
  const across = Math.sign(side) * Math.min(G * Math.tan(out) * 1.5, Math.max(
    G * Math.tan(Math.min(1.45, Math.abs(side) * 4.0)),
    3.2 * v * Math.max(0, Math.abs(side) - 0.08)));
  const upward = G * Math.cos(p.pitch) + gErr * 3.2 * v;
  // The steepest she may be banked: as far as still leaves enough of the pull
  // she can make to hold the climb or the dive she is asked for. Round a flat
  // turn that is what keeps her level; without it she wound up out of it, on
  // her side and hauling, till she had no way left.
  const rise = Math.cos(p.pitch) + Math.max(big ? -0.15 : -0.6, Math.min(0.6, (gErr * v) / G));
  const most = Math.min(1.45, Math.acos(Math.max(0.12, Math.min(0.9, rise / can))));
  // Her lift is the only thing that can give her that push, so she is banked
  // to point it there and pulled for as much of it as lies along her lift.
  //
  // The two used to be flown apart -- a bank for the horizontal and the
  // elevator for the vertical -- and they fought. A mark low and off to one
  // side had her banked over at eighty degrees and pushing on the stick to
  // get the nose down, which in that bank swung her the wrong way round: she
  // hung on her side for seconds on end, nose hardly falling, going nowhere.
  // Pointed at the push she wants, she drops her nose into the turn the way a
  // pilot does. Never past the bank the wing will hold, and never onto her
  // back for a mark dead ahead and below: that is a push, not a roll.
  const wantBank = Math.max(-most, Math.min(most, Math.atan2(across, Math.max(upward, 0.3 * G))));
  const rollT = ((wrapAngle(wantBank - p.bank) - p.roll * tauR) * 5.5) / rmax;
  // The pull: as much of that push as lies along her lift, in the bank she is
  // actually in. That runs smoothly through the vertical bank and round onto
  // her back, and it is nothing at all on her wing tip, where the elevator
  // moves her nose along the horizon.
  let Vx = -F.y * F.x, Vy = 1 - F.y * F.y, Vz = -F.y * F.z;
  const vl = Math.hypot(Vx, Vy, Vz) || 1;
  Vx /= vl; Vy /= vl; Vz /= vl;
  // Square to that and to her path: the way positive bank turns her.
  const Hx = Vy * F.z - Vz * F.y, Hy = Vz * F.x - Vx * F.z, Hz = Vx * F.y - Vy * F.x;
  const wantG = (across * (Hx * U.x + Hy * U.y + Hz * U.z) + upward * (Vx * U.x + Vy * U.y + Vz * U.z)) / G;
  const pitchT = (Math.min(wantG, Math.max(can, 1)) - hold) / span;
  // Rudder, for the last few degrees: a skid onto the mark instead of a roll.
  const yawT = Math.max(-1, Math.min(1, side * 9)) * (1 - smooth(0.05, 0.25, Math.abs(side)));

  // ---- a mark well above or below: over the top ---------------------------
  // Roll until her lift points at it and pull, which is how a loop, an
  // Immelmann and a split-S are all flown.
  let rollTo = Math.atan2(s, b);
  // Dead under her canopy's floor the two ways round are the same distance,
  // and the noise between them threw the stick from one to the other: she goes
  // on round the way she is already rolling.
  if (Math.abs(rollTo) > 2.6 && p.roll * rollTo < 0 && Math.abs(p.roll) > 0.15) {
    rollTo -= Math.sign(rollTo) * Math.PI * 2;
  }
  // And with the mark on her nose there is nothing to roll towards: which way
  // it lies from a point it is sitting on is whichever way the last rounding
  // error went, and that slammed the ailerons from stop to stop the moment
  // she arrived on anything above or below her. Close in she is laid on with
  // the elevator and the rudder instead, the way the last few degrees of any
  // shot are.
  const far = smooth(0.04, 0.22, off);
  // And once she is on it, she is rolled back the right way up. Laid on with
  // the elevator and the rudder and nothing else, she kept whatever bank she
  // had arrived in -- and a dive entered by rolling her lift onto a mark below
  // went all the way down on her back, or hung there at sixty degrees, for as
  // long as the mark stayed on her nose. Not with her nose near the vertical,
  // where which way is level is whichever way the last rounding error went.
  const settle = (1 - smooth(0.12, 0.35, off)) * smooth(0.3, 0.6, Math.cos(p.pitch));
  const levelR = wrapAngle(wantBank - p.bank) * settle;
  const rollV = ((rollTo * far * (1 - settle) + levelR - p.roll * tauR) * 5.5) / rmax;
  // Pull to the mark once her lift is on it; close in, up or down onto it.
  // How fast her path is already swinging toward her canopy is taken off, and
  // so is what gravity is already doing across her path -- pointed straight up
  // she needs no g at all to go on pointing straight up.
  const swinging = (G * (p.g - U.y)) / v;
  const pull = far * off * Math.max(0, Math.cos(rollTo)) + (1 - far) * Math.atan2(b, Math.max(1e-3, c));
  const pitchV = (U.y - hold + ((pull - swinging * tauP) * 3.2 * v) / G) / span;
  const yawV = Math.max(-1, Math.min(1, s * 9)) * (1 - far);

  // A heavy bomber is not looped or split-essed: whatever the mark, she is
  // flown round in a turn and pushed or pulled onto it.
  //
  // And a mark a long way off her nose is flown the same way, wherever it is.
  // Turning flat onto something behind her works from level flight; from the
  // bottom of a loop, nose down with the mark level behind her, it is a
  // diving spiral that never comes out. Putting her lift on the mark and
  // pulling always does. So is anything with her own nose near the vertical,
  // where her heading is whichever way the last rounding error left it.
  const k = !big
    ? Math.max(
      smooth(0.5, 0.6, Math.abs(aim.y)),
      smooth(1.0, 1.5, off) * smooth(0.25, 0.5, -p.pitch),
      smooth(0.95, 1.25, Math.abs(p.pitch)),
    )
    : 0;
  p.stickRoll = Math.max(-1, Math.min(1, rollT + (rollV - rollT) * k));
  // By hand, a mark dragged well up over her nose is the pilot hauling the
  // stick right back, past the buffet: slow, that is what throws a modern
  // fighter's nose up past the stall (a cobra; held, a kulbit). Anything else
  // he hauls a little into the buffet, shaking and losing speed for it, and
  // right past it only when she is close to the stall already, where held on
  // she departs. Only the player's: the simulation's pilots fly those as set
  // pieces.
  // The mark has to be up over her, not merely round the turn she is in: a
  // flat turn held for ever never spins her.
  const hard = p.manual && b > 0.55 && off > 0.6 && aim.y - F.y > 0.35;
  const haul = !hard ? top
    : postStall(a) || p.v < stallSpeed(a) * 1.3 ? 1
      : Math.max(0, (Math.min(wingG * 1.06, limit) - hold) / span);
  p.stickPitch = Math.max(-0.55, Math.min(haul, 1, pitchT + (pitchV - pitchT) * k));
  p.stickYaw = yawT + (yawV - yawT) * k;
  return off;
}

function smooth(a, b, x) {
  const t = Math.max(0, Math.min(1, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
}

/**
 * How hard the stick can be pulled without the wing letting go.
 *
 * The same sum the instructor makes: the most the wing will give at this
 * speed, kept a little short of the buffet and never past the spar, less what
 * holding her height in this bank already takes. A manoeuvre flown at this is
 * flown on the edge of the buffet, which is where a good pilot flies one.
 */
export function pullTop(p) {
  const a = p.a;
  const v = Math.max(20, p.v);
  const [wingG, limit] = reach(p, v);
  const hold = holdG(Math.cos(p.bank));
  return Math.max(0, Math.min(1, (Math.min(wingG * 0.97, limit) - hold) / Math.max(1, limit - 1)));
}

/**
 * The set pieces.
 *
 * Mouse-aim flies her at a point, and that is most of flying. What it cannot
 * do is the handful of things a fighter pilot does with his hands rather than
 * his eyes -- roll her right round to spoil a gunner's aim, haul her over the
 * top, roll her on her back and pull through to reverse and lose height --
 * because none of them is "point the nose at that". Each of these is a short
 * script for the stick, flown through the same wing as everything else: she
 * rolls at her own rate, she pulls to the edge of the buffet and no further,
 * and a loop started too slow hangs at the top exactly the way a real one
 * does.
 *
 *   roll       an aileron roll: the stick hard over and held, round once
 *   barrel     nose up, then rolled round while pulling, so she corkscrews
 *              round a point ahead of her rather than about her own axis
 *   loop       wings level, then pulled right round
 *   immelmann  half a loop and rolled out on top: height for a reversal
 *   splitS     rolled on her back and pulled through: height for a reversal
 *   break      the hardest turn she has, one way, for a couple of seconds
 *   scissors   rolled hard one way and then the other, pulling all the time
 *   hammerhead straight up until she has no way left, cartwheeled round on
 *              her rudder and straight down again: a stall turn
 *
 * And past the stall, which only a modern fighter jet comes back from (see
 * aero.js postStall). Anything else may try; her wing lets go on the way in
 * and she flicks over into a spin (Pilot.departNow).
 *
 *   cobra      Pugachev's: her nose thrown up past the vertical and brought
 *              back down while she goes on level, shedding half her speed --
 *              the man behind her goes straight past
 *   bell       Kvochur's: up on her tail with the power off until she stops
 *              and slides back down it, and her nose falls forward through
 *              the horizon like a bell's clapper
 *   kulbit     her nose thrown right over, round a whole somersault, in
 *              little more than her own length
 */
export const MANEUVERS = [
  'roll', 'barrel', 'loop', 'immelmann', 'splitS', 'break', 'scissors',
  'hammerhead', 'cobra', 'bell', 'kulbit',
];

/** The ones flown past the stall. */
export const POST_STALL = ['cobra', 'bell', 'kulbit'];

/** Start one. `dir` is which way it rolls or turns: 1 right, -1 left. */
export function startManeuver(p, kind, dir = 1) {
  if (!MANEUVERS.includes(kind)) return false;
  // Not while she is spinning out of the last one.
  if (p.depart > 0) return false;
  p.clearPost?.();
  const cg = Math.cos(p.pitch);
  p.man = {
    kind, dir: dir < 0 ? -1 : 1, t: 0, stage: 0,
    // How far her flight path has swung, and how far she has rolled, since it
    // started -- which is what says when a loop is a loop and a roll a roll.
    turned: 0, rolled: 0,
    fx: Math.sin(p.heading) * cg, fy: Math.sin(p.pitch), fz: Math.cos(p.heading) * cg,
  };
  return true;
}

/** Stop one, wherever she is in it. */
export function endManeuver(p) { p.man = null; p.clearPost?.(); }

/**
 * Work the stick for the manoeuvre she is in. Call once a frame before
 * `step`; returns false (and clears it) once it is flown.
 */
export function flyManeuver(p, dt) {
  const m = p.man;
  if (!m) return false;
  if (p.depart > 0) { p.man = null; return false; }
  m.t += dt;
  // Where she has got to since the last frame.
  const cg = Math.cos(p.pitch);
  const fx = Math.sin(p.heading) * cg, fy = Math.sin(p.pitch), fz = Math.cos(p.heading) * cg;
  const dot = Math.max(-1, Math.min(1, fx * m.fx + fy * m.fy + fz * m.fz));
  m.turned += Math.acos(dot);
  m.fx = fx; m.fy = fy; m.fz = fz;
  m.rolled += Math.abs(p.roll) * dt;
  const top = pullTop(p);
  const rmax = Math.max(0.1, rollNow(p.a, p.v) * (p.agility || 1));
  // Roll her to a bank and hold it there.
  const rollTo = (bank) => Math.max(-1, Math.min(1, (wrapAngle(bank - p.bank) * 5) / rmax));
  let stickRoll = 0;
  let stickPitch = 0;
  let done = false;
  const TWO_PI = Math.PI * 2;
  switch (m.kind) {
    case 'roll':
      stickRoll = m.dir;
      // A touch of back stick while she is the right way up and a touch of
      // forward while she is on her back, so the nose does not fall away.
      stickPitch = 0.1 * Math.cos(p.bank);
      if (m.rolled >= TWO_PI * 0.97) done = true;
      break;
    case 'barrel':
      if (m.stage === 0) {
        // Nose up first: a barrel roll goes round a point above and ahead.
        stickRoll = rollTo(0);
        stickPitch = top * 0.85;
        if (m.turned > 0.32 || m.t > 1.2) { m.stage = 1; m.rolled = 0; }
      } else {
        stickRoll = m.dir * 0.8;
        stickPitch = top * 0.5;
        if (m.rolled >= TWO_PI * 0.95) done = true;
      }
      break;
    case 'loop':
      if (m.stage === 0) {
        stickRoll = rollTo(0);
        if (Math.abs(wrapAngle(p.bank)) < 0.12 || m.t > 1.2) { m.stage = 1; m.turned = 0; }
      } else {
        stickPitch = Math.max(0.35, top);
        if (m.turned >= TWO_PI * 0.93) done = true;
      }
      break;
    case 'immelmann':
      if (m.stage === 0) {
        stickRoll = rollTo(0);
        if (Math.abs(wrapAngle(p.bank)) < 0.12 || m.t > 1.2) { m.stage = 1; m.turned = 0; }
      } else if (m.stage === 1) {
        stickPitch = Math.max(0.35, top);
        if (m.turned >= Math.PI * 0.94) { m.stage = 2; m.rolled = 0; }
      } else {
        // Half a roll out, the right way up and going back the way she came.
        stickRoll = m.rolled < 1.5 ? m.dir : rollTo(0);
        if (m.rolled > 1.5 && Math.abs(wrapAngle(p.bank)) < 0.15) done = true;
      }
      break;
    case 'splitS':
      if (m.stage === 0) {
        stickRoll = m.rolled < 1.5 ? m.dir : rollTo(Math.PI);
        if (Math.abs(wrapAngle(p.bank - Math.PI)) < 0.2) { m.stage = 1; m.turned = 0; }
      } else {
        stickPitch = Math.max(0.35, top);
        if (m.turned >= Math.PI * 0.92) done = true;
      }
      break;
    case 'break':
      stickRoll = rollTo(m.dir * 1.35);
      stickPitch = top;
      if (m.t > 2.4) done = true;
      break;
    case 'scissors':
      // Reverse every second and a bit: each reversal puts her nose across
      // the other man's path and makes him overshoot or out-turn himself.
      stickRoll = rollTo((Math.floor(m.t / 1.3) % 2 ? -1 : 1) * m.dir * 1.4);
      // Pulling only while she is banked over: hauled back through wings
      // level she would simply go straight up.
      stickPitch = top * 0.9 * Math.min(1, Math.abs(Math.sin(p.bank)) * 1.4);
      if (m.t > 5.2) done = true;
      break;
    case 'hammerhead':
      if (m.stage === 0) {
        // Up into the vertical, wings level on the way, and the power off
        // once she is going up.
        stickRoll = p.pitch < 0.9 ? rollTo(0) : 0;
        stickPitch = Math.max(0.4, top);
        p.idle = p.pitch > 1.1;
        if (p.pitch > 1.38) m.stage = 1;
        else if (m.t > 7) done = true;
      } else if (m.stage === 1) {
        // Hold it there, power off, until she has nothing left.
        p.psG = upright(p); p.idle = true;
        if (p.v < Math.max(22, Math.min(50, p.vStall * 0.8)) || p.pitch < 0.9) {
          // A big, heavy machine has no rudder left at the top to kick her
          // round with: she falls off it.
          if ((p.a.gLimit ?? 5.5) < 4.5) { p.departNow(); return false; }
          m.stage = 2; m.piv = 0;
        }
      } else if (m.stage === 2) {
        p.psG = 0; p.idle = true;
        p.pivot = m.dir * 2.4;
        m.piv += 2.4 * dt;
        if (m.piv >= Math.PI * 0.96) { p.clearPost(); done = true; }
      }
      break;
    case 'cobra':
      if (m.stage === 0) {
        stickRoll = rollTo(Math.abs(wrapAngle(p.bank)) < Math.PI / 2 ? 0 : Math.PI);
        if (Math.abs(Math.sin(p.bank)) < 0.15 || m.t > 1) { m.stage = 1; m.hold = 0; }
      } else if (m.stage === 1) {
        p.psWant = 1.95;
        if (p.ps >= 1.85) { m.stage = 2; m.hold = 0; }
      } else if (m.stage === 2) {
        m.hold += dt;
        if (m.hold > 0.55) { m.stage = 3; p.psWant = 0; }
      } else if (p.ps < 0.06) { p.clearPost(); done = true; }
      break;
    case 'kulbit':
      if (m.stage === 0) {
        stickRoll = rollTo(Math.abs(wrapAngle(p.bank)) < Math.PI / 2 ? 0 : Math.PI);
        if (Math.abs(Math.sin(p.bank)) < 0.15 || m.t > 1) m.stage = 1;
      } else {
        p.psWant = Math.PI * 2;
        if (p.ps >= Math.PI * 2 - 0.05) {
          p.ps -= Math.PI * 2;
          p.clearPost();
          done = true;
        }
      }
      break;
    case 'bell':
      if (m.stage === 0) {
        // Up into the vertical, the power coming off as she goes.
        stickRoll = p.pitch < 0.9 ? rollTo(0) : 0;
        stickPitch = Math.max(0.4, top);
        p.idle = p.pitch > 1.15;
        if (p.pitch > 1.3) m.stage = 1;
        else if (m.t > 7) done = true;
      } else if (m.stage === 1) {
        // Power off, the nose past the vertical with her wing for a brake,
        // and wait for her to stop.
        p.psG = upright(p); p.idle = true; p.psWant = p.postStall ? 0.7 : 0.3;
        if (p.v < 16 && p.pitch > 0.6) {
          // A machine that cannot fly backwards does not: she falls over and
          // spins.
          if (!p.postStall) { p.departNow(); return false; }
          p.tailSlide();
          m.stage = 2;
        } else if (p.pitch < 0.6) {
          // Fallen off the top before she stopped: a modern jet flies out of
          // it, anything else whips over into a spin.
          if (!p.postStall) { p.departNow(); return false; }
          p.clearPost(); done = true;
        }
      } else {
        // Sliding back down her own track, and the nose swinging over
        // forward through the horizon and down.
        p.psG = 0; p.idle = true; p.psWant = 0;
        if (p.ps < 0.3) { p.clearPost(); done = true; }
      }
      break;
    default:
      done = true;
  }
  // However it was flown, it is over in a quarter of a minute: a loop that
  // has hung at the top for that long has turned into something else.
  if (m.t > 16) { p.clearPost?.(); done = true; }
  if (done) { p.man = null; return false; }
  p.stickRoll = stickRoll;
  p.stickPitch = stickPitch;
  p.stickYaw = 0;
  return true;
}

/**
 * The g that stands her path up on end and keeps it there: what gravity is
 * doing across it, and a pull toward the vertical for whatever is short.
 */
function upright(p) {
  return Math.max(-2, Math.min(6, Math.cos(p.pitch) + ((1.53 - p.pitch) * Math.max(10, p.v) * 2) / G));
}

/** Her flight path as a unit vector in the world. */
export function pathOf(p) {
  const cg = Math.cos(p.pitch);
  return { x: Math.sin(p.heading) * cg, y: Math.sin(p.pitch), z: Math.cos(p.heading) * cg };
}

/** And the way up through her canopy, which is where her lift points. */
export function upOf(p) {
  const ch = Math.cos(p.heading), sh = Math.sin(p.heading);
  const cg = Math.cos(p.pitch), sg = Math.sin(p.pitch);
  const cb = Math.cos(p.bank), sb = Math.sin(p.bank);
  const u0x = -sh * sg, u0y = cg, u0z = -ch * sg;
  return { x: cb * u0x + sb * ch, y: cb * u0y, z: cb * u0z - sb * sh };
}
