// IJN Kongo, drawn from the owner's model of her.
//
// The last capital ship built for Japan abroad, as she was in 1942 after her
// two rebuildings: a fast battleship of 222 metres, eight 35.6 cm/45 in four
// twin turrets -- No.1 and No.2 forward, No.3 abaft her mainmast and No.4 on
// her quarterdeck -- fourteen 15.2 cm in casemates in her side, four twin
// 12.7 cm, twin 25 mm and 13.2 mm about her pagoda and her funnels, and a
// catapult on her centreline between No.3 and No.4.
//
// Her hull, her pagoda, her funnels and her mainmast, her turrets and every
// gun of hers are the model -- "IJN Kongo" by oiopu
// (https://skfb.ly/o88Sz),
// under Creative Commons Attribution 4.0 -- cut by
// build/prepare-kongo-hull.mjs (see build/kriss-hull.mjs), and put together
// by krissShip.js with her armour and her insides, in the Satsuma's colours
// and her look (satsumaLook.js): her weathered plating and her teak.
//
// Her catapult is the model's girder taken off her and one that trains
// drawn in its place, a Jake on its car (seaplaneFits.js).
import * as D from './kongoHull.data.js';
import { krissShip } from './krissShip.js';

/**
 * The ports her 15.2 cm look out of, in her datasheet's order, pairs alike:
 * how far aft and forward of its pivot each embrasure is open, half a metre
 * out from its pivot, as the model draws it. Each gun stands in a recess in
 * her side, its back in the plane of the pivot and its cheeks flared out to
 * the side. The foremost and the after pair of the forward guns' recesses
 * open on along her side, the way they are stowed, and lay as any gun does
 * (null): their barrels never go out across the plane of a port.
 */
const PORTS = [
  null, null, [-1.9, 1.65], [-1.9, 1.65], [-2.1, 1.8], [-2.1, 1.8],
  [-1.95, 1.85], [-1.95, 1.85], [-1.7, 1.85], [-1.7, 1.85], null, null,
  [-3.0, 0.65], [-3.0, 0.65],
];
const PORT_OUT = 0.5;
// The embrasures' sill and head, a gun's height either side of its bore.
const PORT_Y = 5.5;
const PORT_HIGH = 0.6;

/**
 * Each casemate gun's port (`userData.casemate`, see survey-arcs.mjs and the
 * gun sight in game.js): its barrel goes out through her side there by
 * design, and its layer looks out through it.
 */
function ports(g) {
  g.userData.secMounts.forEach((m, i) => {
    if (!PORTS[i]) return;
    const [aft, fwd] = PORTS[i];
    const s = Math.sign(m.position.x);
    m.userData.casemate = {
      x: m.position.x + s * PORT_OUT, y: PORT_Y, z: m.position.z + (aft + fwd) / 2,
      half: (fwd - aft) / 2, high: PORT_HIGH,
    };
  });
}

const SHIP = krissShip({
  id: 'kongo', data: D,
  paints: { steel: 0x6b6d73, steelDark: 0x4e5055, gun: 0x6b6d73, gunDark: 0x4e5055, deckDark: 0x736c66 },
  // In the Satsuma's look at its full strength, her paint the shade it is
  // (not lightened as a dark ship's is).
  look: 'satsuma', weathered: true, lift: false,
  // Her belt from No.1's barbette to No.4's, her armour deck over it, and
  // the barbettes of her four turrets.
  // The armour deck half a metre under her quarterdeck (3.92 m at its
  // lowest): laid at 4 m it stood through the planking there, grey.
  armour: { citadel: [-72, 66], deck: 3.4, foot: -3.0, inset: 0.6, barbette: 4.4 },
  own: { after: ports },
});

export const { LOA, BEAM, zAt, keelY, deckOver, shellAt, LINES, deckAt, MOUNT_SEATS } = SHIP;
export const kongoSurfaceY = SHIP.surfaceY;
export const buildKongo = () => SHIP.build();
export const kongoParts = SHIP.parts;
