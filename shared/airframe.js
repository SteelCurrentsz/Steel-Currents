// What happens to an aeroplane that is hit.
//
// A flight used to be one bar. Four aeroplanes shared a single pool of hit
// points, flak took it down evenly, and when it reached nothing all four
// vanished at the same instant -- so a squadron flew through a battleship's
// close-range battery entirely undamaged right up to the moment it ceased to
// exist. Nothing about it was an aeroplane: there was no engine to hit, no
// tank to set alight, no wing to shoot off, and no such thing as the one
// machine that gets home on a dead engine with her observer dead in the back.
//
// This is the same model the ships have, at an aeroplane's scale. A ship is a
// set of compartments, each with its own strength and its own consequence when
// it goes; an aeroplane is a set of parts, and the parts are what actually
// decide what a hit does:
//
//   engine   she loses her power and drops out of formation
//   tanks    she leaks, and she may catch fire
//   wings    she loses her lift and her manoeuvre; both gone, so is she
//   tail     she cannot be flown accurately, so she cannot bomb accurately
//   crew     nobody is flying her
//   body     her structure, and whatever is slung under it
//
// Every part is hit in proportion to the area it presents, not to how
// important it is -- which is why the wings take most of the rounds and the
// pilot takes very few, and why the few that do find him settle the matter.

/**
 * The parts of an aeroplane.
 *
 * `share` is how much of her strength is in that part; `area` is how much of
 * her a round coming in has to hit to find it. They are not the same thing:
 * a wing is most of what you can hit and very little of what kills her, and a
 * pilot is the other way round.
 */
export const PARTS = [
  { k: 'engine', name: 'Engine', share: 0.15, area: 0.13 },
  { k: 'tanks', name: 'Tanks', share: 0.15, area: 0.19 },
  { k: 'wings', name: 'Wings', share: 0.26, area: 0.34 },
  { k: 'tail', name: 'Tail', share: 0.16, area: 0.15 },
  { k: 'crew', name: 'Crew', share: 0.13, area: 0.07 },
  { k: 'body', name: 'Fuselage', share: 0.15, area: 0.12 },
];

/** The parts that, knocked out, put her in the sea there and then. */
export const FATAL = new Set(['wings', 'crew']);

/**
 * Where each part sits on an aeroplane, as a box in her own frame.
 *
 * Normalised: x across her from wingtip to wingtip, y up from the thrust line,
 * z along her from tail to spinner, each running -1 to 1. The client scales
 * the box by the span and length of whichever machine she actually is, so one
 * table does for a Wildcat and for a Lancaster.
 *
 * This exists so that a hole is somewhere rather than nowhere. A round that
 * finds her wing makes a hole out on the wing; one that finds her engine makes
 * it in the nose. Without it the damage was a set of numbers falling and there
 * was nothing on the aeroplane to see.
 */
export const PART_BOX = {
  engine: { x: [-0.10, 0.10], y: [-0.06, 0.10], z: [0.62, 0.95] },
  tanks: { x: [-0.42, 0.42], y: [-0.05, 0.05], z: [0.02, 0.34] },
  wings: { x: [-1.00, 1.00], y: [-0.04, 0.04], z: [-0.10, 0.30] },
  tail: { x: [-0.34, 0.34], y: [-0.02, 0.22], z: [-1.00, -0.62] },
  crew: { x: [-0.09, 0.09], y: [0.04, 0.16], z: [0.16, 0.46] },
  body: { x: [-0.11, 0.11], y: [-0.09, 0.09], z: [-0.55, 0.55] },
};

/**
 * How many holes one airframe carries. Past this she takes no more of them --
 * the hole that is there stays there: writing the oldest over had a hole
 * vanish out of her skin every time a new one arrived, and the aeroplane a
 * gunner was watching closed up and opened again as he hit her.
 */

/**
 * The pieces an aeroplane can lose, as bits of a mask -- the same bits the
 * screen draws her by (planes.js `CUT`), so what the simulation has shot off
 * her is what every screen leaves off her.
 *
 *   tail      her fin and the cone of her fuselage under it: gone, nothing
 *             holds her nose up and she goes in
 *   tailL/R   one half of her tailplane: she flies on, but turns worse and
 *             cannot be held steady
 *   wingInL/R a wing off at the root (and everything outboard of it): she
 *             spins in toward it
 *   wingOutL/R the outer panel of a wing: she flies on, crabbing, slower,
 *             turning worse
 *   aft       her fuselage broken behind the wing, tail and all: she goes in
 *             in two pieces
 */
