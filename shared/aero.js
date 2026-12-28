// What a wing does in air.
//
// The aircraft used to be moved along a path: so many metres of deck in so many
// seconds, and a height curve fitted to look right. Nothing about it knew what
// an aeroplane is, so nothing about it could be right for the wrong reasons --
// she left the deck at the same point whatever she weighed, and turned as fast
// as the script said rather than as fast as her wing would let her.
//
// This is the small amount of aerodynamics it takes to fix that: lift and drag
// off a real wing area, thrust from a propeller that makes less of it the faster
// she goes, and a turn rate that falls out of the bank angle the way a
// coordinated turn actually does. The coefficients are the real machines'.
//
// It lives in `shared` because both sides of the game fly on it. It used to be
// a client module, so the aeroplane under the player's hands was flown on this
// and every other aeroplane in the battle was flown on a flat turn rate per
// role: a Wildcat and an Avenger came round at a number somebody had chosen,
// the same at a hundred knots as at three hundred, and a formation turned no
// better empty than loaded. The same wing does for both now.

/** Wrap to -PI..PI, so a heading can be added to for ever. */
export function wrapAngle(a) {
  let x = a;
  while (x > Math.PI) x -= Math.PI * 2;
  while (x < -Math.PI) x += Math.PI * 2;
  return x;
}

export const RHO = 1.225;              // kg/m3, sea level
export const G = 9.80665;

/**
 * Wind over the deck.
 *
 * This is the whole reason a loaded Avenger gets off five hundred feet of deck.
 * A carrier turns into wind and works up to thirty knots to launch, so the air
 * is already going past the wing before she has moved: her airspeed on the deck
 * is her speed over it plus this.
 *
 * Thirty knots is a launching carrier's own speed through the water with very
 * little natural wind in it, which is the honest figure. It used to be
 * forty-three, and that is a great deal of free airspeed: a loaded Avenger
 * unstuck in fifty-eight metres, which is a fifth of the Enterprise's flight
 * deck. She takes the whole of it now, as she did.
 */
export const WIND_OVER_DECK = 15.4;    // m/s, thirty knots

/**
 * The three types, to their own weights and wings.
 *
 * `thrust` is static thrust at full power; it falls away with speed, which is
 * what a propeller does. `vMax` is level top speed.
 */
