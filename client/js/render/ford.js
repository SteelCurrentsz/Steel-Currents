// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// USS Gerald R. Ford, CVN-78.
//
// A hundred thousand tons on a Nimitz's hull, two new reactors with three
// times the electrical power, electromagnetic catapults and arresting gear, her
// island smaller and set further aft with her radars' flat faces in its walls,
// and three lifts where a Nimitz has four. She went into commission in 2017.
//
// The numbers everything here is built to:
//
//   length overall     337 m             beam at the waterline   41 m
//   draught             12 m
//   flight deck         18.7 m over the water, 80 m across
//   hangar              one, under her flight deck
//   battery             3 Phalanx, 2 Mk 29 Sea Sparrow, 2 Mk 49 RAM
//   air wing            90: F/A-18 Super Hornet, F-35C Lightning, E-2D
//                       Hawkeye, MH-60 Seahawk
//
// Everything of her is drawn for the game (build/ships/ford.py, with supercv.py
// and usn_modern.py) in the Satsuma's paints: her hull, her island, her sponsons
// and every mounting, and her flight deck with its markings and her lifts
// (build/ships/ford_deck.py). All put together by supercarrier.js: her mountings
// training, her hangar with a door to each of her three lifts, and her deck
// cycle off her two bow catapults and her helicopter spot.
import { supercarrier } from './supercarrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { BRAND, HULL_B64, SURFACE, DECK, ISLAND as HOUSE, GUNS, MOUNTS, LINES as SHAPE } from './fordHull.data.js';
import { DECK_MARKS, LIFTS as PLATES } from './fordDeck.data.js';

const SHIP = supercarrier({
  id: 'ford', label: 'Ford',
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: { steel: SATSUMA_GEAR.steel, steelDark: SATSUMA_GEAR.steelDark }, look: 'satsuma', weathered: true, lift: false,
  // Nothing narrows her hangar inside her plating (`inner`): it is well clear of it.
  data: {
    BRAND, HULL_B64, SURFACE, ISLAND: HOUSE, DECK: { ...DECK, y: DECK_MARKS.y, ...DECK.flat },
    GUNS, MOUNTS, LIFTS: PLATES, DECK_MARKS,
    LINES: { ...SHAPE, inner: { z0: 0, dz: 1, nz: 0, y0: 0, dy: 1, ny: 0, w: [] } },
  },
  // Her hangar, under her flight deck from abaft her port lift to forward of
  // her forward starboard one; a door in her side abreast each lift.
  hangar: { y: 6.5, top: 2.6, z: [-125, 35], hw: 18.3, doorTop: 15.0, door: { dz: 0, hd: 10.8, x: 19.3 } },
  citadel: { z: [-95, 95], deck: 4.2, beltTop: 3.2, beltFoot: -4.5 },
  liftDepth: 1.8,
  // Her two bow catapults: where each starts, how far across it ends, and their stroke.
  cats: [{ x: -13, z: 60, to: -8.6 }, { x: 1.5, z: 60, to: 3 }], stroke: 100,
  // The shield behind each of them, where her deck is painted for it. They are
  // worked by magnets and not by steam, so nothing hangs over their tracks.
  jbd: [{ x: -13.65, z: 46.6, w: 11.4, d: 4.9 }, { x: 1.25, z: 46.5, w: 11.4, d: 4.9 }],
  // Her Seahawks' spot, on her centreline amidships, clear of her catapults
  // and of her landing area's roll-out; and where her jets come down, up her
  // deck from the round-down.
  helo: { x: 0, z: -10 }, land: { x: -1.7, z: -140 }, landLean: 0.155,
  // Her two starboard lifts, forward of her island, for a launch; her port
  // lift aft for a recovery.
  prefer: { launch: [0, 1], heloLaunch: [1, 0], recover: [2, 1], heloRecover: [1, 2, 0] },
  kinds: ['f18', 'f35', 'e2d', 'sh60'],
  kindOf: { fighter: 'f18', dive: 'f18', torpedo: 'sh60', aew: 'e2d' },
});

export const {
  LOA, BEAM, DRAFT, FD, HANGAR, LIFTS, LIFT_DROP, HELO, HELO_RISE, LINES, MOUNT_SEATS, ISLAND, CATS, LAND,
  zAt, keelY, shellAt, stepDeck,
} = SHIP;
export const fordSurfaceY = SHIP.surfaceY;
export const fordSeatY = SHIP.seatY;
export const fordMaterials = SHIP.materials;
export const fordGun = SHIP.gun;
export const buildFord = () => SHIP.build();
export const fordParts = SHIP.parts;