export const CUT_BITS = {
  tail: 1, wingInL: 2, wingInR: 4, wingOutL: 8, wingOutR: 16, prop: 32,
  aft: 64, tailL: 128, tailR: 256,
};

/**
 * Each piece's strength, as a share of the whole aeroplane's. Apart from the
 * parts above: a round through the outer panel of her left wing is a round in
 * her wings (her lift, her manoeuvre) and a round in that panel (whether it
 * stays on). A burst walked along one wing takes that wing off long before
 * the same number of rounds spread over the whole of her would.
 */
export const SECTIONS = {
  // Strong enough that she takes as much shooting to bring down as she did
  // before she had pieces to lose (about half her hp, whatever the rounds).
  wingOutL: 0.10, wingOutR: 0.10,
  wingInL: 0.18, wingInR: 0.18,
  tailL: 0.055, tailR: 0.055,
  tail: 0.10,
  aft: 0.14,
};

/** The pieces that, gone, put her in the sea; and how she goes in. */
const SECTION_FATAL = {
  wingInL: 'wing', wingInR: 'wing', tail: 'tail', aft: 'broke',
};

/**
 * Which piece of her a point in her normalised frame (see PART_BOX) is in,
 * for a round that went into `part` there. Null for one that is in no piece
 * that can come off: her nose, her engine, her cockpit, the middle of her.
 */
export function sectionAt(part, x, y, z) {
  if (part === 'wings' || part === 'tanks') {
    const ax = Math.abs(x);
    if (ax < 0.08) return null;
    if (ax > 0.5) return x < 0 ? 'wingOutL' : 'wingOutR';
    return x < 0 ? 'wingInL' : 'wingInR';
  }
  if (part === 'tail') {
    if (Math.abs(x) > 0.09) return x < 0 ? 'tailL' : 'tailR';
    return 'tail';
  }
  if (part === 'body') return z < -0.22 ? 'aft' : null;
  return null;
}

/** Whether the piece called `name` is off an aeroplane with this mask. */
export function sectionGone(name, off) {
  if (!off) return false;
  const B = CUT_BITS;
  switch (name) {
    case 'tail': return (off & (B.tail | B.aft)) !== 0;
    case 'tailL': return (off & (B.tailL | B.tail | B.aft)) !== 0;
    case 'tailR': return (off & (B.tailR | B.tail | B.aft)) !== 0;
    case 'wingOutL': return (off & (B.wingOutL | B.wingInL)) !== 0;
    case 'wingOutR': return (off & (B.wingOutR | B.wingInR)) !== 0;
    default: return (off & (B[name] || 0)) !== 0;
  }
}

/**
 * Which part a round that went in at a known point found: the part whose box
 * that point is in, or the nearest one to it. A fighter holding his sight on
 * her tail is shooting her tail; on her cockpit, her pilots. Parts already
 * gone are passed over, as a round goes through where they were.
 */
export function partAt(a, x, y, z) {
  // Her cockpit and her engine first: they sit inside the fuselage's box.
  const order = ['crew', 'engine', 'tail', 'tanks', 'body', 'wings'];
  let best = null;
  let bestD = Infinity;
  for (const k of order) {
    // A part shot out is passed over (the round goes on into what is behind
    // it), but her tail is still there to be shot off while it is on her.
    if (a.parts[k].hp <= 0 && k !== 'body' && !(k === 'tail' && !sectionGone('tail', a.off || 0))) continue;
    const b = PART_BOX[k];
    const dx = Math.max(b.x[0] - x, 0, x - b.x[1]);
    const dy = Math.max(b.y[0] - y, 0, y - b.y[1]);
    const dz = Math.max(b.z[0] - z, 0, z - b.z[1]);
    // The flat parts are a hand thick in the table and a round that passes a
    // little over a wing is a round in it.
    const d = Math.hypot(dx, dy * 0.35, dz);
    if (d <= 0) return k;
    if (d < bestD) { bestD = d; best = k; }
  }
  return best || 'body';
}

export const MAX_HOLES = 16;

/**
 * How much damage buys one hole.
 *
 * Not a threshold on the single hit, which is what this was first written as
 * and which does not work: fire arrives here thirty times a second in slivers
 * of four or five, so a per-hit test either fires on every tick and fills her
 * skin in two seconds or -- with a number big enough to stop that -- never
 * fires at all and she is shot down without a mark on her.
 *
 * So it is a till. Every hit puts its damage in, and a hole comes out each
 * time there is enough in there to have made one. The rate of holes then
 * follows the rate of fire rather than the tick rate, which is the only way
 * it means anything: a burst that takes a tenth of her puts the same number
 * of holes in her whether the simulation runs at thirty ticks or at three.
 */