export const AERO = {
  wildcat: {
    mass: 3610, wing: 24.2, span: 11.58, clMax: 1.55, cd0: 0.0250,
    thrust: 15600, vMax: 143, name: 'F4F-4',
    // How she handles, as two numbers about the aeroplane rather than two
    // numbers about how she ought to feel. `helix` is the helix angle her
    // ailerons will wind up -- pb/2V, the standard measure of roll power, and
    // about 0.09 for a good fighter and half that for a bomber -- which turns
    // into a roll rate out of her own span and her own speed. `gLimit` is the
    // limit load factor her structure was stressed to.
    helix: 0.085, gLimit: 6.0,
    brake: 0.085,
  },
  // The Hellcat that replaced her: two thousand horsepower, half as heavy
  // again, faster than a Zero everywhere and as strong as the Grumman Iron
  // Works ever built anything. She does not turn with a Zero -- nothing does
  // -- but she climbs with one and dives away from it.
  hellcat: {
    mass: 5440, wing: 31.0, span: 13.06, clMax: 1.55, cd0: 0.0240,
    thrust: 22500, vMax: 167, name: 'F6F-3',
    helix: 0.080, gLimit: 7.0,
    brake: 0.085,
  },
  // The Implacable's fighter, the Seafire L.III: a Spitfire hooked and
  // given folding wings for the deck, a low-altitude Merlin 55M, and the best
  // climb and turn of anything the Fleet Air Arm flew -- and an undercarriage
  // too narrow and too frail for a pitching deck.
  seafire: {
    stiff: 0.85,
    mass: 3200, wing: 22.5, span: 11.23, clMax: 1.45, cd0: 0.0215,
    thrust: 17500, vMax: 160, name: 'Seafire L.III',
    helix: 0.090, gLimit: 7.5,
    brake: 0.085,
  },
  // The Illustrious's fighter, the Vought Corsair II: two thousand
  // horsepower on the biggest airscrew of any fighter of the war, her wings
  // bent down at the root to keep it off the deck, four 20 mm (drawn as
  // the F4U-1C, the cannon Corsair), and a bomb
  // or rockets under her wings when she went strafing. Faster than anything
  // the Fleet Air Arm had, and a long nose that hid the deck from her pilot
  // all the way down the approach.
  corsair: {
    stiff: 1.1,
    mass: 5400, wing: 29.2, span: 12.5, clMax: 1.5, cd0: 0.0235,
    thrust: 23000, vMax: 182, name: 'Corsair II',
    helix: 0.082, gLimit: 7.0,
    brake: 0.085,
  },
  // And her strike fighter, the Fairey Firefly F.I: a two-seat Griffon
  // fighter with four 20 mm and Youngman flaps that let her turn inside
  // fighters half her weight, and the rails and racks under her wings for
  // bombs or rockets.
  firefly: {
    mass: 6360, wing: 30.5, span: 13.56, clMax: 1.75, cd0: 0.0260,
    thrust: 21000, vMax: 141, name: 'Firefly F.I',
    helix: 0.072, gLimit: 6.0,
    brake: 0.105,
  },
  dauntless: {
    mass: 4320, wing: 30.2, span: 12.66, clMax: 1.50, cd0: 0.0300,
    thrust: 15200, vMax: 125, name: 'SBD-3',
    helix: 0.062, gLimit: 5.0,
    // Her perforated split flaps, opened above and below the trailing edge
    // together: the drag coefficient they add, on her own wing area. See
    // brakeDrag.
    brake: 0.090,
  },
  // The Devastator: the Navy's first all-metal monoplane on a carrier when
  // she came in in 1937, and by 1942 hopelessly slow -- a hundred and ten
  // knots with a Mark 13 under her on the run in. Torpedo Eight flew fifteen
  // of them off the Hornet at Midway and one man came back.
  devastator: {
    mass: 4620, wing: 39.2, span: 15.24, clMax: 1.50, cd0: 0.0330,
    thrust: 11800, vMax: 92, name: 'TBD-1',
    helix: 0.048, gLimit: 4.0,
    brake: 0.080,
  },
  // The B-25B as Doolittle's raiders flew her off the Hornet: thirteen tonnes
  // with extra tanks in her bomb bay and her crawlway, two Wright Cyclones of
  // seventeen hundred horsepower, and flaps full down for a run of a hundred
  // and fifty metres into forty knots of wind. Nobody had ever flown a medium
  // bomber off a carrier, and nobody tried to land one on.
  mitchell: {
    mass: 13200, wing: 56.7, span: 20.6, clMax: 1.75, cd0: 0.0300,
    thrust: 41000, vMax: 125, name: 'B-25B',
    helix: 0.040, gLimit: 3.67,
    brake: 0.075,
  },
  // The Nimitz's and the Ford's air wings. The F/A-18 Super Hornet: two
  // engines and a wing built for the deck, sixteen tonnes with a load on her;
  // nothing in the air of the war she would meet could stay with her.
  f18: {
    mass: 16000, wing: 37.16, span: 13.22, clMax: 1.7, cd0: 0.0240,
    thrust: 190000, vMax: 300, name: 'F/A-18 Super Hornet', jet: true,
    helix: 0.11, gLimit: 7.5,
    // A modern fighter: flown past the stall on purpose (see postStall).
    postStall: true,
    // Her spoilers up out of her leading-edge extensions.
    brake: 0.050,
  },
  // The Ford's F-35C Lightning II: the carrier's own, with the bigger wing
  // of the three, one F135 and her weapons inside her; twenty tonnes loaded,
  // and as quick as the Super Hornet with a good deal more wing.
  f35: {
    mass: 20000, wing: 62.1, span: 13.11, clMax: 1.7, cd0: 0.0230,
    thrust: 191000, vMax: 300, name: 'F-35C Lightning', jet: true,
    helix: 0.10, gLimit: 7.5,
    // A modern fighter: flown past the stall on purpose (see postStall).
    postStall: true,
  },
  // The E-2D Advanced Hawkeye: two T56 turboprops and the rotodome over her
  // back. She does not fight; she sees.
  e2d: {
    mass: 23000, wing: 65.03, span: 24.56, clMax: 1.8, cd0: 0.0330,
    thrust: 72000, vMax: 180, name: 'E-2D',
    helix: 0.05, gLimit: 3.0,
  },
  // The SH-60 Seahawk, flown as an aeroplane with a very big and very slow
  // wing: her rotor holds her up at any speed she likes, which a wing area
  // and a lift coefficient this large stand in for, and she tops out at a
  // hundred and sixty knots.
  sh60: {
    mass: 9900, wing: 60, span: 16.36, clMax: 6.0, cd0: 0.0700,
    thrust: 42000, vMax: 82, name: 'SH-60B',
    helix: 0.07, gLimit: 3.0,
    // And a helicopter: she goes up off the deck and comes down onto it
    // straight, from a hover (see the simulation's heloHover).
    rotor: true,
  },
  // The Kamov Ka-27 Helix, the Soviet navy's shipboard helicopter: two
  // three-bladed rotors one over the other, turning opposite ways, so she has
  // no tail rotor and a short boom with twin fins; flown as the Seahawk is,
  // a little heavier and a little slower.
  ka27: {
    mass: 11000, wing: 66, span: 15.9, clMax: 6.0, cd0: 0.0760,
    thrust: 44000, vMax: 75, name: 'Ka-27',
    helix: 0.07, gLimit: 3.0,
    rotor: true,
  },
  // The Charles de Gaulle's Rafale M: a delta with close-coupled canards and
  // two M88s, a navalised airframe strong enough for a steam catapult and an
  // arrested landing, and quicker round a turn than anything else here.
  rafale: {
    mass: 15000, wing: 45.7, span: 10.9, clMax: 1.8, cd0: 0.0220,
    thrust: 150000, vMax: 300, name: 'Rafale M', jet: true,
    helix: 0.12, gLimit: 9.0,
    // A modern fighter: flown past the stall on purpose (see postStall).
    postStall: true,
  },
  // And her NH90 Caiman, the navy's NFH, flown as the Seahawk is: a little
  // heavier, and a little quicker.
  nh90: {
    mass: 10600, wing: 62, span: 16.3, clMax: 6.0, cd0: 0.0720,
    thrust: 45000, vMax: 83, name: 'NH90 Caiman',
    helix: 0.07, gLimit: 3.0,
    rotor: true,
    // Two heavy machine guns in each of her cabin doors, which fire on their
    // own at whatever of the enemy's comes in reach either side of her (see
    // stepDoorGuns in the simulation).
    doorGuns: 2,
  },
  // The Admiral Kuznetsov's. Her Su-33: the navalised Flanker, big and long-
  // legged, with canards, folding wings and two AL-31Fs; off her ski-jump
  // under her own power, not a catapult.
  su33: {
    mass: 29000, wing: 67.84, span: 14.7, clMax: 1.9, cd0: 0.0230,
    thrust: 250000, vMax: 290, name: 'Su-33', jet: true,
    helix: 0.11, gLimit: 8.0,
    // A modern fighter: flown past the stall on purpose (see postStall).
    postStall: true,
    // The one big brake on her back.
    brake: 0.045,
  },
  // Her MiG-29K: the smaller multirole fighter, with the bigger wing of the
  // naval Fulcrum and two RD-33MKs.
  mig29k: {
    mass: 18500, wing: 42, span: 11.99, clMax: 1.8, cd0: 0.0235,
    thrust: 176000, vMax: 290, name: 'MiG-29K', jet: true,
    helix: 0.11, gLimit: 8.0,
    // A modern fighter: flown past the stall on purpose (see postStall).
    postStall: true,
    // The one big brake on her back.
    brake: 0.045,
  },
  // Her Su-25: the armoured ground-attack jet -- slow for a jet, straight-
  // winged, and steady low down with a great deal under her wings.
  su25: {
    mass: 14600, wing: 30.1, span: 14.36, clMax: 1.9, cd0: 0.0300,
    thrust: 88000, vMax: 270, name: 'Su-25', jet: true,
    helix: 0.1, gLimit: 6.5,
    // The pods at her wingtips split open.
    brake: 0.070,
  },
  // And her Ka-52K Katran: the naval attack helicopter, two coaxial rotors
  // and two seats side by side, quicker than the Ka-27 and handier.
  ka52: {
    mass: 10400, wing: 62, span: 14.5, clMax: 6.0, cd0: 0.0700,
    thrust: 46000, vMax: 83, name: 'Ka-52K',
    helix: 0.07, gLimit: 3.5,
    rotor: true,
  },
  avenger: {
    mass: 7210, wing: 45.5, span: 16.51, clMax: 1.60, cd0: 0.0310,
    thrust: 22400, vMax: 130, name: 'TBF-1',
    // A loaded torpedo bomber is a bus. She rolls slowly and she will not be
    // hauled about, which is exactly why she needs the fighters.
    helix: 0.050, gLimit: 4.0,
    brake: 0.080,
  },
  // The German cruiser's scout: an Arado 196, a low-wing monoplane on two big
  // floats with a nine-hundred-horsepower radial. Faster and a good deal
  // stronger than a Kingfisher -- she was armed well enough to take a
  // submarine on -- and still far too draggy on those floats to get herself
  // off anything without a catapult under her.
  arado: {
    mass: 3300, wing: 28.4, span: 12.44, clMax: 1.48, cd0: 0.0390,
    thrust: 12600, vMax: 86, name: 'Ar 196A-3',
    helix: 0.058, gLimit: 4.5,
  },
  // The Surcouf's own aeroplane, and the smallest thing in the air in this
  // game by a long way: two tonnes loaded, a hundred and seventy-five
  // horsepower, and a hundred and eighteen miles an hour flat out.
  //
  // Everything about her is the hangar she folds into. She is light because
  // two men have to handle the pieces on a wet casing, she is slow because a
  // hundred and seventy-five horsepower is what a Salmson nine gives and
  // because she is carrying a float half as long as she is, and she turns
  // beautifully because a big thick wing on a very light aeroplane always
  // does. What she cannot do is get away from anything: a Wildcat closes on
  // her at twice her speed, and she has one flexible gun aft.
  besson: {
    mass: 2083, wing: 22.0, span: 12.00, clMax: 1.58, cd0: 0.0465,
    thrust: 5200, vMax: 53, name: 'MB.411',
    helix: 0.050, gLimit: 3.8,
  },
  // The Richelieu's scout: a three-seat flying boat with her one Hispano-Suiza
  // on struts over her wing driving a pusher airscrew, and a boat hull for a
  // fuselage. Big wing, big hull, seven hundred horsepower -- slow, steady,
  // and made to sit out a swell alongside, not to fight anything.
  loire: {
    mass: 3500, wing: 40.2, span: 16.00, clMax: 1.52, cd0: 0.0500,
    thrust: 10200, vMax: 61, name: 'Loire 130',
    helix: 0.050, gLimit: 3.5,
  },
  // The King George V's scout: a Supermarine Walrus, a biplane boat with her
  // one Pegasus pushing from under the upper wing. Seven hundred and fifty
  // horsepower, three and a half tonnes and a great deal of wing and wire --
  // a hundred and thirty-five miles an hour flat out, and stressed to be
  // thrown off a catapult loaded.
  walrus: {
    mass: 3266, wing: 56.7, span: 13.97, clMax: 1.55, cd0: 0.0560,
    thrust: 10400, vMax: 60, name: 'Walrus I',
    helix: 0.048, gLimit: 3.5,
  },
  // The Sovetsky Soyuz's scout: a Beriev KOR-1, a biplane on a single float
  // with an M-25 radial of seven hundred horsepower. Two and a half tonnes and
  // a great deal of wing, so she climbs off a catapult well and is slow
  // everywhere: a hundred and fifty-odd miles an hour flat out.
  kor1: {
    mass: 2486, wing: 29.5, span: 11.00, clMax: 1.52, cd0: 0.0500,
    thrust: 9600, vMax: 68, name: 'KOR-1',
    helix: 0.050, gLimit: 3.8,
  },
  // The Morosini's scout: an IMAM Ro.43, a biplane on a single float with a
  // Piaggio P.XR radial of seven hundred horsepower. Lighter and cleaner than
  // the KOR-1 and a good deal quicker, a hundred and eighty miles an hour
  // flat out, but no stouter: she was made to be thrown off a catapult.
  ro43: {
    mass: 2400, wing: 33.4, span: 11.57, clMax: 1.50, cd0: 0.0440,
    thrust: 9800, vMax: 76, name: 'Ro.43',
    helix: 0.052, gLimit: 4.0,
  },
  // The De Ruyter's scout: a Fokker C.XI-W, a biplane on two floats with a
  // Cyclone radial of seven hundred and fifty horsepower. Two and a half
  // tonnes under forty square metres of wing, a hundred and seventy-odd miles
  // an hour flat out, and stressed for the Heinkel catapult.
  cxiw: {
    mass: 2545, wing: 40.0, span: 13.00, clMax: 1.50, cd0: 0.0450,
    thrust: 10000, vMax: 76, name: 'C.XI-W',
    helix: 0.048, gLimit: 4.0,
  },
  // The cruiser's scout. Four hundred and fifty horsepower and a great float
  // hung under her, so she is slow and draggy -- and much too slow to get off
  // anything, which is exactly why she is shot off a catapult instead.
  kingfisher: {
    mass: 2600, wing: 24.3, span: 10.95, clMax: 1.50, cd0: 0.0410,
    thrust: 9000, vMax: 74, name: 'OS2U-3',
    helix: 0.054, gLimit: 4.0,
  },
  // And the Japanese three. The Zero is the lightest fighter of the war and
  // handles like it: she out-climbs and out-turns anything, and at four
  // hundred kilos less than a Wildcat she has no armour and no self-sealing
  // tanks to show for it. Anything that hits her, kills her.
  zero: {
    // Her big ailerons all but locked past two hundred knots.
    stiff: 0.62,
    mass: 2733, wing: 22.44, span: 12.00, clMax: 1.60, cd0: 0.0215,
    thrust: 13400, vMax: 155, name: 'A6M2',
    helix: 0.080, gLimit: 7.0,
    brake: 0.080,
  },
  // The Hosho's fighter, the A5M4 -- "Claude" -- the Navy's first carrier
  // monoplane: open cockpit, fixed spatted legs, a 785 hp Kotobuki, and a
  // wing so lightly loaded that she turned inside everything of her day.
  a5m: {
    stiff: 0.78,
    mass: 1671, wing: 17.8, span: 11.00, clMax: 1.55, cd0: 0.0265,
    thrust: 9300, vMax: 121, name: 'A5M4',
    helix: 0.092, gLimit: 7.0,
    brake: 0.080,
  },
  // And her attack aeroplane, the B4Y1 -- "Jean" -- the last of the Navy's
  // biplanes at sea: two wings and their bracing, a fixed undercarriage and an
  // 840 hp Hikari, a torpedo or two 250 kg bombs, and a hundred and fifty
  // knots flat out.
  b4y: {
    mass: 3600, wing: 50.0, span: 15.00, clMax: 1.70, cd0: 0.0420,
    thrust: 10200, vMax: 77, name: 'B4Y1',
    helix: 0.048, gLimit: 4.5,
    brake: 0.070,
  },
  // The Bearn's air group of 1939: the Dewoitine D.373 parasol fighter, the
  // Loire-Nieuport LN.401 dive bomber and the Levasseur PL.7 torpedo biplane;
  // and the Aquila's Reggiane Re.2001, as a fighter and a fighter-bomber.
  d373: {
    mass: 1730, wing: 16.5, span: 11.50, clMax: 1.50, cd0: 0.0300,
    thrust: 8600, vMax: 110, name: 'D.373',
    helix: 0.085, gLimit: 7.0,
    brake: 0.080,
  },
  ln401: {
    mass: 2800, wing: 27.0, span: 14.00, clMax: 1.50, cd0: 0.0300,
    thrust: 9400, vMax: 105, name: 'LN.401',
    helix: 0.060, gLimit: 6.0,
    brake: 0.110,
  },
  pl7: {
    mass: 3900, wing: 74.0, span: 18.00, clMax: 1.70, cd0: 0.0450,
    thrust: 8200, vMax: 60, name: 'PL.7',
    helix: 0.046, gLimit: 4.0,
    brake: 0.070,
  },
  re2001: {
    mass: 3240, wing: 20.4, span: 11.00, clMax: 1.50, cd0: 0.0230,
    thrust: 12600, vMax: 150, name: 'Re.2001 OR',
    helix: 0.076, gLimit: 7.0,
    brake: 0.085,
  },
  re2001g: {
    mass: 3700, wing: 20.4, span: 11.00, clMax: 1.50, cd0: 0.0250,
    thrust: 12600, vMax: 138, name: 'Re.2001 G',
    helix: 0.070, gLimit: 6.0,
    brake: 0.085,
  },
  // The Aichi D3A1 -- "Val" -- the dive bomber the Navy went to war with
  // off the Akagi and the Soryu: fixed spatted legs, an elliptical wing with
  // dive brakes under it, a 1,070 hp Kinsei, and a 250 kg bomb on a crutch
  // that swings it clear of her airscrew in the dive. Slower than the Suisei
  // that replaced her, and the steadier for it in a dive.
  val: {
    mass: 3650, wing: 34.9, span: 14.37, clMax: 1.55, cd0: 0.0305,
    thrust: 12600, vMax: 118, name: 'D3A1',
    helix: 0.058, gLimit: 6.0,
    brake: 0.120,
  },
  // The Suisei: an inline-engined dive bomber, faster than most fighters of
  // her generation, with an internal bomb bay and dive brakes under the wing.
  suisei: {
    mass: 3650, wing: 23.6, span: 11.50, clMax: 1.48, cd0: 0.0255,
    thrust: 14800, vMax: 156, name: 'D4Y3',
    helix: 0.060, gLimit: 5.5,
    brake: 0.110,
  },
  // The B5N: as big in the wing as an Avenger and a great deal lighter, on a
  // Sakae of a thousand horsepower, carrying one eighteen-inch Type 91 under
  // her belly. Slow, and handling the way a loaded torpedo bomber handles --
  // which is to say not much -- but she gets off a deck in no distance at all.
  b5n: {
    mass: 3800, wing: 37.7, span: 15.52, clMax: 1.55, cd0: 0.0295,
    thrust: 11900, vMax: 105, name: 'B5N2',
    helix: 0.052, gLimit: 4.5,
    brake: 0.080,
  },
  // The B6N2 Tenzan -- "Jill" -- the B5N's successor off the Taiho and the
  // carriers of 1944: a 1,850 hp Kasei under a long cowling, half as fast
  // again as the Kate with the same Type 91 under her, and a good deal
  // heavier on the deck for it.
  tenzan: {
    mass: 5200, wing: 37.2, span: 14.89, clMax: 1.5, cd0: 0.0275,
    thrust: 17600, vMax: 133, name: 'B6N2',
    helix: 0.05, gLimit: 4.5,
    brake: 0.080,
  },
  // And the German three, the Graf Zeppelin's group. The Bf 109T is an E with
  // a longer wing to bring her landing speed down for a deck: a little slower
  // than a Zero and a good deal heavier, she out-dives anything she meets and
  // she rolls well until her ailerons stiffen at speed.
  bf109: {
    stiff: 0.74,
    mass: 3080, wing: 17.5, span: 11.08, clMax: 1.55, cd0: 0.0235,
    thrust: 15200, vMax: 158, name: 'Bf 109T-1',
    helix: 0.075, gLimit: 7.0,
    brake: 0.080,
  },
  // The Ju 87C, the carrier Stuka: a B with a hook, folding wings and a
  // 500 kg bomb under her. Slow, fixed-geared and draggy, and the steadiest
  // platform there was to put a bomb on a ship from straight above it.
  ju87c: {
    mass: 5300, wing: 31.9, span: 13.80, clMax: 1.50, cd0: 0.0360,
    thrust: 15600, vMax: 106, name: 'Ju 87C-1',
    helix: 0.055, gLimit: 6.5,
    // The slats under her outer wings, turned square to the air.
    brake: 0.100,
  },
  // The Ju 87D with the aerial torpedo a carrier Stuka would have carried
  // instead: the later airframe and the more powerful Jumo, and a tonne more
  // of her to haul off the deck.
  ju87d: {
    mass: 5900, wing: 31.9, span: 13.80, clMax: 1.50, cd0: 0.0380,
    thrust: 18500, vMax: 112, name: 'Ju 87D-4',
    helix: 0.050, gLimit: 5.5,
    brake: 0.110,
  },
  // The battleship's and the cruiser's scout: three seats, fifteen hours'
  // endurance, and two great floats that cost her every knot she has.
  jake: {
    mass: 3640, wing: 36.0, span: 14.50, clMax: 1.50, cd0: 0.0395,
    thrust: 11800, vMax: 80, name: 'E13A1',
    helix: 0.052, gLimit: 4.0,
  },
};

