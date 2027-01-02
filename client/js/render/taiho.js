// Taiho (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
// Steel Currents: Naval Battles. This model was made for the game and is the game's own;
// her files carry its mark (see build/brand.mjs).
//
// IJN Taihō. The one armoured carrier Japan finished: two hangars under a flight deck plated
// with seventy-five millimetres of steel between her two lifts, her bow shut in to it, a big
// island to starboard with her funnel raked out over the water, and a hundred and twenty-six
// aircraft. Ozawa's flagship in the Philippine Sea, torpedoed by the Albacore and blown up by
// her own petrol vapour six and a half hours later, on 19 June 1944.
//
// Her hull, her island, her funnel, her galleries, her boats and every gun of hers were
// modelled in Blender (build/ships/taiho.py, taiho_form.py, taiho_up.py) as she was commissioned in March
// 1944, cut for the game by build/prepare-taiho-hull.mjs, and are put together by carrier.js
// with her planking, her two lifts cut through it, her hangar, her air group and her deck
// evolution.
import * as D from './taihoHull.data.js';
import { carrier } from './carrier.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = carrier({
  // Her deck is rounded over at both ends by her own plating, and carried on under it to meet it.
  ends: { aft: 0, fwd: 0, lap: [0.1, 0.1] },
  id: 'taiho', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js);
  // her flight deck planked, as a Japanese carrier's was, in the Satsuma's teak.
  paints: { ...SATSUMA_GEAR, flightDeck: 0x736c66 }, look: 'satsuma', weathered: false, lift: false,
  lifts: [
    // No.1, forward, at the fore end of her armoured deck.
    { z: 75.4, hw: 7.0, hd: 7.2, ch: 0.5 },
    // And No.2, aft, at the after end of it: the one that works her
    // launches and her recoveries.
    { z: -89.6, hw: 7.0, hd: 7.2, ch: 0.5 },
  ],
  // Her hangar, under her flight deck.
  hangar: { y: 7.6, top: 12.3, z: [-101, 86], hw: 8.8 },
  citadel: { z: [-72, 72], deck: 5.0, top: 5.6, foot: -3.6 },
});

export const { LOA, BEAM, FD, HANGAR, FD_FWD, FD_AFT, SPOT, LIFTS, zAt, keelY, shellAt, fdY, LINES, MOUNT_SEATS, ISLAND, hangarSpots, stepDeck } = SHIP;
export const taihoSurfaceY = SHIP.surfaceY;
export const buildTaiho = () => SHIP.build();
export const taihoParts = SHIP.parts;