export const HOLE_COST = 14;

/**
 * How big a hole a burst of this size tears, in metres.
 *
 * A rifle-calibre round makes a hole you have to look for and a 40 mm shell
 * makes one you can see from the next aeroplane. The damage number a hit
 * arrives with already carries the calibre -- twenty rounds of .303 in a
 * second is a smaller number than one Bofors shell -- so the size comes off
 * that rather than off a calibre nobody passes down here.
 */
export function holeSize(damage) {
  return Math.min(0.85, 0.06 + Math.sqrt(Math.max(0, damage)) * 0.055);
}

/**
 * Record where a round went through her.
 *
 * Kept on the airframe, in her own frame, so the hole is a fact about the
 * aeroplane rather than something the client invents to have something to
 * draw: the same list goes on her damage board, out on the wire, and onto the
 * model, and a test can ask how many holes are in her wing.
 */
export function punchAirframe(a, part, damage, roll, roll2, roll3) {
  const box = PART_BOX[part] || PART_BOX.body;
  const lerp = (r, u) => r[0] + (r[1] - r[0]) * u;
  const hole = {
    k: part,
    x: lerp(box.x, roll),
    y: lerp(box.y, roll2),
    z: lerp(box.z, roll3),
    r: holeSize(damage),
  };
  if (!a.holes) a.holes = [];
  // A wing is a finite amount of wing. Past a certain number of them the holes
  // stop being separate holes and start being one piece of missing aeroplane,
  // so the list stops growing -- and the holes already in her stay in her.
  if (a.holes.length >= MAX_HOLES) return hole;
  a.holes.push(hole);
  return hole;
}

/**
 * One aeroplane, whole. `hp` is what the class datasheet gives a machine.
 *
 * `tough` is how slowly a fire eats her. A bomber is built heavier than a
 * fighter -- more spar, more skin, self-sealing tanks and armour plate -- so
 * a fire that would have a fighter's wing off in ten seconds takes a good deal
 * longer over a bomber's, and more hits besides to bring her down.
 */
export function freshAirframe(hp, tough = 1, armour = null) {
  const parts = {};
  for (const p of PARTS) parts[p.k] = { hp: hp * p.share, max: hp * p.share };
  return {
    parts,
    // Every round that has been through her, where it went and how big a hole
    // it left, and the damage taken since the last one. See punchAirframe.
    holes: [],
    pend: 0,
    // How hard she is burning, 0 to 1, and how much of her fuel is running out
    // over the side a second. Both of them are what a hit leaves behind rather
    // than what it does at the time, and both of them are what actually brings
    // an aeroplane down: very few are shot to pieces in the air.
    fire: 0,
    leak: 0,
    // Where she is burning: every place a fire has caught on her, each with
    // its own strength, in her normalised frame. A fire is not only in a
    // tank: a burst in her fuselage, her wing or her tail can set her going
    // there, and one fire is not the only one she can have.
    fires: [],
    // Each piece of her that can come off (see SECTIONS), and which have.
    // A bomber's are built heavier, the way the rest of her is.
    sec: Object.fromEntries(Object.entries(SECTIONS).map(([k, v]) => {
      const m = hp * v * (1 + Math.max(0, tough - 1) * 0.6);
      return [k, { hp: m, max: m }];
    })),
    off: 0,
    // How she went, once she has: 'wing', 'tail', 'broke', 'pilot', 'blown',
    // or nothing in particular.
    how: null,
    // Her armour, where she has any: part by part, [mm, share of that part
    // the plate covers]; and how well her tanks seal themselves (0 to 1).
    plates: (armour && armour.plates) || null,
    seal: (armour && armour.seal) || 0,
    // How much of her endurance she has left, as a fraction. She burns it
    // flying and loses it through her tanks.
    fuel: 1,
    // Whether she is still flying, and whether she is still with the flight.
    alive: true,
    left: false,
    tough,
  };
}

/** What she has left, as a fraction of a whole aeroplane. */
export function airframeHp(a) {
  let hp = 0;
  let max = 0;
  for (const p of PARTS) { hp += Math.max(0, a.parts[p.k].hp); max += a.parts[p.k].max; }
  return max > 0 ? hp / max : 0;
}