/**
 * And the heavy squadrons, which are flown by the same wing and the same
 * engine and are simply a great deal bigger.
 *
 * Loaded weights, wing areas and spans off the machines themselves. What they
 * fly like falls out of those three numbers and needs no separate rules: a
 * thirty-tonne aeroplane on a hundred and twenty square metres of wing stalls
 * at ninety knots, turns like a barn and cannot be hauled about, and a pilot
 * who tries to throw one around finds that out in the first turn.
 *
 * The same two handling numbers everything else has, and they do the rest on
 * their own: a helix angle about half a fighter's, wound up over thirty-one
 * metres of span instead of eleven, comes out at a roll rate of thirteen
 * degrees a second. And `gLimit` is the limit load factor she was stressed to
 * with fourteen thousand pounds of bombs in the bay -- two and a half, not the
 * six a fighter will take -- so full back stick on a Lancaster is a good deal
 * less than full back stick on a Wildcat, which is the whole difference.
 *
 * She will roll right over if you hold the stick there long enough. It takes
 * about twenty-five seconds and it is a bad idea.
 */
export const HEAVY_AERO = {
  lancaster: {
    mass: 30000, wing: 120.5, span: 31.09, clMax: 1.55, cd0: 0.0270,
    thrust: 52000, vMax: 128, name: 'Lancaster B.I',
    helix: 0.040, gLimit: 2.5,
  },
  fortress: {
    mass: 29700, wing: 131.9, span: 31.62, clMax: 1.58, cd0: 0.0255,
    thrust: 50000, vMax: 128, name: 'B-17G',
    helix: 0.038, gLimit: 2.7,
  },
  // Twice a Fortress's weight on a wing that is not twice the size: the
  // Superfortress was built to cruise high and fast and she is a handful
  // slow. The Duplex-Cyclones give her the power to carry it.
  silverplate: {
    mass: 54000, wing: 161.3, span: 43.05, clMax: 1.55, cd0: 0.0240,
    thrust: 78000, vMax: 160, name: 'B-29 Silverplate',
    helix: 0.034, gLimit: 2.5,
  },
  heinkel: {
    mass: 14000, wing: 87.6, span: 22.60, clMax: 1.52, cd0: 0.0285,
    thrust: 26000, vMax: 120, name: 'He 111H-6',
    helix: 0.046, gLimit: 3.0,
  },
  junkers: {
    mass: 14000, wing: 54.5, span: 20.08, clMax: 1.48, cd0: 0.0250,
    thrust: 28000, vMax: 142, name: 'Ju 88A-4',
    helix: 0.055, gLimit: 4.0,
  },
  // Eight turbofans on a wing of three hundred and seventy square metres,
  // swept and flexible enough that her tips move six metres in turbulence.
  // Fast, and as slow to come round as anything that has ever flown: she is
  // stressed for two g and a little.
  // The Me 262s: a fighter's wing loading and two turbojets, so a fighter's
  // handling and a good deal more speed than anything else in the sky.
  // The P-51D: a laminar-flow wing and a Merlin, as clean an aeroplane as
  // the war produced, and stressed to eight g.
  p51: {
    stiff: 1.1,
    mass: 4585, wing: 21.65, span: 11.28, clMax: 1.45, cd0: 0.0163,
    thrust: 17000, vMax: 195, name: 'P-51D',
    helix: 0.085, gLimit: 8.0,
  },
  me262: {
    mass: 6400, wing: 21.7, span: 12.65, clMax: 1.40, cd0: 0.0210,
    thrust: 17600, vMax: 241, name: 'Me 262 A-1a',
    helix: 0.060, gLimit: 6.0,
  },
  me262u4: {
    mass: 7000, wing: 21.7, span: 12.65, clMax: 1.40, cd0: 0.0225,
    thrust: 17600, vMax: 232, name: 'Me 262 A-1a/U4',
    helix: 0.055, gLimit: 5.5,
  },
  // The Warthog: a straight, thick wing of forty-seven square metres for
  // twenty tonnes, so she turns tight and slow and rolls well, and two
  // turbofans that will not make her fast. Stressed to seven and a third g.
  a10: {
    mass: 20400, wing: 47.0, span: 17.53, clMax: 1.60, cd0: 0.0330,
    thrust: 80600, vMax: 196, name: 'A-10C',
    helix: 0.070, gLimit: 7.33,
  },
  // A Hercules with seventy tonnes in her and four turboprops: she flies her
  // orbit banked at thirty-odd degrees, and nothing quicker than that.
  ac130: {
    mass: 69800, wing: 162.1, span: 40.41, clMax: 1.50, cd0: 0.0300,
    thrust: 110000, vMax: 134, name: 'AC-130',
    helix: 0.034, gLimit: 3.0,
  },
  stratofortress: {
    mass: 150000, wing: 370, span: 56.39, clMax: 1.35, cd0: 0.0180,
    thrust: 600000, vMax: 290, name: 'B-52H',
    helix: 0.028, gLimit: 2.0,
  },
};

