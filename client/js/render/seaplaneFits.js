// Where each ship's catapult stands on her own model, for the ships whose
// models drew one -- with its scout sat on it, or bare -- and nothing that
// worked it (see seaplaneFit.js for what each figure means).
//
// Every one of these was found by looking at her: a top view and a side view
// of her waist and her quarterdeck on a metre grid, and a height map of the
// model over it, the girder and the scout on it measured off them. A ship
// whose model has no catapult on it is not here, however many aircraft she
// carried in life.

const PI = Math.PI;

// `deep` on each drawn catapult: how deep its girder is drawn (1 as the
// Kongo's), read once off the room under her rails, stowed and trained out
// (girderDepth in seaplaneFit.js), and kept here so no ship reads it as she
// is built. Read again for a ship whose catapult or deck is changed.

export const SEAPLANE_FITS = {
  // ---------------------------------------------------- the Royal Navy ----
  // The fixed cross-deck D-type abaft her hangars, built into her model (build/ships/repulse.py), a Walrus on it.
  repulse: {
    aero: 'walrus', cross: true, at: [0, 8.02, -27.0], gauge: 2.0, front: 14.5, draw: false,
  },
  // The Tiger's, across her forecastle deck abaft Q turret, built into her model (build/ships/tiger.py): one
  // Walrus on it, as the drawing of her rebuilt has it.
  tiger: {
    aero: 'walrus', cross: true, one: true, at: [0, 8.33, -49.3], gauge: 2.0, front: 13.9, draw: false,
  },
  // The King George V's, built into her model (build/ships/kgv.py) from side to side of her
  // between her funnels, a Walrus out either way along it.
  kgv: {
    aero: 'walrus', cross: true, at: [0, 6.42, -11.3], gauge: 2.0, front: 15, draw: false,
  },
  // The Warspite's across the well abaft her hangar, built into her model (build/ships/warspite.py). One Walrus on it:
  // her boat cranes' jibs stand up where a second one's wings would be.
  warspite: {
    aero: 'walrus', cross: true, one: true, at: [0, 7.81, -20.3], gauge: 2.0, front: 13.7, draw: false,
  },
  // A Leander: the girder on its turntable on her centreline between her
  // funnel and her mainmast, under the crane.
  ajax: {
    deep: 0.959, aero: 'walrus', at: [0, 10.5, -17.3], rest: 0.25, a: 6.3, base: 0, back: -1.2, front: 15.3, out: 1.2,
    cut: [[-1.4, 1.4, 9.4, 11.4, -21.5, -0.5]],
  },

  // ------------------------------------------- the Royal Netherlands Navy ----
  // The De Ruyter's Heinkel, on its turntable amidships abaft her funnel,
  // stowed fore and aft with a Fokker C.XI-W on it. (Her model's own is left
  // off her at build time: it is a piece of the model to itself.)
  deruyter: {
    deep: 0.57, aero: 'cxiw', at: [0, 10.6, 0.7], base: 0, back: -9.5, front: 6.4, a: -1.5, out: 1.2,
  },

  // ---------------------------------------------------- the US Navy ----
  // A Cleveland's quarterdeck: two catapults on their turntables either side
  // of the crane, stowed pointing forward and trained out over her quarters.
  cleveland: {
    deep: 1, aero: 'kingfisher', pair: true, at: [6.18, 8.3, -71.66],
    base: 0.075, out: 1.16, back: -10.6, front: 10.6, a: 1.5,
    // Clear of her quarterdeck (6.4-6.5 m there): cut lower, the deck went too.
    cut: [[3.4, 9.6, 6.8, 13, -84, -60], [-9.6, -3.4, 6.8, 13, -84, -60]],
  },
  // The Fargo's pair on her quarterdeck, either side of her hangar's hatch, each on its
  // turntable abaft the middle of its girder (build/ships/fargo.py): stowed pointing ahead
  // and a little outboard, and trained out over her quarters.
  fargo: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [6.33, 8.15, -72.63], base: 0.044,
    rest: 0, out: 1.0, back: -10.6, front: 9.6, a: -1,
  },
  wichita: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [5.974, 8.04, -72.663], base: 0,
    rest: 0, out: 1.0, back: -10.58, front: 10.58, a: -1,
  },
  // Her two on her quarterdeck's edges, on her model's own turntables, as her sister's
  // (build/ships/montana.py).
  louisiana: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [8.169, 7.83, -126.13], base: 0,
    rest: 0.32, out: 1.1, back: -10.8, front: 10.8, a: -1,
  },

  // Her two on her quarterdeck, either side of her crane, stowed along her sides
  // (build/ships/northcarolina.py).
  northcarolina: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [7.803, 7.47, -90.321], base: 0,
    rest: 0.14, out: 1.1, back: -10.8, front: 10.8, a: -1,
  },
  // The Iowa's pair on her quarterdeck, either side of her crane, each on its turntable
  // halfway along its girder (build/ships/iowa.py): stowed pointing ahead and trained
  // out over her quarters.
  iowa: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [8.626, 7.95, -116.77], base: 0,
    rest: 0, out: 1.1, back: -10.8, front: 10.8, a: -1,
  },
  // The Montana's pair, one on either quarter as her general arrangement lays them: each on
  // its turntable, stowed along her side with its fore end out over her rail
  // (build/ships/montana.py).
  montana: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [8.169, 7.83, -126.13], base: 0,
    rest: 0.32, out: 1.1, back: -10.8, front: 10.8, a: -1,
  },
  // One on her fantail: her plane on it, her two cranes either side.
  tennessee: {
    deep: 0.39, aero: 'kingfisher', at: [0, 8.05, -84], a: -7.4, base: PI, back: -9, front: 11, out: 1.2,
    cut: [[-1.6, 1.6, 5.8, 9.5, -96, -72], [-4.5, 4.5, 6.6, 9.5, -88, -79]],
  },
  // The Brooklyn's pair on her fantail, either side of her crane, each on a
  // turntable halfway along its girder: stowed pointing astern and trained
  // out over her quarters. The model's girders are left off her at build
  // time (build/prepare-brooklyn-hull.mjs).
  brooklyn: {
    deep: 1, aero: 'kingfisher', pair: true, astern: true, at: [6.17, 8.12, -72.59], base: PI,
    rest: 0.02, out: 1.16, back: -10.57, front: 10.57, a: -1,
  },
  // The Massachusetts's pair on her fantail, each turntable at its girder's
  // after end, the girder stowed running forward and a little outboard, as
  // the model lays them, and trained out over her quarter.
  massachusetts: { deep: 0.64, aero: 'kingfisher', pair: true, at: [6.97, 8.85, -93.0], base: 0.207, rest: 0, out: 1.1, back: -2.8, front: 19.1, a: 1.5 },
  // The Baltimore's pair on her quarterdeck, either side of her hangar's hatch, each on
  // its turntable halfway along its girder (build/ships/baltimore.py): stowed pointing
  // ahead and trained out over her quarters.
  baltimore: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [6.52, 8.2, -77.72], base: 0,
    rest: 0, out: 1.0, back: -10.58, front: 10.58, a: -1,
  },
  // The Tillman's pair on her quarterdeck either side abaft Y turret, each on
  // its pedestal halfway along its girder: stowed pointing ahead and trained
  // out over her quarters. The model's girders are left off her at build
  // time (build/prepare-tillman-hull.mjs).
  tillman: {
    deep: 1, aero: 'kingfisher', pair: true, at: [9.2, 8.56, -127.11], base: 0,
    rest: 0, out: 1.0, back: -11.51, front: 11.51, a: -3,
  },
  // Her pair amidships, out by her sides.
  alaska: {
    deep: 0.61, aero: 'kingfisher', pair: true, at: [11.75, 10.4, -2.3], a: -4, base: 0, back: -10.2, front: 10.4, out: 0.9,
    cut: [[8.8, 12, 9.0, 13, -10, 10], [-12, -8.8, 9.0, 13, -10, 10]],
  },
  // On the roof of her hangar between her funnels, trained out to starboard.
  indianapolis: {
    // Hers to port, on her model's own pedestal; to starboard is her crane.
    deep: 0.908, aero: 'kingfisher', at: [7.7, 11.85, 3.14], base: 0, back: -10.5, front: 10.5, a: -2, out: 1.2,
  },
  // Her pair amidships, trained out over either beam.
  pensacola: {
    // A pair, each on the ring of its silo either side between her funnels.
    deep: 0.624, aero: 'kingfisher', pair: true, at: [7.1, 8.41, 7.91], base: 0, back: -10.6, front: 10.5, a: 1.5, out: 1.2,
  },
  // Her one left, to starboard on its silo in her waist: Mare Island had taken
  // the port one off her. The girder is the game's, over the model's own ring.
  neworleans: {
    deep: 0.624, aero: 'kingfisher', at: [-7.13, 10.87, -17.5], base: 0, sgn: -1, back: -10.7, front: 10.6, a: -1, out: 1.2,
  },

  // ---------------------------------------------- the Imperial Navy ----
  // Her girder on her centreline abaft her funnel, the two Jakes on it.
  agano: {
    deep: 0.65, aero: 'jake', at: [0, 10.0, -30], base: 0, back: -10, front: 11, out: 1.3,
    cut: [[-7.5, 7.5, 10.4, 15.5, -41, -12.5], [-1.6, 1.6, 8.9, 10.4, -41, -18]],
  },
  aoba: {
    // On her centreline on its column between her aircraft deck and No.3 (build/ships/aoba.py),
    // stowed pointing ahead and trained out to starboard.
    deep: 0.55, aero: 'jake', at: [0, 10.05, -39.0], base: 0, back: -8.6, front: 10.6, out: 1.2,
  },
  // Hers on her centreline on its column between her after director and her aircraft deck
  // (build/ships/furutaka.py), stowed pointing ahead and trained out to starboard.
  furutaka: {
    deep: 0.55, aero: 'jake', at: [0, 9.45, -27.5], base: 0, back: -8.6, front: 10.6, out: 1.2,
  },
  b65: {
    deep: 0.85, aero: 'jake', at: [0, 9.6, -20], base: PI, back: -9, front: 8, out: -1.2,
    cut: [[-1.6, 2.6, 8.6, 10.4, -29, -10], [-7, 7, 9.6, 14.5, -9.5, 1.5]],
  },
  // The Kongo's: on her centreline between No.3 and No.4, its turntable at
  // its after end, stowed pointing forward and trained out to starboard.
  // The model's girder and its cradles are bare; build/prepare-kongo-hull.mjs
  // leaves them off her, and one is drawn here, a Jake on the car.
  // Hers on her starboard quarter on its column (build/ships/fuso.py), stowed along her deck
  // edge pointing ahead and trained out over her starboard side.
  fuso: {
    deep: 0.55, aero: 'jake', at: [-4.4, 6.10, -90.0], base: -0.27, back: -6.5, front: 9.5, a: -1, out: -1.45,
  },
  kongo: {
    deep: 0.72, aero: 'jake', at: [0, 7.7, -54.5], base: 0, back: -2.5, front: 17.5, out: 1.2,
  },
  // The Yumihari's: the Kongo's catapult, on her centreline on her upper
  // deck (6.2 m, as the Kongo's stands), its fore end stowed a little abaft
  // the foot of her funnel's sloped after face, its turntable at its after
  // end, stowed pointing forward and trained out to starboard. Her after
  // superstructure stands abaft it.
  yumihari: {
    deep: 0.88, aero: 'jake', at: [0, 7.7, -21.5], base: 0, back: -2.5, front: 17.5, out: 1.2,
  },
  // The aircraft cruisers: a catapult either side at the fore end of the
  // aircraft deck, abreast the mainmast, stowed aft and trained out -- far
  // enough out that the two Jakes' wings clear each other.
  // One at either side of her aircraft deck on its column (build/ships/mogami.py), stowed
  // pointing aft and trained out over her side.
  mogami: {
    deep: 0.55, aero: 'jake', pair: true, at: [8.6, 9.55, -26.6], rest: 0, a: 4.3, base: PI, out: -1.2, back: -7.0, front: 11.4,
  },
  // One at either side of her aircraft deck on its column (build/ships/suzuya.py), stowed
  // pointing aft and trained out over her side.
  suzuya: {
    deep: 0.55, aero: 'jake', pair: true, at: [8.6, 9.55, -26.6], rest: 0, a: 4.3, base: PI, out: -1.2, back: -7.0, front: 11.4,
  },
  // One at either side of her aircraft deck on its column (build/ships/tone.py), stowed
  // pointing aft and trained out over her side.
  tone: {
    deep: 0.55, aero: 'jake', pair: true, at: [8.55, 9.55, -38.6], rest: 0, a: 4.3, base: PI, out: -1.2, back: -7.0, front: 11.4,
  },
  // The Shikishima (the class `satsuma`), on the Yamato's model grown: a
  // catapult on each quarter, its turntable on a pedestal at her deck edge,
  // stowed fore and aft with its fore end a touch outboard and trained out
  // over her side to shoot. The model's girders are bare; each is cut away
  // and drawn here, a Jake on its car.
  // Both keep the old drawn girder and car (`legacy`): they are finished and
  // checked as they are (donotredo).
  satsuma: {
    legacy: true, aero: 'jake', pair: true, at: [11, 11.7, -123.4], base: 0, rest: 0.04, out: 0.9, back: -7.2, front: 12.4,
    cut: [[9.6, 13.2, 10.45, 12.6, -131.5, -109.5], [-13.2, -9.6, 10.45, 12.6, -131.5, -109.5]],
  },
  // The Satsuma, the Shikishima lengthened aft: her catapults the same, 12.6 m
  // further aft in her and out at her broader deck edge.
  satsuma2: {
    legacy: true, aero: 'jake', pair: true, at: [11.56, 11.92, -136], base: 0, rest: 0.04, out: 0.9, back: -7.2, front: 12.4,
    cut: [[10.09, 13.88, 10.65, 12.84, -144.1, -122.1], [-13.88, -10.09, 10.65, 12.84, -144.1, -122.1]],
  },
  // Her great catapult on its column along her quarterdeck, and the scout on it (build/ships/oyodo.py).
  oyodo: {
    deep: 0.64, aero: 'jake', at: [0, 8.30, -72], base: 0, back: -21, front: 21, out: 1.2,
  },
  // One at either side of her aircraft deck on its column (build/ships/yodo.py), stowed
  // pointing aft and trained out over her side.
  yodo: {
    deep: 0.55, aero: 'jake', pair: true, at: [9.55, 9.55, -35.6], rest: 0, a: 4.3, base: PI, out: -1.2, back: -7.0, front: 11.4,
  },

  // ----------------------------------------------------- the others ----
  // The Trento's laid along her forecastle before her turrets, her scout thrown off over her bow
  // (build/ships/trento.py draws the girder).
  trento: { aero: 'ro43', at: [0, 7.00, 65.4], base: 0, back: -6.0, front: 6.0, a: 0.5, gauge: 1.24, draw: false },
  // The Roma's on its turntable on the middle of her quarterdeck (build/ships/roma.py), stowed
  // pointing ahead and trained out over her side.
  roma: {
    deep: 0.55, aero: 'ro43', at: [0, 6.75, -105.4], base: 0, back: -9.6, front: 11.2, a: -1, out: 1.2,
  },
  // Fixed along her quarterdeck abaft Y on its trestles (build/ships/morosini.py), pointing aft.
  morosini: {
    deep: 0.55, aero: 'ro43', at: [0, 7.45, -90.5], base: PI, back: -9.6, front: 11.2, a: -5.5,
  },
  // The Cesare Borgia's on its turntable on her quarterdeck (build/ships/borgia.py), stowed
  // pointing ahead and trained out over her side.
  borgia: {
    deep: 0.55, aero: 'ro43', at: [0, 6.90, -87], base: 0, back: -9.6, front: 11.2, a: -1, out: 1.2,
  },
  dunkerque: {
    deep: 1, aero: 'loire', at: [0, 9.6, -91], base: PI, back: -11.5, front: 11.5, out: 1.0,
    cut: [[-2, 2, 8.4, 10.8, -104, -78]],
  },
  // Hers along her port side on its column abreast her funnel (build/ships/algerie.py),
  // stowed pointing ahead and trained out over her port bow.
  algerie: {
    deep: 0.55, aero: 'loire', at: [7.95, 10.82, 8.6], base: 0, back: -8.3, front: 11.1, a: -1, out: 1.2,
  },
  lorraine: {
    deep: 0.83, aero: 'loire', at: [0, 6.0, -68], base: PI, back: -3, front: 11, out: 0.9,
    cut: [[-4.6, 4.2, 5.0, 8.5, -71, -58]],
  },
  kirov: {
    deep: 1, aero: 'kor1', at: [0, 10.6, -1], base: 0, back: -9.5, front: 9.5, out: 1.2,
    cut: [[-1.4, 1.4, 9.9, 13, -11, 10]],
  },
  // Her catapult on its turntable abaft her funnel, stowed over her port
  // bow and trained out to eighty-one degrees off it to shoot. The model's
  // own is left off her at build time (build/prepare-scheer-hull.mjs).
  scheer: {
    deep: 0.71, aero: 'arado', at: [-0.13, 11.167, -13.696], base: 0.8901, out: 0.53, back: -6.269, front: 7.341, a: 1.2,
  },
  // Her sister the Graf Spee's, off the same model.
  spee: {
    deep: 0.71, aero: 'arado', at: [-0.13, 11.167, -13.696], base: 0.8901, out: 0.53, back: -6.269, front: 7.341, a: 1.2,
  },
  // Her fixed double catapult athwart her abaft her funnel, from side to side of her,
  // built into her model (build/ships/bismarck.py), throwing an Arado off either beam: her
  // two stand on it tail to tail.
  bismarck: {
    aero: 'arado', cross: true, at: [0, 9.25, -7.4], gauge: 1.9, front: 17, a: 6.75, draw: false,
  },
  // Her sister's is the same, with four aboard.
  tirpitz: {
    aero: 'arado', cross: true, at: [0, 9.25, -7.4], gauge: 1.9, front: 17, a: 6.75, draw: false,
  },
  // The Aki's pair on her flight deck abaft her lift, one either side of her
  // centreline: her model carries no catapult (the lattice girders along her
  // deck edges are her aircraft cranes, stowed flat), so both are drawn here,
  // each on a pedestal off her planking, stowed pointing ahead and trained out
  // over her beam to throw her Suisei off forward and outboard, clear of her
  // upperworks and of the aircraft parked forward of them.
  aki: {
    deep: 0.8, aero: 'suisei', pair: true, at: [7, null, -104], lift: 1.3, base: 0,
    rest: 0, out: 1.0, back: -3, front: 17,
  },
  // A cross-deck catapult between her funnels, bare.
  // Her own girder across her waist abaft her funnel (build/ships/hannover.py), one Arado to each beam.
  hannover: { aero: 'arado', cross: true, at: [0, 12.45, -16], gauge: 1.2, a: 6.35, front: 10.8, draw: false },
  // ---- fitted in the scan of December 2026: ships whose models drew a
  // catapult (some with a scout fixed to it) that did nothing, and those that
  // flew scouts with none to be seen. Each was measured off the model's own
  // girder and turntable (build/catapult-clear.mjs, LIST).
  // The cross-deck D-type between her funnels, as the King George V's.
  // The Lion's, the King George V's again, built into her model (build/ships/lion.py).
  lion: { aero: 'walrus', cross: true, at: [0, 7.62, -14.9], gauge: 2.0, front: 15.4, draw: false },
  // Built into her model (build/ships/fiji.py) from side to side of her between her funnels.
  fiji: { aero: 'walrus', cross: true, at: [0, 7.65, 2.06], gauge: 1.6, front: 10.2, a: 6.7, draw: false },
  // Flush across her quarterdeck, between her after deckhouses.
  // The N3's on the roof of X turret, as the Nelsons carried theirs, a Walrus on it: it goes round with
  // the turret and is swung out abeam to shoot.
  n3: { aero: 'walrus', on: 2, at: [0, 11.63, -18.6], base: PI, sgn: 1, out: 1.5, back: -7.0, front: 9.6, a: -1.8 },
  // One on her centreline on the fantail, her scout stowed facing her guns (build/ships/nevada.py).
  nevada: { deep: 0.45, aero: 'kingfisher', at: [0, 6.94, -71.933], base: 0, rest: 0, out: 1.45, back: -10.4, front: 9.0, a: -3 },
  // The Standards' one on the fantail, stowed cornerwise across her.
  pennsylvania: { deep: 0.827, aero: 'kingfisher', at: [0, 6.81, -75], base: 2.356, sgn: -1, out: 0.6, back: -10.4, front: 10.4, a: -5.2 },
  maryland: { deep: 0.624, aero: 'kingfisher', at: [0, 6.02, -78.46], base: 2.434, sgn: -1, out: 0.6, back: -8.6, front: 8.6, a: -3.6 },
  newmexico: { deep: 0.69, aero: 'kingfisher', at: [0, 6.49, -78.7], base: -2.265, out: 0.5, back: -9.4, front: 8.6, a: -5.3 },
  // On the roof of No.3 turret: it goes round with the turret, and is swung
  // out abeam to shoot, whichever way her guns lie.
  texas: { deep: 0.55, aero: 'kingfisher', on: 2, at: [-1.65, 10.86, -20.8], base: 0.155, sgn: -1, out: 1.5, back: -8.2, front: 8.2, a: -4.6 },
  // On her port quarter; the ring to starboard never had its girder. Her scout is
  // the Walrus, as the Argentine Navy's cruisers flew.
  // On her turntable on her port quarter (build/ships/sanmartin.py), stowed pointing ahead.
  sanmartin: { deep: 0.55, aero: 'walrus', at: [6.31, 8.49, -78.00], base: 0.041, rest: 0, out: 1.1, back: -9.8, front: 9.6, a: -1.5 },
  desmoines: { deep: 0.851, aero: 'kingfisher', pair: true, at: [7.18, 9.82, -85.2], base: 0, out: 1.1, back: -10.5, front: 10.4, a: -2 },
  // On her model's own turntables, toed in as her design sheet draws them (build/ships/puertorico.py).
  puertorico: { deep: 0.55, aero: 'kingfisher', pair: true, at: [7.132, 7.76, -116.92], base: 0, rest: 0.23, out: 1.1, back: -7.1, front: 10.8, a: -1 },
  // On her starboard quarter abreast No.6's guns, lying out along her deck edge.
  ise: { deep: 1, aero: 'jake', at: [-4.33, 7.03, -86.9], base: -0.166, sgn: -1, out: 1.2, back: -7.3, front: 12.1, a: -3.5 },
  owari: { deep: 1, aero: 'jake', at: [-4.33, 7.03, -86.9], base: -0.166, sgn: -1, out: 1.2, back: -7.3, front: 12.1, a: -3.5 },
  // Athwart her on the after deckhouse, thrown off to starboard.
  mutsu: { deep: 0.55, aero: 'jake', at: [5.5, 9.90, -36.97], base: 0, out: 1.45, back: -5.6, front: 10.4, a: -1 },
  // Hers to port between her after tower and No.3, on its column (build/ships/nagato.py), stowed
  // pointing ahead and trained out over her port beam.
  nagato: { deep: 0.55, aero: 'jake', at: [5.5, 9.90, -32.4], base: 0, out: 1.45, back: -5.6, front: 10.4, a: -1 },
  // On the turntable on her hangar's roof (build/ships/scharnhorst.py).
  scharnhorst: { deep: 0.55, aero: 'arado', at: [0, 15.25, -28.5], base: 0, out: 1.45, back: -7.0, front: 7.4, a: 0.5 },
  frithjof: { deep: 0.72, aero: 'arado', at: [0, 15.8, -29.3], base: 0, out: 1.45, back: -6.5, front: 7.2, a: 0.5 },
  beowulf: { deep: 0.87, aero: 'arado', at: [1.2, 13.79, -14.25], base: 0, out: 1.45, back: -7.4, front: 6.95, a: -3 },
  hipper: { deep: 0.993, aero: 'arado', at: [0, 14.5, -9], base: 0, out: 1.45, back: -6.4, front: 7.05, a: 0 },
  // Flush across her between her funnels, under the boat deck's bridge.
  hagen: { aero: 'arado', cross: true, at: [0, 6.17, -17.93], gauge: 1.29, front: 11.7, a: 6.9, high: 0.6, draw: false },
  hildebrand: { aero: 'arado', cross: true, at: [0, 4.38, -10.13], gauge: 1.2, front: 11.7, a: 6.9, high: 0.25, draw: false },
  // On her turntable abaft Dora, where the design of 1939 has it (build/ships/kurfurst.py): athwart her, trained out to shoot.
  kurfurst: { deep: 0.55, aero: 'arado', at: [0, 8.40, -109], base: PI / 2, out: 0.2, back: -7.0, front: 7.4, a: 0.5 },
  // On the turntable on its house between her funnels (build/ships/sevastopol.py).
  sevastopol: { deep: 0.8, aero: 'kor1', at: [0, 12.25, -10.9], base: 0, out: 1.3, back: -10, front: 10, a: -4.5 },
  // Either side of her hangar deck, each on a turntable at its after end.
  napoli: { deep: 1, aero: 'ro43', pair: true, at: [5.13, 7.23, -11.94], base: 0, rest: 0.14, out: 1.2, back: -1.2, front: 18.4, a: 7 },
  // Her catapults went at her refit and her model has none: one drawn athwart
  // her quarterdeck, forward of her Bofors.
  richelieu: { deep: 0.986, aero: 'loire', at: [0, null, -91.6], lift: 1.42, base: PI / 2, back: -9.5, front: 10, a: -4 },
  // A pair on sponsons at her deck edge, abreast her catapult deck.
  // One at either side of her aircraft deck on its column out over her side (build/ships/takao.py),
  // stowed fore and aft and trained out over her side.
  takao: {
    deep: 0.55, aero: 'jake', pair: true, at: [9.05, 9.55, -24.9], rest: 0, a: 4.3, base: 0, out: 1.2, back: -7.0, front: 11.4,
  },
  maya: {
    deep: 0.55, aero: 'jake', pair: true, at: [9.05, 9.55, -24.9], rest: 0, a: 4.3, base: 0, out: 1.2, back: -7.0, front: 11.4,
  },
  // On her sponsons either side forward of her flight deck, a Suisei on each.
  hyuga: { deep: 1, aero: 'suisei', pair: true, at: [13.2, 11.4, -32], base: 0, out: 1.0, back: -8.8, front: 16.4, a: -1 },
  // Hers on their columns at either edge of her aircraft deck (build/ships/musashi.py),
  // stowed along the edge and pointing aft.
  musashi: {
    deep: 0.93, aero: 'jake', pair: true, astern: true, at: [10.6, 11, -106.4], base: -2.96, out: 0.8, back: -6.6, front: 12.2, a: -2,
  },
  // The Yamato's the same (donotredo: her model is as it was; only the
  // catapult is worked, as the Shikishima's and the Satsuma's are).
  yamato: { deep: 0.91, aero: 'jake', pair: true, at: [10.35, 11.45, -114.5], base: 0.08, out: 0.9, back: -8.1, front: 11.3, a: -4 },
};