/**
 * Which part a round that has found her finds.
 *
 * By presented area, so most of them go through a wing and very few reach the
 * pilot -- and a part already shot away cannot be hit again, so a machine with
 * her tail gone takes the next burst somewhere that still matters.
 */
export function partHit(a, roll) {
  let total = 0;
  for (const p of PARTS) if (a.parts[p.k].hp > 0) total += p.area;
  if (total <= 0) return 'body';
  let pick = roll * total;
  for (const p of PARTS) {
    if (a.parts[p.k].hp <= 0) continue;
    pick -= p.area;
    if (pick <= 0) return p.k;
  }
  return 'body';
}

/**
 * Put damage into one aeroplane.
 *
 * Returns what it did: which part took it, whether that part is out, and
 * whether she is finished. Damage past what a part had left runs on into her
 * structure, because a round that goes clean through a wing tank has still
 * gone through the wing.
 *
 * `roll` is two numbers from the simulation's own generator, so a replay of
 * the same battle takes the same aeroplanes down in the same order.
 */
/** What a round with no calibre given goes through: flak splinters, a fighter's mixed belt. */
export const DEFAULT_PEN = 12;

/**
 * What of a round gets through her armour at this point: the whole of it
 * where there is no plate, a splash of splinters where the plate stops it,
 * and a share in between where it goes through. `cover` is decided by the
 * point the round went in at, so a plate covers the same part of her every
 * time. Returns the multiplier on its damage.
 */
export function armourStops(a, part, pen, u) {
  const pl = a.plates && a.plates[part];
  if (!pl || !(pl[0] > 0) || u >= pl[1]) return 1;
  const p = Math.max(1, pen ?? DEFAULT_PEN);
  if (p <= pl[0]) return 0.06;
  return Math.max(0.35, 1 - pl[0] / p);
}