/**
 * The roll rate she will settle at with the stick hard over, in radians a
 * second.
 *
 * `pb/2V` is the helix angle the wing tip describes as she rolls, and it is
 * the standard measure of how much roll an aeroplane has: it is very nearly
 * constant for a given set of ailerons, so the rate itself is the helix angle
 * times twice the airspeed over the span.
 *
 * Which is the whole answer to why a bomber does not roll like a fighter. It
 * is not that somebody decided she should be slow: it is that the same helix
 * angle wound up over thirty-one metres of wing instead of eleven gives a
 * third of the rate, and she is slower as well, which takes another third
 * off. A Wildcat at cruise comes round at ninety degrees a second and a
 * Lancaster at thirteen, and neither number was chosen.
 *
 * It also means she rolls faster the faster she is going, which is what
 * killed people in dives: the rate used to be a constant and she rolled the
 * same at fifty knots as at three hundred.
 */
export function rollRate(a, v) {
  return (2 * Math.max(8, v) * (a.helix ?? 0.06)) / Math.max(1, a.span);
}

/**
 * How long she takes to get there, and to answer the elevator, in seconds.
 *
 * An aeroplane has mass and it is spread out along her wing and her fuselage,
 * so a control does not put her where you want it -- it starts her moving and
 * the air damps her into a steady rate. That time is the roll mode and the
 * short period, and both of them come out of inertia over aerodynamic
 * damping: mass over dynamic pressure times wing area, to within the constant.
 *
 * This is what "she should not react so suddenly" is: the stick used to be the
 * rate, so a fighter and a thirty-tonne bomber both snapped to full deflection
 * inside one frame. Now a Wildcat takes about a sixth of a second to wind up
 * to her roll rate and a Lancaster the better part of a third of a second, and
 * both of them take longer again when they are slow -- because that is where
 * the damping comes from.
 */
