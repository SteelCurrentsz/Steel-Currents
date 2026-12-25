// What has to go from each ship for her catapult to be clear, for
// catapult-clear.mjs. `take`: boxes [x0, x1, y0, y1, z0, z1]; every piece of
// the model wholly inside one goes. `keep`: boxes whose pieces stay. `part`:
// boxes a long piece (a railing's wire) is cut away in, and only there. `most`:
// how big a thing (metres corner to corner) met on the way may be and still be
// taken off without being named (6). `auto: false`: only what is named.
export const CLEAR = {
  // The model's own scouts, and the gear they stood on.
  lion: { take: [[-7, 7, 7.45, 13, -19, -4]] },
  fiji: { take: [[-7, 7, 8.3, 14, -9, 7]] },
  n3: { take: [[-6, 1, 7.94, 10.5, -78, -72]] },
  pennsylvania: { take: [[-8.5, 8.5, 5.6, 9, -84, -66]] },
  maryland: { take: [[-7, 6, 5.05, 9, -85, -70.5]] },
  newmexico: { take: [[-7, 9, 5.15, 9, -85, -71.5]] },
  sanmartin: { take: [[3.5, 8.1, 6.1, 9.5, -93, -72]] },
  desmoines: { take: [[4.8, 9.2, 8.6, 13, -97.5, -74.5], [-9.2, -4.8, 8.6, 13, -97.5, -74.5]] },
  ise: { take: [[-7.5, -1.7, 5.4, 9, -95, -74]] },
  owari: { take: [[-7.5, -1.7, 5.4, 9, -95, -74]] },
  // (And the derrick boom that lay across hers.)
  mutsu: { take: [[-11.5, 9, 9.2, 14, -37.5, -33.5], [-5, 0.6, 10, 29, -44.2, -26.3]] },
  scharnhorst: { take: [[-4.1, 4.1, 13.2, 17, -34.5, -20.5]] },
  frithjof: { take: [[-4.4, 4.4, 14.05, 18, -36.2, -21.8]] },
  beowulf: { take: [[-2.4, 4.8, 12.3, 16.5, -22, -7]] },
  hipper: { take: [[-4, 4, 12.95, 17, -15.6, -1.8]] },
  hagen: { take: [[-6, 6, 6.18, 11, -22, -13.5], [5.5, 8.9, 6.15, 9, -18.9, -17], [-8.9, -5.5, 6.15, 9, -18.9, -17]] },
  hildebrand: { take: [[5.2, 8.15, 4.1, 6.85, -10.95, -9.3], [-8.15, -5.2, 4.1, 6.85, -10.95, -9.3], [8, 11.1, 4.9, 9.6, -20, -16.9], [-11.1, -8, 4.9, 9.6, -20, -16.9]] },
  sevastopol: { take: [[-0.8, -0.6, 12.1, 13.5, -19.3, 4.2], [-6.2, 6.2, 12.6, 18.5, -20, 4.6]] },
  napoli: { take: [[-4.8, -3.8, 5.1, 7.1, -12, -11.8], [3.8, 4.8, 5.1, 7.1, -12, -11.8], [4.4, 5.9, 5.85, 9, -14, 7], [-5.9, -4.4, 5.85, 9, -14, 7]] },
  takao: { take: [[8.4, 11.6, 6.9, 11, -33.5, -12.8], [-11.6, -8.4, 6.9, 11, -33.5, -12.8]] },
  maya: { take: [[8.4, 11.6, 6.9, 11, -33.5, -12.8], [-11.6, -8.4, 6.9, 11, -33.5, -12.8]] },
  hyuga: { take: [[11.6, 14.8, 9.4, 13.6, -42, -15], [-14.8, -11.6, 9.4, 13.6, -42, -15]] },
  yamato: { take: [[8.9, 12.1, 10.1, 11.9, -122.9, -102.9], [-12.1, -8.9, 9.6, 11.9, -122.9, -102.9]] },
  texas: { take: [[-4, 1, 8.2, 13, -29.5, -7]] },
  // Her old scout's hull, and her boat cranes' booms, swung in over the new.
  warspite: { take: [[-6.5, 3.7, 7.35, 9.4, -21.6, -19.5], [4, 9.9, 11.6, 14.8, -29.4, -11.1], [-9.9, -4, 11.6, 14.8, -29.4, -11.1]] },
  fargo: { take: [[4.8, 7.8, 6.6, 7.7, -81, -59.6], [-7.8, -4.8, 6.6, 7.7, -81, -59.6]] },
  // Her stern crane stood in the wing's way as the scout went.
  tennessee: { take: [[-0.4, 0.5, 6, 15.2, -91.2, -80.8]] },
  alaska: { take: [[10.5, 13, 9.6, 10.8, -12.9, 8.3], [-13, -10.5, 9.6, 10.8, -12.9, 8.3]] },
  // The starboard crane's boom and its falls, lying across.
  indianapolis: { take: [[5.6, 9.7, 10.5, 12, -8, 13.7], [-4.9, 0.8, 11.3, 21.6, -13.2, -2.3], [-9, -4.3, 9.4, 13.7, -3.4, 6.2]] },
  // Her old girder, and the derrick boom over the scout's tail.
  // Two spare floats, and the derricks' booms over the scout with their lifts.
  b65: { part: [[-7.3, -7.2, 8.3, 9.1, -20.7, -14.9]], take: [[-2.2, 3, 8.2, 9.8, -31, -9.7]] },
  // Her old girder, and the floats stowed beside it.
  oyodo: { take: [[-5.4, -3.3, 7.4, 8.4, -81.7, -79.5], [-2.4, 2.4, 7.1, 8.45, -78.1, -59.8]] },
  // The crane lying across her stern.
  roma: { take: [[-10, 0.4, 7, 8.45, -116.3, -100.4], [-0.4, 0.4, 7, 7.45, -108.2, -87.2]] },
  // Her crane, her ensign staff, and the stops that caught the car.
  morosini: { take: [[0.405, 0.5, 5.13, 5.4, -97.5, -95.9], [-0.5, -0.405, 5.13, 5.4, -97.5, -95.9], [-8.3, 0.3, 5, 6, -100.8, -90.3], [-0.2, 0.2, 3.5, 10, -105.6, -105.2], [-0.4, 0.4, 5.05, 5.4, -95.9, -95.7]] },
  // Her ensign staff.
  borgia: { take: [[-0.1, 0.1, 8.38, 8.75, -104, -84], [-0.2, 0.2, 5.8, 16.1, -114.2, -113.7]] },
  // Her cranes, which stood in the wings' way.
  bismarck: { take: [[4.9, 16, 12.3, 22.7, -6.4, 8.2], [-16, -4.9, 12.3, 22.7, -6.4, 8.2]] },
  tirpitz: { take: [[4.9, 16, 12.3, 22.7, -6.4, 8.2], [-16, -4.9, 12.3, 22.7, -6.4, 8.2]] },
  // The stands on her girder, and her ensign staff.
  soyuz: { take: [[-0.7, 0.7, 8.35, 10.5, -123.1, -119.7], [-1.5, 1.5, 5.9, 16, -137.5, -133.3]] },
  satsuma: {
    take: [[9.3, 12.7, 10.4, 15, -132.1, -110.5], [-12.7, -9.3, 9.9, 15, -132.1, -110.5]],
    keep: [[9.4, 12.6, 10.9, 11.3, -125, -121.8], [-12.6, -9.4, 10.2, 10.8, -125, -121.6]],
  },
  satsuma2: {
    take: [[9.7, 13.7, 10.9, 15, -144.9, -123.2], [-13.7, -9.7, 10.3, 15, -144.9, -123.2]],
    keep: [[10, 13.2, 11.1, 11.5, -137.6, -134.4], [-13.2, -10, 10.4, 11, -137.6, -134.2]],
  },
  yodo: { take: [[-6.7, -4.5, 5.8, 9.2, -104.6, -85.8]] },
  dunkerque: { take: [[-1.6, 1.6, 8.1, 9.7, -105, -77], [1.1, 2.55, 7.6, 8.9, -92.7, -89.7], [-2.6, 2.6, 9.4, 11.5, -99, -90]] },
  kirov: { take: [[-3.05, 3.05, 8.35, 10.1, -10.7, 13.2]] },
  ajax: { take: [[-0.5, 0.6, 9, 9.85, -17.6, -3]] },
  agano: { take: [[-0.65, 0.65, 8, 9.3, -39, -19]] },
  aki: { take: [[14.4, 15.4, 15.4, 15.5, -99.8, -91.4], [-15.4, -14.4, 15.4, 15.5, -99.8, -91.4]] },
  yumihari: { part: [[11.9, 13.5, 7, 7.1, -18.25, -8.7]], take: [[12, 13.5, 6.1, 7.2, -17, -9.9]] },
};
