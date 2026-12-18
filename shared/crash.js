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
export function startFall(f, kind, rnd, side = 0) {
  f.ck = kind;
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

/** Her crash, as the few numbers the screen needs to fly the same one. */
export function fallWire(f) {
  if (f.gl) return [f.tr, f.sk, f.sr, f.sp];
  if (f.dh) return [f.dh, f.dv, f.sd || 0];
  return undefined;
}

/** The same on the screen's side: what the wire carried, put back on her. */
export function fallFromWire(w, kind, cw) {
  w.ck = kind;
  if (!cw) return w;
  if (kind === 'pilot') {
    w.gl = 1;
    [w.tr, w.sk, w.sr, w.sp] = cw;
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
    f.sk = Math.min(45, f.sk + f.sr * dt);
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