export function rollTau(a, v) {
  return Math.min(1.3, Math.max(0.08,
    a.mass / (7.2 * RHO * Math.max(12, v) * a.wing)));
}

/** And the same for the elevator, which is slower: a longer arm, more inertia. */
export function pitchTau(a, v) {
  return Math.min(1.6, Math.max(0.10,
    a.mass / (5.4 * RHO * Math.max(12, v) * a.wing)));
}

/**
 * How fast her nose will swing in the vertical, in radians a second.
 *
 * A long aeroplane swings her nose more slowly than a short one for the same
 * reason a long ship answers her helm more slowly: there is more of her, and
 * it is further from the middle. Off her span, so it is one number about the
 * aeroplane rather than a number per type that somebody had to choose.
 */
export function pitchRate(a) {
  return 26.4 / (12 + a.span);
}

/**
 * Whether she can be flown past the stall and come back: the cobra, the
 * Kvochur bell, the kulbit. Only a modern fighter jet -- a wing and controls
 * that still answer at a hundred degrees of attack, and engines that will
 * hold her up while the wing does not. Anything else that tries it departs:
 * the wing lets go, she flicks over and spins, and her pilot has to wait for
 * her to come back to him.
 */
export function postStall(a) {
  return !!(a && a.jet && a.postStall);
}