export function hitAirframe(a, damage, roll, roll2, aim = null, pen = null) {
  const out = {
    part: null, knocked: false, lit: false, leaking: false, down: false, hole: null, lost: 0, how: null,
    stopped: false,
  };
  if (!a.alive) return out;
  if (!a.sec) upgradeAirframe(a);
  // A round whose way in is known goes into what is there; anything else --
  // flak, a burst somewhere about her -- by area, as before.
  const k = aim ? partAt(a, aim.x, aim.y, aim.z) : partHit(a, roll);
  const c = a.parts[k];
  out.part = k;
  // Where on her it went in, in her own frame: the aimed point (held inside
  // the part's box), or a point in the part off the dice.
  const box = PART_BOX[k] || PART_BOX.body;
  const lerp = (r, u) => r[0] + (r[1] - r[0]) * u;
  const clampTo = (r, v) => Math.max(r[0], Math.min(r[1], v));
  const n = (a.holes ? a.holes.length : 0);
  const px = aim ? clampTo(box.x, aim.x) : lerp(box.x, (roll * 7.31 + n * 0.37) % 1);
  const py = aim ? clampTo(box.y, aim.y) : lerp(box.y, (roll2 * 5.17 + n * 0.61) % 1);
  const pz = aim ? clampTo(box.z, aim.z) : lerp(box.z, (roll * roll2 * 11.7 + n * 0.23) % 1);
  // Her armour, if there is a plate where it went in.
  if (a.plates) {
    const u = Math.abs(Math.sin(px * 127.1 + py * 311.7 + pz * 74.7) * 43758.5453) % 1;
    const m = armourStops(a, k, pen, u);
    if (m < 1) {
      damage *= m;
      // Rung off the plate: a dent and a spray of splinters, no hole, and
      // nothing behind it set going.
      if (m < 0.1) {
        out.stopped = true;
        c.hp -= damage;
        if (c.hp <= 0 && FATAL.has(k)) c.hp = Math.min(c.max * 0.02, 1);
        return out;
      }
    }
  }
  // The holes it made, where it made them. Everything below is what the damage
  // does to her; this is the holes themselves, and they stay in her skin.
  a.pend = (a.pend || 0) + damage;
  if (a.pend >= HOLE_COST) {
    // One hit, one hole, and its size comes off what actually arrived. A
    // stream of rifle calibre fills the till a sliver at a time and leaves
    // small holes; one Bofors shell fills it at a stroke and leaves a hole you
    // can see from the next aeroplane.
    const bite = Math.min(a.pend, Math.max(HOLE_COST, damage));
    a.pend -= bite;
    const u = (r, v) => (r[1] > r[0] ? (v - r[0]) / (r[1] - r[0]) : 0.5);
    out.hole = punchAirframe(a, k, bite, u(box.x, px), u(box.y, py), u(box.z, pz));
  }
  // The piece of her it went into, and whether that piece stays on.
  const sk = sectionAt(k, px, py, pz);
  if (sk && !sectionGone(sk, a.off)) {
    const s = a.sec[sk];
    // A round into a tank in the wing is half a round into the wing's
    // structure: most of what it did, it did to the tank.
    s.hp -= k === 'tanks' ? damage * 0.5 : damage;
    if (s.hp <= 0) {
      const lost = loseSection(a, sk);
      out.lost |= lost;
      // Fatal, but what the round did on its way through (a tank opened, a
      // fire caught) is still recorded: she goes down with it.
      if (SECTION_FATAL[sk]) out.how = SECTION_FATAL[sk];
    }
  }
  const had = c.hp;
  // The end of a wing is a small share of what holds her wings on: shot
  // there, she loses the end of it long before she loses her wings.
  // So is the after end of her fuselage of what holds her together: rounds
  // there break her back only once that piece has had enough (see 'aft').
  c.hp -= (k === 'wings' && sk && sk.startsWith('wingOut')) ? damage * 0.4
    : (k === 'body' && sk === 'aft') ? damage * 0.5 : damage;
  if (c.hp <= 0) {
    out.knocked = true;
    // What is left over goes into her structure.
    const spill = Math.max(0, damage - Math.max(0, had));
    if (k !== 'body') a.parts.body.hp -= spill * 0.5;
    if (FATAL.has(k)) {
      out.down = true;
      a.alive = false;
      // Her pilots dead at the controls: nobody is flying her, and she goes
      // on down the way she was trimmed. A wing that has given way goes at
      // the root on the side it was being shot through.
      if (out.how) { /* a piece came off with this round: that is how */ }
      else if (k === 'crew') out.how = 'pilot';
      else if (k === 'wings') {
        // Her wings shot through all over: the one that was being worked on
        // hardest folds if it was near going anyway; otherwise she simply
        // comes apart (how the screen breaks her is its own business).
        const L = a.sec.wingInL, R = a.sec.wingInR;
        const side = L.hp / L.max < R.hp / R.max ? 'wingInL' : 'wingInR';
        if (a.sec[side].hp < a.sec[side].max * 0.4) {
          out.lost |= loseSection(a, side);
          out.how = 'wing';
        }
      }
      a.how = out.how;
      return out;
    }
  }
  if (a.parts.body.hp <= 0) {
    out.down = true;
    a.alive = false;
    // Her structure has gone: behind the wing it breaks in two.
    // (Unless this same round has just taken a piece off that brought her
    // down: that is how she went.)
    if (pz < 0.05 && !out.how) { out.lost |= loseSection(a, 'aft'); out.how = 'broke'; }
    a.how = out.how;
    return out;
  }

  // A tank that has been through is a tank that is running out, and petrol and
  // hot metal in the same place is a fire more often than not.
  if (k === 'tanks') {
    // How much of the tank this round opened. Everything that follows goes
    // with that rather than with the fact that a round arrived at all --
    // flak is applied twenty times a second, and a flat chance per call set
    // every aeroplane in the game alight within a second of the first round
    // through a tank, so almost nothing was ever shot down: they all burned.
    const bite = Math.min(1, damage / Math.max(1, c.max));
    // A self-sealing tank closes up round the hole: she leaks less, and less
    // often catches.
    const seal = 1 - 0.7 * (a.seal || 0);
    a.leak = Math.min(0.35, a.leak + bite * 0.9 * seal);
    out.leaking = true;
    // Very likely, never certain: a round can go through a tank and leave
    // nothing but a fuel trail, and plenty of them did.
    if (roll2 < Math.min(0.85, bite * 2.2 * (1 - 0.5 * (a.seal || 0)))) {
      // Reported only when it starts. A machine already alight that takes
      // another round through the same tank is not a second fire.
      out.lit = a.fire <= 0;
      if (out.lit) a.fireAt = whereHit(a, k, out.hole);
      igniteAt(a, k, px, py, pz, 0.3 + Math.min(0.45, bite * 3));
    }
  }
  // An engine hit is oil and heat, and it burns too -- less often, and it is
  // the fire that is out in front of the pilot rather than under him.
  if (k === 'engine' && c.hp <= 0 && roll2 < 0.30) {
    out.lit = a.fire <= 0;
    if (out.lit) a.fireAt = whereHit(a, k, out.hole);
    igniteAt(a, k, px, py, pz, 0.3);
  }
  // And anywhere else: the fuel in her wing outboard of the tanks, the
  // hydraulics and oxygen in her fuselage, the flares and the ammunition in
  // her, an incendiary in her tail. Less likely than a tank and in
  // proportion to how much of the part the round opened, as a tank is.
  const SPARK = { wings: 0.55, body: 0.35, tail: 0.18, crew: 0.18 };
  const sectionDown = () => {
    if (!out.how || out.down) return out;
    out.down = true;
    a.how = out.how;
    a.alive = false;
    return out;
  };
  if (SPARK[k] && !out.lit) {
    const bite = Math.min(1, damage / Math.max(1, c.max));
    if (((roll2 * 13.37 + roll * 3.1) % 1) < Math.min(0.5, bite * SPARK[k])) {
      out.lit = a.fire <= 0;
      if (out.lit) a.fireAt = { k, x: px, y: py, z: pz };
      igniteAt(a, k, px, py, pz, 0.25 + Math.min(0.3, bite * 2));
    }
  }
  return sectionDown();
}

