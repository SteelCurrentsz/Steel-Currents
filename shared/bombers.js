// The heavy squadrons: the bombers a side can call on, and what they carry.
//
// These are the aircraft nobody flies off a deck. A carrier's group is chosen
// in the yard by role -- so many fighters, so many dive bombers -- because a
// hangar holds a mixture and the captain is balancing it. A bomber squadron is
// not balanced against anything: it is ordered by type, one type at a time,
// and what a commander is choosing is which machine goes over the target.
//
// So they are commissioned the way hulls and coast batteries are, off a screen
// of their own with the aeroplane in the middle of it, and the figures here
// are the ones that screen reads out. They are the real ones: span, length,
// what she weighed loaded, what she did flat out, what armour her crew had
// behind them, what she carried and what she carried it in.
//
// It sits beside ships.js and batteries.js because it is the same kind of
// thing -- a catalogue written down once, read by whatever needs it.

/** The order the bomber yard steps through them. The Lancaster leads. */
export const BOMBER_ORDER = [
  'lancaster', 'fortress', 'silverplate', 'heinkel', 'junkers', 'p51', 'stratofortress',
  'me262', 'me262u4', 'a10', 'ac130',
];

/**
 * The two generations the bomber yard sorts them into: the Second World
 * War's, and the jet age's. A bomber says which she is with `era`; one that
 * says nothing is of the war.
 */
export const BOMBER_ERAS = [
  { id: 'ww2', name: 'WWII' },
  // The fighters that go with the heavies: the P-51s, flown as a flight of
  // three and called on up to ESCORT_MAX machines a side.
  { id: 'escort', name: 'Escorts' },
  { id: 'modern', name: 'Modern' },
  // The Premium store's aircraft (Premium Equipment, Aircraft): open only
  // while that pass is.
  { id: 'premium', name: 'Premium' },
];

/** Which generation she is. */
export const bomberEra = (b) => (b && b.era) || 'ww2';

/** The bomber yard's order, for one generation. */
export function bomberOrder(era) {
  return BOMBER_ORDER.filter((id) => bomberEra(BOMBERS[id]) === era);
}

/** How many squadrons one side may have on call. */
export const BOMBER_MAX = 15;

/**
 * How many escort fighters one side may have on call, machines rather than
 * squadrons: they are commissioned three or eight at a time, and always go
 * into the air in flights of three (see escortFlights). They do not count
 * against BOMBER_MAX.
 */
export const ESCORT_MAX = 24;
/** The most flights that makes: what the battle takes besides the heavies. */
export const ESCORT_FLIGHTS = Math.ceil(ESCORT_MAX / 3);

/** Whether she is an escort fighter (the P-51). */
export const isEscort = (id) => !!(BOMBERS[id] && BOMBERS[id].escort);

/**
 * So many escort machines as flights of three: eight are three, three and two.
 */
export function escortFlights(n) {
  const out = [];
  for (let left = Math.max(0, Math.min(ESCORT_MAX, n | 0)); left > 0; left -= 3) out.push(Math.min(3, left));
  return out;
}