/** Aspect ratio: span squared over wing area, which is where induced drag comes from. */
export function aspect(a) { return (a.span * a.span) / a.wing; }

/** The speed below which the wing will not hold her up. */
export function stallSpeed(a, flaps = 1) {
  return Math.sqrt((2 * a.mass * G) / (RHO * a.wing * a.clMax * flaps));
}

/** Lift, in newtons. */
export function lift(a, v, cl) { return 0.5 * RHO * v * v * a.wing * cl; }

/** Drag, in newtons: what she has at zero lift, plus what the lift costs her. */
export function drag(a, v, cl) {
  const cd = a.cd0 + (cl * cl) / (Math.PI * aspect(a) * 0.78);
  return 0.5 * RHO * v * v * a.wing * cd;
}

/**
 * What her dive brakes cost her, in newtons, `out` of the way open.
 *
 * On a dive bomber they are what they were built as; on the machines made with
 * the kit in Blender (23 Dec 2026, the owner's asking: every one with brakes
 * that work) they are her landing flaps run out in the dive, or a panel split
 * off the underside of her wing, and cost her a little less.
 *
 * Nothing at all on a type that has none. On one that has, they are sized so
 * that with them right out she settles at about two hundred and seventy knots
 * in a seventy degree dive with the throttle back -- which is the whole
 * point of them: slow enough to aim, to hold the dive steady, and to pull
 * out of it at the bottom without folding the wings. Without them the same
 * dive runs away to well over three hundred.
 */
