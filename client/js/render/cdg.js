// FS Charles de Gaulle (Remodeled)
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// FS Charles de Gaulle, R91.
//
// The French Navy's carrier, and the only nuclear-powered carrier that is not
// American: forty-two thousand tons, two K15 reactors on two shafts, her
// flight deck angled to port, two C-13-3 steam catapults -- one on her bow,
// one in her waist -- and two deck-edge lifts to starboard abaft her island.
// She went into commission in 2001.
//
// The numbers everything here is built to:
//
//   length overall     261.5 m           draught                  9.4 m
//   flight deck         18 m over the water
//   hangar              one, under her flight deck
//   battery             4 Sylver A43 (32 Aster 15), 6 Sadral (Mistral); no gun
//   air wing            40: Rafale M, E-2 Hawkeye, NH90 Caiman
//
// Everything of her is drawn for the game (build/ships/cdg.py, with cdg_up.py
// for her island and cdg_lines.py for her hull), laid out on the owner's four
// pictures of her, in the Satsuma's paints; her flight deck's markings and her
// lifts are build/ships/cdg_deck.py's. All put together by supercarrier.js:
// her Sadrals training, her hangar with a door to each of her lifts, and her
// deck cycle off her two catapults and her helicopter spot.
import { supercarrier } from './supercarrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { BRAND, HULL_B64, SURFACE, DECK, ISLAND as HOUSE, GUNS, MOUNTS, LINES as SHAPE } from './cdgHull.data.js';
import { DECK_MARKS, LIFTS as PLATES } from './cdgDeck.data.js';

const SHIP = supercarrier({
  id: 'cdg', label: 'Charles de Gaulle',
  data: {
    BRAND, HULL_B64, SURFACE, ISLAND: HOUSE, DECK: { ...DECK, y: DECK_MARKS.y, ...DECK.flat },
    GUNS, MOUNTS, LIFTS: PLATES, DECK_MARKS,
    LINES: { ...SHAPE, inner: { z0: 0, dz: 1, nz: 0, y0: 0, dy: 1, ny: 0, w: [] } },
  },
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: { steel: SATSUMA_GEAR.steel, steelDark: SATSUMA_GEAR.steelDark }, look: 'satsuma', weathered: true, lift: false,
  // Her hangar, under her flight deck from abaft her after lift to forward of
  // her forward one; each door abreast its lift, where the lift's inboard
  // edge comes down past her side.
  hangar: { y: 7.0, top: 1.6, z: [-80, 40], hw: 13.5, doorTop: 16.0, door: { dz: 0, hd: 10.3, x: 14.3 } },
  citadel: { z: [-80, 80], deck: 3.6, beltTop: 2.8, beltFoot: -4.0 },
  liftDepth: 0.6,
  // Narrow at her waterline, flaring out hard over it: her insides kept within
  // her narrowest plating two metres up and down (supercarrier.js).
  insideSpan: 2,
  // Her bow catapult, running a little to starboard as it goes forward, and
  // her waist one along the port side of her angled deck, where each is painted.
  cats: [{ x: 6.1, z: 54, to: -1.1 }, { x: 23.4, z: -18, to: 21.2 }], stroke: 75,
  // The shield behind each, and her steam. A Hawkeye's wings do not clear her island on the bow one.
  jbd: [{ x: 7.4, z: 40.6, w: 9, d: 4.6, yaw: -0.096 }, { x: 23.8, z: -31, w: 9, d: 4.6, yaw: -0.029 }], steam: true, catOf: { e2d: 1 },
  // Her Caimans' spot aft on her angled deck, clear of her lifts and her
  // landing area's roll-out; and where her jets come down, up her angled deck
  // from the round-down.
  helo: { x: 10, z: -60 }, land: { x: -0.3, z: -100 }, landLean: 0.1147,
  // Her forward lift for a launch, her after one for a recovery.
  // Her forward lift (the second, abreast her island's after end) for a
  // launch, her after one for a recovery.
  prefer: { launch: [1, 0], heloLaunch: [1, 0], recover: [0, 1], heloRecover: [0, 1] },
  kinds: ['rafale', 'e2d', 'nh90'],
  kindOf: { fighter: 'rafale', dive: 'rafale', torpedo: 'nh90', aew: 'e2d' },
  railPiece: { mistral: 'sadral' },
});

export const {
  LOA, BEAM, DRAFT, FD, HANGAR, LIFTS, LIFT_DROP, HELO, HELO_RISE, LINES, MOUNT_SEATS, ISLAND, CATS, LAND,
  zAt, keelY, shellAt, stepDeck,
} = SHIP;
export const cdgSurfaceY = SHIP.surfaceY;
export const cdgSeatY = SHIP.seatY;
export const cdgMaterials = SHIP.materials;
export const buildCdg = () => SHIP.build();
export const cdgParts = SHIP.parts;