/**
 * Burning thermite gone into her: a fire started where the pellets went in,
 * in her wings and tanks for the most part (that is most of her a cone of
 * pellets meets), in her engine or fuselage for the rest. `roll` picks the
 * part, `roll2` the place in it. Returns whether she is newly alight.
 */
export function burnAirframe(a, roll, roll2) {
  if (!a || !a.alive) return false;
  if (!a.sec) upgradeAirframe(a);
  const k = roll < 0.4 ? 'wings' : roll < 0.7 ? 'tanks' : roll < 0.85 ? 'engine' : 'body';
  const box = PART_BOX[k] || PART_BOX.body;
  const at = (r, u) => r[0] + (r[1] - r[0]) * u;
  const x = at(box.x, roll2), y = at(box.y, (roll2 * 7.13) % 1), z = at(box.z, (roll2 * 3.71 + roll) % 1);
  const lit = a.fire <= 0;
  if (lit) a.fireAt = { k, x, y, z };
  igniteAt(a, k, x, y, z, 0.35 + roll2 * 0.25);
  return lit;
}

/**
 * A fire caught at a point on her. A second round into the same piece of her
 * feeds the fire already there; one somewhere else is a second fire.
 */
function igniteAt(a, k, x, y, z, s) {
  if (!a.fires) a.fires = [];
  const sec = sectionAt(k, x, y, z);
  let f = a.fires.find((q) => q.sec === sec && (sec || q.k === k));
  if (!f && a.fires.length < 4) {
    f = { k, x, y, z, s: 0, sec };
    a.fires.push(f);
  }
  if (!f) f = a.fires.reduce((p, q) => (q.s < p.s ? q : p));
  f.s = Math.max(f.s, s);
  a.fire = Math.max(a.fire || 0, f.s);
}

/**
 * Take a piece off her, and whatever goes with it: a wing at the root takes
 * its outer panel, her fuselage aft takes her tail. Returns the bits that
 * came off now. The fires in what went go with it.
 */
export function loseSection(a, name) {
  if (!a.sec) upgradeAirframe(a);
  const B = CUT_BITS;
  let bits = B[name] || 0;
  if (name === 'wingInL') bits |= B.wingOutL;
  if (name === 'wingInR') bits |= B.wingOutR;
  if (name === 'tail') bits |= B.tailL | B.tailR;
  if (name === 'aft') bits |= B.tail | B.tailL | B.tailR;
  const now = bits & ~(a.off || 0);
  if (!now) return 0;
  a.off = (a.off || 0) | now;
  for (const [k, s] of Object.entries(a.sec)) if (now & (B[k] || 0)) s.hp = 0;
  // What she lost with it: a panel of wing is lift and manoeuvre, a tailplane
  // is her tail.
  if (now & (B.wingOutL | B.wingOutR)) a.parts.wings.hp -= a.parts.wings.max * 0.18;
  if (now & (B.tailL | B.tailR)) a.parts.tail.hp -= a.parts.tail.max * 0.3;
  if (a.fires && a.fires.length) {
    a.fires = a.fires.filter((f) => !(f.sec && sectionGone(f.sec, a.off)));
    a.fire = a.fires.reduce((m, f) => Math.max(m, f.s), 0);
  }
  return now;
}

/** An airframe made before she had pieces: given them, whole. */
function upgradeAirframe(a) {
  const total = PARTS.reduce((m, p) => m + (a.parts[p.k] ? a.parts[p.k].max : 0), 0);
  a.sec = Object.fromEntries(Object.entries(SECTIONS).map(([k, v]) => [k, { hp: total * v, max: total * v }]));
  a.off = a.off || 0;
  a.fires = a.fires || [];
}

