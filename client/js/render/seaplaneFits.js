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
  // The fixed cross-deck D-type abaft her after funnel, with a Walrus on it.
  repulse: {
    aero: 'walrus', cross: true, at: [0, 7.9, -29.5], a: 6.85, front: 10.8, draw: false,
    cut: [[-7.5, 7.5, 8.3, 14, -37, -21]],
  },
  // The King George V's, on the Lion's model: the model's cross-deck girder
  // between her funnels, a Walrus out either way along it.
  kgv: {
    aero: 'walrus', cross: true, at: [0, 6.95, -10.8], front: 14.6, draw: false,
  },
  // Her cross-deck catapult between the hangars and her funnel, the same.
  // One Walrus on her girder: her boat cranes' booms lie where a second one's
  // wings would be, and the two together lapped tails.
  warspite: {
    aero: 'walrus', cross: true, one: true, at: [0, 7.4, -21.5], a: 3.83, front: 10.8, draw: false,
    cut: [[-7.5, 7.5, 7.8, 13.5, -29, -14]],
  },
  // A Leander: the girder on its turntable on her centreline between her
  // funnel and her mainmast, under the crane.
  ajax: {
    deep: 0.953, aero: 'walrus', at: [0, 10.5, -19], rest: 0.25, a: 8, base: 0, back: -1.5, front: 17, out: 1.2,
    cut: [[-1.4, 1.4, 9.4, 11.4, -21.5, -0.5]],
  },

  // ------------------------------------------- the Royal Netherlands Navy ----
  // The De Ruyter's Heinkel, on its turntable amidships abaft her funnel,
  // stowed fore and aft with a Fokker C.XI-W on it. (Her model's own is left
  // off her at build time: it is a piece of the model to itself.)
  deruyter: {
    deep: 0.787, aero: 'cxiw', at: [0, 9.9, 0.7], base: 0, back: -9.5, front: 6.4, a: -1.5, out: 1.2,
  },

  // ---------------------------------------------------- the US Navy ----
  // A Cleveland's quarterdeck: two catapults on their turntables either side
  // of the crane, stowed pointing forward and trained out over her quarters.
  cleveland: {
    deep: 0.922, aero: 'kingfisher', pair: true, at: [6.2, 8.8, -79.3], a: 8,
    base: 0, rest: 0.1, out: 1.16, back: -3, front: 18,
    // Clear of her quarterdeck (6.4-6.5 m there): cut lower, the deck went too.
    cut: [[3.4, 9.6, 6.8, 13, -84, -60], [-9.6, -3.4, 6.8, 13, -84, -60]],
  },
  fargo: {
    deep: 0.507, aero: 'kingfisher', pair: true, at: [5.8, 7.4, -86.5], a: 8,
    base: 0, rest: 0.1, out: 1.16, back: -3, front: 20,
    cut: [[3.6, 9, 6.3, 13, -90, -62], [-9, -3.6, 6.3, 13, -90, -62]],
  },
  wichita: {
    deep: 0.3, aero: 'kingfisher', pair: true, at: [5.6, 8.6, -86], a: 6,
    base: 0, rest: 0.1, out: 1.16, back: -3, front: 18,
  },
  // Her two on the fantail, lying forward and a little outboard, and trained
  // out abeam.
  louisiana: {
    deep: 0.3, aero: 'kingfisher', pair: true, at: [5.6, 7.3, -133.5], a: 6,
    base: 0.23, out: 1.3, back: -2, front: 17,
    cut: [[4.8, 10.5, 6.4, 9.5, -134, -124], [7.2, 10.5, 6.4, 9.5, -124, -115],
      [-10.5, -4.8, 6.4, 9.5, -134, -124], [-10.5, -7.2, 6.4, 9.5, -124, -115]],
  },
  // Her two on the fantail with a Kingfisher on each, and two more on deck.
  northcarolina: {
    deep: 0.717, aero: 'kingfisher', pair: true, at: [8.8, 6.3, -93], a: 8,
    base: 0, rest: 0.35, out: 1.0, back: -3, front: 19,
    cut: [[2.5, 10, 5.4, 12, -103, -72], [-10, -2.5, 5.4, 12, -103, -72], [-6, 6, 5.4, 12, -95, -80]],
  },
  // The Iowa's two on her fantail, forward of her crane, lying fore and aft
  // and trained out over her quarters to shoot. Her model drew neither:
  // both are drawn here, a Kingfisher on each.
  iowa: {
    deep: 0.901, aero: 'kingfisher', pair: true, at: [9.4, null, -113], lift: 1.3, a: 5,
    base: 0, rest: 0.05, out: 1.2, back: -3.5, front: 17,
  },
  // The Montana's, the Iowa's two where her fantail took them: as far out
  // across her broader quarterdeck (121.2/108.2 of 9.4 m), and moved aft with
  // it (shared/montanaLines.js).
  montana: {
    deep: 0.9, aero: 'kingfisher', pair: true, at: [10.53, null, -118.2], lift: 1.3, a: 5,
    base: 0, rest: 0.05, out: 1.2, back: -3.5, front: 17,
  },
  // One on her fantail: her plane on it, her two cranes either side.
  tennessee: {
    deep: 0.752, aero: 'kingfisher', at: [0, 6.9, -84], a: -7.4, base: PI, back: -9, front: 11, out: 1.2,
    cut: [[-1.6, 1.6, 5.8, 9.5, -96, -72], [-4.5, 4.5, 6.6, 9.5, -88, -79]],
  },
  // The Brooklyn's pair on her fantail, either side of her crane, each on a
  // turntable halfway along its girder: stowed pointing astern and trained
  // out over her quarters. The model's girders are left off her at build
  // time (build/prepare-brooklyn-hull.mjs).
  brooklyn: {
    deep: 0.922, aero: 'kingfisher', pair: true, astern: true, at: [6.17, 8.12, -72.59], base: PI,
    rest: 0.02, out: 1.16, back: -10.57, front: 10.57, a: -8.57,
  },
  // The Baltimore's pair on her fantail, either side of her centreline, each
  // on the turntable halfway along its girder where the model stands it:
  // stowed pointing ahead and trained out over her quarters. The model's
  // girders and Kingfishers are left off her at build time
  // (build/prepare-baltimore2-hull.mjs).
  // The Massachusetts's pair on her fantail, each turntable at its girder's
  // after end, the girder stowed running forward and a little outboard, as
  // the model lays them, and trained out over her quarter.
  massachusetts: { deep: 0.667, aero: 'kingfisher', pair: true, at: [6.97, 8.85, -93.0], base: 0.207, rest: 0, out: 1.1, back: -2.8, front: 19.1, a: 1.5 },
  baltimore: {
    deep: 0.345, aero: 'kingfisher', pair: true, at: [6.37, 8.68, -77.55], base: 0,
    rest: 0, out: 1.0, back: -10.58, front: 10.58, a: -8.6,
  },
  // The Tillman's pair on her quarterdeck either side abaft Y turret, each on
  // its pedestal halfway along its girder: stowed pointing ahead and trained
  // out over her quarters. The model's girders are left off her at build
  // time (build/prepare-tillman-hull.mjs).
  tillman: {
    deep: 0.922, aero: 'kingfisher', pair: true, at: [9.2, 8.56, -127.11], base: 0,
    rest: 0, out: 1.0, back: -11.51, front: 11.51, a: -9.31,
  },
  // Her pair amidships, out by her sides.
  alaska: {
    deep: 0.406, aero: 'kingfisher', pair: true, at: [10.2, 10.4, -6], base: 0, back: -2, front: 15, out: 0.9,
    cut: [[8.8, 12, 9.0, 13, -10, 10], [-12, -8.8, 9.0, 13, -10, 10]],
  },
  // On the roof of her hangar between her funnels, trained out to starboard.
  indianapolis: {
    deep: 0.924, aero: 'kingfisher', at: [-1, 13.2, -9.5], rest: -0.12, a: 2.5, base: -0.435, sgn: -1, back: -2.5, front: 15, out: 0.8,
    cut: [[-8.5, 0.5, 12.0, 15, -10, 6]],
  },
  // Her pair amidships, trained out over either beam.
  pensacola: {
    deep: 0.3, aero: 'kingfisher', cross: true, at: [0, 12.0, 4], front: 12.5,
    cut: [[2, 13.5, 8.5, 13.5, -2.5, 9.5], [-13.5, -2, 8.5, 13.5, -2.5, 9.5]],
  },
  // The one the model drew, trained out to starboard over her waist.
  neworleans: {
    deep: 0.838, aero: 'kingfisher', at: [-0.8, 12.2, -20.5], base: -PI / 2, sgn: -1, back: -2, front: 12,
    cut: [[-12.5, -0.8, 11.0, 16, -27, -14]],
  },

  // ---------------------------------------------- the Imperial Navy ----
  // Her girder on her centreline abaft her funnel, the two Jakes on it.
  agano: {
    deep: 0.686, aero: 'jake', at: [0, 10.0, -30], base: 0, back: -10, front: 11, out: 1.3,
    cut: [[-7.5, 7.5, 10.4, 15.5, -41, -12.5], [-1.6, 1.6, 8.9, 10.4, -41, -18]],
  },
  aoba: {
    deep: 1, aero: 'jake', at: [0, 9.4, -30], rest: 0.3, a: 8.4, base: PI, back: -2, front: 16, out: -1.2,
    cut: [[-1.6, 1.6, 8.3, 10.2, -47, -28.5]],
  },
  furutaka: {
    deep: 0.4, aero: 'jake', at: [0, 9.2, -27.5], base: 0, back: -9, front: 11, out: 1.2,
    cut: [[-1.4, 1.4, 8.6, 9.6, -37, -14], [-7.5, 7.5, 9.6, 14, -34, -21]],
  },
  b65: {
    deep: 0.311, aero: 'jake', at: [0, 9.6, -20], base: PI, back: -9, front: 8, out: -1.2,
    cut: [[-1.6, 2.6, 8.6, 10.4, -29, -10], [-7, 7, 9.6, 14.5, -9.5, 1.5]],
  },
  // The Kongo's: on her centreline between No.3 and No.4, its turntable at
  // its after end, stowed pointing forward and trained out to starboard.
  // The model's girder and its cradles are bare; build/prepare-kongo-hull.mjs
  // leaves them off her, and one is drawn here, a Jake on the car.
  // The Fuso's on her starboard quarter: the turntable at its fore end
  // abreast No.6, the girder stowed pointing aft and a little inboard, as the
  // model's lay, and trained out over her starboard quarter. The model's
  // girder is taken off her at build time (prepare-fuso-hull.mjs).
  fuso: {
    deep: 0.922, aero: 'jake', at: [-7.15, 5.0, -73.0], base: 2.913, sgn: 1, back: -1.5, front: 16, out: 0.9,
  },
  kongo: {
    deep: 0.922, aero: 'jake', at: [0, 7.7, -54.5], base: 0, back: -2.5, front: 17.5, out: 1.2,
  },
  // The Yumihari's: the Kongo's catapult, on her centreline on her upper
  // deck (6.2 m, as the Kongo's stands), its fore end stowed a little abaft
  // the foot of her funnel's sloped after face, its turntable at its after
  // end, stowed pointing forward and trained out to starboard. Her after
  // superstructure stands abaft it.
  yumihari: {
    deep: 0.524, aero: 'jake', at: [0, 7.7, -21.5], base: 0, back: -2.5, front: 17.5, out: 1.2,
  },
  // The aircraft cruisers: a catapult either side at the fore end of the
  // aircraft deck, abreast the mainmast, stowed aft and trained out -- far
  // enough out that the two Jakes' wings clear each other.
  mogami: {
    deep: 0.599, aero: 'jake', pair: true, at: [7.3, 8.7, -25], rest: -0.05, a: 6.5, base: PI, out: -1.3, back: -3, front: 14,
    cut: [[-4.5, 4.5, 7.9, 13, -46, -38]],
  },
  suzuya: {
    deep: 0.547, aero: 'jake', pair: true, at: [7.3, 8.5, -25.5], rest: -0.06, a: 8, base: PI, out: -1.3, back: -3, front: 14,
  },
  tone: {
    deep: 0.556, aero: 'jake', pair: true, at: [7.3, 8.3, -36], rest: -0.12, a: 4.3, base: PI, out: -1.2, back: -3, front: 15,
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
  // Her great catapult on her quarterdeck, and the scout on it.
  oyodo: {
    deep: 0.53, aero: 'jake', at: [0, 8.6, -70], base: 0, back: -14, front: 14, out: 1.2,
    cut: [[-1.6, 1.6, 7.4, 9.2, -86, -54.5], [-8, 8, 8.8, 13, -82, -68]],
  },
  yodo: {
    deep: 0.938, aero: 'jake', pair: true, at: [7.2, 7.2, -100], rest: 0.08, a: 6, base: 0, out: 1.1, back: -3, front: 15,
    cut: [[2, 6, 6.2, 9, -106, -84], [-7.5, -3.5, 6.2, 9, -106, -84]],
  },

  // ----------------------------------------------------- the others ----
  // The Littorio's: fixed on her quarterdeck, pointing aft, the scout thrown
  // off over her stern.
  roma: {
    aero: 'ro43', at: [0, 7.0, -93], base: PI, back: 0, front: 23, draw: false,
    cut: [[-7, 7, 7.4, 12, -118, -103]],
  },
  // Fixed on her quarterdeck abaft Y, pointing aft.
  morosini: {
    aero: 'ro43', at: [0, 5.05, -88], base: PI, back: -8, front: 10, a: -5.5, draw: false, cut: [],
  },
  borgia: {
    aero: 'ro43', at: [0, 8.62, -88], base: PI, back: 0, front: 19, draw: false,
    cut: [[-6, 6, 8.95, 12.5, -101, -89]],
  },
  dunkerque: {
    deep: 0.3, aero: 'loire', at: [0, 9.6, -91], base: PI, back: -11.5, front: 11.5, out: 1.0,
    cut: [[-2, 2, 8.4, 10.8, -104, -78]],
  },
  // Trained out over her port side, as the model stood it.
  algerie: {
    deep: 0.967, aero: 'loire', at: [1, 11.2, 10.5], a: 6.6, rest: -0.12, base: PI / 2, back: -2, front: 15,
    cut: [[1.6, 17, 9.0, 14.5, 4, 14]],
  },
  lorraine: {
    deep: 0.911, aero: 'loire', at: [0, 6.0, -68], base: PI, back: -3, front: 11, out: 0.9,
    cut: [[-4.6, 4.2, 5.0, 8.5, -71, -58]],
  },
  kirov: {
    deep: 0.343, aero: 'kor1', at: [0, 10.6, -1], base: 0, back: -9.5, front: 9.5, out: 1.2,
    cut: [[-1.4, 1.4, 9.9, 13, -11, 10]],
  },
  // Her catapult on its turntable abaft her funnel, stowed over her port
  // bow and trained out to eighty-one degrees off it to shoot. The model's
  // own is left off her at build time (build/prepare-scheer-hull.mjs).
  scheer: {
    deep: 0.686, aero: 'arado', at: [-0.13, 11.167, -13.696], base: 0.8901, out: 0.53, back: -6.269, front: 7.341, a: 1.2,
  },
  // Her sister the Graf Spee's, off the same model.
  spee: {
    deep: 0.686, aero: 'arado', at: [-0.13, 11.167, -13.696], base: 0.8901, out: 0.53, back: -6.269, front: 7.341, a: 1.2,
  },
  // Her fixed double catapult athwart her abaft her funnel, the model's own
  // girder, throwing her Arado off either beam (each car 5.75 m out, so the
  // two Arados stand tail to tail clear of each other); the model's Arado is left
  // off her at build time (build/prepare-bismarck2-hull.mjs).
  bismarck: {
    aero: 'arado', cross: true, at: [0, 9.82, -8.85], front: 11.3, a: 6.75, draw: false,
  },
  // Her sister the Tirpitz's, off the same model.
  tirpitz: {
    aero: 'arado', cross: true, at: [0, 9.82, -8.85], front: 11.3, a: 6.75, draw: false,
  },
  // The Aki's pair on her flight deck abaft her lift, one either side of her
  // centreline: her model carries no catapult (the lattice girders along her
  // deck edges are her aircraft cranes, stowed flat), so both are drawn here,
  // each on a pedestal off her planking, stowed pointing ahead and trained out
  // over her beam to throw her Suisei off forward and outboard, clear of her
  // upperworks and of the aircraft parked forward of them.
  aki: {
    deep: 0.901, aero: 'suisei', pair: true, at: [7, null, -104], lift: 1.3, base: 0,
    rest: 0, out: 1.0, back: -3, front: 17,
  },
  // A cross-deck catapult between her funnels, bare.
  hannover: {
    aero: 'arado', cross: true, at: [0, 9.5, -7.3], a: 6.35, front: 10.8, draw: false,
    // A locker a side, under the bow of an Arado's float.
    cut: [[9.6, 10.8, 9.25, 10.8, -9.7, -8.6], [-10.8, -9.6, 9.25, 10.8, -9.7, -8.6]],
  },
};
