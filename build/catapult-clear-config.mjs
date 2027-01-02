// What has to go from each ship for her catapult to be clear, for
// catapult-clear.mjs. `take`: boxes [x0, x1, y0, y1, z0, z1]; every piece of
// the model wholly inside one goes. `keep`: boxes whose pieces stay. `part`:
// boxes a long piece (a railing's wire) is cut away in, and only there. `most`:
// how big a thing (metres corner to corner) met on the way may be and still be
// taken off without being named (6). `auto: false`: only what is named.
export const CLEAR = {
  // The little staff on her launch's cabin, under the girder as it swings.
  b65: { take: [[3.2, 3.9, 10.3, 12, -20.3, -19.1]] },
  // The models' own scouts, and the gear they stood on.
  yamato: { take: [[8.9, 12.1, 10.1, 11.9, -122.9, -102.9], [-12.1, -8.9, 9.6, 11.9, -122.9, -102.9]] },
  // Her old scout's hull, and her boat cranes' booms, swung in over the new.
  fargo: { take: [[4.8, 7.8, 6.6, 7.7, -81, -59.6], [-7.8, -4.8, 6.6, 7.7, -81, -59.6]] },
  // Her stern crane stood in the wing's way as the scout went.
  // The starboard crane's boom and its falls, lying across.
  // Her old girder, and the derrick boom over the scout's tail.
  // Two spare floats, and the derricks' booms over the scout with their lifts.
  // Her old girder, and the floats stowed beside it.
  // The crane lying across her stern.
  // Her crane, her ensign staff, and the stops that caught the car.
  // Her ensign staff.
  // The stands on her girder, and her ensign staff.
  satsuma: {
    take: [[9.3, 12.7, 10.4, 15, -132.1, -110.5], [-12.7, -9.3, 9.9, 15, -132.1, -110.5]],
    keep: [[9.4, 12.6, 10.9, 11.3, -125, -121.8], [-12.6, -9.4, 10.2, 10.8, -125, -121.6]],
  },
  satsuma2: {
    take: [[9.7, 13.7, 10.9, 15, -144.9, -123.2], [-13.7, -9.7, 10.3, 15, -144.9, -123.2]],
    keep: [[10, 13.2, 11.1, 11.5, -137.6, -134.4], [-13.2, -10, 10.4, 11, -137.6, -134.2]],
  },
  algerie: { take: [], part: [[7.0, 8.1, 7.2, 8.2, 12.7, 17.2]] },
  dunkerque: { take: [[-1.6, 1.6, 8.1, 9.7, -105, -77], [1.1, 2.55, 7.6, 8.9, -92.7, -89.7], [-2.6, 2.6, 9.4, 11.5, -99, -90]] },
};
