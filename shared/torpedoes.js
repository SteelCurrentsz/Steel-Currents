// The torpedoes, each its own weapon.
//
// A ship's torpedo used to be whatever numbers her own datasheet gave it, so
// the same Type 93 ran at thirty-six knots out of a destroyer's tubes and at
// forty out of a cruiser's and hit harder from the cruiser, and a Fletcher's
// Mk 15 ran at thirty knots out of one ship and forty-five out of another.
// A torpedo is not her captain's to set: it is the weapon its navy built,
// with the warhead and the speed its designers gave it. So each is set down
// here once, and every ship that carries it carries the same fish
// (`torpedoes.type` in shared/ships.js; see applyTorpedo).
//
//   warhead   its charge, kilograms
//   filler    what the charge was filled with -- what decides how hard a
//             kilogram of it hits (FILLERS)
//   speed     knots, at the setting it was fired at in action
//   range     metres it runs at that speed, held within what a battle here
//             is fought across (RANGE_CAP)
//   damage    set by hand only where the warhead does not say it
//
// How hard a torpedo hits goes as its charge in TNT: an American Mark 14,
// 292 kg of Torpex, is the yardstick at 14,800, and every other fish is
// scaled off it (torpedoDamage).

/** How much harder than TNT a kilogram of each filling hits. */
export const FILLERS = {
  tnt: 1.0,
  // Torpex: TNT, RDX and aluminium, the Allies' torpedo filling from 1943.
  torpex: 1.5,
  // The Imperial Navy's Type 97: TNT with hexanitrodiphenylamine.
  type97: 1.07,
  // The Kriegsmarine's Schiesswolle 36 (hexanite).
  hexanite: 1.08,
  // The plastic-bonded fillings of the missile age.
  pbx: 1.6,
};

/** An American Mark 14's warhead, in kilograms of TNT, and what it does. */
const YARDSTICK = { tnt: 292 * FILLERS.torpex, damage: 14800 };

/** No fish here runs further than this: the battles are not fought across thirty kilometres. */
export const RANGE_CAP = 14000;

