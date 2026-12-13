// The G4M1 Betty's entry in KINDS, build/heavy-source.mjs, taken out 13 Dec
// 2026. Paste it back into KINDS (after the Junkers') to build her again; the
// helpers it uses (BETTY, bettyRaw, bettyAt, segment, BETTY_PAINT) stay in
// heavy-source.mjs. Her model is ToBeAdded/models/Meshy_AI_Mitsubishi_G4M_Betty_*.glb
// (back to assets/models/).
/* eslint-disable */
const KINDS_BETTY = {
  // The G4M1, off the owner's Meshy model: one welded skin with no paint of
  // its own, nose along -x, a unit long, wheels down. Stretched to her real
  // span and length (Meshy's proportions are not quite hers), her wheels
  // left behind, her airscrews and her dorsal gun cut out of her by where
  // they are, and painted here (BETTY_PAINT) in the Navy's green over grey.
  betty: {
    src: 'Meshy_AI_Mitsubishi_G4M_Betty__1201134407_low_poly-maximum-compressed.glb',
    credit: 'the owner\'s Meshy model of the G4M1',
    turn: (x, y, z) => [z * BETTY.sx, y * BETTY.sy, -x * BETTY.sz],
    turnNormal: (x, y, z) => [z / BETTY.sx, y / BETTY.sy, -x / BETTY.sz],
    cl: 2.40, datum: [0, -0.047 * BETTY.sy, 0],
    drop: (c) => {
      const [x, y, z] = bettyRaw(c);
      // Her main wheels and legs, and the doors of their wells hanging open.
      return (Math.abs(Math.abs(z) - 0.229) < 0.08 && y < -0.15 && x > -0.27 && x < -0.05)
        || (Math.abs(Math.abs(z) - 0.229) < 0.075 && y < -0.138 && x > -0.3 && x < 0.02)
        || (x > 0.5 && x < 0.66 && Math.abs(z) < 0.05 && y < -0.135);
    },
    glass: () => false,
    paint: (c, n) => BETTY_PAINT(bettyRaw(c), [-n[2], n[1], n[0]]),
    // Her two Kasei, each a three-bladed airscrew ahead of a black cowling.
    engines: [[0.229 * BETTY.sx, -0.08 * BETTY.sy, 0.43 * BETTY.sz]],
    propR: 1.75, propAft: 0.5, propFwd: 0.6, hubR: 0.3,
    // The Type 92 in her dorsal blister, stowed aft and up; and the 20 mm in
    // her tail cone, which the model is too small to have and is made.
    guns: [
      { name: 'dorsal', at: bettyAt([0.07, 0.075, 0]), home: Math.PI,
        near: (c) => { const [x, y, z] = bettyRaw(c); return Math.abs(z) < 0.012 && segment([x, y], [0.095, 0.083], [0.178, 0.114]) < 0.009; } },
      { name: 'tail', at: bettyAt([0.825, -0.005, 0]), home: Math.PI, make: { len: 1.3, r: 0.035 } },
    ],
    bay: { z0: -0.1 * BETTY.sz, z1: 0.2 * BETTY.sz, y: -0.125 * BETTY.sy, x: 0.055 * BETTY.sx, deep: 0.6 },
    keep: 0.4,
    fine: 0.25,
  },
};
