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
    aero: 'walrus', cross: true, at: [0, 8.02, -27.08], gauge: 2.0, front: 14.5, draw: false,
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
    aero: 'walrus', cross: true, one: true, at: [0, 7.81, -20.8], gauge: 1.7, front: 13.7, draw: false,
  },

  // The Ajax's on its drum on her middle line between her funnel and her crane (build/ships/ajax.py), stowed
  // fore and aft and trained out over her side.
  ajax: {
    deep: 0.55, aero: 'walrus', at: [0, 9.42, -10.6], base: 0, back: -8, front: 8.6, a: 2.2, out: 1.2,
  },
  // ------------------------------------------- the Royal Netherlands Navy ----
  // The De Ruyter's Heinkel, on its turntable amidships abaft her funnel,
  // stowed fore and aft with a Fokker C.XI-W on it. (Her model's own is left
  // off her at build time: it is a piece of the model to itself.)
  deruyter: {
    deep: 0.57, aero: 'cxiw', at: [0, 10.6, 0.7], base: 0, back: -9.5, front: 6.4, a: -1.5, out: 1.2,
  },

  cleveland: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [6.33, 8.15, -72.63], base: 0.044,
    rest: 0, out: 1.0, back: -10.6, front: 9.6, a: -1,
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
  tennessee: { deep: 0.55, aero: 'kingfisher', at: [0, 7.1, -79.8], base: 2.434, sgn: -1, out: 0.6, back: -8.6, front: 8.6, a: -1 },
  brooklyn: {
    deep: 0.55, aero: 'kingfisher', pair: true, astern: true, at: [5.974, 8.04, -72.663], base: PI,
    rest: 0.02, out: 1.0, back: -10.58, front: 10.58, a: -1,
  },
  // Hers on her quarterdeck either side of her crane, each turntable at its girder's after end, the girder stowed running
  // forward and a little outboard, and trained out over her quarter (build/ships/massachusetts.py).
  massachusetts: { deep: 0.64, aero: 'kingfisher', pair: true, at: [6.97, 8.5, -93.0], base: 0.207, rest: 0, out: 1.1, back: -2.8, front: 19.1, a: 1.5 },
  // The Baltimore's pair on her quarterdeck, either side of her hangar's hatch, each on
  // its turntable halfway along its girder (build/ships/baltimore.py): stowed pointing
  // ahead and trained out over her quarters.
  baltimore: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [6.52, 8.2, -77.72], base: 0,
    rest: 0, out: 1.0, back: -10.58, front: 10.58, a: -1,
  },
  tillman: { deep: 0.64, aero: 'kingfisher', pair: true, at: [9.2, 7.95, -127.1], base: 0, rest: 0, out: 1.1, back: -11.5, front: 11.5, a: -3 },
  // The Alaska's pair amidships, each on its tower abreast the space between her hangars and her funnel
  // (build/ships/alaska.py): stowed pointing ahead and trained out over her side.
  alaska: { deep: 0.61, aero: 'kingfisher', pair: true, at: [11.55, 10.95, -2.3], a: -4, base: 0, back: -9.6, front: 11.0, out: 0.9 },
  indianapolis: {
    // Her one left, on its tower in her well to port.
    deep: 0.55, aero: 'kingfisher', at: [7.7, 12.33, 3.14], base: 0, back: -10.5, front: 10.5, a: -1, out: 1.2,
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

  // Hers on its column abaft her aircraft deck (build/ships/agano.py), stowed pointing ahead over the deck's end.
  agano: { deep: 0.65, aero: 'jake', at: [0, 10.33, -31.9], base: 0, back: -8.4, front: 11, out: 1.3 },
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
  // Hers on its drum between her boats (build/ships/b65_up.py), stowed pointing aft, trained out to starboard.
  b65: { deep: 0.55, aero: 'jake', at: [0, 11.75, -21.9], base: PI, back: -7.6, front: 9.6, a: -1, out: 1.2 },
  // Hers on her starboard quarter on its column (build/ships/fuso.py), stowed along her deck
  // edge pointing ahead and trained out over her starboard side.
  fuso: {
    deep: 0.55, aero: 'jake', at: [-4.4, 6.10, -90.0], base: -0.27, back: -6.5, front: 9.5, a: -1, out: -1.45,
  },
  // On the raised deck between her after turrets, on its column (build/ships/kongo.py), stowed
  // pointing ahead and trained out over her beam.
  kongo: { deep: 0.55, aero: 'jake', at: [0, 9.30, -48.6], base: 0, out: 1.45, back: -5.6, front: 10.4, a: -1 },
  // One on its column at either edge of her aeroplane deck (build/ships/yumihari.py), stowed along
  // her side and trained out over her beam.
  yumihari: { deep: 0.55, aero: 'jake', pair: true, at: [13.9, 8.9, -26.4], base: 0, out: 1.3, back: -7.6, front: 13.4, a: -1 },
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
  // The Littorio's on its turntable right aft on her quarterdeck, its long end on the curved rail (build/ships/roma.py),
  // stowed pointing ahead and trained out over her side, as the owner's picture of her stern has it.
  roma: {
    deep: 0.55, aero: 'ro43', at: [0, 6.75, -111.2], base: 0, back: -2.8, front: 21.0, a: 6.4, out: 1.2,
  },
  // On its pivot right aft on her quarterdeck, its long end on the curved rail (build/ships/morosini_up.py), stowed
  // pointing ahead to her hangar and trained out over her port side, clear of her crane's jib.
  morosini: {
    deep: 0.55, aero: 'ro43', at: [0, 5.3, -95], base: 0, back: -2.9, front: 14.3, a: 5.5, out: 1.2,
  },
  // The Cesare Borgia's on its turntable on her quarterdeck (build/ships/borgia.py), stowed
  // pointing ahead and trained out over her side.
  borgia: {
    deep: 0.55, aero: 'ro43', at: [0, 6.90, -87], base: 0, back: -9.6, front: 11.2, a: -1, out: 1.2,
  },
  // Her own girder on its drum on her quarterdeck (build/ships/dunkerque_up.py), stowed pointing
  // ahead with her scout at its after end and trained out over her side.
  dunkerque: {
    aero: 'loire', at: [0.05, 10.8, -95], base: 0, back: -8.4, front: 13.8, a: -4.4, out: 1.2, gauge: 1.7, draw: false,
    own: [[-1.95, 2.05, 8.68, 11.1, -104.1, -80.4]],
  },
  // Hers along her port side on its column abreast her funnel (build/ships/algerie.py),
  // stowed pointing ahead and trained out over her port bow.
  algerie: {
    deep: 0.55, aero: 'loire', at: [7.95, 10.82, 8.6], base: 0, back: -8.3, front: 11.1, a: -1, out: 1.2,
  },
  // Her own girder on its drum on her quarterdeck (build/ships/lorraine.py), stowed pointing ahead
  // with her scout at its after end and trained out over her side.
  lorraine: {
    aero: 'loire', at: [0, 9.35, -112.5], base: 0, back: -5.0, front: 9.0, a: -2.4, out: 1.2, gauge: 1.22, draw: false,
    own: [[-1.4, 1.4, 7.79, 9.60, -118.9, -102.0]],
  },
  // On her turntable abaft her funnel (build/ships/panzer.py), stowed over her port bow and trained out over
  // her port side to shoot.
  scheer: {
    deep: 0.55, aero: 'arado', at: [0, 11.5, -13.5], base: 0.95, out: 0.47, back: -7.0, front: 7.4, a: 1.2,
  },
  // On her turntable abaft her funnel (build/ships/panzer.py), stowed over her port bow and trained out over
  // her port side to shoot.
  spee: {
    deep: 0.55, aero: 'arado', at: [0, 11.5, -13.5], base: 0.95, out: 0.47, back: -7.0, front: 7.4, a: 1.2,
  },
  // Her fixed double catapult athwart her abaft her funnel, from side to side of her,
  // built into her model (build/ships/bismarck41.py), throwing an Arado off either beam: her
  // two stand on it tail to tail.
  bismarck: {
    aero: 'arado', cross: true, at: [0, 9.5, -10], gauge: 1.9, front: 17, a: 6.75, draw: false,
  },
  // Her sister's is the same, with four aboard.
  tirpitz: {
    aero: 'arado', cross: true, at: [0, 9.5, -10], gauge: 1.9, front: 17, a: 6.75, draw: false,
  },
  // Hers on their columns at the fore end of her flight deck (build/ships/aki.py).
  aki: { deep: 0.7, aero: 'suisei', pair: true, at: [17.2, 18.4, -49.6], base: 0, out: 1.0, back: -6.0, front: 15.0, a: -1 },
  // A cross-deck catapult between her funnels, bare.
  // Her own girder across her waist abaft her funnel (build/ships/hannover.py), one Arado to each beam.
  hannover: { aero: 'arado', cross: true, at: [0, 12.45, -16], gauge: 1.2, a: 6.35, front: 10.8, draw: false },
  // ---- fitted in the scan of December 2026: ships whose models drew a
  // catapult (some with a scout fixed to it) that did nothing, and those that
  // flew scouts with none to be seen. Each was measured off the model's own
  // girder and turntable (build/catapult-clear.mjs, LIST).
  // The cross-deck D-type between her funnels, as the King George V's.
  // The Lion's, the King George V's again, built into her model (build/ships/lion.py).
  lion: { aero: 'walrus', cross: true, at: [0, 7.62, -13.45], gauge: 1.3, front: 15.0, draw: false },
  // Built into her model (build/ships/fiji.py) from side to side of her between her funnels.
  fiji: { aero: 'walrus', cross: true, at: [0, 7.65, 2.06], gauge: 1.6, front: 10.2, a: 6.7, draw: false },
  // Flush across her quarterdeck, between her after deckhouses.
  // The N3's on the roof of X turret, as the Nelsons carried theirs, a Walrus on it: it goes round with
  // the turret and is swung out abeam to shoot.
  n3: { aero: 'walrus', on: 2, at: [0, 11.63, -18.6], base: PI, sgn: 1, out: 1.5, back: -7.0, front: 9.6, a: -1.8 },
  // One on her centreline on the fantail, her scout stowed facing her guns (build/ships/nevada.py).
  nevada: { deep: 0.45, aero: 'kingfisher', at: [0, 6.94, -71.933], base: 0, rest: 0, out: 1.45, back: -10.4, front: 9.0, a: -3 },
  pennsylvania: { deep: 0.55, aero: 'kingfisher', at: [0, 6.95, -75], base: 2.434, sgn: -1, out: 0.6, back: -8.6, front: 8.6, a: -1 },
  maryland: { deep: 0.55, aero: 'kingfisher', at: [0, 6.75, -78.46], base: 2.434, sgn: -1, out: 0.6, back: -8.6, front: 8.6, a: -1 },
  newmexico: { deep: 0.55, aero: 'kingfisher', at: [0, 7.15, -78.7], base: 2.434, sgn: -1, out: 0.6, back: -8.6, front: 8.6, a: -1 },
  texas: { deep: 0.5, aero: 'kingfisher', on: 2, at: [-1.65, 11.25, -20.37], base: 0, sgn: -1, out: 1.5, back: -8.2, front: 8.2, a: -4.6 },
  // On her port quarter; the ring to starboard never had its girder. Her scout is
  // the Walrus, as the Argentine Navy's cruisers flew.
  // On her turntable on her port quarter (build/ships/sanmartin.py), stowed pointing ahead.
  sanmartin: { deep: 0.55, aero: 'walrus', at: [6.31, 8.49, -78.00], base: 0.041, rest: 0, out: 1.1, back: -9.8, front: 9.6, a: -1.5 },
  desmoines: {
    deep: 0.55, aero: 'kingfisher', pair: true, at: [7.18, 9.4, -85.2], base: 0,
    rest: 0, out: 1.0, back: -10.5, front: 10.4, a: -1,
  },
  // On her model's own turntables, toed in as her design sheet draws them (build/ships/puertorico.py).
  puertorico: { deep: 0.55, aero: 'kingfisher', pair: true, at: [7.132, 7.76, -116.92], base: 0, rest: 0.23, out: 1.1, back: -7.1, front: 10.8, a: -1 },
  // Hers on her starboard quarter on its column (build/ships/ise.py), as the Fuso's.
  ise: { deep: 0.55, aero: 'jake', at: [-4.4, 7.90, -88.6], base: -0.27, back: -6.5, front: 9.5, a: -1, out: -1.45 },
  // Hers as the Ise's (build/ships/owari.py).
  owari: { deep: 0.55, aero: 'jake', at: [-4.4, 7.90, -88.6], base: -0.27, back: -6.5, front: 9.5, a: -1, out: -1.45 },
  // Athwart her on the after deckhouse, thrown off to starboard.
  mutsu: { deep: 0.55, aero: 'jake', at: [5.5, 9.90, -36.97], base: 0, out: 1.45, back: -5.6, front: 10.4, a: -1 },
  // Hers to port between her after tower and No.3, on its column (build/ships/nagato.py), stowed
  // pointing ahead and trained out over her port beam.
  nagato: { deep: 0.55, aero: 'jake', at: [5.5, 9.90, -32.4], base: 0, out: 1.45, back: -5.6, front: 10.4, a: -1 },
  // On the turntable on her hangar's roof (build/ships/scharnhorst.py).
  scharnhorst: { deep: 0.55, aero: 'arado', at: [0, 15.25, -28.5], base: 0, out: 1.45, back: -7.0, front: 7.4, a: 0.5 },
  // On her hangar's roof (build/ships/frithjof.py), as the Scharnhorst's.
  frithjof: {
    deep: 0.55, aero: 'arado', at: [0, 15.25, -28.5], base: 0, out: 1.45, back: -7.0, front: 7.4, a: 0.5,
  },
  // On her turntable beside her boats (build/ships/beowulf.py), stowed fore and aft and trained out over her
  // port side to shoot.
  beowulf: {
    deep: 0.55, aero: 'arado', at: [1.9, 13.93, -14.2], base: 0, out: 1.45, back: -7.0, front: 7.0, a: -3,
  },
  // On her stand abaft her hangar (`CAT` in build/ships/hipper_up.py), stowed along its roof and trained out
  // over her port side to shoot.
  hipper: {
    deep: 0.55, aero: 'arado', at: [0, 14.2, -10.6], base: 0, out: 1.45, back: -5.5, front: 7.2, a: 0,
  },
  // Laid across her waist, low on her deck between her funnels (build/ships/hagen.py).
  hagen: { aero: 'arado', cross: true, at: [0, 6.9, -17.9], gauge: 1.29, front: 11.7, a: 6.9, high: 0.6, draw: false },
  // Laid across her waist, low on her deck between her funnels (build/ships/hildebrand.py).
  hildebrand: { aero: 'arado', cross: true, at: [0, 5.05, -12], gauge: 1.2, front: 11.3, a: 6.9, high: 0.25, draw: false },
  // On her turntable abaft Dora, where the design of 1939 has it (build/ships/kurfurst.py): athwart her, trained out to shoot.
  kurfurst: { deep: 0.55, aero: 'arado', at: [0, 8.40, -109], base: PI / 2, out: 0.2, back: -7.0, front: 7.4, a: 0.5 },
  // On the turntable on her quarterdeck, its girder stowed fore and aft and trained out over her
  // starboard quarter (build/ships/soyuz.py).
  soyuz: { deep: 0.7, aero: 'kor1', at: [-1, 6.0, -119.3], base: PI, rest: -0.06, out: 0.75, back: -12.4, front: 10.6, a: -1.5 },
  // On the turntable on its house between her funnels (build/ships/sevastopol.py).
  sevastopol: { deep: 0.8, aero: 'kor1', at: [0, 12.25, -10.9], base: 0, out: 1.3, back: -10, front: 10, a: -4.5 },
  // Either side of her long house, on a turntable at its after end, its girder lying along the house's wall
  // (build/ships/napoli.py).
  napoli: { deep: 0.62, aero: 'ro43', pair: true, at: [7.58, 8.08, -11.1], base: 0, rest: 0, out: 1.2, back: -0.8, front: 16.4, a: 6.2 },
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
  // Hers on their columns abreast No.4 turret (build/ships/hyuga.py).
  hyuga: { deep: 0.7, aero: 'suisei', pair: true, at: [13.2, 11.4, -32], base: 0, out: 1.0, back: -7.0, front: 16.4, a: -1 },
  // Hers on their columns at either edge of her aircraft deck (build/ships/musashi.py),
  // stowed along the edge and pointing aft.
  musashi: {
    deep: 0.93, aero: 'jake', pair: true, astern: true, at: [10.6, 11, -106.4], base: -2.96, out: 0.8, back: -6.6, front: 12.2, a: -2,
  },
  // The Yamato's the same (donotredo: her model is as it was; only the
  // catapult is worked, as the Shikishima's and the Satsuma's are).
  yamato: { deep: 0.91, aero: 'jake', pair: true, at: [10.35, 11.45, -114.5], base: 0.08, out: 0.9, back: -8.1, front: 11.3, a: -4 },
};