export const TORPEDOES = {
  // ---- the United States ----
  // The submarines' Mark 14: steam, twenty-one inches, and 292 kg of Torpex
  // from 1943; forty-six knots on its high-speed setting, 4,100 m.
  mk14: { name: 'Mark 14', caliber: 533, warhead: 292, filler: 'torpex', speed: 46, range: 4100 },
  // The destroyers' Mark 15: 374 kg of TNT, and the medium setting the fleet
  // fired it at, thirty-three and a half knots for ten thousand yards.
  mk15: { name: 'Mark 15', caliber: 533, warhead: 374, filler: 'tnt', speed: 33.5, range: 9100 },
  // The PT boats' Mark 8, a Great War design fired from their Mark 18 tubes
  // until the Mark 13 replaced it in 1943: 211 kg (466 lb) of TNT, sixteen
  // thousand yards at thirty-six knots (capped at the game's RANGE_CAP).
  mk8us: { name: 'Mark 8', caliber: 533, warhead: 211, filler: 'tnt', speed: 36, range: 14630 },
  // The Burke's lightweight Mark 46, homing: a small warhead for a boat.
  mk46: { name: 'Mark 46', caliber: 324, warhead: 44, filler: 'pbx', speed: 40, range: 7500, damage: 7000 },

  // ---- Japan ----
  // The Long Lance: 61 cm, oxygen, half a ton of Type 97 in its head.
  type93: { name: 'Type 93', caliber: 610, warhead: 490, filler: 'type97', speed: 40, range: 11000 },
  // Its predecessor, the Type 90 the Fubukis were built with: air, 61 cm.
  type90: { name: 'Type 90', caliber: 610, warhead: 375, filler: 'type97', speed: 46, range: 7000 },
  // The submarines' Type 95: the Long Lance's oxygen drive in a 53 cm body,
  // fifty knots.
  type95: { name: 'Type 95', caliber: 533, warhead: 405, filler: 'type97', speed: 49, range: 9000 },
  // The old 53 cm 6th Year Type of the Tenryus: 200 kg, thirty-six knots.
  yr6: { name: '6th Year Type', caliber: 533, warhead: 200, filler: 'tnt', speed: 36, range: 7000 },
  // The Type 1 Kaiten: a Long Lance's engine under a man, a ton and a half
  // of explosive in its nose, and thirty knots. Not a weapon for a ship's
  // tubes: it is carried on a submarine's deck and steered in by its pilot
  // (see `kaiten` in shared/ships.js). It hits four times as hard as an
  // American Mark 14 -- 1,550 kg against 292 -- and so it is given that.
  kaiten: { name: 'Type 1 Kaiten', caliber: 1000, warhead: 1550, filler: 'tnt', speed: 30, range: 23000, damage: 4 * YARDSTICK.damage, manned: true },

  // ---- Germany ----
  // The G7a: compressed air, 280 kg of hexanite, forty knots for 7,500 m.
  g7a: { name: 'G7a', caliber: 533, warhead: 280, filler: 'hexanite', speed: 40, range: 7500 },
  // The G7e: the same warhead on batteries, and no wake, at thirty knots.
  g7e: { name: 'G7e', caliber: 533, warhead: 280, filler: 'hexanite', speed: 30, range: 5000 },

  // ---- Britain ----
  // The 21-inch Mark IX of the destroyers and cruisers: 327 kg, forty-one
  // knots for ten and a half thousand yards.
  mk9: { name: '21-inch Mark IX', caliber: 533, warhead: 327, filler: 'tnt', speed: 41, range: 9600 },
  // The submarines' 21-inch Mark VIII**: 365 kg of Torpex, forty-five knots.
  mk8: { name: '21-inch Mark VIII', caliber: 533, warhead: 365, filler: 'torpex', speed: 45.5, range: 4570 },
  // The 21-inch Mark VII of the Counties: 340 kg, thirty-three knots, long.
  mk7: { name: '21-inch Mark VII', caliber: 533, warhead: 340, filler: 'tnt', speed: 33, range: 14000 },
  // The Hood's 21-inch Mark IV: 234 kg.
  mk4: { name: '21-inch Mark IV', caliber: 533, warhead: 234, filler: 'tnt', speed: 35, range: 7300 },
  // The Great War's 21-inch Mark II: 127 kg.
  mk2: { name: '21-inch Mark II', caliber: 533, warhead: 127, filler: 'tnt', speed: 35, range: 4100 },
  // The Rodney's 24.5-inch Mark I, oxygen-enriched: 337 kg.
  mk1: { name: '24.5-inch Mark I', caliber: 622, warhead: 337, filler: 'tnt', speed: 35, range: 13700 },

  // ---- Italy ----
  // The Whitehead/Silurificio SI 270 of the Regia Marina: 270 kg, thirty-eight
  // knots for eight thousand metres.
  si270: { name: 'SI 270', caliber: 533, warhead: 270, filler: 'tnt', speed: 38, range: 8000 },

  // ---- France ----
  // The 55 cm 1923D of the cruisers and the 1924V of the submarines: 310 kg.
  m1923d: { name: '550 mm 1923D', caliber: 550, warhead: 310, filler: 'tnt', speed: 39, range: 9000 },
  m1924v: { name: '550 mm 1924V', caliber: 550, warhead: 310, filler: 'tnt', speed: 39, range: 3000 },

  // ---- the Soviet Union ----
  t5338: { name: '53-38', caliber: 533, warhead: 300, filler: 'tnt', speed: 34.5, range: 8000 },
  // The Sovremenny's TEST-71ME, wire-guided and homing.
  test71: { name: 'TEST-71ME', caliber: 533, warhead: 205, filler: 'pbx', speed: 40, range: 9000, damage: 11500 },

  // ---- China ----
  // The Guangzhou's Yu-6, homing.
  yu6: { name: 'Yu-6', caliber: 533, warhead: 240, filler: 'pbx', speed: 45, range: 8000, damage: 12000 },
};

/** How hard torpedo `id` hits: its own figure, or its charge in TNT against a Mark 14's. */
export function torpedoDamage(id) {
  const t = TORPEDOES[id];
  if (!t) throw new Error(`no torpedo ${id}`);
  if (t.damage) return t.damage;
  const tnt = t.warhead * (FILLERS[t.filler] ?? 1);
  return Math.round((tnt / YARDSTICK.tnt) * YARDSTICK.damage / 100) * 100;
}

/**
 * A ship's torpedo battery, given its fish: the speed, range and damage the
 * torpedo carries are the torpedo's, whatever the battery had. `knots` is the
 * game's metres-a-second in a knot.
 */
export function applyTorpedo(T, knots) {
  const t = TORPEDOES[T.type];
  if (!t) throw new Error(`no torpedo ${T.type}`);
  T.speed = t.speed * knots;
  T.range = Math.min(t.range, RANGE_CAP);
  T.damage = torpedoDamage(T.type);
  T.warhead = t.warhead;
  return T;
}
