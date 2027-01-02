// Akagi (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Akagi. Laid down as a battlecruiser of the Eight-Eight fleet and converted on the
// slip after the Washington treaty: two hundred and sixty metres, forty-one thousand tonnes
// at full load, thirty-one knots, and as she was rebuilt in 1938 a single flight deck the
// length of her that falls away to her stern, an island amidships to port, her funnel turned
// out of her starboard side and down over the water, and the six 20 cm guns she kept on
// a shelf along her quarters. Ninety-one aircraft -- Zeros, Vals and Kates -- and Nagumo's
// flagship at Pearl Harbor, Darwin and in the Indian Ocean; set on fire by a single bomb from
// Richard Best's Dauntless at Midway, and scuttled the next morning.
//
// Her hull, her island in its padding of rolled hammocks, her funnels, her galleries and every
// gun of hers were laid out in Blender over the owner's five pictures of her
// (build/ships/akagi.py, akagi_up.py, akagi_form.py), cut for the game by build/prepare-akagi-hull.mjs, and are put
// together by carrier.js with her planking along the slope of her flight deck, her three lifts
// cut through it, her hangar and her air group, and her deck evolution.
import * as D from './akagiHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  id: 'akagi', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js); her flight
  // deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: false, lift: false,
  // The widest forward, one abaft her island, and a narrow one aft on the slope of her deck:
  // the one that works her launches and her recoveries.
  lifts: [
    { z: 47.0, hw: 7.9, hd: 5.7, ch: 1.2 },
    { z: -11.25, hw: 6.0, hd: 6.05, ch: 1.1 },
    { z: -76.75, hw: 4.25, hd: 6.25, ch: 0.9 },
  ],
  // The upper of her hangars, under her flight deck; past the ends of them she is open over
  // her forecastle, over her boats and over her quarterdeck.
  hangar: { y: 13.0, top: 17.6, z: [-86, 100], hw: 11.5, under: (z) => (z > 56 ? 6.6 : z > -86 ? 13.0 : z > -101 ? 7.9 : 5.8) },
  citadel: { z: [-62, 76], deck: 4.5, top: 4.9, foot: -3.5 },
  // Her deck is rounded over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const akagiSurfaceY = SHIP.surfaceY;
export const buildAkagi = () => SHIP.build();
export const akagiParts = SHIP.parts;
