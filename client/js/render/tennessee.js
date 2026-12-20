// DONOTREDO: the California is remade (19 Dec 2026): the owner's model of her
// in the Satsuma's colours and look, its doubled pieces and game traces taken
// off, and checked (no holes, every mounting the model's own and turning on
// its own seat: 14-inch triples, 5-inch twins, ten quad Bofors, forty-three
// Oerlikons). Leave her model and this file as they are. Rebuilt unthinned
// and her open faces closed (20 Dec 2026, owner's asking; see her script).
//
// USS California (BB-44), class id 'tennessee' (kept so saved load outs and
// designs still find her). Rebuilt after Pearl Harbor with bulges, a tower
// bridge and eight twin 5-inch/38: twelve 14-inch in four triples. At
// Surigao Strait.
//
// Her hull, her upperworks and her mountings are the model -- "USS California" by HappySunpore,
// under Creative Commons Attribution 4.0 -- cut by build/prepare-tennessee-hull.mjs
// (see build/kriss-hull.mjs), and put together by krissShip.js with her
// armour and her insides.
import * as D from './tennesseeHull.data.js';
import { krissShip } from './krissShip.js';
import { SATSUMA_GEAR } from './satsumaLook.js';

const SHIP = krissShip({
  id: 'tennessee', data: D,
  // In the Satsuma's colours and her look at full strength (satsumaLook.js).
  look: 'satsuma', weathered: true, lift: false,
  // Her belt over her machinery and her magazines, her armour deck over it,
  // and her barbettes; and, as her model's bulges are open shells (the port
  // one with plates left out), a lining inside them in her plating's grey
  // (`lining`, krissShip.js), so no gap looks into her.
  armour: { citadel: [-62, 52], deck: 5.0, foot: -3.6, inset: 0.5, barbette: 5.6,
    lining: { y: [1.2, 5.4], z: [-82, 72], inset: 0.2, paint: 'hullGrey' } },
  paints: { ...SATSUMA_GEAR, hullGrey: 0x6b6d73 },
  // Her insides held inside her plating as she is drawn (bottomHold.js): at
  // her fine bow and her stern her lines read wider than her plating near her
  // waterline, and her insides stood out through her forefoot and her
  // counter as pale plates (20 Dec 2026).
  holdBottom: true,
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const tennesseeSurfaceY = SHIP.surfaceY;
export const buildTennessee = () => SHIP.build();
export const tennesseeParts = SHIP.parts;
