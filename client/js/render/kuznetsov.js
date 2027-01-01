// Admiral Kuznetsov, the game's own model of her, drawn for it in Blender.
//
// The Russian Navy's one aircraft-carrying cruiser, Project 1143.5: fifty-
// eight thousand tons, three hundred and five metres, steam turbines on four
// shafts, and no catapult at all -- her aircraft go off a fourteen-degree
// ski-jump over her bow under their own power, and come back to the wires on
// her angled deck. Two deck-edge lifts to starboard, either side of her
// island, serve her hangar. She went into commission in 1990.
//
// The numbers everything here is built to:
//
//   length overall     305 m             draught                  10.5 m
//   flight deck         15.3 m over the water, the ski-jump over her bow
//   hangar              one, 153 m by 26, under her flight deck
//   battery             6 AK-630, 8 Kashtan, 12 P-700 Granit under hatches
//                       forward, 24 Kinzhal launchers, 2 RBU-12000
//   air wing            52: Su-33, MiG-29K, Su-25, Ka-27, Ka-52K
//
// Everything of her is drawn for the game (build/ships/kuznetsov.py, off
// photographs of her at sea and in dock) in the Satsuma's paints: her hull,
// her island, her lifts, her sponsons and every mounting, and her flight deck
// with its markings (build/ships/kuznetsov_deck.py). All put together by
// supercarrier.js: her guns training, her hangar with a door to each of her
// lifts, and her deck cycle up her ski-jump and onto her helicopter spot aft.
import { supercarrier } from './supercarrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';
import { BRAND, HULL_B64, SURFACE, DECK, ISLAND as HOUSE, GUNS, MOUNTS, LINES as SHAPE } from './kuznetsovHull.data.js';
import { DECK_MARKS, LIFTS as PLATES } from './kuznetsovDeck.data.js';

const SHIP = supercarrier({
  id: 'kuznetsov', label: 'Admiral Kuznetsov',
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  paints: { steel: SATSUMA_GEAR.steel, steelDark: SATSUMA_GEAR.steelDark }, look: 'satsuma', weathered: true, lift: false,
  // Nothing narrows her hangar inside her plating (`inner`): it is well clear of it.
  data: {
    BRAND, HULL_B64, SURFACE, ISLAND: HOUSE,
    // Her deck's own level, not her ramp's lip, which is the highest of it.
    DECK: { ...DECK, y: DECK_MARKS.y, ...DECK.flat },
    GUNS, MOUNTS, LIFTS: PLATES, DECK_MARKS,
    LINES: { ...SHAPE, inner: { z0: 0, dz: 1, nz: 0, y0: 0, dy: 1, ny: 0, w: [] } },
  },
  mainPiece: 'ak630',
  // Her hangar, under her flight deck from abaft her after lift to forward
  // of her forward one; each door abreast its lift, where the lift's inboard
  // edge comes down past her side.
  hangar: { y: 6.1, top: 2.0, z: [-100, 53], hw: 13, doorTop: 12.9, door: { dz: 0, hd: 8.2, x: 17.9 } },
  citadel: { z: [-100, 90], deck: 4.0, beltTop: 3.0, beltFoot: -4.5 },
  liftDepth: 0.5,
  // No catapults: her two forward take-off positions, a shield behind each,
  // and from each a run of a hundred metres up to the lip of her ski-jump, in
  // some four and a half seconds, their tracks coming together as they go.
  cats: [{ x: -12, z: 47, to: -1.4 }, { x: 10.7, z: 47, to: 0.7 }], stroke: 101, skiJump: true, runT: 4.4,
  jbd: [{ x: -13.7, z: 31.7, w: 10.8, d: 5.1, yaw: 0.105 }, { x: 12.2, z: 31.9, w: 10.8, d: 5.1, yaw: -0.099 }],
  // Her helicopters' spot aft, to starboard of her landing strip; and where
  // her jets come down, on the strip up from the round-down, along its lean.
  helo: { x: -12, z: -126 }, land: { x: 9.7, z: -112 }, landLean: 0.1236,
  // Her forward lift (abreast her island's forward end) for a launch, her
  // after one for a recovery.
  prefer: { launch: [1, 0], heloLaunch: [0, 1], recover: [0, 1], heloRecover: [0, 1] },
  // A Su-33 is 21.2 m long: she stands aslant on her after lift, the longer of
  // the two, and goes in and out of her hangar nose first, as the MiG does.
  long: { su33: { yaw: 0.52, lifts: [0, 1] }, mig29k: { yaw: 0 } },
  kinds: ['su33', 'mig29k', 'su25', 'ka27', 'ka52'],
  kindOf: { fighter: 'su33', dive: 'su25', torpedo: 'ka27' },
});

export const {
  LOA, BEAM, DRAFT, FD, HANGAR, LIFTS, LIFT_DROP, HELO, HELO_RISE, LINES, MOUNT_SEATS, ISLAND, CATS, LAND,
  zAt, keelY, shellAt, stepDeck,
} = SHIP;
export const kuznetsovSurfaceY = SHIP.surfaceY;
export const kuznetsovSeatY = SHIP.seatY;
export const kuznetsovMaterials = SHIP.materials;
export const buildKuznetsov = () => SHIP.build();
export const kuznetsovParts = SHIP.parts;
