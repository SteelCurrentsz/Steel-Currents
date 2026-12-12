// HMS Tiger and IJN I-53, as they stood in SHIP_CLASSES (shared/ships.js)
// when they were taken out of the game. Not loaded by anything: to put a
// ship back, paste her entry into SHIP_CLASSES (see README.md).
import { KNOTS } from '../shared/math.js';
const AP = 'ap', HE = 'he';

// A copy of shells() in shared/ships.js (not exported there).
function shells(caliber, apDamage, heDamage, pen, velocity, fireChance) {
  return {
    [AP]: { type: AP, caliber, damage: apDamage, pen, velocity, fuseArm: Math.round(caliber / 6), fireChance: 0.02, drag: 0.0022 },
    [HE]: { type: HE, caliber, damage: heDamage, pen: Math.round(caliber / 6), velocity: velocity * 0.96, fuseArm: 0, fireChance, drag: 0.0026 },
  };
}

export const TO_BE_ADDED = {
  tiger: {
    // HMS Tiger, the last and the finest of the Royal Navy's "splendid cats":
    // eight 13.5-inch in four twin turrets -- A and B forward, Q abaft her
    // funnels, X aft -- ten 6-inch in a battery in her
    // side, two 3-inch high-angle guns, and four submerged 21-inch tubes, on
    // a hull that made twenty-nine knots on her trials. Completed in October
    // 1914, she fought at the Dogger Bank three months later with Beatty's
    // battlecruisers, and at Jutland, where she took eighteen heavy hits and
    // kept her place in the line; she was the last battlecruiser of her war
    // in commission, and was scrapped in 1932.
    //
    // She is drawn from the owner's models of her (see tiger.js and
    // build/prepare-tiger-hull.mjs), at her own length, 214.6 m, and her own
    // breadth, floated at 9.9 m, her draught at deep load.
    id: 'tiger',
    name: 'Tiger',
    fullName: 'HMS Tiger',
    className: 'Tiger',
    type: 'BB',
    typeName: 'Battlecruiser',
    nation: 'gbr',
    blurb: 'The last of the splendid cats: eight thirteen-and-a-half-inch guns on a twenty-nine-knot hull, at the Dogger Bank and at Jutland.',
    hull: {
      // Where her funnels come out, [across, along, up] in metres off her
      // model: what she makes smoke from. See funnelsOf in game.js.
      funnels: [[0, 16.1, 22.9], [0, 2.1, 22.9], [0, -12.3, 22.9]], length: 214.6, beam: 27.6, draft: 9.9, superstructure: 1.4 },
    hp: 50500,
    // Twenty-eight knots designed for, on four shafts; she made twenty-nine
    // on her trials at an overload of eighty-five thousand horse-power.
    maxSpeed: 28 * KNOTS,
    reverseSpeed: 7 * KNOTS,
    accel: 0.4,
    turnRate: 0.045,
    rudderShift: 14,
    speedLossInTurn: 0.17,
    concealment: 15600,
    fireDetectPenalty: 6900,
    // No radar: she was paid off in 1931, before there was any.
    radarRange: 0,
    repairCooldown: 100,
    repairHeal: 0.13,
    smokeCharges: 0,
    // Nine inches of belt over her machinery and magazines, six and five at
    // her ends forward and four aft; three inches of deck at most: a
    // battlecruiser's armour, bought with speed.
    armor: { belt: 229, deck: 64, citadel: 229, bow: 102, superstructure: 25 },
    turrets: [
      // A on her forecastle and B superfiring over it, trained ahead; Q
      // abaft her third funnel, clear of her boilers, and X on her quarterdeck,
      // trained astern; each where the model stood it.
      { id: 0, name: 'A', x: 0, z: 58.57, angle: 0.01, arc: 2.6, rest: 0, guns: 2, my: 7.41,
        lift: [[-2.3, -2.26, 0], [-2.27, -2.17, 0.009], [-2.13, -1.89, 0.009], [-1.83, -1.78, 0.009], [-1.79, -1.7, 0.018], [-1.71, -1.64, 0.009], [-1.65, -1.61, 0], [-1.62, -1.52, 0.009], [-1.53, -1.43, 0.018], [-1.44, -1.42, 0.009], [-1.43, -1.35, 0], [-1.31, -1.09, 0.009], [-1.06, -1, 0.009], [-1.01, -0.81, 0.018], [-0.82, -0.79, 0.009], [-0.8, -0.65, 0.018], [-0.66, -0.61, -0.008], [-0.62, -0.56, 0], [-0.57, -0.35, 0.009], [-0.36, -0.34, 0], [-0.35, -0.13, 0.009], [-0.14, -0.11, -0.008], [0.13, 0.15, -0.008], [0.14, 0.17, 0], [0.16, 0.61, 0.009], [0.6, 0.69, 0], [0.68, 0.75, -0.008], [0.74, 0.76, 0.009], [0.75, 0.82, 0.018], [0.81, 0.92, 0.027], [0.91, 1.04, 0.018], [1.03, 1.11, 0.009], [1.1, 1.2, 0.018], [1.19, 1.29, 0], [1.37, 1.43, 0], [1.42, 1.44, 0.009], [1.43, 1.46, 0.018], [1.45, 1.57, 0.027], [1.56, 1.58, 0.018], [1.57, 1.71, 0.009], [1.7, 1.81, 0.018], [1.8, 2.13, 0.009], [2.15, 2.28, 0.009]],
        mask: [[-2.61, -2.52, -0.008], [-2.51, -2.45, -0.008], [-2.28, -2.26, 0], [-2.27, -2.19, 0.009], [-2.11, -2.01, 0.009], [-2.02, -1.99, 0], [-1.99, -1.91, 0.009], [-1.81, -1.77, 0.009], [-1.78, -1.71, 0.018], [-1.72, -1.66, 0.009], [-1.67, -1.61, 0], [-1.6, -1.52, 0.009], [-1.51, -1.45, 0.018], [-1.46, -1.43, 0.009], [-1.44, -1.37, 0], [-1.29, -1.21, 0.009], [-1.22, -1.19, 0], [-1.2, -1.1, 0.009], [-1.04, -0.98, 0.009], [-0.99, -0.82, 0.018], [-0.83, -0.79, 0.009], [-0.8, -0.67, 0.018], [-0.68, -0.65, 0], [-0.66, -0.53, 0.009], [-0.54, -0.37, 0.018], [-0.38, -0.32, 0], [-0.33, -0.23, 0.027], [-0.24, -0.21, 0.018], [-0.22, -0.16, 0.027], [-0.17, -0.09, 0.035], [-0.1, -0.07, 0.009], [-0.08, 0.08, 0.053], [0.07, 0.17, 0.018], [0.16, 0.19, 0.009], [0.18, 0.24, 0.027], [0.23, 0.26, 0.009], [0.25, 0.38, 0.027], [0.37, 0.61, 0.018], [0.6, 0.66, 0.009], [0.65, 0.71, 0.027], [0.7, 0.76, 0], [0.75, 0.78, 0.009], [0.77, 0.83, 0.018], [0.82, 0.9, 0.027], [0.89, 1.03, 0.018], [1.03, 1.1, 0.009], [1.12, 1.18, 0.018], [1.17, 1.27, 0], [1.38, 1.44, 0], [1.43, 1.46, 0.009], [1.45, 1.48, 0.018], [1.47, 1.55, 0.027], [1.54, 1.57, 0.018], [1.56, 1.71, 0.009], [1.71, 1.79, 0.018], [1.78, 1.99, 0.009], [1.99, 2.11, 0.009], [2.12, 2.27, 0.009], [2.26, 2.32, 0], [2.45, 2.54, -0.008], [2.55, 2.63, -0.008]] },
      { id: 1, name: 'B', x: 0, z: 44.27, angle: 0, arc: 2.67, rest: 0, guns: 2, my: 10.33 },
      { id: 2, name: 'Q', x: 0, z: -25.27, angle: 3.12, arc: 2.61, rest: 3.1416, guns: 2, my: 7.96,
        lift: [[-0.61, -0.53, 0.123]],
        mask: [[2.6, 2.63, 0.009], [2.62, 2.65, 0.044], [2.64, 2.72, 0.07], [2.71, 2.74, 0.027], [2.73, 2.82, 0.07], [2.9, 3, -0.008], [3.02, 3.05, -0.008], [3.04, 3.07, 0.009], [3.06, -3.06, 0.035], [-3.07, -3.04, 0.009], [-3.05, -3.02, -0.008], [-2.96, -2.87, -0.008], [-2.82, -2.73, 0.07], [-2.74, -2.71, 0.018], [-2.72, -2.64, 0.07], [-2.65, -2.62, 0.044], [-2.63, -2.6, 0.009], [-0.59, -0.53, 0.123]] },
      { id: 3, name: 'X', x: 0, z: -66.97, angle: 3.14, arc: 2.68, rest: 3.1416, guns: 2, my: 5.87,
        lift: [[0.44, 0.5, 0.123], [0.49, 0.52, 0.088], [0.51, 0.54, 0.027], [-0.54, -0.51, 0], [-0.52, -0.49, 0.053], [-0.5, -0.44, 0.105]],
        mask: [[0.44, 0.48, 0.123], [0.47, 0.5, 0.105], [0.49, 0.52, 0.027], [2.88, 2.96, -0.008], [2.95, 3.02, 0], [3.04, 3.07, 0], [3.06, 3.12, 0.009], [3.11, -3.09, -0.008], [-3.02, -2.94, 0], [-2.95, -2.88, -0.008], [-0.52, -0.49, 0], [-0.5, -0.44, 0.105]] },
    ],
    gun: {
      name: '13.5"/45 Mk V', role: 'surface',
      // Five below the horizontal to twenty up in her Mk II turrets.
      elev: { min: -0.087, max: 0.349 },
      // Pivot to muzzle on the model's turret.
      reach: 11.9,
      caliber: 343, reload: 30, traverse: 0.05, range: 21000, sigma: 1.45,
      // The 1,400 lb heavy shell: 760 m/s.
      shells: shells(343, 10500, 4900, 470, 760, 0.2),
    },
    torpedoes: {
      // Her four submerged 21-inch tubes, two a side: a pair forward of her
      // forward barbette and a pair abaft her after one, each to a sluice
      // door in her side three metres under the water.
      mounts: [
        { id: 0, x: 1.5, z: 80, angle: 1.35, arc: 1.84, tubes: 1, my: -3,
          mask: [[0.41, 3.1]] },
        { id: 1, x: -1.5, z: 80, angle: -1.35, arc: 1.84, tubes: 1, my: -3,
          mask: [[-3.1, -0.41]] },
        { id: 2, x: 1.5, z: -80, angle: 1.79, arc: 1.84, tubes: 1, my: -3,
          mask: [[0.04, 2.77]] },
        { id: 3, x: -1.5, z: -80, angle: -1.79, arc: 1.84, tubes: 1, my: -3,
          mask: [[-2.77, -0.04]] },
      ],
      // The mk2: its warhead, speed and range are the torpedo's own (shared/torpedoes.js).
      type: 'mk2',
      name: '21" Mk II torpedo', role: 'surface', caliber: 533,
      tubeLabel: '21"',
      reach: 6.25,
      inHull: true,
      traverse: 0.35,
      reload: 150,
      detection: 1300, arming: 400, spread: 0.06, floodChance: 0.34,
      launch: {
        eject: 9, stagger: 0, lanes: [0], lie: 3.1, muzzle: 6.25, wet: true, clear: 4.5,
        fish: { len: 6.0, r: 0.267, kind: 'mk15' },
      },
    },
    // Her 6-inch/45 Mk VII singles as the model has them, five a side in her
    // battery along her upper deck, each in a port of her side. Each trains
    // in its port; its barrel swings in a ball in her side.
    secondary: {
      name: '6"/45 BL Mk VII', role: 'surface',
      elev: { min: -0.122, max: 0.244 },
      reach: 6.6,
      caliber: 152, reload: 7.5, traverse: 0.14, range: 12000, sigma: 1.5,
      shells: shells(152, 3300, 2500, 150, 773, 0.12),
      mounts: [
        { x: 10.973, z: 23.6, angle: 1.51, arc: 0.91, rest: 1.4814, guns: 1, my: 5 },
        { x: -10.919, z: 23.6, angle: -1.51, arc: 0.9, rest: -1.4731, guns: 1, my: 5 },
        { x: 11.768, z: 12.9, angle: 1.54, arc: 0.95, rest: 1.5334, guns: 1, my: 5 },
        { x: -11.737, z: 12.9, angle: -1.55, arc: 0.95, rest: -1.5384, guns: 1, my: 5 },
        { x: 12.066, z: 1.5, angle: 1.56, arc: 0.96, rest: 1.5639, guns: 1, my: 5 },
        { x: -12.036, z: 1.5, angle: -1.56, arc: 0.96, rest: -1.5553, guns: 1, my: 5 },
        { x: 12.144, z: -9.2, angle: 1.56, arc: 0.96, rest: 1.5653, guns: 1, my: 5 },
        { x: -12.151, z: -9.2, angle: -1.56, arc: 0.96, rest: -1.5689, guns: 1, my: 5 },
        { x: 10.805, z: -36.5, angle: 1.67, arc: 0.88, rest: 1.7, guns: 1, my: 5 },
        { x: -10.795, z: -36.5, angle: -1.67, arc: 0.88, rest: -1.7099, guns: 1, my: 5 },
      ],
    },
    aa: {
      range: 5000, dps: 12,
      guns: [
        // Her two QF 3-inch 20 cwt high-angle guns, the model's own, one a
        // side at her deck edge abreast her mainmast: what she had against
        // Zeppelins.
        { name: 'QF 3" 20 cwt', caliber: 76, role: 'dp', reload: 3.0, range: 5000, piece: 'aa',
          elev: { min: -0.175, max: 1.57 },
          mounts: [
            { x: 8.4, z: -43.8, angle: 3.02, arc: 3.1, rest: 1.57, guns: 1, my: 8.42,
              mask: [[-0.1, -0.06, 0.262], [-0.07, -0.04, 0.088], [-0.05, 0.03, 0.07], [0.02, 0.08, 0.088], [0.07, 0.14, -0.017], [0.13, 0.19, -0.026], [-3.07, -2.9, -0.026], [-2.86, -2.8, -0.026], [-2.81, -2.73, -0.017], [-2.74, -2.71, 0], [-2.72, -2.55, 0.035], [-2.56, -2.5, 0.175], [-2.51, -2.48, 0.088], [-2.49, -2.46, -0.017], [-2.47, -2.45, -0.026], [-2.37, -2.31, -0.026], [-2.32, -2.24, -0.017], [-2.25, -2.22, -0.026], [-1.65, -1.63, -0.017], [-1.64, -1.59, 0.018], [-1.6, -1.54, 0.035], [-1.55, -1.5, 0.018], [-1.51, -1.49, -0.017], [-0.99, -0.93, -0.026], [-0.92, -0.82, -0.026], [-0.71, -0.61, -0.026], [-0.62, -0.6, 0], [-0.61, -0.58, 0.018], [-0.59, -0.53, 0.053], [-0.54, -0.49, 0.035], [-0.5, -0.41, 0.053], [-0.42, -0.35, 0.262], [-0.36, -0.16, 0.524], [-0.17, -0.14, 0.437]] },
            { x: -8.4, z: -43.8, angle: -3.02, arc: 3.1, rest: -1.57, guns: 1, my: 8.41,
              mask: [[0.14, 0.17, 0.437], [0.16, 0.36, 0.524], [0.35, 0.42, 0.262], [0.41, 0.5, 0.053], [0.49, 0.54, 0.035], [0.53, 0.59, 0.053], [0.58, 0.61, 0.018], [0.6, 0.62, 0], [0.61, 0.71, -0.026], [0.82, 0.92, -0.026], [0.93, 0.99, -0.026], [1.49, 1.51, -0.017], [1.5, 1.55, 0.018], [1.54, 1.6, 0.035], [1.59, 1.64, 0.018], [1.63, 1.65, -0.017], [2.22, 2.25, -0.026], [2.24, 2.32, -0.017], [2.31, 2.37, -0.026], [2.45, 2.47, -0.026], [2.46, 2.49, -0.017], [2.48, 2.51, 0.088], [2.5, 2.56, 0.175], [2.55, 2.72, 0.035], [2.71, 2.74, 0], [2.73, 2.81, -0.017], [2.8, 2.86, -0.026], [2.9, 3.07, -0.026], [-0.19, -0.13, -0.026], [-0.14, -0.07, -0.017], [-0.08, -0.02, 0.088], [-0.03, 0.05, 0.07], [0.04, 0.07, 0.088], [0.06, 0.1, 0.262]] },
          ] },
      ],
    },
    planes: null,
    datasheet: {
      displacement: 28430,
      aircraft: 0,
      mainRounds: 640,
      secondary: { caliber: 152, label: '6"', barrels: 10, rounds: 1200 },
      tertiary: [
        { caliber: 76, label: '3"', barrels: 2, rounds: 600 },
      ],
    },
  },
  i53: {
    // IJN I-53, a Type C3 boat of the I-52 class: a hundred and eight metres,
    // six 53 cm tubes in her bow and nineteen Type 95s, the Long Lance's
    // oxygen drive in a submarine's torpedo. Commissioned in 1944, she was
    // refitted early in 1945 to carry Kaiten -- her deck gun landed and six of
    // the manned torpedoes put on cradles on her casing in its place -- and
    // took them out against the American convoys off Okinawa and the
    // Philippines. On 24 July 1945 her Kaiten sank the destroyer escort
    // Underhill. She survived the war.
    //
    // She is drawn from the owner's model of her (see i53.js and
    // build/prepare-i53-hull.mjs), credited on the Credits screen, and her six
    // Kaiten from the owner's model of one (kaiten.js).
    id: 'i53',
    name: 'I-53',
    fullName: 'IJN I-53',
    className: 'Type C3',
    type: 'SS',
    typeName: 'Submarine',
    nation: 'jpn',
    blurb: 'Six bow tubes and six Kaiten on her deck: manned torpedoes, steered in by hand, each hitting four times as hard as a Mark 14.',
    hull: { length: 108.7, beam: 9.3, draft: 5.25, superstructure: 0.9 },
    hp: 12700,
    // Seventeen and a half knots on the surface on her two diesels; six and
    // a half under it.
    maxSpeed: 17.7 * KNOTS,
    reverseSpeed: 5 * KNOTS,
    accel: 0.5,
    turnRate: 0.075,
    rudderShift: 4.2,
    speedLossInTurn: 0.18,
    concealment: 4000,
    fireDetectPenalty: 4600,
    // Her Type 22 surface search set.
    radarRange: 8000,
    repairCooldown: 96,
    repairHeal: 0.07,
    smokeCharges: 0,
    armor: { belt: 18, deck: 6, citadel: 18, bow: 6, superstructure: 6 },
    dive: {
      periscope: 12, max: 36,
      rate: 2.4, blow: 3.4,
      oxygen: 900, recharge: 95,
      speed: 6.5 * KNOTS,
      concealment: 1400,
    },
    // Her deck gun was landed for the Kaiten: she has no gun but her 25 mm.
    turrets: [],
    gun: {
      name: 'None', role: 'surface',
      elev: { min: -0.1, max: 0.6 },
      reach: 0.5,
      caliber: 20, reload: 9999, traverse: 1, range: 1000, sigma: 1.4,
      shells: shells(20, 1, 1, 1, 800, 0.004),
    },
    // Six 53 cm tubes in her bow, inside her pressure hull, and the Type 95:
    // oxygen, fifty knots, and next to no wake.
    torpedoes: {
      mounts: [
        { id: 0, x: 0, z: 48.0, angle: 0, arc: 0.30, tubes: 6, my: -1.8,
          bores: [[-0.62, 0.0, 0.5], [0.62, 0.0, 0.5], [-0.62, -1.0, 0.5], [0.62, -1.0, 0.5], [-0.62, -2.0, 0.5], [0.62, -2.0, 0.5]],
          launch: { eject: 9, stagger: 0.5, lanes: [-0.62, 0.62, -0.62, 0.62, -0.62, 0.62], lie: -3.11, muzzle: 0.5, wet: true, clear: 4.2,
            fish: { len: 7.15, r: 0.267, kind: 'type95' } } },
      ],
      // The type95: its warhead, speed and range are the torpedo's own (shared/torpedoes.js).
      type: 'type95',
      name: 'Type 95 torpedo', role: 'surface', caliber: 533,
      tubeLabel: '53 cm',
      reach: 0.6,
      inHull: true,
      traverse: 0.0,
      reload: 100,
      // Oxygen: the wake of a Long Lance, which is to say almost none.
      detection: 800, arming: 300, spread: 0.035, floodChance: 0.4,
    },
    // The Kaiten: six on her casing, three abaft her tower and three forward
    // of it, each on its cradle. Each goes in turn (see launchKaiten in
    // sim.js): it rolls off its cradle over her side into the sea, and runs
    // at thirty knots, homing on the nearest enemy ahead of it -- clumsily,
    // turning less hard than a modern homing torpedo -- unless its pilot
    // steers it himself: left and right, down, and up as far as the surface.
    // There are six and no more: they are not reloaded.
    kaiten: {
      type: 'kaiten',
      name: 'Type 1 Kaiten',
      carried: 6,
      // Where each one lies, in the order they go, and the side it is
      // pushed off: the outer two of each three first, then the middle one
      // across where one of them was.
      racks: [
        { x: -1.45, z: -9.0, y: 4.95, side: -1 },
        { x: 1.45, z: -9.0, y: 4.95, side: 1 },
        { x: 0, z: -21.5, y: 4.95, side: -1 },
        { x: -1.45, z: 26.0, y: 4.95, side: -1 },
        { x: 1.45, z: 26.0, y: 4.95, side: 1 },
        { x: 0, z: 31.5, y: 4.95, side: 1 },
      ],
      // Let go off its cradle, it rolls across her casing -- quicker every
      // second, `roll` metres a second more -- over her side, and drops in
      // this far clear of it.
      roll: 2.5, clear: 1.0,
      // How hard it can be put round, radians a second -- by its pilot's
      // hands or by itself -- and how fast it goes up or down, metres a
      // second. A modern homing torpedo turns at 0.14 to 0.2.
      turn: 0.11, climb: 1.5,
      // Left to itself it runs in on the nearest enemy ahead of it, inside
      // this many metres and this far either side of its course.
      seek: 2000, cone: 0.6,
      // The depth it goes in at and the deepest it can be taken.
      startDepth: 3, maxDepth: 40,
      // Its periscope and its wake, at thirty knots under a few metres of sea.
      detection: 1000,
    },
    // A twin 25 mm Type 96 on the after end of her bridge.
    aa: {
      range: 2600, dps: 10,
      guns: [
        { name: '25 mm Type 96', caliber: 25, role: 'aa', reload: 0.16, range: 2600, elev: { min: -0.17, max: 1.40 }, build: 'twin25',
          mounts: [
            { x: 0, z: 3.5, angle: Math.PI, arc: 2.4, rest: Math.PI, guns: 2, my: 7.7 },
          ] },
      ],
    },
    planes: null,
    datasheet: {
      displacement: 2095,
      aircraft: 0,
      mainRounds: 0,
      torpedoesCarried: 19,
      kaiten: 6,
      tertiary: [
        { caliber: 25, label: '25mm', barrels: 2, rounds: 2000 },
      ],
    },
  },
};
