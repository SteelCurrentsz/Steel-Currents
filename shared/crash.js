// How an aeroplane that has been lost comes down.
//
// One routine, read by the simulation (which flies the wreck down to see what
// she lands on) and by every screen (which draws her on the way), so the
// wreck a gunner watches go in is the wreck that hits the ship she goes into.
//
// What she does depends on what killed her, and that is the whole point of
// having more than one way down:
//
//   pilot  nobody at the controls: she flies on as she was trimmed, wandering
//          off in a slow turn, losing height a little more every second
//   wing   a wing gone at the root: she rolls toward it and spins in, falling
//          nearly straight down, turning as she goes
//   tail   her tail gone: nothing holds her nose up, she goes over into a
//          steep dive and goes in fast
//   broke  her back broken: the front of her falls like the tail-less machine
//          she now is, the back of her on its own
//   fire   burning: she falls off on a wing trailing it, the old way
//   limp   out of fuel, crippled: a glide, nose down, into the sea
//   blown  blown apart in the air: nothing big enough to fly

/** The ways down a wreck can be flown, by what she went down of. */
export function crashKind(why, how) {
  if (how === 'pilot' || how === 'wing' || how === 'tail' || how === 'broke' || how === 'blown') return how;
  if (why === 'crippled' || why === 'dry' || why === 'fuel' || why === 'nodeck') return 'limp';
  if (why === 'fire') return 'fire';
  return 'shot';
}

/**
 * Set a new faller going on her kind of crash. `f` carries her position and
 * velocity already; `rnd` is a number 0-1 from the simulation's own dice.
 * What is written onto `f` is what the screen is told (see `fallWire`).
 */
export function startFall(f, kind, rnd, side = 0, heavy = false) {
  f.ck = kind;
  if (heavy && heavyFall(f, kind, rnd, side)) return f;
  const sp = Math.hypot(f.vx, f.vz);
  if (kind === 'pilot') {
    // Trimmed for the cruise and left: she holds her speed, wanders round in
    // a turn one way or the other and lets down, a little steeper every
    // second, until she meets the sea.
    f.gl = 1;
    f.sp = Math.max(35, sp);
    f.hd = Math.atan2(f.vx, f.vz);
    f.tr = (rnd < 0.5 ? -1 : 1) * (0.03 + rnd * 0.08);
    f.sk = 1.5 + rnd * 1.5;
    f.sr = 0.35 + rnd * 0.25;
    f.vy = Math.min(f.vy, -1);
  } else if (kind === 'wing') {
    // Into a spin: her way through the air goes, and she falls nearly
    // straight down, quicker than a wreck tumbling flat.
    f.dh = 0.55;
    f.dv = 0.80;
    f.sd = side || (rnd < 0.5 ? -1 : 1);
  } else if (kind === 'tail' || kind === 'broke') {
    // Nose straight down: she keeps her speed and goes in fast.
    f.dh = 0.8;
    f.dv = 0.9;
    f.vy = Math.min(f.vy, -14 - rnd * 8);
  }
  return f;
}

/**
 * A heavy bomber's way down. Thirty tonnes of aeroplane with four engines
 * and a big wing does not drop like a stone the moment she is done for: her
 * pilots (or what is left of her trim) hold her as long as they can, and
 * what follows is a long slanting fall, steepening as she goes -- a glide
 * into the sea, a wide spiral round the wing that is failing, a burning
 * slant, a flat spin. Only with her tail or her back gone does her nose
 * drop, and even then it drops over seconds, not at once.
 *
 * Returns false for a kind it leaves to the ordinary fall ('blown').
 */