/**
 * @typedef {object} Bomber
 * @property {string} name      what she is called, short
 * @property {string} fullName  her service designation in full
 * @property {string} role      what she was built to do
 * @property {string} nation    whose roundel she wears
 * @property {number} crew      men aboard
 * @property {number} span      metres, wingtip to wingtip
 * @property {number} length    metres
 * @property {number} weight    tonnes, loaded
 * @property {number} empty     tonnes, empty
 * @property {number} speed     mph, maximum
 * @property {number} cruise    mph, cruising
 * @property {number} ceiling   feet, service
 * @property {number} reach     miles, with a normal load
 * @property {number} armour    millimetres of crew armour
 * @property {string} engines   what turns her airscrews
 * @property {number} payload   pounds of bombs, normal maximum
 * @property {string} load      how that load was usually made up
 * @property {number} turrets   powered turrets aboard
 * @property {string} stations  where those turrets are
 * @property {string[]} posts   every gun position, in the model's order
 * @property {number[][]} postAt where each position is: [up, forward] in metres
 * @property {number} guns      barrels, all told
 * @property {string} calibre   what those barrels are
 * @property {string} arcs      how far each mounting trains, in degrees
 * @property {string} blurb     one line, for the roster
 * @property {boolean} [atomic] she carries one atomic bomb rather than a stick:
 *                              see the simulation's `nukeBlast`
 * @property {string} [era]     'modern' for the jet age; the war's otherwise
 * @property {{kind: string, n: number, internal: number, external: number}} [alcm]
 *                              she carries cruise missiles rather than bombs,
 *                              and fires them from a distance (see
 *                              stepMissileCarrier in the simulation)
 * @property {number} [flight]  how many go in one formation, when it is not a vic
 * @property {object} [cannon]  she carries no bombs: she dives on her target and
 *                              fires her guns (see stepJet in the simulation).
 *                              `bore` mm, `passes` her load count (never spent:
 *                              bullets are unlimited), `hurt` what a second of fire
 *                              does a ship, `air` what it does an aeroplane
 * @property {number} [tough]   what one of her can take, against a heavy's
 * @property {number} [armoured] the share of a hit that gets through her armour
 * @property {object} [plates]  her armour by part: { part: [mm, share covered] }
 * @property {number} [seal]    how well her tanks seal, 0 to 1
 * @property {string} [armourNote] her armour, said in words
 *                              (the A-10's titanium tub, the gunship's plate)
 * @property {object} [stores]  what hangs on her pylons, a machine's worth:
 *                              `bombs` (the kind on each station, released
 *                              from the last), `mav` Mavericks and `rkt`
 *                              rockets (see jetStores in the simulation)
 * @property {object} [gunship] she orbits her target and fights it with the
 *                              guns down her port side (see stepGunship)
 */