/**
 * Where on her a fire that has just caught is burning, in her normalised
 * frame: the hole this round made in that part, or the last one in it, or the
 * middle of the part. The flame is drawn there, so a machine hit in her wing
 * tank burns at her wing tank and one hit in her engine burns at her engine.
 */
function whereHit(a, k, hole) {
  let h = hole && hole.k === k ? hole : null;
  if (!h) for (const q of a.holes || []) if (q.k === k) h = q;
  if (h) return { k, x: h.x, y: h.y, z: h.z };
  const box = PART_BOX[k] || PART_BOX.body;
  const mid = (r) => (r[0] + r[1]) / 2;
  return { k, x: k === 'tanks' ? 0.24 : mid(box.x), y: mid(box.y), z: mid(box.z) };
}

/**
 * A second of a damaged aeroplane's life.
 *
 * Fire burns through what is holding her up; a leak empties her tanks. Neither
 * is instant and both of them are what finally puts her in the water -- an
 * aeroplane that flies out of the flak still flying is very often one that
 * does not get home.
 *
 * Returns 'fire', 'dry' or null: how she went, if she went.
 */
export function stepAirframe(a, dt, roll) {
  if (!a.alive) return null;
  if (!a.sec) upgradeAirframe(a);
  // A fire set going by hand (or by an older save) with nowhere to burn: it is
  // in her tank, where most of them are.
  if (a.fire > 0 && !a.fires.length) {
    const at = a.fireAt || { k: 'tanks', x: 0.24, y: 0, z: 0.18 };
    a.fires.push({ k: at.k, x: at.x, y: at.y, z: at.z, s: a.fire, sec: sectionAt(at.k, at.x, at.y, at.z) });
  }
  if (a.fires.length) {
    // Each grows, and eats what is under it; a slipstream will occasionally
    // blow one out.
    for (let i = a.fires.length - 1; i >= 0; i--) {
      const f = a.fires[i];
      f.s = Math.min(1, f.s + 0.06 * dt);
      // Two per cent of a second, so about a quarter of them go out before
      // they have burned her down -- which is the only way a burning
      // aeroplane ever got home. Written as a per-frame chance it came to
      // seven in ten every second, and no aeroplane in the game ever burned
      // for longer than a moment.
      const r = i === 0 ? roll : (roll * (7.31 + i * 3.7) + i * 0.37) % 1;
      if (r < 0.02 * dt) { a.fires.splice(i, 1); continue; }
      // It burns through the piece it is in: a wing tank alight long enough
      // takes the wing off, a fire in her fuselage breaks her back.
      if (f.sec && !sectionGone(f.sec, a.off)) {
        const s = a.sec[f.sec];
        s.hp -= s.max * 0.12 * f.s * dt / Math.max(0.1, a.tough || 1);
        if (s.hp <= 0) {
          const gone = f.sec;
          loseSection(a, gone);
          // The fires on what fell away went with it: carry on from where
          // the list now ends.
          i = Math.min(i, a.fires.length);
          if (SECTION_FATAL[gone]) {
            a.alive = false;
            a.how = SECTION_FATAL[gone];
            a.fire = 0;
            return 'fire';
          }
        }
      }
    }
    a.fire = a.fires.reduce((m, f) => Math.max(m, f.s), 0);
  }
  if (a.fire > 0) {
    // It grows, and it eats the airframe under it.
    const eat = a.fire * dt / Math.max(0.1, a.tough || 1);
    a.parts.body.hp -= a.parts.body.max * 0.10 * eat;
    a.parts.wings.hp -= a.parts.wings.max * 0.06 * eat;
    // A fire that has got into her tanks or her bomb bay and burned hard for
    // long enough goes up: she is blown apart in the air.
    const deep = a.fires.some((f) => f.s > 0.85 && (f.k === 'tanks' || f.k === 'body'));
    if (deep && ((roll * 31.7) % 1) < 0.025 * dt) { a.alive = false; a.how = 'blown'; return 'fire'; }
    if (a.parts.body.hp <= 0 || a.parts.wings.hp <= 0) { a.alive = false; return 'fire'; }
  }
  // A holed tank is a machine that will not get home, not one that falls out
  // of the sky: at her worst she has four or five minutes of fuel left, which
  // is the difference between ditching alongside the fleet and ditching alone.
  if (a.leak > 0) a.fuel -= a.leak * dt * 0.010;
  if (a.fuel <= 0) { a.alive = false; return 'dry'; }
  return null;
}