function heavyFall(f, kind, rnd, side) {
  const sp = Math.hypot(f.vx, f.vz);
  // A glide: `tr` her turn (rad/s), `sk` her sink now (m/s), `sr` how fast
  // that steepens (m/s a second), `cap` the steepest she gets.
  const glide = (tr, sk, sr, cap) => {
    f.gl = 1;
    f.sp = Math.max(45, sp);
    f.hd = Math.atan2(f.vx, f.vz);
    f.tr = tr;
    f.sk = sk;
    f.sr = sr;
    f.cap = cap;
    f.vy = Math.max(Math.min(f.vy, -0.5), -3);
  };
  const way = (rnd < 0.5 ? -1 : 1);
  const r2 = (rnd * 7.31) % 1;
  switch (kind) {
    case 'pilot':
      // Nobody at the controls: trimmed, wandering, letting down.
      glide(way * (0.02 + r2 * 0.06), 1.5 + r2 * 1.5, 0.25 + r2 * 0.2, 28);
      return true;
    case 'limp':
      // Engines gone or shot about: her crew hold her as straight and as
      // flat as she will go and put her in the sea.
      glide(way * r2 * 0.02, 2 + r2 * 2, 0.08 + r2 * 0.1, 12 + r2 * 6);
      return true;
    case 'fire':
      // Burning: still flown, but the fire is eating her, and she slants
      // down steeper every second.
      glide(way * (0.01 + r2 * 0.05), 3 + r2 * 3, 0.5 + r2 * 0.6, 26 + r2 * 10);
      return true;
    case 'shot':
      glide(way * (0.02 + r2 * 0.08), 3 + r2 * 4, 0.6 + r2 * 0.8, 24 + r2 * 14);
      return true;
    case 'wing':
      if (rnd < 0.55) {
        // A wide spiral round the wing that is going: banked hard toward
        // it, losing height faster each turn.
        glide((side || way) * (0.18 + r2 * 0.14), 5 + r2 * 3, 1.0 + r2 * 0.8, 34 + r2 * 8);
      } else {
        // A flat spin: she rotates round her middle and sinks, nose not far
        // below the horizon. `sd` of two says flat to the screen.
        f.dh = 0.5;
        f.dv = 0.70;
        f.sd = 2 * (side || way);
        f.vy = Math.max(f.vy, -4);
      }
      return true;
    case 'tail':
    case 'broke':
      if (kind === 'broke' && rnd < 0.35) {
        // Her back gone: what is left tumbles, slowly for her size.
        f.dh = 0.6;
        f.dv = 0.65;
        f.vy = Math.max(f.vy, -5);
        return true;
      }
      // Her nose goes down because nothing holds it up, but over seconds:
      // a slant that steepens into a dive.
      glide(way * r2 * 0.05, 4 + r2 * 3, 1.8 + r2 * 1.4, 40 + r2 * 10);
      return true;
    default:
      return false;
  }
}

/** Her crash, as the few numbers the screen needs to fly the same one. */
export function fallWire(f) {
  if (f.gl) return f.cap ? [f.tr, f.sk, f.sr, f.sp, f.cap] : [f.tr, f.sk, f.sr, f.sp];
  if (f.dh) return [f.dh, f.dv, f.sd || 0];
  return undefined;
}

/** The same on the screen's side: what the wire carried, put back on her. */
export function fallFromWire(w, kind, cw) {
  w.ck = kind;
  if (!cw) return w;
  if (cw.length >= 4) {
    w.gl = 1;
    [w.tr, w.sk, w.sr, w.sp, w.cap] = cw;
    w.hd = Math.atan2(w.vx, w.vz);
  } else {
    [w.dh, w.dv, w.sd] = cw;
  }
  return w;
}

/**
 * A step of her fall. Plain physics for a tumbling wreck -- a great deal of
 * drag and no lift -- and a held glide for a machine with nobody flying her.
 */
export function stepFall(f, dt) {
  if (f.gl) {
    f.hd += f.tr * dt;
    // The nose drops a little more each second and she picks up speed down
    // the slope.
    f.sk = Math.min(f.cap || 45, f.sk + f.sr * dt);
    f.sp = Math.min(140, f.sp + f.sr * 0.6 * dt);
    f.vx = Math.sin(f.hd) * f.sp;
    f.vz = Math.cos(f.hd) * f.sp;
    f.vy += (-f.sk - f.vy) * Math.min(1, dt * 0.8);
  } else {
    const dh = Math.pow(f.dh ?? 0.72, dt);
    const dv = Math.pow(f.dv ?? f.dh ?? 0.72, dt);
    f.vx *= dh;
    f.vz *= dh;
    f.vy = f.vy * dv - 9.81 * dt;
  }
  f.x += f.vx * dt;
  f.y += f.vy * dt;
  f.z += f.vz * dt;
}