/** @type {Record<string, Bomber>} */
export const BOMBERS = {
  // The one that carried the war to Germany, and the only aeroplane of the war
  // with a bomb bay long enough to take a twelve-thousand-pound bomb without
  // being cut about for it. Thirty-three feet of unobstructed bay is the whole
  // design: everything else about her is arranged round not interrupting it.
  lancaster: {
    name: 'Avro Lancaster',
    fullName: 'Avro Lancaster B.I',
    role: 'Heavy night bomber',
    nation: 'raf',
    crew: 7,
    span: 31.09, length: 21.18,
    weight: 30.8, empty: 16.8,
    speed: 282, cruise: 200,
    ceiling: 21400, reach: 2530,
    armour: 9,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: { crew: [9, 0.55], tail: [6, 0.3] },
    seal: 0.6,
    armourNote: "Pilot's seat and head plate, tail gunner's plate; self-sealing tanks",
    engines: '4 × Merlin XX, 1,280 hp',
    payload: 14000,
    load: '1 × 4,000 lb cookie + 12 SBC',
    turrets: 3,
    stations: 'Nose, dorsal, tail',
    // Every gun position aboard, powered or not, in the order the model
    // builds them -- the simulation fights each one, and each can be shot out.
    posts: ['nose', 'dorsal', 'tail'],
    // Where each one is on her, [up, forward] in metres off her middle and
    // her centreline, as the owner's model has them (build/heavy-source.mjs).
    postAt: [[-0.23, 9.60], [0.83, -2.78], [-0.02, -9.51]],
    // Where her bombs hang in her bay, [up, forward] in metres in the frame
    // she is drawn in (her model's): what she drops leaves from there.
    bayAt: [1.19, 3.53],
    guns: 8,
    calibre: '.303 in Browning',
    arcs: 'Nose 190°, dorsal 360°, tail 188°',
    blurb: 'Thirty-three feet of bomb bay, and nothing in it.',
  },

  // The other half of the round-the-clock offensive: she flew by day, which is
  // why she is the most heavily gunned aeroplane on this list by a long way.
  // Thirteen fifties, and a chin turret added on the G because the head-on
  // pass was killing the earlier marks.
  fortress: {
    name: 'B-17 Fortress',
    fullName: 'Boeing B-17G Flying Fortress',
    role: 'Heavy day bomber',
    nation: 'usaaf',
    crew: 10,
    span: 31.62, length: 22.66,
    weight: 29.7, empty: 16.4,
    speed: 287, cruise: 182,
    ceiling: 35600, reach: 2000,
    armour: 13,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: { crew: [13, 0.6], body: [8, 0.25], tail: [8, 0.35], engine: [6, 0.2] },
    seal: 0.7,
    armourNote: "Flak plate round the flight deck, waist and tail positions; self-sealing tanks",
    engines: '4 × R-1820 Cyclone, 1,200 hp',
    payload: 8000,
    load: '8 × 1,000 lb GP',
    turrets: 4,
    stations: 'Chin, dorsal, ball, tail',
    // Every gun position aboard, powered or not, in the order the model
    // builds them -- the simulation fights each one, and each can be shot out.
    posts: ['chin', 'dorsal', 'ball', 'tail'],
    // Where each one is on her, [up, forward] in metres off her middle and
    // her centreline, as the owner's model has them (build/heavy-source.mjs).
    postAt: [[-1.25, 10.32], [1.52, 6.27], [-1.50, 0.42], [0.10, -10.55]],
    // Where her bombs hang in her bay, [up, forward] in metres in the frame
    // she is drawn in (her model's): what she drops leaves from there.
    bayAt: [2.40, 3.40],
    guns: 13,
    calibre: '.50 in Browning M2',
    arcs: 'Chin 174°, dorsal 360°, ball 360°, tail 90°',
    blurb: 'Thirteen fifties, and she flew in daylight.',
  },

  // The Superfortress as the 509th Composite Group flew her: a Silverplate
  // airframe, built for one weapon and nothing else. The forward bay was
  // rebuilt round a single British-pattern hook and the bomb on it, the
  // reversible-pitch airscrews and fuel-injected engines were fitted so she
  // could get up and away, and she went to the target as one of three -- the
  // strike aircraft with the bomb, and two more with the instruments and the
  // cameras. What she drops cannot be shot down, and it is not a stick.
  silverplate: {
    name: 'B-29 Silverplate',
    fullName: 'Boeing B-29-45-MO Superfortress (Silverplate)',
    role: 'Atomic strike bomber',
    nation: 'usaaf',
    crew: 12,
    span: 43.05, length: 30.18,
    weight: 60.6, empty: 32.4,
    speed: 357, cruise: 220,
    ceiling: 31850, reach: 3250,
    armour: 0,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: null,
    seal: 0.35,
    armourNote: "Armour and most guns taken out to make height; tanks partly self-sealing",
    engines: '4 × R-3350-41 Duplex-Cyclone, 2,200 hp',
    payload: 9700,
    load: '1 × atomic bomb, 9,700 lb, 16 kt; escorts 20,000 lb of GP bombs each',
    // What each of the other two in the vic carries: a Superfortress's
    // ordinary load, forty 500 lb general-purpose bombs, laid in a stick
    // behind the weapon.
    escortPayload: 20000,
    turrets: 5,
    stations: 'Fwd upper, fwd lower, aft upper, aft lower, tail',
    // Every gun position aboard, in the order the model builds them -- the
    // simulation fights each one, and each can be shot out. The four barbettes
    // are the General Electric remote system, laid from the sighting blisters;
    // the tail is the one position with a man in it.
    posts: ['upper', 'lower', 'aftupper', 'aftlower', 'tail'],
    // Where each one is on her, [up, forward] in metres off her middle.
    postAt: [[1.55, 6.30], [-1.58, 5.60], [1.55, -7.40], [-0.31, -13.00], [1.04, -19.20]],
    // Where her bombs hang in her bay, [up, forward] in metres in the frame
    // she is drawn in (her model's): what she drops leaves from there.
    bayAt: [-0.49, 2.77],
    guns: 12,
    calibre: '.50 in Browning M2',
    arcs: 'Upper 360°, lower 360°, tail 60°',
    blurb: 'One aeroplane, one bomb, and nothing under it left standing.',
    atomic: true,
  },

  // The Luftwaffe's medium, and the one that could be hung with torpedoes --
  // which is what makes her worth having over a fleet. That glazed nose with
  // no step in front of the pilot is the one thing about her nobody else had.
  heinkel: {
    name: 'He 111',
    fullName: 'Heinkel He 111 H-6',
    role: 'Medium bomber and torpedo carrier',
    nation: 'luftwaffe',
    crew: 5,
    span: 22.60, length: 16.40,
    weight: 14.0, empty: 8.7,
    speed: 270, cruise: 227,
    ceiling: 21300, reach: 1750,
    armour: 8,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: { crew: [8, 0.5], engine: [6, 0.3], body: [5, 0.2] },
    seal: 0.6,
    armourNote: "Pilot's seat and back plates, plate round the radiators; self-sealing tanks",
    engines: '2 × Jumo 211F, 1,340 hp',
    payload: 4400,
    load: '2 × LT F5b torpedoes, or 8 × SC 250',
    turrets: 1,
    stations: 'Dorsal',
    // Every gun position aboard, powered or not, in the order the model
    // builds them -- the simulation fights each one, and each can be shot out.
    posts: ['dorsal', 'nose', 'gondola'],
    // Where each one is on her, [up, forward] in metres off her middle and
    // her centreline, as the owner's model has them (build/heavy-source.mjs).
    postAt: [[1.07, 1.65], [-0.13, 8.05], [-1.19, -0.65]],
    // Where her bombs hang in her bay, [up, forward] in metres in the frame
    // she is drawn in (her model's): what she drops leaves from there.
    bayAt: [1.70, 3.93],
    guns: 6,
    calibre: '20 mm MG FF, 7.92 mm MG 15',
    arcs: 'Dorsal 200°, nose 80°, gondola 70°',
    blurb: 'A glazed nose with no step, and a torpedo under each wing.',
  },

  // The maid of all work: bomber, dive bomber, night fighter and everything
  // between. Fast enough that the early marks outran the fighters sent up to
  // stop them, and the only machine here with dive brakes under the wing.
  junkers: {
    name: 'Ju 88',
    fullName: 'Junkers Ju 88 A-4',
    role: 'Fast medium bomber',
    nation: 'luftwaffe',
    crew: 4,
    span: 20.08, length: 14.36,
    weight: 14.0, empty: 8.6,
    speed: 317, cruise: 248,
    ceiling: 27900, reach: 1430,
    armour: 8,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: { crew: [8, 0.5], body: [5, 0.2] },
    seal: 0.6,
    armourNote: "Crew plates in the cabin; self-sealing tanks",
    engines: '2 × Jumo 211J, 1,420 hp',
    payload: 6600,
    load: '4 × SC 500 under the wing, 28 × SC 50 within',
    turrets: 0,
    stations: 'Flexible mountings only',
    // Every gun position aboard, powered or not, in the order the model
    // builds them -- the simulation fights each one, and each can be shot out.
    posts: ['dorsal', 'gondola'],
    // Where each one is on her, [up, forward] in metres off her middle and
    // her centreline, as the owner's model has them (build/heavy-source.mjs).
    postAt: [[0.80, 4.45], [-0.84, 4.12]],
    // Where her bombs hang in her bay, [up, forward] in metres in the frame
    // she is drawn in (her model's): what she drops leaves from there.
    bayAt: [1.74, 2.10],
    guns: 5,
    calibre: '13 mm MG 131, 7.92 mm MG 81',
    arcs: 'Dorsal 110°, gondola 70° — hand-held',
    blurb: 'Fast enough that the fighters sent up could not catch her.',
  },

  // The escort fighter: the P-51D, the aeroplane that took the bombers all
  // the way to Berlin and back. Two seventy-five-gallon drop tanks under her
  // wings and a Packard-built Merlin, six fifties in her wings, and a pilot
  // whose orders were to stay with the bombers. She is called on as a flight
  // of three, and she goes for whatever of theirs is in the air near her
  // heavies before anything else (see escortFoe in the simulation). With
  // nothing of theirs aloft and no heavies to look after, she strafes.
  p51: {
    name: 'P-51D Mustang',
    fullName: 'North American P-51D-20-NA Mustang',
    role: 'Long-range escort fighter',
    nation: 'usaaf',
    era: 'escort',
    escort: true,
    crew: 1,
    span: 11.28, length: 9.83,
    weight: 5.49, empty: 3.47,
    speed: 437, cruise: 362,
    ceiling: 41900, reach: 1650,
    armour: 11,
    plates: { crew: [11, 0.5], engine: [6, 0.15] },
    seal: 0.65,
    armourNote: 'Seat and head plate; self-sealing tanks',
    engines: '1 × Packard V-1650-7 Merlin, 1,490 hp',
    payload: 0,
    load: '6 × .50 in M2 Browning in the wings, 1,880 rounds; 2 × 75 gal drop tanks',
    // Every gun forward, harmonised on one point: on aircraft first (`dp`),
    // and a strafing pass on whatever else is there when the sky is clear.
    cannon: { bore: 12.7, guns: 6, passes: 6, hurt: 260, air: 170, dp: 1 },
    tough: 0.35,
    flight: 3,
    turrets: 0,
    stations: 'None',
    posts: [],
    postAt: [],
    guns: 6,
    calibre: '.50 in Browning M2',
    arcs: 'Fixed, forward',
    blurb: 'Six fifties, two drop tanks, and orders to stay with the bombers.',
  },

  // The jet age's, and the only one here still in service: the BUFF, flying
  // since 1955 and to be flying until 2050. She does not go over the target
  // at all. She stands off outside the defences and lets go of cruise
  // missiles -- twenty AGM-86Bs with W80-1 thermonuclear warheads, eight on
  // the rotary launcher in her bay and twelve on her wing pylons, the most
  // nuclear-armed cruise missiles she is rated to carry -- and each one flies
  // itself in to whatever it was sent at, ship, gun, ground or aeroplane.
  // She goes alone: twenty of those is enough for one aeroplane.
  stratofortress: {
    name: 'B-52H Stratofortress',
    fullName: 'Boeing B-52H Stratofortress',
    role: 'Strategic heavy bomber',
    nation: 'usaf',
    era: 'modern',
    crew: 5,
    span: 56.39, length: 48.50,
    weight: 220.0, empty: 83.3,
    speed: 650, cruise: 525,
    ceiling: 50000, reach: 8800,
    armour: 0,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: null,
    seal: 0.15,
    armourNote: "None: a jet's wet wing full of fuel",
    engines: '8 × Pratt & Whitney TF33-P-3/103, 17,000 lbf',
    // Her bay full of iron bombs, as she carried them over Vietnam and the
    // Gulf: twenty-seven 750 lb M117s on the clips in her bay, laid as a
    // stick out of her doors like every other heavy's.
    payload: 20250,
    load: '27 × 750 lb M117 in the bay',
    // A machine her size takes a great deal more stopping than a Fortress.
    tough: 2.5,
    turrets: 0,
    stations: 'None — tail guns removed 1991',
    // No gun position aboard: what she has instead is her electronic
    // countermeasures, her chaff and her flares, and her distance.
    posts: [],
    postAt: [],
    // Where her bombs hang in her bay, [up, forward] in metres off her middle
    // (build/b52-source.mjs `BAY`): what she drops leaves from there.
    bayAt: [-1.4, 1.2],
    guns: 0,
    calibre: 'None',
    arcs: 'None',
    blurb: 'Twenty-seven 750 lb bombs a machine, three machines to a cell: the whole target goes at once.',
  },

  // The Premium store's two jets (Premium Equipment, Aircraft). Neither drops
  // anything: they come on to the battle the way a heavy squadron does, a
  // Kette of three at her height, and then go down on their target in a
  // shallow dive with every gun going, pull out over her and climb away to
  // come round again (stepJet in the simulation).
  //
  // The A-1a Schwalbe: the first jet fighter in service, and the four MK 108s
  // in her nose -- a hundred and fifty pounds of thirty-millimetre mine shell
  // a second -- are what she was built round. Three hits brought down a
  // Fortress.
  me262: {
    name: 'Me 262 A-1a',
    fullName: 'Messerschmitt Me 262 A-1a Schwalbe',
    role: 'Jet fighter',
    nation: 'luftwaffe',
    era: 'premium',
    crew: 1,
    span: 12.65, length: 10.60,
    weight: 6.4, empty: 3.8,
    speed: 541, cruise: 460,
    ceiling: 37565, reach: 650,
    armour: 15,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: { crew: [15, 0.6], tanks: [4, 0.4] },
    seal: 0.5,
    armourNote: "15 mm seat and head plate, 90 mm glass ahead, plate over the forward tank",
    engines: '2 × Jumo 004B turbojets, 1,980 lbf',
    payload: 0,
    load: '4 × 30 mm MK 108 in the nose',
    // `dp`: the MK 108 was a bomber-killer first; she goes for aircraft as
    // readily as for ships, and can be ordered onto either off the plot.
    cannon: { bore: 30, guns: 4, passes: 4, hurt: 1500, air: 260, dp: 1 },
    tough: 0.55,
    turrets: 0,
    stations: 'None',
    posts: [],
    postAt: [],
    guns: 4,
    calibre: '30 mm MK 108',
    arcs: 'Fixed, forward',
    blurb: 'Four thirty-millimetre cannon, and nothing in the sky to catch her.',
  },

  // The A-1a/U4, the Pulkzerstörer: two of them were built, each with a
  // Mauser MK 214 -- a fifty-millimetre anti-tank gun -- through her nose in
  // place of the four MK 108s, its barrel standing two metres out in front of
  // her. Built to break up bomber boxes from out of their guns' reach; here a
  // fifty-millimetre round goes into a ship.
  me262u4: {
    name: 'Me 262 A-1a/U4',
    fullName: 'Messerschmitt Me 262 A-1a/U4 Pulkzerstörer',
    role: 'Heavy-gun jet fighter',
    nation: 'luftwaffe',
    era: 'premium',
    crew: 1,
    span: 12.65, length: 12.60,
    weight: 7.0, empty: 4.2,
    speed: 520, cruise: 450,
    ceiling: 36000, reach: 600,
    armour: 15,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: { crew: [15, 0.6], tanks: [4, 0.4] },
    seal: 0.5,
    armourNote: "15 mm seat and head plate, 90 mm glass ahead, plate over the forward tank",
    engines: '2 × Jumo 004B turbojets, 1,980 lbf',
    payload: 0,
    load: '1 × 50 mm MK 214A in the nose',
    cannon: { bore: 50, guns: 1, passes: 4, hurt: 1700, air: 320, pen: 1, dp: 1 },
    tough: 0.6,
    turrets: 0,
    stations: 'None',
    posts: [],
    postAt: [],
    guns: 1,
    calibre: '50 mm MK 214A',
    arcs: 'Fixed, forward',
    blurb: 'A fifty-millimetre anti-tank gun, two metres out in front of her nose.',
  },

  // The Thunderbolt II -- the Warthog -- built round her gun: the GAU-8/A
  // Avenger, seven barrels of thirty-millimetre that fire seventy rounds a
  // second, with the airframe put round it afterwards. Her pilot sits in a
  // tub of titanium plate, her controls are doubled and her engines stand
  // apart so one round cannot take both, and she will fly home with half a
  // wing. Eleven pylons, hung for ships and anything ashore: two Mk 84s, two
  // Mk 82s, four Mavericks and two pods of rockets.
  a10: {
    name: 'A-10C Thunderbolt II',
    fullName: 'Fairchild Republic A-10C Thunderbolt II',
    role: 'Close air support and attack',
    nation: 'usaf',
    era: 'premium',
    crew: 1,
    span: 17.53, length: 16.26,
    weight: 20.4, empty: 11.3,
    speed: 439, cruise: 340,
    ceiling: 45000, reach: 800,
    armour: 38,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: { crew: [38, 0.95], engine: [6, 0.3], tanks: [6, 0.5], body: [6, 0.2] },
    seal: 0.9,
    armourNote: "Titanium tub round the pilot, foam-filled self-sealing tanks, doubled controls",
    engines: '2 × GE TF34-GE-100A turbofans, 9,065 lbf',
    payload: 8880,
    load: '30 mm GAU-8/A, 2 × Mk 84, 2 × Mk 82, 4 × AGM-65, 38 × Hydra 70',
    // Dual-purpose: she fires on whatever crosses her nose in the air as
    // well as on what she dives on (`dp`).
    cannon: { bore: 30, guns: 1, barrels: 7, passes: 6, hurt: 2600, air: 420, pen: 1, dp: 1 },
    // A machine's worth, stations listed as the client hangs them: the Mk 84s
    // on the stations by her fuselage go last.
    stores: { bombs: ['mk84', 'mk84', 'mk82', 'mk82'], mav: 4, rkt: 38 },
    tough: 1.35,
    armoured: 0.55,
    turrets: 0,
    stations: 'None',
    posts: [],
    postAt: [],
    guns: 1,
    calibre: '30 mm GAU-8/A Avenger',
    arcs: 'Fixed, forward',
    blurb: 'A seven-barrelled gun with an aeroplane built round it.',
  },

  // A Hercules with a battery down her port side, flown in a slow left-hand
  // orbit with the target in the middle of it so every gun bears on the same
  // spot the whole way round. Two 105 mm M102 howitzers aft and a 30 mm
  // GAU-23/A forward, every one of them laid by her fire control on the
  // sea, the shore or the sky: the howitzers' shells are fused to burst
  // under an aeroplane as well as on a deck. Armour round her crew and her
  // guns, and she flies alone.
  ac130: {
    name: 'AC-130 Gunship',
    fullName: 'Lockheed AC-130 Gunship (2 × 105 mm, 30 mm)',
    role: 'Gunship',
    nation: 'usaf',
    era: 'premium',
    crew: 13,
    span: 40.41, length: 29.79,
    weight: 69.8, empty: 36.4,
    speed: 300, cruise: 300,
    ceiling: 25000, reach: 1300,
    armour: 25,
    // Where her armour is and how much of each part it covers, in mm and as a
    // share (see airframe.js `armourStops`), and how well her tanks seal.
    plates: { crew: [25, 0.75], body: [10, 0.4], engine: [4, 0.2] },
    seal: 0.8,
    armourNote: "Plated flight deck and gun stations; self-sealing tanks",
    engines: '4 × Allison T56-A-15 turboprops, 4,910 shp',
    payload: 0,
    load: '2 × 105 mm M102, 1 × 30 mm GAU-23/A, all to port',
    gunship: {
      // Her orbit: how far out from her target, how high, and how fast.
      orbit: 1300, alt: 1250, speed: 92,
      // Each gun: its bore, how long it takes to serve, a round's effect on
      // a ship (`hurt`) and on an aeroplane (`air`), its muzzle velocity and
      // where its muzzle is on her model: `z` forward of her middle, `out` to
      // port and `y` up, metres, in the frame her model is drawn in.
      guns: [
        { name: '105 mm', bore: 105, reload: 6.5, v: 494, z: -0.66, out: 4.5, y: 1.33, hurt: 1500, pen: 35 },
        { name: '105 mm', bore: 105, reload: 6.5, v: 494, z: -2.38, out: 4.5, y: 1.33, hurt: 1500, pen: 35 },
        { name: '30 mm', bore: 30, reload: 0.3, v: 1080, z: 7.7, out: 2.47, y: 1.06, hurt: 80, pen: 1, air: 55 },
      ],
    },
    flight: 1,
    tough: 2.4,
    armoured: 0.6,
    turrets: 0,
    stations: 'None',
    posts: [],
    postAt: [],
    guns: 3,
    calibre: '105 mm M102, 30 mm GAU-23/A',
    arcs: 'Port side, 30° each way',
    blurb: 'Two howitzers and a cannon, round and round over the target.',
  },
};

