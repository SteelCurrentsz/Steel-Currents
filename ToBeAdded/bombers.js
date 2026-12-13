// The G4M1 Betty, taken out of the game 13 Dec 2026, kept whole.
// `BETTY` goes back into BOMBERS (shared/bombers.js) after the Junkers, and
// 'betty' back into BOMBER_ORDER after 'junkers'; `BETTY_AERO` back into the
// flight table in shared/aero.js after the Ju 88's.
export const TO_BE_ADDED_BOMBERS = {
  // The long-legged one. She would fly a thousand miles out, put a torpedo
  // into a battleship and fly a thousand miles home, and she did exactly that
  // to Prince of Wales and Repulse -- with no armour and no sealing in her
  // tanks, which is the other half of her reputation.
  betty: {
    name: 'G4M Betty',
    fullName: 'Mitsubishi G4M1 Model 11',
    role: 'Land-based torpedo bomber',
    nation: 'ijn',
    crew: 7,
    span: 24.89, length: 20.00,
    weight: 9.5, empty: 6.8,
    speed: 266, cruise: 196,
    ceiling: 27890, reach: 3250,
    armour: 0,
    engines: '2 × Kasei 11 radials, 1,530 hp',
    payload: 2200,
    load: '1 × Type 91 torpedo, or 12 × 60 kg',
    turrets: 2,
    stations: 'Dorsal, tail',
    // Every gun position aboard, powered or not, in the order the model
    // builds them -- the simulation fights each one, and each can be shot out.
    posts: ['dorsal', 'tail'],
    // Where each one is on her, [up, forward] in metres off her middle and
    // her centreline, as the owner's model has them (build/heavy-source.mjs).
    postAt: [[1.52, -0.79], [0.52, -9.81]],
    guns: 5,
    calibre: '20 mm Type 99, 7.7 mm Type 92',
    arcs: 'Dorsal 360°, tail 60°',
    blurb: 'Two thousand miles of legs, and not an ounce of armour.',
  },
};

export const BETTY_AERO = {
  betty: {
    mass: 12500, wing: 78.1, span: 24.88, clMax: 1.50, cd0: 0.0265,
    thrust: 24000, vMax: 119, name: 'G4M1',
    helix: 0.044, gLimit: 2.6,
  },
};
