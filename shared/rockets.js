// How an unguided rocket gets up to speed.
//
// A rocket leaves its rail or its tube slowly and is driven on by its motor:
// an M-13 comes off a Katyusha's rail at 70 m/s and is doing 355 half a second
// and 125 metres later. Its fire control lays it for the speed it burns out
// at, so its path here is that arc, and the motor decides only how fast it
// goes along it: slowly at first, gathering way evenly till the motor is out.
//
//   burn  seconds its motor burns
//   from  how much of its burnt-out speed it has as it comes off the launcher
//
// The M-13's figures are the published ones, and the RP-3's burning time. What
// the UP's and the Japanese 12 cm's motors did was not written down where it
// could be found: theirs are worked out from their size and their reach.

export const MOTORS = {
  m13: { burn: 0.7, from: 0.2 },
  rp3: { burn: 1.6, from: 0.3 },
  up: { burn: 0.9, from: 0.2 },
  aa12: { burn: 0.6, from: 0.2 },
};

/** Seconds of its arc a rocket has covered `t` seconds after it was fired. */
export function arcTime(M, t) {
  if (!M || t <= 0) return Math.max(0, t);
  if (t >= M.burn) return t - motorLag(M);
  return M.from * t + ((1 - M.from) * t * t) / (2 * M.burn);
}

/** How far behind a round that had its whole speed from the start it ends up, in seconds. */
export const motorLag = (M) => (M ? (M.burn * (1 - M.from)) / 2 : 0);

/** The other way: how long after firing it is `tau` seconds along its arc. */
export function flightTime(M, tau) {
  if (!M || tau <= 0) return Math.max(0, tau);
  if (tau >= M.burn - motorLag(M)) return tau + motorLag(M);
  const a = (1 - M.from) / (2 * M.burn);
  return (Math.sqrt(M.from * M.from + 4 * a * tau) - M.from) / (2 * a);
}

/**
 * When the `k`th round of a launcher's ripple goes, seconds after the first:
 * `ripple` between one and the next, and `pause` between one salvo of `salvo`
 * and the next (the UP's twenty tubes were fired ten at a time).
 */
export const rippleAt = (R, k) => k * R.ripple + (R.salvo ? Math.floor(k / R.salvo) * (R.pause || 0) : 0);