/**
 * How well a damaged aeroplane still flies, as multipliers on the whole one.
 *
 * This is the part that has to reach the game. A machine with her engine shot
 * about cannot keep station, one with her tail shot about cannot be aimed, and
 * one with a wing panel gone can neither turn nor carry herself -- and all
 * three of those are things a captain being attacked can see happening.
 */
export function airframeState(a) {
  const frac = (k) => Math.max(0, a.parts[k].hp) / a.parts[k].max;
  const eng = frac('engine');
  const wing = frac('wings');
  const tail = frac('tail');
  // What she has lost outright. Half a tailplane gone is a machine that turns
  // like a barge and wanders off any line she is put on; the end of a wing
  // gone is one crabbing along on what is left of her lift.
  const off = a.off || 0;
  const B = CUT_BITS;
  const tails = ((off & B.tailL) ? 1 : 0) + ((off & B.tailR) ? 1 : 0);
  const panels = ((off & B.wingOutL) ? 1 : 0) + ((off & B.wingOutR) ? 1 : 0);
  const lostTurn = Math.pow(0.55, tails) * Math.pow(0.7, panels);
  return {
    // What she can still make. An engine at half is a machine that cannot hold
    // her place in the formation, which is why she drops out of it.
    speed: (0.35 + 0.65 * eng) * Math.pow(0.9, panels),
    // What she can still be hauled round at.
    turn: (0.25 + 0.45 * wing + 0.30 * tail) * lostTurn,
    // And what she can still hit with. A bomb aimed by an aeroplane that will
    // not fly straight goes where the aeroplane was pointing, which is not
    // where the target is.
    // A bomb-aimer or an observer hit is a bomb laid by somebody else.
    aim: (0.20 + 0.45 * tail + 0.35 * wing) * Math.pow(0.75, tails) * (0.6 + 0.4 * frac('crew')),
    // Which way she pulls, with the end of one wing gone: toward it.
    yaw: ((off & B.wingOutR) ? 1 : 0) - ((off & B.wingOutL) ? 1 : 0)
      + 0.5 * (((off & B.tailR) ? 1 : 0) - ((off & B.tailL) ? 1 : 0)),
    // Whether she is any use to the strike at all.
    // Whether she is any use to the strike at all. A fire is not in this: a
    // burning aeroplane goes on flying, and very often goes on attacking,
    // until the fire has eaten enough of her -- and counting one as crippled
    // the moment it started meant a single tank hit took a machine out of the
    // sky instantly.
    crippled: eng <= 0 || wing < 0.34,
    // And whether she is finished: not hurt, not crippled, but going down.
    //
    // A pilot knows the difference. A machine with an engine out and half a
    // wing gone is one he turns for home in and very often gets there; one
    // that is burning hard with her structure open and her tanks running out
    // is one he has a minute in, and what he does with that minute is the
    // whole of why this is a separate question from `crippled`.
    doomed: a.fire > 0.55
      || frac('body') <= 0.1
      || (eng <= 0 && wing < 0.2)
      || (a.leak > 0.2 && (a.fuel ?? 1) < 0.08),
  };
}

/**
 * The flight as a whole: what it is worth now.
 *
 * A formation goes at the speed of its slowest and turns at the rate of its
 * worst, because otherwise it is not a formation -- which is the same reason
 * a strike climbs at the rate of its heaviest aeroplane.
 */
export function flightState(machines) {
  let speed = 1;
  let turn = 1;
  let aim = 0;
  let n = 0;
  let smoking = 0;
  let burning = 0;
  let leaking = 0;
  for (const a of machines) {
    if (!a.alive || a.left) continue;
    const s = airframeState(a);
    speed = Math.min(speed, s.speed);
    turn = Math.min(turn, s.turn);
    aim += s.aim;
    n++;
    if (a.fire > 0.05 || a.leak > 0.02) smoking++;
    if (a.fire > 0.05) burning++;
    else if (a.leak > 0.02) leaking++;
  }
  return {
    count: n,
    speed: n ? speed : 1,
    turn: n ? turn : 1,
    // Averaged, because each aeroplane aims her own bomb.
    aim: n ? aim / n : 0,
    smoking,
    // And how many of those are alight, which is a different thing to see:
    // flame streaming back off her, not a grey thread of oil.
    burning,
    // And how many are not alight but are losing fuel: a white plume of
    // petrol vapour streaming back off a holed wing tank.
    leaking,
  };
}