/** The bombs an A-10 hangs, by the name her stations give them. */
export const STORE_BOMBS = {
  mk82: { name: 'Mk 82', lb: 500 },
  mk84: { name: 'Mk 84', lb: 2000 },
};

const num = (n) => n.toLocaleString('en-US');

/**
 * What she is, what she weighs and what she will do: the sheet in the lower
 * left of the bomber yard.
 *
 * Weight, speed and armour lead it, because those are the three a commander
 * is actually trading off when he picks one of these over another.
 */
export function airframeSheet(b) {
  return [
    ['Weight', `${b.weight.toFixed(1)} t loaded`],
    ['Speed', `${num(b.speed)} mph`],
    ['Armour', b.armourNote || (b.armour ? `${b.armour} mm crew` : 'None fitted')],
    ['Ceiling', `${num(b.ceiling)} ft`],
    ['Range', `${num(b.reach)} miles`],
    ['Crew', `${b.crew} ${b.crew === 1 ? 'man' : 'men'}`],
    ['Engines', b.engines],
  ];
}

/**
 * What she carries and what she defends herself with: the sheet in the lower
 * right. Payload, then the turrets, then what is in them.
 */
export function payloadSheet(b) {
  if (b.gunship) {
    return [
      ['Payload', 'No bombs'],
      ['Guns', b.load],
      ['Rounds', 'Unlimited'],
      ['Attack', 'Orbits her target, guns to port'],
      ['Air', 'Shells fused to burst on aircraft'],
      ['Targets', 'Ships, guns ashore, aircraft'],
      ['Defence', `${b.armour} mm armour`],
    ];
  }
  if (b.cannon && b.stores) {
    const S = b.stores;
    const lb = S.bombs.reduce((n, k) => n + STORE_BOMBS[k].lb, 0);
    return [
      ['Payload', `${num(b.payload)} lb`],
      ['Gun', `${b.calibre}, ${b.cannon.barrels} barrels`],
      ['Bombs', `${S.bombs.length} (${num(lb)} lb)`],
      ['Missiles', `${S.mav} × AGM-65 Maverick`],
      ['Rockets', `${S.rkt} × Hydra 70 in 2 pods`],
      ['Targets', 'Ships, guns ashore, aircraft'],
      ['Defence', `${b.armour} mm titanium tub`],
    ];
  }
  if (b.escort) {
    return [
      ['Payload', 'No bombs'],
      ['Guns', `${b.guns} × .50 in Browning M2`],
      ['Rounds', '1,880, belted (reloads between belts)'],
      ['Duty', 'Stays with your bombers'],
      ['Attack', 'Enemy aircraft first, then strafes'],
      ['Flights', 'Of three; up to 24 a side'],
      ['Defence', 'Her speed, and her wingman'],
    ];
  }
  if (b.cannon) {
    const c = b.cannon;
    return [
      ['Payload', 'No bombs'],
      ['Guns', b.load],
      ['Rounds', 'Unlimited'],
      ['Attack', 'Dives on her target, guns firing'],
      ['Runs', 'Until she is shot down'],
      ['Targets', 'Ships, guns ashore, aircraft'],
      ['Defence', 'Her speed'],
    ];
  }
  if (b.alcm) {
    return [
      ['Payload', `${num(b.payload)} lb`],
      ['Missiles', `${b.alcm.n} × AGM-86B ALCM`],
      ['Warhead', 'W80-1 thermonuclear, 5 kt each'],
      ['Internal', `${b.alcm.internal} on the rotary launcher`],
      ['External', `${b.alcm.external} on two wing pylons`],
      ['Targets', 'Ships, ground, aircraft'],
      ['Defence', b.stations],
    ];
  }
  return [
    ['Payload', `${num(b.payload)} lb`],
    ['Bomb load', b.load],
    ['Turrets', b.turrets ? `${b.turrets} powered` : 'None'],
    ['Stations', b.stations],
    ['Guns', `${b.guns} barrels`],
    ['Calibre', b.calibre],
    // How far each mounting trains. It is the figure that decides where a
    // fighter attacks from: a Fortress was taken from dead astern because the
    // Cheyenne in her tail had ninety degrees and nothing either side of it.
    ['Arcs', b.arcs],
  ];
}
