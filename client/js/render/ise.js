// IJN Ise, drawn from the owner's model of her sister Hyuga.
//
// The second pair of Japan's Great War dreadnoughts as rebuilt in 1937: two
// hundred and sixteen metres, twelve 35.6 cm/45 in six twin turrets -- two
// forward, two back to back amidships and two aft -- a pagoda of a bridge, a
// single funnel and twenty-five knots.
//
// Her hull, her pagoda, her funnel and her mainmast, her turrets and her
// guns are the model -- "Japanese Battleship Hyuga" by kriss50
// (https://skfb.ly/ptuAM), under Creative Commons Attribution 4.0; the two
// sisters were alike to the rivet in 1941 -- cut by
// build/prepare-ise-hull.mjs (see build/kriss-hull.mjs), and put together by
// krissShip.js with her armour and her insides.
//
// The model draws her sixteen 14 cm in the battery under her upper deck, from
// abaft her funnel to No.2's barbette, and cut free of her they train (see
// build/prepare-ise-hull.mjs). But it draws the battery as an open trench
// down her side: her forecastle deck stops short of her side, her side stops
// at her upper deck under it, and there is no inner wall behind the guns, so
// that from abeam the sea showed straight through her. So her casemates are
// built here (see CASEMATES in iseLines.js): her forecastle deck carried out
// to her side, her side carried up to it with a port for each gun, the
// battery's inner wall, and a rail and a lip along the deck's new edge. And
// under her bridge, between the after end of her forward 12.7 cm sponson and
// where the wall of the deck over the battery takes up again, the model
// draws no wall either: it is plated here too.
//
// She wears the Satsuma's colours and her look (satsumaLook.js), as her
// sister the Hyuga does. Her mainmast yard is the model's flat sheet taken
// off her (see build/prepare-ise-hull.mjs), drawn here as the round spar it
// was. And where the model's bow section meets the citadel's, 63.2 m
// forward, the two do not follow the same line and the sea showed through
// the slit between them: a bulkhead closes it (seams.js).
import * as D from './iseHull.data.js';
import { krissShip } from './krissShip.js';
import { satsumaGuns } from './yamatoGuns.js';
import { batteryWalls } from './iseDress.js';

const SHIP = krissShip({
  id: 'ise', data: D,
  paints: { steel: 0x6b6d73, steelDark: 0x4e5055, gun: 0x6b6d73, gunDark: 0x4e5055, deckDark: 0x736c66 },
  // In the Satsuma's look at its full strength, her paint the shade it is
  // (not lightened as a dark ship's is).
  look: 'satsuma', weathered: true, lift: false,
  // Her 25 mm triples: the Satsuma's own, textured as her model draws them
  // (yamatoGuns.js); her 12.7 cm her own model's.
  own: { light: satsumaGuns },
  // Her belt from forward of No.1 to abaft No.6, her armour deck over it, and
  // the barbettes of her six turrets.
  armour: { citadel: [-70, 65], deck: 4.4, foot: -3.0, inset: 0.6, barbette: 4.4 },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const iseSurfaceY = SHIP.surfaceY;
export { BRIDGE_GAP, BARBETTE3, ports, YARD, SEAMS, SHELL, BATTERY_WALL, CASEMATES, batteryWalls } from './iseDress.js';
export const buildIse = () => SHIP.build(batteryWalls);
export const iseParts = SHIP.parts;