export function brakeDrag(a, v, out) {
  if (!a.brake || !(out > 0)) return 0;
  return 0.5 * RHO * v * v * a.wing * a.brake * Math.min(1, out);
}

/** Thrust, in newtons. A propeller makes most of it standing still. */
/**
 * Whether she can hang in the air: a helicopter (`rotor`) or a VTOL aeroplane
 * (`vtol`). Only these have the hover hold on the throttle.
 */
export function hovers(a) {
  return !!(a && (a.rotor || a.vtol));
}

export function thrust(a, v, throttle = 1) {
  return a.thrust * throttle * Math.max(0.28, 1 - 0.52 * (v / a.vMax));
}

/** The lift coefficient she needs to hold her weight up at this speed. */
export function clFor(a, v, load = 1) {
  if (v < 1) return a.clMax;
  return Math.min(a.clMax, (2 * a.mass * G * load) / (RHO * v * v * a.wing));
}

/**
 * The angle her nose sits at above her own flight path.
 *
 * A wing makes lift by meeting the air at an angle, and how big that angle has
 * to be depends on how hard the wing is working: heavy and slow it is a great
 * deal, fast and light it is almost nothing. That difference is the whole of
 * why a loaded torpedo bomber climbing out looks as though she is hanging on
 * her propeller while a fighter at speed looks level.
 *
 * Lift-curve slope of a thin aerofoil, corrected for the aspect ratio she
 * actually has, plus the couple of degrees the wing is rigged at.
 */
export function alphaFor(a, v, load = 1) {
  const cl = clFor(a, Math.max(1, v), load);
  const AR = aspect(a);
  const slope = (2 * Math.PI * AR) / (AR + 2);
  return Math.min(0.32, (a.rig ?? 0.03) + cl / slope);
}

/**
 * The attitude to draw a flight at, from what is known about her.
 *
 * Her flight path is her rate of climb over her speed across the ground, and
 * her nose sits above it by the angle of attack her wing is working at. Both
 * halves used to be missing: the path was her rate of climb over a fixed
 * seventy-eight metres a second whatever she was actually doing, and there was
 * no angle of attack at all -- so every aeroplane in the game was an arrow
 * pointing exactly down its own track, and a torpedo bomber running in slow and
 * level was drawn dead level instead of hanging on her propeller.
 */
export function flightAttitude(a, groundSpeed, climbRate, load = 1) {
  const gs = Math.max(12, groundSpeed);
  const gamma = Math.atan2(climbRate, gs);
  const alpha = alphaFor(a, Math.hypot(gs, climbRate), load);
  return Math.max(-1.25, Math.min(0.6, gamma + alpha));
}

/**
 * Which way something falling out of the sky is pointing.
 *
 * What is left of an aeroplane has no lift and a great deal of drag, so she
 * weathercocks into her own path -- and that path steepens as she loses her way
 * and keeps her fall, which is why a wreck goes in nearly vertically however
 * level she was when she was hit. Wound down at a fixed rate instead she
 * pointed at the sea a second or two after being hit whatever she was doing,
 * which is the one thing that makes a falling aeroplane read as a falling
 * marker.
 */
export function weathercock(pitch, groundSpeed, climbRate, dt, rate = 2.0) {
  const want = Math.atan2(climbRate, Math.max(4, groundSpeed));
  const d = Math.max(-rate * dt, Math.min(rate * dt, want - pitch));
  return Math.max(-1.45, Math.min(0.5, pitch + d));
}

/**
 * The bank a level turn is flown at, and what the wing will give.
 *
 * A coordinated turn is the horizontal part of the lift pulling her round, so
 * the rate falls out of the bank and the speed and nothing else: g tan(phi)
 * over v. Everything about how well an aeroplane turns is therefore about how
 * much bank she can hold -- and that is limited twice over, by the spar she
 * was stressed to and by the wing, which near the stall runs out first.
 *
 * `holdBank` is the steepest turn this machine can hold at this speed;
 * `turnFor` is the rate she comes round at when she is in it.
 *
 * These are the same two lines the Pilot flies on. They are here rather than
 * in the cockpit because the simulation turns its own aeroplanes with them: an
 * aeroplane nobody is flying is still an aeroplane.
 */
export function holdBank(a, v) {
  const vs = stallSpeed(a);
  const speed = Math.max(12, v);
  // What the wing can pull at this speed, and what the structure will stand.
  const wingG = Math.max(0.15, (speed * speed) / (vs * vs));
  const maxG = Math.min(wingG, a.gLimit ?? 5.5);
  // A level turn at load factor n is flown at a bank of arccos(1/n). Below one
  // g the wing cannot hold her up at all, let alone turn her.
  if (maxG <= 1.02) return 0;
  return Math.acos(1 / maxG);
}

/** The rate she comes round at, in radians a second, at this bank and speed. */
export function turnFor(v, bank) {
  const c = Math.cos(bank);
  if (Math.abs(c) < 1e-3) return 0;
  return (G * Math.tan(bank)) / Math.max(18, v);
}

/**
 * Which machine a flight actually is.
 *
 * Her type if her ship flies one, and otherwise whatever her job takes: a
 * carrier's fighters are Wildcats and her torpedo squadron is Avengers, and a
 * cruiser's one scout is a float plane and nothing else. The same rule the
 * client draws her by, so the aeroplane the simulation turns and the aeroplane
 * on the screen are the same aeroplane.
 */
export function airframeOf(type, role) {
  if (type && AERO[type]) return AERO[type];
  const byRole = {
    fighter: 'hellcat', dive: 'dauntless', torpedo: 'avenger', scout: 'dauntless',
  };
  return AERO[byRole[role] || 'avenger'] || AERO.avenger;
}

/**
 * The steepest turn she can hold without losing speed.
 *
 * `holdBank` above is what the wing and the spar will give for a moment. This
 * is the different and harder question: at what bank does the drag of the turn
 * eat exactly the thrust she has, so that she comes round at a steady rate at
 * a steady speed instead of winding down and falling out of it?
 *
 * It matters because an aeroplane nobody is flying is flown at a cruise: the
 * simulation does not model her energy, so given the instantaneous limit she
 * would hold six g for ever and a formation of Wildcats would come round at
 * thirty-one degrees a second and never slow down. Thirty-one is a real
 * number -- for about four seconds. Her sustained rate is a third of that, and
 * it is the one a squadron actually manoeuvres at.
 *
 * Solved by walking the load factor up until the drag passes the thrust, which
 * is a dozen multiplications and needs no algebra anybody has to check.
 */
export function sustainBank(a, v, throttle = 1) {
  const speed = Math.max(12, v);
  const T = thrust(a, speed, throttle);
  const ceiling = holdBank(a, speed);
  if (ceiling <= 0) return 0;
  let best = 0;
  for (let n = 1.05; n <= 8; n += 0.05) {
    const bank = Math.acos(1 / n);
    if (bank > ceiling) break;
    const cl = clFor(a, speed, n);
    if (cl > a.clMax) break;
    if (drag(a, speed, cl) > T) break;
    best = bank;
  }
  // And she can always turn something.
  //
  // A machine with no thrust margin at all -- shot about, slowed down, or
  // simply heavy and low -- comes out of the loop above with nothing, and
  // nothing means an aeroplane that cannot alter course: a damaged flight flew
  // dead straight out of her formation and off the edge of the battle. That is
  // not what a pilot does. He turns anyway and accepts that he is going
  // downhill, which is what a turn with no thrust for it is -- and what he has
  // left to turn with then is the wing, not the engine. So the floor is a
  // fraction of what the wing will still give rather than a fixed angle: a
  // machine at cruise sits well above it, and one slowed right down turns as
  // hard as her wing still allows and loses height for it.
  return Math.max(best, ceiling * 0.65);
}
